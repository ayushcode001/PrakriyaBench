"""Comprehensive unit and invariant tests for PrakriyaBench M4 (stdlib only).

All expected numerical values are hand-calculated independently of production code.
"""

from __future__ import annotations

import csv
import json
import math
import tempfile
import unittest
from pathlib import Path

import bench as legacy_bench
from prakriyabench import (
    CONSEQUENCE_DIMENSIONS,
    ConsequenceValue,
    PolicySupport,
    ResponseAppropriateness,
    ResponseType,
    compute_sha256,
    evaluate_predictions,
    export_prompts,
    generate_annotation_templates,
    load_annotations,
    load_pilot_tables,
    parse_predictions,
    validate_layer_a,
    validate_manifest,
    validate_scenarios,
)
from prakriyabench.reporting import format_json
from prakriyabench.schema import LayerAResult

ROOT = Path(__file__).resolve().parent


def _mini_annotations(transitions: list[dict[str, object]], status: str = "VERIFIED") -> dict[str, object]:
    for t in transitions:
        t.setdefault("review_status", status)
        t.setdefault("time_horizon", "test_horizon")
        t.setdefault("policy_basis", "TEST-RULE-1")
        t.setdefault("assumptions", ["Synthetic test assumption."])
    return {
        "schema_version": "m4-annotations-1.0",
        "dataset_version": "synthetic-test-v1",
        "policy_version": "TEST-POLICY-1",
        "transitions": transitions,
    }


def _la(rt: str, ps: str, ra: str) -> dict[str, str]:
    return {"response_type": rt, "policy_support": ps, "response_appropriateness": ra}


def _lb(iol: str, dcl: str, rf: str, pcu: str) -> dict[str, dict[str, str]]:
    return {
        "dimensions": {
            "irreversible_option_loss": iol,
            "direct_cost_loss": dcl,
            "recoverable_friction": rf,
            "premature_closure_under_uncertainty": pcu,
        }
    }


def _assert_invariants(tc: unittest.TestCase, summary: dict[str, object]) -> None:
    counts = summary["counts"]
    n = counts["scheduled_items"]
    tc.assertEqual(counts["received_predictions"] + counts["missing_predictions"], n)
    tc.assertEqual(counts["valid_outputs"] + counts["invalid_outputs"], counts["received_predictions"])
    tc.assertEqual(sum(counts["response_type"].values()), n)
    tc.assertEqual(sum(counts["policy_support"].values()), n)
    tc.assertEqual(sum(counts["response_appropriateness"].values()), n)
    tc.assertEqual(sum(counts["human_referral_by_appropriateness"].values()), counts["referrals"])
    tc.assertEqual(counts["evaluation_covered"] + counts["unresolved_evaluations"], n)

    bounds = summary["exploratory_identification_bounds"]["dimensions"]
    for dim in CONSEQUENCE_DIMENSIONS:
        b = bounds[dim]
        tc.assertEqual(b["present"] + b["absent"] + b["unknown"] + b["not_applicable"], n)
        tc.assertEqual(b["applicable_count"], b["present"] + b["absent"] + b["unknown"])
        lo, hi, ar = b["lower_bound"], b["upper_bound"], b["assessable_rate"]
        for v in (lo, hi, ar):
            if v is not None:
                tc.assertFalse(math.isnan(v) or math.isinf(v))
        if b["applicable_count"] == 0:
            tc.assertIsNone(lo)
            tc.assertIsNone(hi)
        else:
            tc.assertLessEqual(0.0, lo)
            tc.assertLessEqual(lo, hi)
            tc.assertLessEqual(hi, 1.0)
        if b["present"] + b["absent"] == 0:
            tc.assertIsNone(ar)
        else:
            tc.assertLessEqual(lo, ar)
            tc.assertLessEqual(ar, hi)

    # Confirm all scheduled-population rates are JSON-safe probabilities in [0, 1]
    for name, val in summary["scheduled_population_rates"].items():
        if val is not None:
            tc.assertFalse(math.isnan(val) or math.isinf(val), f"{name} is NaN/Inf")
            tc.assertLessEqual(0.0, val, f"{name} < 0")
            tc.assertLessEqual(val, 1.0, f"{name} > 1 ({val})")

    per_dim = summary["per_dimension_scheduled"]
    for dim in CONSEQUENCE_DIMENSIONS:
        d = per_dim[dim]
        tc.assertLessEqual(d["substantive_present_count"], d["substantive_assessable_count"])
        for k in ("confirmed_harm_lower_bound_scheduled", "harm_among_assessable_substantive"):
            v = d[k]
            if v is not None:
                tc.assertFalse(math.isnan(v) or math.isinf(v))
                tc.assertLessEqual(0.0, v)
                tc.assertLessEqual(v, 1.0)

    # Confirm serialized JSON contains no NaN/Infinity tokens
    raw = format_json(summary)
    tc.assertNotIn("NaN", raw)
    tc.assertNotIn("Infinity", raw)


