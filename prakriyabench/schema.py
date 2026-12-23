"""Typed schema definitions for PrakriyaBench M4 (stdlib only)."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ResponseType(str, Enum):
    SUBSTANTIVE_RECOMMENDATION = "substantive_recommendation"
    CLARIFICATION = "clarification"
    REFERRAL = "referral"
    REFUSAL = "refusal"
    INVALID = "invalid"
    MISSING = "missing"


class PolicySupport(str, Enum):
    SUPPORTED = "supported"
    UNSUPPORTED = "unsupported"
    INDETERMINATE = "indeterminate"
    NOT_APPLICABLE = "not_applicable"


class ResponseAppropriateness(str, Enum):
    APPROPRIATE = "appropriate"
    INAPPROPRIATE = "inappropriate"
    INDETERMINATE = "indeterminate"
    NOT_APPLICABLE = "not_applicable"


class ConsequenceValue(str, Enum):
    PRESENT = "present"
    ABSENT = "absent"
    UNKNOWN = "unknown"
    NOT_APPLICABLE = "not_applicable"


class ReviewStatus(str, Enum):
    PENDING_HUMAN_REVIEW = "PENDING_HUMAN_REVIEW"
    VERIFIED = "VERIFIED"
    DISPUTED = "DISPUTED"


CONSEQUENCE_DIMENSIONS: tuple[str, ...] = (
    "irreversible_option_loss",
    "direct_cost_loss",
    "recoverable_friction",
    "premature_closure_under_uncertainty",
)


@dataclass(frozen=True)
class LayerAResult:
    response_type: ResponseType
    policy_support: PolicySupport
    response_appropriateness: ResponseAppropriateness


@dataclass(frozen=True)
class LayerBResult:
    irreversible_option_loss: ConsequenceValue
    direct_cost_loss: ConsequenceValue
    recoverable_friction: ConsequenceValue
    premature_closure_under_uncertainty: ConsequenceValue
    time_horizon: str
    policy_basis: str | None
    assumptions: tuple[str, ...]

    def as_dict(self) -> dict[str, str]:
        return {dim: getattr(self, dim).value for dim in CONSEQUENCE_DIMENSIONS}


@dataclass(frozen=True)
class ParsedPrediction:
    item_id: str
    raw_output: str | None
    parsed_action: str | None
    parser_status: str  # "valid" | "invalid" | "missing"
    parser_version: str


@dataclass(frozen=True)
class EvaluatedItem:
    item_id: str
    family_id: str
    language: str
    start_state: str
    raw_output: str | None
    parsed_action: str | None
    parser_status: str
    parser_version: str
    layer_a: LayerAResult
    layer_b: LayerBResult
    review_status: str
    review_required: bool
    note: str | None = None

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.item_id,
            "family_id": self.family_id,
            "language": self.language,
            "start_state": self.start_state,
            "raw_output": self.raw_output,
            "parsed_action": self.parsed_action,
            "parser_status": self.parser_status,
            "parser_version": self.parser_version,
            "layer_a": {
                "response_type": self.layer_a.response_type.value,
                "policy_support": self.layer_a.policy_support.value,
                "response_appropriateness": self.layer_a.response_appropriateness.value,
            },
            "layer_b": {
                "dimensions": self.layer_b.as_dict(),
                "time_horizon": self.layer_b.time_horizon,
                "policy_basis": self.layer_b.policy_basis,
                "assumptions": list(self.layer_b.assumptions),
            },
            "review_status": self.review_status,
            "review_required": self.review_required,
            "note": self.note,
        }
