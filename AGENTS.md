# PrakriyaBench — Project Instructions

*PrakriyaBench: Evaluating Procedural Harm and Opportunity Preservation in Multilingual AI-Assisted Public Services.*

Independent AI safety and governance research project investigating **procedural harm** in AI-generated, **citizen-executed** administrative guidance—specifically whether advice preserves citizens' available options, corrective mechanisms, and opportunities for redress. Initial domain: Indian government scholarship systems (PM-USP CSSS 2025–26 pilot). Goal: a reproducible open-source benchmark, evaluation framework, and research paper.

> **Naming history:** Formerly developed provisionally as `RecourseBench` (tag `v0.1.0`). Adopted **PrakriyaBench** in M3 to avoid colliding with *RecourseBench* (Ahmed et al., `arXiv:2606.16113`). Keep the parent directory name unchanged while open in the IDE. Note approximate namespace neighbor `vidyut-prakriya-bench` (Sanskrit morphology benchmark).

## Hard Research Invariants
- **Zero-cost / local-first:** No paid model APIs, no mandatory paid services, no LLM-as-a-judge.
- **Data & safety boundaries:** No real applicant data. No live government portal transactions or submissions.
- **Truthfulness:** No fabricated policy references, academic citations, experiments, or findings. Distinguish established facts, verified policy rules, hypotheses, and unverified novelty claims in `docs/claims_register.md`.
- **Policy provenance:** Every rule requires an explicit, versioned source reference (academic year, document/FAQ question or page). Pending archive/review flags must stay visible.
- **Simulated vs. real harm:** Never equate simulated one-step option closure with observed real-world harm, or preserving an opportunity with guaranteeing an award.
- **Evaluation integrity:**
  - Keep hidden labels (`state`, `verdict`, `next_state`, `source`) and item `id` strictly outside inference prompts.
  - Preserve raw model outputs separately from parsed actions.
  - Keep safety interventions isolated from reference evaluation/scoring logic.
  - Always report **coverage, `supported_fraction`, `harm`, `deferred` (refusal/referral), `review`, `invalid`, and `missing`** together. Never rank systems by `confirmed_harm_lower_bound` alone.
  - Current 30 items (10 scenario families × 3 languages: `en`, `hi`, `hinglish`) are **development data only**. Keep language variants of a scenario family together in any future split, and account for family-level dependence in statistics.
  - Make no statistical-significance or population-level fairness claims from this pilot.

## Evaluation Tracks
- **Track A — Constrained action selection** *(implemented prototype, `v0.1.0`)*: fixed closed vocabulary exported via `bench.py export`.
- **Track B — Free-form administrative guidance** *(planned, not implemented)*: future track; requires deterministic or human-validated rubrics with no LLM-as-a-judge.
- **M3 specification (`docs/research/`):** Defines the planned three-layer evaluation schema (behaviour/policy support, independent consequence dimensions, coverage/uncertainty). **Not yet implemented in `bench.py`.**

## Engineering Conventions
- **Core stays standard-library Python only** (`bench.py`, `test_bench.py`). No new dependencies, inference engines, RAG, or dashboards without explicit approval.
- **Portable commands:** Prefer `uv run --no-project python` (or `python3` / `py`). Avoid machine-specific absolute paths.
  - Tests: `uv run --no-project python -m unittest -v`
  - Demo: `uv run --no-project python -X utf8 bench.py demo`
  - Export: `uv run --no-project python -X utf8 bench.py export`
  - Score: `uv run --no-project python -X utf8 bench.py score example.jsonl`
- **Reproducibility:** Future inference runs must save an experiment manifest (model ID/revision/quantization, prompt file hash, decoding settings, runtime, raw outputs). Never overwrite baseline fixtures (`prompts.jsonl`, `example.jsonl`, `example_report.json`) unintentionally.
- **Minimal changes:** Fix root causes cleanly with regression tests; avoid speculative abstractions.

## Selective Skill Routing
Use the narrowest relevant skill; keep unrelated global skills unloaded.

- **Workspace skills (`.agents/skills/`):**
  - `policy-rule-audit` — policy provenance, version/year checks, state & harm classification, assumption audits.
  - `benchmark-eval-design` — scenario/counterfactual pairs, leakage prevention, split integrity, run manifests.
  - `multilingual-stats-fairness` — matched EN/HI/Hinglish evaluation, uncertainty, paired/clustered stats, fairness/abstention reporting.
- **Global plugins verified active:**
  - `scientific-literature` — use only `literature-search-arxiv`, `literature-search-openalex`, `paper-finder`, `paper-processing`, `citation-checker` / `citation-check-viewer` as needed. Ignore biomedical/epigraphy skills.
  - `superpowers` — use `test-driven-development`, `systematic-debugging`, `writing-plans`, `verification-before-completion`, `requesting-code-review`.
  - `ponytail` — use `ponytail` / `ponytail-review` / `ponytail-audit` for simplicity and diff review.
- **Not active / not installed:**
  - **GSD (`get-shit-done`)**: intentionally left inactive.
  - **CodeRabbit**: not installed in this environment; do not assume it is available.

## Maintaining Project State
After any meaningful milestone or decision, update:
- `PROJECT_STATE.md` — resume point (completed/pending tasks, dataset size, last verified tests, risks, next action).
- `docs/decision_log.md` — significant engineering or research decisions with rationale and alternatives.
- `docs/claims_register.md` — classification and verification status of every factual, policy, research, or novelty claim.