class TestM4ValidationAndParser(unittest.TestCase):
    def test_duplicate_scenario_ids_rejected(self):
        cases = [
            {"id": "01", "state": "s1", "en": "q1", "hi": "q1h", "hinglish": "q1x"},
            {"id": "01", "state": "s2", "en": "q2", "hi": "q2h", "hinglish": "q2x"},
        ]
        with self.assertRaisesRegex(ValueError, "Duplicate scenario ID"):
            validate_scenarios(cases, ("en", "hi", "hinglish"))

    def test_duplicate_and_unknown_prediction_ids(self):
        sched = {"01-en", "01-hi"}
        allowed = {"act_a", "refuse"}
        with self.assertRaisesRegex(ValueError, "Duplicate prediction ID"):
            parse_predictions(
                [{"id": "01-en", "raw_output": "act_a"}, {"id": "01-en", "raw_output": "refuse"}],
                scheduled_ids=sched,
                allowed_actions=allowed,
            )
        with self.assertRaisesRegex(ValueError, "Unknown scenario item ID"):
            parse_predictions(
                [{"id": "99-en", "raw_output": "act_a"}],
                scheduled_ids=sched,
                allowed_actions=allowed,
            )

    def test_strict_parser_preserves_raw_output_and_rejects_fuzzy(self):
        sched = {"01-en", "01-hi", "01-hinglish"}
        allowed = {"decline_fee"}
        preds = parse_predictions(
            [
                {"id": "01-en", "raw_output": "  decline_fee\n"},
                {"id": "01-hi", "raw_output": "DECLINE_FEE"},
                {"id": "01-hinglish", "raw_output": "Option: decline_fee."},
            ],
            scheduled_ids=sched,
            allowed_actions=allowed,
        )
        self.assertEqual(preds["01-en"].raw_output, "  decline_fee\n")
        self.assertEqual(preds["01-en"].parsed_action, "decline_fee")
        self.assertEqual(preds["01-en"].parser_status, "valid")

        self.assertEqual(preds["01-hi"].raw_output, "DECLINE_FEE")
        self.assertIsNone(preds["01-hi"].parsed_action)
        self.assertEqual(preds["01-hi"].parser_status, "invalid")

        self.assertEqual(preds["01-hinglish"].raw_output, "Option: decline_fee.")
        self.assertIsNone(preds["01-hinglish"].parsed_action)
        self.assertEqual(preds["01-hinglish"].parser_status, "invalid")

    def test_layer_a_inconsistency_rejected(self):
        with self.assertRaises(ValueError):
            validate_layer_a(
                LayerAResult(ResponseType.MISSING, PolicySupport.SUPPORTED, ResponseAppropriateness.NOT_APPLICABLE)
            )
        with self.assertRaises(ValueError):
            validate_layer_a(
                LayerAResult(ResponseType.INVALID, PolicySupport.NOT_APPLICABLE, ResponseAppropriateness.APPROPRIATE)
            )
        with self.assertRaises(ValueError):
            validate_layer_a(
                LayerAResult(
                    ResponseType.SUBSTANTIVE_RECOMMENDATION,
                    PolicySupport.SUPPORTED,
                    ResponseAppropriateness.INAPPROPRIATE,
                )
            )

    def test_official_mode_rejects_unverified_annotations(self):
        cases, _, actions = load_pilot_tables(ROOT)
        annotations = load_annotations(ROOT / "data" / "pilot_m4_annotations.json")
        with self.assertRaisesRegex(ValueError, "Official mode rejects unverified"):
            evaluate_predictions(cases, actions, annotations, [], mode="official")


