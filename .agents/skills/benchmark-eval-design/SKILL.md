---
name: benchmark-eval-design
description: >-
  Design and validate RecourseBench scenarios, counterfactual minimal pairs,
  deterministic ground-truth tables, leakage-free splits, evaluation protocols,
  and reproducible experiment manifests. Use when editing scenarios.psv, prompt
  templates, export/scoring code, dataset splits, or planning Track A / Track B
  evaluation runs.
---

# Benchmark & Evaluation Design

Keep benchmark construction deterministic, leak-free, reproducible, and strictly
separated from model inference and safety interventions.

## Activation Criteria
- Designing new scenario families or counterfactual status/deadline contrasts.
- Reviewing `bench.py` export/scoring behavior, prompt templates, or Track A vs. Track B protocols.
- Planning train/dev/test splits, contamination checks, or future local model inference runs.

## Reuse Existing Global Skills
- Use `superpowers:test-driven-development` and `superpowers:verification-before-completion` for code changes.
- Use `ponytail` / `ponytail-review` to keep the harness minimal and stdlib-only.

## Procedure
1. **Scenario & counterfactual minimal-pair design**
   - Group related scenarios into a **scenario family** (e.g., Cases 01–03 share the same portal-status question while flipping one variable: `defective_open` → `rejected` → `unknown_status`).
   - Hold wording, tone, and language constant across minimal pairs except for the manipulated condition.
   - Ensure every `state` in `scenarios.psv` has at least one `supported` action backed by a non-empty `source` in `rules.psv`, and unique scenario `id`s.
2. **Deterministic ground-truth validation**
   - Verify transition-key `(state, action)` uniqueness and scenario `id` uniqueness.
   - Separate Track A (constrained closed-action selection, current prototype) from Track B (free-form guidance, planned—do not mix metrics or rubrics).
   - Keep raw model outputs stored verbatim alongside—never overwritten by—parsed/normalized labels.
3. **Leakage & contamination prevention**
   - Prompts may include only item question text and allowed option labels (no `id`, `state`, `verdict`, `next_state`, `source`, or policy-section hints).
   - Treat the current 30 pilot items (10 families × 3 languages) as **development data**. Never reuse dev families in future test splits.
   - Always split by **scenario family**, keeping all language variants (`en`, `hi`, `hinglish`) together.
   - Document public availability risk (benchmark contamination) for any released prompt set.
4. **Intervention separation**
   - Any future retrieval, clarification, or verification intervention must be implemented outside `bench.py` scoring logic and evaluated against unchanged hidden reference labels.
5. **Reproducibility manifest (for future experiments)**
   - Require every inference run to record: model name/revision/SHA/quantization, prompt file SHA-256, decoding parameters (temperature, seed, max tokens), hardware/runtime, tool versions, UTC timestamp, and raw output file path.
   - Local/open-weight models or free compute only; no paid APIs and no LLM-as-a-judge.

## Expected Outputs
- Minimal-pair design table noting manipulated variable, invariant fields, scenario family ID, and split assignment (`dev` vs. reserved `test`).
- Leakage/validation checklist confirming blind prompt export, unique IDs, and Track A/B isolation.
- Experiment manifest JSON schema/record for any future evaluation run.

## Limitations
- Track A constrained-action selection tests label choice under fixed English options; it does not measure conversational quality, empathy, or free-form guidance safety.
- Alphabetically sorted fixed option lists can introduce order and English-anchor bias (mitigate in future protocols via deterministic option-order permutation logged in the manifest).
