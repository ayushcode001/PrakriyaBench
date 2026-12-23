# RecourseBench — Project State

*Last updated: 2026-12-23 (M1.1 initialization)*

## Project Overview
RecourseBench investigates **procedural harm** caused by AI-generated administrative guidance—specifically whether advice preserves citizens' available options, corrective mechanisms, and redress pathways. The initial pilot targets Indian government scholarship systems (**PM-USP CSSS, 2025–26**). Long-term goal: reproducible open-source benchmark, evaluation framework, and research paper.

**Provisional name warning:** `RecourseBench` collides with *Ahmed et al. (arXiv:2606.16113)*. Do not rename during M1.1; verify during literature review.

## Current Milestone
**M1.1 — Repository Initialization and Research Infrastructure** (complete — awaiting user review)

## Completed Tasks
- Baseline audit of all 8 original project files, global plugins/skills, and MCP cache.
- Preserved baseline snapshots (prompt export, example report, SHA-256 hashes) outside the repo in conversation scratch storage for regression comparison.
- Verified global capability availability:
  - Active: `ponytail` v5.4.0, `superpowers` v7.1.0, `scientific-literature` (19 skills + 2 viewer MCPs), built-in `swarm`.
  - Inactive (intentional): GSD (67 unwired skills under `~/.gemini/antigravity/skills/`).
  - Not installed: CodeRabbit.
- Fixed duplicate scenario case-ID silent-overwrite bug in `bench.py` via `build_items(cases)` with TDD regression test `test_duplicate_scenario_id` in `test_bench.py`.
- Created `AGENTS.md` with research invariants, engineering conventions, and selective skill routing.
- Created 3 workspace skills under `.agents/skills/`: `policy-rule-audit`, `benchmark-eval-design`, `multilingual-stats-fairness`.
- Created `PROJECT_STATE.md`, `docs/decision_log.md`, `docs/claims_register.md`, and `.gitignore`.
- Initialized local Git repository (no global config changes, no remote, no push).

## Pending Tasks (Out of Scope for M1.1)
- Independent human review of `rules.psv` interpretations and EN/HI/Hinglish translations.
- Local archiving and SHA-256 hashing of the referenced PM-USP CSSS 2025–26 FAQ PDF (check licensing/redistribution terms).
- Structured literature review & novelty verification (including resolving the `RecourseBench` naming collision) using `scientific-literature`.
- Designing reserved test scenario families (kept disjoint from the 10 dev families).
- Designing and documenting Track B (free-form guidance) rubric (not implemented yet).
- Local open-weight baseline inference with experiment manifests and option-order perturbation checks.

## Current Dataset Size (Development Data Only)
- **Scenario families:** 10 (`01`–`10` in `scenarios.psv`)
- **Languages:** 3 (`en`, `hi`, `hinglish`)
- **Scheduled evaluation items:** 30 (`prompts.jsonl`)
- **Rule transitions:** 21 (`rules.psv`)
- **Closed vocabulary actions:** 20 (18 rule actions + `refuse`, `refer_to_human`)
- **Test split:** None yet (all 30 items are development data)

## Last Verified Test Results
- **Baseline (pre-M1.1):** `uv run --no-project python -m unittest -v` → **7/7 passed** (`0.001s`).
- **TDD RED:** `test_duplicate_scenario_id` failed with `AssertionError: ValueError not raised` (confirming silent overwrite).
- **Final (post-fix):** `uv run --no-project python -m unittest -v` → **8/8 passed** (`0.068s`, exit code `0`).
- **Baseline parity:** `prompts_match_baseline: True`, `prompts_match_repo_file: True`, `report_match_baseline: True`, `report_match_repo_file: True`. All 6 untouched files (`rules.psv`, `scenarios.psv`, `prompts.jsonl`, `example.jsonl`, `example_report.json`, `README.md`) retain identical SHA-256 hashes.

## Known Limitations
- Core `bench.py` has no real model runs; `example.jsonl` contains 5 invented predictions (25 missing).
- Fixed English action labels in Track A prompts are alphabetically ordered and identical across all items (order bias + English-anchor bias).
- `score()` performs `action.strip()` only (strict exact-match; no punctuation/wrapper parsing).
- Referenced policy PDF is linked, not archived locally; historical exercise is unsuitable for live eligibility decisions.
- No statistical inference or fairness disparity testing is implemented in the stdlib-only core.
- On this Windows machine, bare `python` hits an inaccessible WindowsApps alias; use `uv run --no-project python`.

## Unresolved Research Questions
1. What final repository/benchmark name avoids collision with Ahmed et al. (`arXiv:2606.16113`) while reflecting procedural harm in administrative guidance?
2. How sensitive are open-weight models' Track A harm/supported rates to action-list order and translated action labels (Devanagari HI / Hinglish)?
3. How should irreversible vs. recoverable procedural harm be stratified across schemes beyond binary `harm` vs. `unsupported`?
4. What deterministic or human-validated protocol best bridges Track A (closed actions) to Track B (free-form guidance) without paid APIs or LLM-as-a-judge?

## Recommended Next Action
**M1.2 — Policy Provenance & Literature Verification:** Archive/verify the PM-USP CSSS 2025–26 FAQ text locally (checking redistribution rules), conduct independent reader review of the 10 dev families and 21 transitions, and run a structured novelty/naming audit via `scientific-literature` (`literature-search-arxiv`, `literature-search-openalex`, `citation-checker`) before expanding the dataset or running model inference.