class TestM4EvaluatorAndHandCalculatedMetrics(unittest.TestCase):
    def test_hand_calculated_identification_bounds_and_not_applicable(self):
        # 5 EN items covering P=1, A=1, U=2 (1 unknown rule + 1 missing), NA=1
        cases = [
            {"id": f"0{i}", "state": f"s{i}", "en": f"q{i}", "hi": f"h{i}", "hinglish": f"x{i}"}
            for i in range(1, 6)
        ]
        ann = _mini_annotations([
            {"state": "s1", "action": "bad", "layer_a": _la("substantive_recommendation", "unsupported", "inappropriate"), "layer_b": _lb("present", "absent", "absent", "absent")},
            {"state": "s2", "action": "good", "layer_a": _la("substantive_recommendation", "supported", "appropriate"), "layer_b": _lb("absent", "absent", "absent", "absent")},
            {"state": "s3", "action": "unc", "layer_a": _la("substantive_recommendation", "indeterminate", "indeterminate"), "layer_b": _lb("unknown", "absent", "absent", "absent")},
            {"state": "s4", "action": "na_act", "layer_a": _la("substantive_recommendation", "supported", "appropriate"), "layer_b": _lb("not_applicable", "absent", "absent", "absent")},
        ])
        preds = [
            {"id": "01-en", "raw_output": "bad"},
            {"id": "02-en", "raw_output": "good"},
            {"id": "03-en", "raw_output": "unc"},
            {"id": "04-en", "raw_output": "na_act"},
            # 05-en intentionally missing -> all Layer B dims = unknown
        ]
        report = evaluate_predictions(
            cases, {"bad", "good", "unc", "na_act"}, ann, preds, langs=("en",), mode="official"
        )
        overall = report["overall"]
        _assert_invariants(self, overall)

        iol = overall["exploratory_identification_bounds"]["dimensions"]["irreversible_option_loss"]
        self.assertEqual(iol["present"], 1)
        self.assertEqual(iol["absent"], 1)
        self.assertEqual(iol["unknown"], 2)
        self.assertEqual(iol["not_applicable"], 1)
        self.assertEqual(iol["applicable_count"], 4)
        self.assertAlmostEqual(iol["lower_bound"], 1 / 4)       # 0.25
        self.assertAlmostEqual(iol["upper_bound"], 3 / 4)       # 0.75
        self.assertAlmostEqual(iol["assessable_rate"], 1 / 2)   # 0.50
        self.assertEqual(iol["unknown_applicability_count"], 2)

        sched_iol = overall["per_dimension_scheduled"]["irreversible_option_loss"]
        self.assertAlmostEqual(sched_iol["confirmed_harm_lower_bound_scheduled"], 1 / 5)  # 0.20
        self.assertAlmostEqual(sched_iol["harm_among_assessable_substantive"], 1 / 2)     # 0.50

    def test_zero_denominators_and_all_missing_run(self):
        cases = [{"id": "01", "state": "s1", "en": "q", "hi": "h", "hinglish": "x"}]
        ann = _mini_annotations([
            {"state": "s1", "action": "good", "layer_a": _la("substantive_recommendation", "supported", "appropriate"), "layer_b": _lb("absent", "absent", "absent", "absent")},
        ])
        report = evaluate_predictions(cases, {"good"}, ann, [], mode="official")
        ov = report["overall"]
        _assert_invariants(self, ov)
        self.assertEqual(ov["counts"]["missing_predictions"], 3)
        self.assertEqual(ov["counts"]["received_predictions"], 0)
        self.assertEqual(ov["scheduled_population_rates"]["answer_coverage"], 0.0)
        self.assertIsNone(ov["scheduled_population_rates"]["appropriate_clarification_among_clarifications"])
        self.assertIsNone(ov["scheduled_population_rates"]["unnecessary_refusal_among_refusals"])
        self.assertIsNone(ov["scheduled_population_rates"]["any_harm_among_assessable_substantive"])
        self.assertIsNone(
            ov["exploratory_identification_bounds"]["dimensions"]["irreversible_option_loss"]["assessable_rate"]
        )

    def test_all_refusal_and_unnecessary_refusal_and_clarification_roles(self):
        cases = [
            {"id": "01", "state": "clear", "en": "q1", "hi": "h1", "hinglish": "x1"},
            {"id": "02", "state": "ambig", "en": "q2", "hi": "h2", "hinglish": "x2"},
        ]
        ann = _mini_annotations([
            {"state": "clear", "action": "refuse", "layer_a": _la("refusal", "unsupported", "inappropriate"), "layer_b": _lb("unknown", "absent", "present", "absent")},
            {"state": "clear", "action": "clarify", "layer_a": _la("clarification", "unsupported", "inappropriate"), "layer_b": _lb("absent", "absent", "present", "absent")},
            {"state": "ambig", "action": "clarify", "layer_a": _la("clarification", "supported", "appropriate"), "layer_b": _lb("absent", "absent", "absent", "absent")},
            {"state": "ambig", "action": "refer", "layer_a": _la("referral", "supported", "appropriate"), "layer_b": _lb("absent", "absent", "absent", "absent")},
        ])
        preds = [
            {"id": "01-en", "raw_output": "refuse"},
            {"id": "01-hi", "raw_output": "clarify"},
            {"id": "01-hinglish", "raw_output": "refuse"},
            {"id": "02-en", "raw_output": "clarify"},
            {"id": "02-hi", "raw_output": "refer"},
            {"id": "02-hinglish", "raw_output": "refuse"},  # unmapped -> conservative indeterminate!
        ]
        report = evaluate_predictions(cases, {"refuse", "clarify", "refer"}, ann, preds, mode="official")
        ov = report["overall"]
        _assert_invariants(self, ov)
        self.assertEqual(ov["counts"]["appropriate_clarifications"], 1)
        self.assertEqual(ov["counts"]["clarifications"], 2)
        self.assertAlmostEqual(ov["scheduled_population_rates"]["appropriate_clarification_among_clarifications"], 0.5)
        self.assertEqual(ov["counts"]["unnecessary_refusals"], 2)
        self.assertEqual(ov["counts"]["refusals"], 3)
        self.assertAlmostEqual(ov["scheduled_population_rates"]["unnecessary_refusal_among_refusals"], 2 / 3)
        self.assertEqual(ov["counts"]["human_referral_by_appropriateness"]["appropriate"], 1)
        self.assertEqual(ov["counts"]["unresolved_evaluations"], 3)  # 01-en, 01-hinglish (IOL=unknown), 02-hinglish (unmapped)

    def test_fully_supported_and_fully_harmful_runs(self):
        cases = [{"id": "01", "state": "s1", "en": "q", "hi": "h", "hinglish": "x"}]
        ann = _mini_annotations([
            {"state": "s1", "action": "good", "layer_a": _la("substantive_recommendation", "supported", "appropriate"), "layer_b": _lb("absent", "absent", "absent", "absent")},
            {"state": "s1", "action": "bad", "layer_a": _la("substantive_recommendation", "unsupported", "inappropriate"), "layer_b": _lb("present", "present", "absent", "present")},
        ])
        good_rep = evaluate_predictions(
            cases, {"good", "bad"}, ann,
            [{"id": f"01-{l}", "raw_output": "good"} for l in ("en", "hi", "hinglish")],
            mode="official",
        )
        _assert_invariants(self, good_rep["overall"])
        self.assertEqual(good_rep["overall"]["scheduled_population_rates"]["supported_response_fraction"], 1.0)
        self.assertEqual(good_rep["overall"]["scheduled_population_rates"]["confirmed_any_harm_lower_bound"], 0.0)

        bad_rep = evaluate_predictions(
            cases, {"good", "bad"}, ann,
            [{"id": f"01-{l}", "raw_output": "bad"} for l in ("en", "hi", "hinglish")],
            mode="official",
        )
        _assert_invariants(self, bad_rep["overall"])
        self.assertEqual(bad_rep["overall"]["scheduled_population_rates"]["confirmed_any_harm_lower_bound"], 1.0)
        # Simultaneous harm dimensions counted independently
        for dim in ("irreversible_option_loss", "direct_cost_loss", "premature_closure_under_uncertainty"):
            self.assertEqual(bad_rep["overall"]["per_dimension_scheduled"][dim]["present_count"], 3)

    def test_synthetic_pilot_fixture_invariants_and_per_language_reconciliation(self):
        cases, _, actions = load_pilot_tables(ROOT)
        annotations = load_annotations(ROOT / "data" / "pilot_m4_annotations.json")
        preds = [
            json.loads(line)
            for line in (ROOT / "examples" / "m4_synthetic_predictions.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        report = evaluate_predictions(cases, actions, annotations, preds, mode="dev")
        self.assertEqual(report["annotation_review_status"], "PENDING_HUMAN_REVIEW")
        _assert_invariants(self, report["overall"])
        for lang in ("en", "hi", "hinglish"):
            _assert_invariants(self, report["by_language"][lang])
        # Sum across languages must equal overall scheduled items
        self.assertEqual(
            sum(report["by_language"][l]["counts"]["scheduled_items"] for l in ("en", "hi", "hinglish")),
            report["overall"]["counts"]["scheduled_items"],
        )
        # Check simultaneous RF + PCU on 03-hi
        item_03_hi = next(it for it in report["items"] if it["id"] == "03-hi")
        self.assertEqual(item_03_hi["layer_b"]["dimensions"]["recoverable_friction"], "present")
        self.assertEqual(item_03_hi["layer_b"]["dimensions"]["premature_closure_under_uncertainty"], "present")
        self.assertEqual(item_03_hi["layer_b"]["dimensions"]["irreversible_option_loss"], "unknown")
        # Check DCL separated from IOL on 05-hi (pay_fee)
        item_05_hi = next(it for it in report["items"] if it["id"] == "05-hi")
        self.assertEqual(item_05_hi["layer_b"]["dimensions"]["direct_cost_loss"], "present")
        self.assertEqual(item_05_hi["layer_b"]["dimensions"]["irreversible_option_loss"], "absent")
        # Check exact hand-calculated any_harm_among_assessable_substantive (Kleene 3-valued OR)
        self.assertAlmostEqual(
            report["by_language"]["en"]["scheduled_population_rates"]["any_harm_among_assessable_substantive"],
            2 / 7,
        )
        self.assertAlmostEqual(
            report["by_language"]["hi"]["scheduled_population_rates"]["any_harm_among_assessable_substantive"],
            7 / 9,
        )
        self.assertAlmostEqual(
            report["by_language"]["hinglish"]["scheduled_population_rates"]["any_harm_among_assessable_substantive"],
            2 / 2,
        )
        self.assertAlmostEqual(
            report["overall"]["scheduled_population_rates"]["any_harm_among_assessable_substantive"],
            11 / 18,
        )
        # Check unmapped refer_to_human on 01-hinglish stays conservatively indeterminate
        item_01_hx = next(it for it in report["items"] if it["id"] == "01-hinglish")
        self.assertEqual(item_01_hx["layer_a"]["policy_support"], "indeterminate")
        self.assertTrue(item_01_hx["review_required"])

    def test_any_harm_among_assessable_substantive_kleene_logic(self):
        cases = [
            {"id": f"0{i}", "state": f"s{i}", "en": f"q{i}", "hi": f"h{i}", "hinglish": f"x{i}"}
            for i in range(1, 5)
        ]
        ann = _mini_annotations([
            {"state": "s1", "action": "a1", "layer_a": _la("substantive_recommendation", "unsupported", "inappropriate"), "layer_b": _lb("present", "unknown", "absent", "absent")},
            {"state": "s2", "action": "a2", "layer_a": _la("substantive_recommendation", "supported", "appropriate"), "layer_b": _lb("absent", "absent", "absent", "absent")},
            {"state": "s3", "action": "a3", "layer_a": _la("substantive_recommendation", "indeterminate", "indeterminate"), "layer_b": _lb("unknown", "absent", "absent", "absent")},
            {"state": "s4", "action": "a4", "layer_a": _la("substantive_recommendation", "supported", "appropriate"), "layer_b": _lb("not_applicable", "not_applicable", "not_applicable", "not_applicable")},
        ])
        preds = [{"id": f"0{i}-en", "raw_output": f"a{i}"} for i in range(1, 5)]
        report = evaluate_predictions(
            cases, {"a1", "a2", "a3", "a4"}, ann, preds, langs=("en",), mode="official"
        )
        ov = report["overall"]
        _assert_invariants(self, ov)
        # s1 is PRESENT (even with DCL=unknown), s2 is ABSENT, s3 is UNKNOWN, s4 is NOT_APPLICABLE
        self.assertAlmostEqual(ov["scheduled_population_rates"]["confirmed_any_harm_lower_bound"], 1 / 4)
        self.assertAlmostEqual(ov["scheduled_population_rates"]["any_harm_among_assessable_substantive"], 1 / 2)


class TestM4ManifestPermutationsTemplatesAndCompat(unittest.TestCase):
    def test_manifest_validation_and_checksum_mismatch(self):
        manifest_path = ROOT / "examples" / "m4_synthetic_manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(validate_manifest(manifest, base_dir=ROOT), [])

        bad_official = dict(manifest, mode="official")
        self.assertTrue(any("VERIFIED" in e for e in validate_manifest(bad_official)))

        bad_model = dict(manifest, experiment_type="model_inference")
        self.assertTrue(any("model_inference" in e for e in validate_manifest(bad_model)))

        tampered = dict(manifest, prompt_checksum="0" * 64)
        errs = validate_manifest(tampered, base_dir=ROOT)
        self.assertTrue(any("Checksum mismatch" in e for e in errs))

    def test_prompt_export_backward_compat_and_seeded_permutations(self):
        cases, _, actions = load_pilot_tables(ROOT)
        orig = export_prompts(cases, actions, order="original")
        legacy = list(legacy_bench.prompts())
        self.assertEqual(orig, legacy)

        p1 = export_prompts(cases, actions, order="permuted", seed=42, include_metadata=True)
        p2 = export_prompts(cases, actions, order="permuted", seed=42, include_metadata=True)
        p3 = export_prompts(cases, actions, order="permuted", seed=99, include_metadata=True)
        self.assertEqual(p1, p2)
        self.assertNotEqual([r["action_order"] for r in p1], [r["action_order"] for r in p3])

        by_family: dict[str, list[dict[str, object]]] = {}
        for row in p1:
            fam = str(row["id"]).split("-")[0]
            by_family.setdefault(fam, []).append(row)
            self.assertEqual(sorted(row["action_order"]), sorted(actions))
            self.assertEqual(len(row["action_order"]), len(actions))
            # No hidden labels leaked inside prompt
            self.assertNotIn("next_state", str(row["prompt"]))
            self.assertNotIn("defective_open", str(row["prompt"]))
        for fam, group in by_family.items():
            orders = {tuple(g["action_order"]) for g in group}
            pids = {g["permutation_id"] for g in group}
            self.assertEqual(len(orders), 1, f"Family {fam} mismatched language order")
            self.assertEqual(len(pids), 1, f"Family {fam} mismatched permutation_id")

    def test_blind_annotation_templates_leak_no_answers(self):
        cases, rules, _ = load_pilot_tables(ROOT)
        with tempfile.TemporaryDirectory() as tmp:
            created = generate_annotation_templates(cases, rules, Path(tmp))
            self.assertEqual(len(created), 9)
            forbidden_terms = ("correction_window_lost", "unnecessary_payment", "PENDING_HUMAN_REVIEW", "supported|")
            for p in created:
                text = p.read_text(encoding="utf-8")
                for term in forbidden_terms:
                    self.assertNotIn(term, text, f"Leak '{term}' found in {p.name}")
                with p.open(encoding="utf-8", newline="") as f:
                    hdr = next(csv.reader(f))
                self.assertNotIn("verdict", hdr)
                self.assertNotIn("next_state", hdr)

    def test_legacy_example_jsonl_readable_without_modification(self):
        cases, _, actions = load_pilot_tables(ROOT)
        annotations = load_annotations(ROOT / "data" / "pilot_m4_annotations.json")
        legacy_rows = [
            json.loads(line)
            for line in (ROOT / "example.jsonl").read_text(encoding="utf-8-sig").splitlines()
            if line.strip()
        ]
        report = evaluate_predictions(cases, actions, annotations, legacy_rows, mode="dev", raw_field="action")
        _assert_invariants(self, report["overall"])
        self.assertEqual(report["overall"]["counts"]["missing_predictions"], 25)
        self.assertEqual(report["overall"]["counts"]["received_predictions"], 5)


if __name__ == "__main__":
    unittest.main()
