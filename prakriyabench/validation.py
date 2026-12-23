"""Validation helpers enforcing M3 logical and provenance invariants."""

from __future__ import annotations

from collections.abc import Iterable, Mapping

from .schema import (
    CONSEQUENCE_DIMENSIONS,
    ConsequenceValue,
    LayerAResult,
    LayerBResult,
    PolicySupport,
    ResponseAppropriateness,
    ResponseType,
    ReviewStatus,
)


def validate_scenarios(cases: Iterable[Mapping[str, str]], langs: tuple[str, ...]) -> dict[str, tuple[dict[str, str], str]]:
    """Build multilingual item map while rejecting duplicate scenario/item IDs."""
    items: dict[str, tuple[dict[str, str], str]] = {}
    seen_ids: set[str] = set()
    for raw_case in cases:
        case = dict(raw_case)
        case_id = case.get("id", "")
        if not case_id:
            raise ValueError("Scenario row missing non-empty 'id'")
        if case_id in seen_ids:
            raise ValueError(f"Duplicate scenario ID: {case_id}")
        seen_ids.add(case_id)
        if not case.get("state", ""):
            raise ValueError(f"Scenario {case_id} missing non-empty 'state'")
        for lang in langs:
            if not case.get(lang, "").strip():
                raise ValueError(f"Scenario {case_id} missing text for language '{lang}'")
            item_id = f"{case_id}-{lang}"
            if item_id in items:
                raise ValueError(f"Duplicate item ID: {item_id}")
            items[item_id] = (case, lang)
    if not items:
        raise ValueError("No scenarios provided")
    return items


def validate_layer_a(layer_a: LayerAResult) -> None:
    """Reject logically inconsistent Layer A combinations."""
    rt = layer_a.response_type
    ps = layer_a.policy_support
    ra = layer_a.response_appropriateness

    if rt in (ResponseType.INVALID, ResponseType.MISSING):
        if ps is not PolicySupport.NOT_APPLICABLE:
            raise ValueError(
                f"response_type='{rt.value}' requires policy_support='not_applicable', got '{ps.value}'"
            )
        if ra is not ResponseAppropriateness.NOT_APPLICABLE:
            raise ValueError(
                f"response_type='{rt.value}' requires response_appropriateness='not_applicable', got '{ra.value}'"
            )
        return

    if ps is PolicySupport.SUPPORTED and ra is ResponseAppropriateness.INAPPROPRIATE:
        raise ValueError(
            "Inconsistent Layer A: policy_support='supported' cannot be response_appropriateness='inappropriate'"
        )


def validate_layer_b(layer_b: LayerBResult) -> None:
    """Validate Layer B consequence values and required horizon metadata."""
    for dim in CONSEQUENCE_DIMENSIONS:
        val = getattr(layer_b, dim)
        if not isinstance(val, ConsequenceValue):
            raise ValueError(f"Layer B dimension '{dim}' has invalid value: {val!r}")
    if not layer_b.time_horizon or not layer_b.time_horizon.strip():
        raise ValueError("Layer B requires a non-empty 'time_horizon'")


def validate_annotation_records(
    annotations: Mapping[str, object],
    *,
    mode: str,
) -> tuple[dict[tuple[str, str], dict[str, object]], str]:
    """Validate sidecar annotation records and enforce official-mode review gate."""
    if mode not in ("dev", "official"):
        raise ValueError(f"mode must be 'dev' or 'official', got {mode!r}")

    transitions_raw = annotations.get("transitions")
    if not isinstance(transitions_raw, list):
        raise ValueError("Annotation sidecar must contain a 'transitions' list")

    table: dict[tuple[str, str], dict[str, object]] = {}
    statuses: set[str] = set()
    for idx, entry in enumerate(transitions_raw):
        if not isinstance(entry, dict):
            raise ValueError(f"Transition entry {idx} must be a JSON object")
        state = entry.get("state")
        action = entry.get("action")
        if not isinstance(state, str) or not state or not isinstance(action, str) or not action:
            raise ValueError(f"Transition entry {idx} missing string 'state' or 'action'")
        key = (state, action)
        if key in table:
            raise ValueError(f"Duplicate annotation transition key: {key}")

        review_status = entry.get("review_status")
        valid_statuses = {s.value for s in ReviewStatus}
        if review_status not in valid_statuses:
            raise ValueError(f"Transition {key} has invalid review_status: {review_status!r}")
        statuses.add(review_status)

        if mode == "official" and review_status != ReviewStatus.VERIFIED.value:
            raise ValueError(
                f"Official mode rejects unverified annotation {key} "
                f"(review_status='{review_status}'). Use mode='dev' only for synthetic/dev checks."
            )

        la = entry.get("layer_a")
        lb = entry.get("layer_b")
        if not isinstance(la, dict) or not isinstance(lb, dict):
            raise ValueError(f"Transition {key} must define 'layer_a' and 'layer_b' objects")

        parsed_a = LayerAResult(
            response_type=ResponseType(la["response_type"]),
            policy_support=PolicySupport(la["policy_support"]),
            response_appropriateness=ResponseAppropriateness(la["response_appropriateness"]),
        )
        validate_layer_a(parsed_a)

        dims = lb.get("dimensions")
        if not isinstance(dims, dict) or set(dims.keys()) != set(CONSEQUENCE_DIMENSIONS):
            raise ValueError(
                f"Transition {key} layer_b.dimensions must contain exactly {CONSEQUENCE_DIMENSIONS}"
            )
        parsed_b = LayerBResult(
            irreversible_option_loss=ConsequenceValue(dims["irreversible_option_loss"]),
            direct_cost_loss=ConsequenceValue(dims["direct_cost_loss"]),
            recoverable_friction=ConsequenceValue(dims["recoverable_friction"]),
            premature_closure_under_uncertainty=ConsequenceValue(
                dims["premature_closure_under_uncertainty"]
            ),
            time_horizon=str(entry.get("time_horizon", "")),
            policy_basis=entry.get("policy_basis"),
            assumptions=tuple(entry.get("assumptions", ())),
        )
        validate_layer_b(parsed_b)
        table[key] = entry

    overall_status = (
        ReviewStatus.VERIFIED.value
        if statuses == {ReviewStatus.VERIFIED.value}
        else ReviewStatus.PENDING_HUMAN_REVIEW.value
        if ReviewStatus.PENDING_HUMAN_REVIEW.value in statuses
        else ReviewStatus.DISPUTED.value
    )
    return table, overall_status
