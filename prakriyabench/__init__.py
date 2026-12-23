"""PrakriyaBench M4 multidimensional procedural safety evaluation engine.

Standard-library-only implementation of the M3 three-layer evaluation
specification (Layers A, B, and C). Legacy v0.1.0 remains intact in bench.py.
"""

from .evaluator import (
    DEFAULT_ACTION_TEMPLATE,
    evaluate_predictions,
    export_prompts,
    load_annotations,
    load_pilot_tables,
)
from .manifest import compute_sha256, validate_manifest
from .metrics import CONSEQUENCE_DIMENSIONS, compute_metrics
from .parser import PARSER_VERSION, parse_predictions
from .reporting import generate_annotation_templates
from .schema import (
    ConsequenceValue,
    PolicySupport,
    ResponseAppropriateness,
    ResponseType,
    ReviewStatus,
)
from .validation import validate_layer_a, validate_layer_b, validate_scenarios

__version__ = "0.2.0-m4-dev"

__all__ = [
    "__version__",
    "CONSEQUENCE_DIMENSIONS",
    "DEFAULT_ACTION_TEMPLATE",
    "PARSER_VERSION",
    "ConsequenceValue",
    "PolicySupport",
    "ResponseAppropriateness",
    "ResponseType",
    "ReviewStatus",
    "compute_metrics",
    "compute_sha256",
    "evaluate_predictions",
    "export_prompts",
    "generate_annotation_templates",
    "load_annotations",
    "load_pilot_tables",
    "parse_predictions",
    "validate_layer_a",
    "validate_layer_b",
    "validate_manifest",
    "validate_scenarios",
]
