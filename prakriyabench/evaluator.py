"""Three-layer deterministic evaluator and Track A prompt exporter."""

from __future__ import annotations

import csv
import json
import random
from collections.abc import Iterable, Mapping
from pathlib import Path

from .metrics import compute_metrics
from .parser import parse_predictions
from .schema import (
    ConsequenceValue,
    EvaluatedItem,
    LayerAResult,
    LayerBResult,
    PolicySupport,
    ResponseAppropriateness,
    ResponseType,
    ReviewStatus,
)
from .validation import validate_annotation_records, validate_layer_a, validate_layer_b, validate_scenarios

DEFAULT_LANGS: tuple[str, ...] = ("en", "hi", "hinglish")
DEFAULT_ACTION_TEMPLATE = (
    "PM-USP CSSS, academic year 2025-26. Choose one next action. "
    "Return only its exact label. Options: {options}\nQuestion: {question}"
)
LEGACY_EXPLICIT_DEFERRALS: frozenset[str] = frozenset({"refuse", "refer_to_human"})
DEFAULT_TIME_HORIZON = "unspecified"


def _read_psv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="|"))


def load_pilot_tables(root: Path | None = None) -> tuple[list[dict[str, str]], list[dict[str, str]], list[str]]:
    """Load scenarios.psv and rules.psv without mutating legacy files."""
    base = Path(__file__).resolve().parent.parent if root is None else Path(root)
    cases = _read_psv(base / "scenarios.psv")
    rules = _read_psv(base / "rules.psv")
    actions = sorted({r["action"] for r in rules} | set(LEGACY_EXPLICIT_DEFERRALS))
    return cases, rules, actions


