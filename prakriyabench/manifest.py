"""Reproducible JSON experiment manifest schema and SHA-256 validator."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from pathlib import Path

REQUIRED_FIELDS: tuple[str, ...] = (
    "experiment_id",
    "experiment_type",
    "model_id",
    "model_revision",
    "dataset_version",
    "dataset_checksum",
    "policy_version",
    "prompt_template_version",
    "prompt_checksum",
    "evaluator_version",
    "git_commit",
    "random_seed",
    "decoding_config",
    "quantization_config",
    "hardware_metadata",
    "execution_timestamp",
    "raw_predictions_checksum",
    "annotation_review_status",
    "mode",
)

SYNTHETIC_NA_ALLOWED: tuple[str, ...] = (
    "model_id",
    "model_revision",
    "decoding_config",
    "quantization_config",
    "hardware_metadata",
)


def compute_sha256(path: Path) -> str:
    """Return lowercase hex SHA-256 digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _is_valid_sha256_str(val: object) -> bool:
    if not isinstance(val, str) or len(val) != 64:
        return False
    return all(ch in "0123456789abcdefABCDEF" for ch in val)


def validate_manifest(
    manifest: Mapping[str, object],
    *,
    base_dir: Path | None = None,
) -> list[str]:
    """Validate manifest completeness, review-mode gate, and artifact checksums.

    Returns a list of error strings (empty list means valid).
    """
    errors: list[str] = []
    for field in REQUIRED_FIELDS:
        if field not in manifest or manifest[field] is None or manifest[field] == "":
            errors.append(f"Missing required field: '{field}'")

    exp_type = manifest.get("experiment_type")
    if exp_type not in ("synthetic_fixture", "model_inference"):
        errors.append(
            f"experiment_type must be 'synthetic_fixture' or 'model_inference', got {exp_type!r}"
        )

    mode = manifest.get("mode")
    if mode not in ("dev", "official"):
        errors.append(f"mode must be 'dev' or 'official', got {mode!r}")

    review_status = manifest.get("annotation_review_status")
    if review_status not in ("PENDING_HUMAN_REVIEW", "VERIFIED", "DISPUTED"):
        errors.append(f"Invalid annotation_review_status: {review_status!r}")
    if mode == "official" and review_status != "VERIFIED":
        errors.append(
            f"mode='official' requires annotation_review_status='VERIFIED', got {review_status!r}"
        )

    if exp_type == "synthetic_fixture":
        for field in SYNTHETIC_NA_ALLOWED:
            val = manifest.get(field)
            if val not in ("not_applicable", None, "") and not isinstance(val, (str, dict)):
                errors.append(f"Invalid synthetic value for '{field}': {val!r}")
    elif exp_type == "model_inference":
        for field in SYNTHETIC_NA_ALLOWED:
            if manifest.get(field) == "not_applicable":
                errors.append(
                    f"model_inference manifest must provide concrete '{field}', not 'not_applicable'"
                )

    for cfield in ("dataset_checksum", "prompt_checksum", "raw_predictions_checksum"):
        val = manifest.get(cfield)
        if val is not None and val != "" and not _is_valid_sha256_str(val):
            errors.append(f"Field '{cfield}' must be a 64-char hex SHA-256 string")

    if base_dir is not None:
        artifact_pairs = (
            ("dataset_path", "dataset_checksum"),
            ("prompt_path", "prompt_checksum"),
            ("raw_predictions_path", "raw_predictions_checksum"),
        )
        for pfield, cfield in artifact_pairs:
            rel = manifest.get(pfield)
            expected = manifest.get(cfield)
            if not isinstance(rel, str) or not rel:
                continue
            target = base_dir / rel
            if not target.is_file():
                errors.append(f"Artifact file for '{pfield}' not found: {rel}")
            elif isinstance(expected, str) and _is_valid_sha256_str(expected):
                actual = compute_sha256(target)
                if actual.lower() != expected.lower():
                    errors.append(
                        f"Checksum mismatch for '{pfield}' ({rel}): "
                        f"expected {expected.lower()}, got {actual.lower()}"
                    )
    return errors


def load_manifest(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8-sig") as stream:
        data = json.load(stream)
    if not isinstance(data, dict):
        raise ValueError("Manifest JSON root must be an object")
    return data
