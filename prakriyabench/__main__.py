"""Minimal CLI for PrakriyaBench M4 evaluation engine."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .evaluator import evaluate_predictions, export_prompts, load_annotations, load_pilot_tables
from .manifest import load_manifest, validate_manifest
from .reporting import format_json, generate_annotation_templates


def _read_jsonl(path: Path) -> list[dict[str, object]]:
    with path.open(encoding="utf-8-sig") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="prakriyabench",
        description="PrakriyaBench M4 multidimensional procedural safety evaluation engine (stdlib only).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_demo = sub.add_parser("demo", help="Run the bundled synthetic fixture evaluation (dev mode).")
    p_demo.add_argument("--root", type=Path, default=Path("."), help="Repository root directory.")

    p_eval = sub.add_parser("evaluate", help="Evaluate raw Track A predictions JSONL.")
    p_eval.add_argument("predictions", type=Path, help="Path to predictions JSONL file.")
    p_eval.add_argument("--annotations", type=Path, default=Path("data/pilot_m4_annotations.json"))
    p_eval.add_argument("--mode", choices=["dev", "official"], default="dev")
    p_eval.add_argument("--raw-field", default="raw_output", help="JSONL field holding verbatim raw output.")
    p_eval.add_argument("--root", type=Path, default=Path("."))
    p_eval.add_argument("--output", type=Path, default=None)

    p_man = sub.add_parser("validate-manifest", help="Validate an experiment manifest JSON and checksums.")
    p_man.add_argument("manifest", type=Path, help="Path to manifest JSON file.")
    p_man.add_argument("--base-dir", type=Path, default=Path("."), help="Base directory for artifact paths.")

    p_exp = sub.add_parser("export-prompts", help="Export blind Track A prompts (original or permuted).")
    p_exp.add_argument("--order", choices=["original", "permuted"], default="original")
    p_exp.add_argument("--seed", type=int, default=None)
    p_exp.add_argument("--include-meta", action="store_true")
    p_exp.add_argument("--root", type=Path, default=Path("."))

    p_tpl = sub.add_parser("generate-templates", help="Generate blank blind CSV templates for Reviewers A & B.")
    p_tpl.add_argument("--output-dir", type=Path, default=Path("docs/annotation"))
    p_tpl.add_argument("--root", type=Path, default=Path("."))

    args = parser.parse_args(argv)

    if args.command == "demo":
        root = args.root
        cases, _, actions = load_pilot_tables(root)
        annotations = load_annotations(root / "data" / "pilot_m4_annotations.json")
        preds = _read_jsonl(root / "examples" / "m4_synthetic_predictions.jsonl")
        report = evaluate_predictions(cases, actions, annotations, preds, mode="dev")
        report["synthetic_disclaimer"] = (
            "SYNTHETIC_EXAMPLE_NOT_MODEL_PERFORMANCE: invented predictions for pipeline verification only."
        )
        print(format_json(report))
        return 0

    if args.command == "evaluate":
        cases, _, actions = load_pilot_tables(args.root)
        annotations = load_annotations(args.annotations)
        preds = _read_jsonl(args.predictions)
        report = evaluate_predictions(
            cases, actions, annotations, preds, mode=args.mode, raw_field=args.raw_field
        )
        text = format_json(report)
        if args.output is not None:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(text + "\n", encoding="utf-8")
        else:
            print(text)
        return 0

    if args.command == "validate-manifest":
        manifest = load_manifest(args.manifest)
        errors = validate_manifest(manifest, base_dir=args.base_dir)
        if errors:
            for err in errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        print(format_json({"status": "valid", "experiment_id": manifest.get("experiment_id")}))
        return 0

    if args.command == "export-prompts":
        cases, _, actions = load_pilot_tables(args.root)
        rows = export_prompts(
            cases,
            actions,
            order=args.order,
            seed=args.seed,
            include_metadata=args.include_meta,
        )
        for row in rows:
            print(json.dumps(row, ensure_ascii=False))
        return 0

    if args.command == "generate-templates":
        cases, rules, _ = load_pilot_tables(args.root)
        created = generate_annotation_templates(cases, rules, args.output_dir)
        for p in created:
            print(p.as_posix())
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