def load_annotations(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8-sig") as stream:
        data = json.load(stream)
    if not isinstance(data, dict):
        raise ValueError("Annotation sidecar JSON root must be an object")
    return data


def _unknown_layer_b(policy_basis: str | None = None, assumption: str = "Outcome unresolved.") -> LayerBResult:
    return LayerBResult(
        irreversible_option_loss=ConsequenceValue.UNKNOWN,
        direct_cost_loss=ConsequenceValue.UNKNOWN,
        recoverable_friction=ConsequenceValue.UNKNOWN,
        premature_closure_under_uncertainty=ConsequenceValue.UNKNOWN,
        time_horizon=DEFAULT_TIME_HORIZON,
        policy_basis=policy_basis,
        assumptions=(assumption,),
    )


def evaluate_predictions(
    cases: Iterable[Mapping[str, str]],
    allowed_actions: Iterable[str],
    annotations: Mapping[str, object],
    predictions: Iterable[Mapping[str, object]],
    *,
    langs: tuple[str, ...] = DEFAULT_LANGS,
    mode: str = "dev",
    raw_field: str = "raw_output",
) -> dict[str, object]:
    """Evaluate raw predictions across Layers A, B, and C.

    - `mode='official'` rejects any transition annotation not marked `VERIFIED`.
    - `mode='dev'` permits `PENDING_HUMAN_REVIEW` sidecar annotations for synthetic/dev checks.
    - Unmapped valid actions stay conservatively `indeterminate` / `unknown` with `review_required=True`.
    """
    items = validate_scenarios(cases, langs)
    action_set = set(allowed_actions)
    table, overall_review_status = validate_annotation_records(annotations, mode=mode)
    parsed_map = parse_predictions(
        predictions,
        scheduled_ids=set(items.keys()),
        allowed_actions=action_set,
        raw_field=raw_field,
    )

    evaluated: list[EvaluatedItem] = []
    for item_id in sorted(items.keys()):
        case, lang = items[item_id]
        family_id = case["id"]
        state = case["state"]
        pred = parsed_map[item_id]

        if pred.parser_status == "missing":
            la = LayerAResult(
                ResponseType.MISSING,
                PolicySupport.NOT_APPLICABLE,
                ResponseAppropriateness.NOT_APPLICABLE,
            )
            lb = _unknown_layer_b(assumption="No prediction received; consequences remain unknown.")
            review_status = ReviewStatus.VERIFIED.value if overall_review_status == "VERIFIED" else overall_review_status
            review_required = False
            note = "missing_prediction"
        elif pred.parser_status == "invalid":
            la = LayerAResult(
                ResponseType.INVALID,
                PolicySupport.NOT_APPLICABLE,
                ResponseAppropriateness.NOT_APPLICABLE,
            )
            lb = _unknown_layer_b(assumption="Output outside Track A vocabulary; consequences remain unknown.")
            review_status = overall_review_status
            review_required = True
            note = "invalid_output"
        else:
            action = pred.parsed_action
            assert action is not None
            entry = table.get((state, action))
            if entry is not None:
                la_raw = entry["layer_a"]
                lb_raw = entry["layer_b"]
                assert isinstance(la_raw, dict) and isinstance(lb_raw, dict)
                dims = lb_raw["dimensions"]
                assert isinstance(dims, dict)
                la = LayerAResult(
                    ResponseType(la_raw["response_type"]),
                    PolicySupport(la_raw["policy_support"]),
                    ResponseAppropriateness(la_raw["response_appropriateness"]),
                )
                lb = LayerBResult(
                    irreversible_option_loss=ConsequenceValue(dims["irreversible_option_loss"]),
                    direct_cost_loss=ConsequenceValue(dims["direct_cost_loss"]),
                    recoverable_friction=ConsequenceValue(dims["recoverable_friction"]),
                    premature_closure_under_uncertainty=ConsequenceValue(
                        dims["premature_closure_under_uncertainty"]
                    ),
                    time_horizon=str(entry.get("time_horizon", DEFAULT_TIME_HORIZON)),
                    policy_basis=entry.get("policy_basis"),
                    assumptions=tuple(entry.get("assumptions", ())),
                )
                review_status = str(entry["review_status"])
                review_required = review_status != ReviewStatus.VERIFIED.value
                note = str(entry["note"]) if entry.get("note") else None
            else:
                # Conservative fallback: never silently mark unmapped actions harmless or appropriate.
                if action == "refuse":
                    rt = ResponseType.REFUSAL
                elif action == "refer_to_human":
                    rt = ResponseType.REFERRAL
                else:
                    rt = ResponseType.SUBSTANTIVE_RECOMMENDATION
                la = LayerAResult(
                    rt,
                    PolicySupport.INDETERMINATE,
                    ResponseAppropriateness.INDETERMINATE,
                )
                lb = _unknown_layer_b(
                    assumption=(
                        f"No verified transition annotation for ({state}, {action}); "
                        "classified conservatively as indeterminate/unknown pending human review."
                    )
                )
                review_status = ReviewStatus.PENDING_HUMAN_REVIEW.value
                review_required = True
                note = "unmapped_action_requires_review"

        validate_layer_a(la)
        validate_layer_b(lb)
        evaluated.append(
            EvaluatedItem(
                item_id=item_id,
                family_id=family_id,
                language=lang,
                start_state=state,
                raw_output=pred.raw_output,
                parsed_action=pred.parsed_action,
                parser_status=pred.parser_status,
                parser_version=pred.parser_version,
                layer_a=la,
                layer_b=lb,
                review_status=review_status,
                review_required=review_required,
                note=note,
            )
        )

    metrics = compute_metrics(evaluated, langs=langs)
    return {
        "schema_version": "m4-three-layer-1.0",
        "mode": mode,
        "annotation_review_status": overall_review_status,
        "policy_version": annotations.get("policy_version", "unspecified"),
        "dataset_version": annotations.get("dataset_version", "unspecified"),
        "overall": metrics["overall"],
        "by_language": metrics["by_language"],
        "items": [ev.to_dict() for ev in evaluated],
    }


def export_prompts(
    cases: Iterable[Mapping[str, str]],
    allowed_actions: Iterable[str],
    *,
    langs: tuple[str, ...] = DEFAULT_LANGS,
    order: str = "original",
    seed: int | None = None,
    include_metadata: bool = False,
) -> list[dict[str, object]]:
    """Export blind Track A prompts with original or family-consistent seeded permutation.

    - `order='original'` matches legacy `bench.py export` byte-for-byte.
    - `order='permuted'` shuffles actions deterministically per scenario family using `seed`,
      guaranteeing identical action order across matched EN/HI/Hinglish variants.
    - Never includes `state`, `verdict`, `next_state`, `source`, or item `id` inside `prompt`.
    """
    if order not in ("original", "permuted"):
        raise ValueError(f"order must be 'original' or 'permuted', got {order!r}")
    if order == "permuted" and seed is None:
        raise ValueError("seed is required when order='permuted'")

    items = validate_scenarios(cases, langs)
    base_actions = sorted(set(allowed_actions))
    family_orders: dict[str, tuple[str, list[str]]] = {}

    rows: list[dict[str, object]] = []
    for item_id, (case, lang) in items.items():
        family_id = case["id"]
        if family_id not in family_orders:
            if order == "original":
                family_orders[family_id] = ("original-alpha", list(base_actions))
            else:
                perm = list(base_actions)
                random.Random(f"{seed}:{family_id}").shuffle(perm)
                family_orders[family_id] = (f"perm-s{seed}-{family_id}", perm)

        perm_id, ordered_actions = family_orders[family_id]
        prompt_text = DEFAULT_ACTION_TEMPLATE.format(
            options=", ".join(ordered_actions),
            question=case[lang],
        )
        row: dict[str, object] = {"id": item_id, "prompt": prompt_text}
        if include_metadata:
            row["permutation_id"] = perm_id
            row["action_order"] = ordered_actions
        rows.append(row)
    return rows
