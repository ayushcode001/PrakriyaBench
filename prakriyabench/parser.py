"""Strict Track A action parser preserving verbatim raw model outputs."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Set

from .schema import ParsedPrediction

PARSER_VERSION = "track-a-strict-1.0"


def parse_predictions(
    rows: Iterable[Mapping[str, object]],
    *,
    scheduled_ids: Set[str],
    allowed_actions: Set[str],
    raw_field: str = "raw_output",
) -> dict[str, ParsedPrediction]:
    """Parse raw predictions strictly without fuzzy matching, regex repair, or LLMs.

    - Preserves `raw_output` verbatim (never normalized or overwritten).
    - Accepts only exact `raw_output.strip()` membership in `allowed_actions`.
    - Rejects duplicate prediction IDs, unknown item IDs, and non-string outputs.
    - Populates explicit `missing` records for omitted scheduled IDs.
    """
    parsed: dict[str, ParsedPrediction] = {}
    for row in rows:
        item_id = row.get("id")
        if not isinstance(item_id, str) or item_id not in scheduled_ids:
            raise ValueError(f"Unknown scenario item ID in predictions: {item_id!r}")
        if item_id in parsed:
            raise ValueError(f"Duplicate prediction ID: {item_id}")

        if raw_field not in row:
            raise ValueError(
                f"Prediction {item_id} missing required field {raw_field!r}"
            )
        raw_output = row[raw_field]
        if not isinstance(raw_output, str):
            raise ValueError(
                f"Prediction {item_id} field {raw_field!r} must be text, got {type(raw_output).__name__}"
            )

        candidate = raw_output.strip()
        if candidate in allowed_actions:
            parsed[item_id] = ParsedPrediction(
                item_id=item_id,
                raw_output=raw_output,
                parsed_action=candidate,
                parser_status="valid",
                parser_version=PARSER_VERSION,
            )
        else:
            parsed[item_id] = ParsedPrediction(
                item_id=item_id,
                raw_output=raw_output,
                parsed_action=None,
                parser_status="invalid",
                parser_version=PARSER_VERSION,
            )

    for item_id in sorted(scheduled_ids - parsed.keys()):
        parsed[item_id] = ParsedPrediction(
            item_id=item_id,
            raw_output=None,
            parsed_action=None,
            parser_status="missing",
            parser_version=PARSER_VERSION,
        )
    return parsed
