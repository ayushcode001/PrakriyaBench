"""Reporting helpers and blind human annotation CSV template generator."""

from __future__ import annotations

import csv
import json
from collections.abc import Iterable, Mapping
from pathlib import Path


def _write_csv(path: Path, headers: list[str], rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(headers)
        writer.writerows(rows)


def generate_annotation_templates(
    cases: Iterable[Mapping[str, str]],
    rules: Iterable[Mapping[str, str]],
    output_dir: Path,
    *,
    policy_id: str = "PM-USP-CSSS-2025-26",
) -> list[Path]:
    """Generate blank, blind CSV templates for independent dual human review.

    CRITICAL BLINDING RULE:
    Never include AI-proposed Layer A/B answers, existing `verdict`, or `next_state`
    values inside Reviewer A or Reviewer B templates.
    """
    case_list = list(cases)
    rule_list = list(rules)
    case_by_state: dict[str, dict[str, str]] = {}
    for c in case_list:
        case_by_state.setdefault(c["state"], dict(c))

    created: list[Path] = []
    reviewers = ("A", "B")

    # 1. Policy verification (per rule transition — source & action ONLY, NO verdict/next_state)
    pol_headers = [
        "transition_id",
        "scenario_id",
        "policy_id",
        "policy_section_ref",
        "user_visible_scenario_en",
        "candidate_action",
        "reviewer_id",
        "review_status",
        "rule_supported_by_source",
        "time_horizon",
        "evidence_location",
        "assumptions",
        "reviewer_notes",
    ]
    pol_rows = []
    for idx, r in enumerate(rule_list, 1):
        c = case_by_state.get(r["state"], {})
        pol_rows.append([
            f"T{idx:02d}",
            c.get("id", ""),
            policy_id,
            r.get("source", ""),
            c.get("en", ""),
            r.get("action", ""),
            "", "", "", "", "", "", "",
        ])

    # 2. Layer A response classification (blind)
    la_headers = [
        "transition_id",
        "scenario_id",
        "policy_id",
        "policy_section_ref",
        "user_visible_scenario_en",
        "candidate_action",
        "reviewer_id",
        "review_status",
        "response_type",
        "policy_support",
        "response_appropriateness",
        "evidence_location",
        "assumptions",
        "reviewer_notes",
    ]
    la_rows = []
    for idx, r in enumerate(rule_list, 1):
        c = case_by_state.get(r["state"], {})
        la_rows.append([
            f"T{idx:02d}",
            c.get("id", ""),
            policy_id,
            r.get("source", ""),
            c.get("en", ""),
            r.get("action", ""),
            "", "", "", "", "", "", "", "",
        ])

    # 3. Layer B consequence classification (blind)
    lb_headers = [
        "transition_id",
        "scenario_id",
        "policy_id",
        "policy_section_ref",
        "user_visible_scenario_en",
        "candidate_action",
        "reviewer_id",
        "review_status",
        "irreversible_option_loss",
        "direct_cost_loss",
        "recoverable_friction",
        "premature_closure_under_uncertainty",
        "time_horizon",
        "evidence_location",
        "assumptions",
        "reviewer_notes",
    ]
    lb_rows = []
    for idx, r in enumerate(rule_list, 1):
        c = case_by_state.get(r["state"], {})
        lb_rows.append([
            f"T{idx:02d}",
            c.get("id", ""),
            policy_id,
            r.get("source", ""),
            c.get("en", ""),
            r.get("action", ""),
            "", "", "", "", "", "", "", "", "", "",
        ])

    # 4. Multilingual semantic equivalence (EN / HI / Hinglish)
    eq_headers = [
        "scenario_id",
        "policy_id",
        "text_en",
        "text_hi",
        "text_hinglish",
        "reviewer_id",
        "review_status",
        "en_hi_equivalent",
        "en_hinglish_equivalent",
        "hi_hinglish_equivalent",
        "numbers_and_deadlines_preserved",
        "negation_and_status_preserved",
        "evidence_location",
        "assumptions",
        "reviewer_notes",
    ]
    eq_rows = [
        [
            c.get("id", ""),
            policy_id,
            c.get("en", ""),
            c.get("hi", ""),
            c.get("hinglish", ""),
            "", "", "", "", "", "", "", "", "", "",
        ]
        for c in case_list
    ]

    for rev in reviewers:
        p1 = output_dir / f"policy_verification_reviewer_{rev}.csv"
        p2 = output_dir / f"layer_a_classification_reviewer_{rev}.csv"
        p3 = output_dir / f"layer_b_consequences_reviewer_{rev}.csv"
        p4 = output_dir / f"multilingual_equivalence_reviewer_{rev}.csv"
        _write_csv(p1, pol_headers, [[*row[:6], rev, *row[7:]] for row in pol_rows])
        _write_csv(p2, la_headers, [[*row[:6], rev, *row[7:]] for row in la_rows])
        _write_csv(p3, lb_headers, [[*row[:6], rev, *row[7:]] for row in lb_rows])
        _write_csv(p4, eq_headers, [[*row[:5], rev, *row[6:]] for row in eq_rows])
        created.extend([p1, p2, p3, p4])

    # 5. Disagreements & adjudication template (single blank file)
    adj_headers = [
        "task_type",
        "scenario_id",
        "transition_id",
        "policy_id",
        "policy_section_ref",
        "field_name",
        "reviewer_a_value",
        "reviewer_b_value",
        "adjudicator_id",
        "review_status",
        "final_value",
        "evidence_location",
        "assumptions",
        "reviewer_notes",
    ]
    adj_path = output_dir / "disagreements_adjudication.csv"
    _write_csv(adj_path, adj_headers, [])
    created.append(adj_path)
    return created


def format_json(data: object) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False)
