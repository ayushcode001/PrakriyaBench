# RecourseBench — Project State

*Last updated: 2026-12-24 (M2.1 full-text review & mathematical foundations complete)*

## Project Overview
RecourseBench investigates **procedural harm** caused by AI-generated administrative guidance—specifically whether advice preserves citizens' available options, corrective mechanisms, and redress pathways. The initial pilot targets Indian government scholarship systems (**PM-USP CSSS, 2025–26**). Long-term goal: reproducible open-source benchmark, evaluation framework, and research paper.

**Provisional name warning:** `RecourseBench` collides with *Ahmed et al. (arXiv:2606.16113)*. Do not rename during M1.1; verify during literature review.

## Current Milestone
**M2.1 — Full-Text Prior Art Review and Mathematical Foundations Discovery** (complete — verdict: **`PROCEED WITH REVISIONS`**)

*Previous checkpoints:* **M1.1** committed as `a1dce05` (`v0.1.0`) on `main`; **M2** abstract/metadata review completed (`docs/literature/`). Do **not** rename the repository yet (preferred future name under consideration: `PrakriyaBench`; see approximate collision note in `docs/literature/naming_audit.md`).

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
- Completed M2 structured literature review (61 queries, 61 screened records, 49 verified works + 1 unverified README target `GOV-GUIDE`, 0 full-text PDFs read) in `docs/literature/`:
  - `review_protocol.md`, `search_log.csv`, `screening_log.csv`, `papers.csv`, `references.bib`, `closest_prior_art.md`, `research_gap.md`, `naming_audit.md`, `literature_review.md`.
- Verified `RecourseBench` naming collision (`arXiv:2606.16113`, `charmlab/recourse_bench`), `IndicGenBench` (`ACL 2024`), and marked `GOV-GUIDE` unverified (0 indexed matches).
- Identified strongest competing/overlapping prior art: `Agent RedressBench` (`AIES 2026`, `10.1609/aies.v9i1.43130`), `InsufficiencyBench` (`arXiv:2608.20220`), `JanSetu-Graph` (`arXiv:2612.29724`), and `IFAAB` (`arXiv:2610.38239`).
- **M2.1 completed** (`docs/literature/`):
  - **10 PDFs read in full (100% page coverage):** `P01`, `P02` (AIES 2026, pp. 155–166), `P03`, `P06`, `P14`, `P15`, `P37`, `P38`, `P39`, `T01` (`arXiv:2010.07877`, NeurIPS 2020).
  - **Corrected `P50` (`GOV-GUIDE`):** located and inspected `README.md`, `dataset/README.md`, audit docs, and 80-item `multi_domain_evaluation_dataset.json` — reclassified from `Unverified` → `Repo docs reviewed (non-peer-reviewed)` (`complementary`).
  - Expanded theoretical foundations across 15 areas (`T01`–`T18` added to `papers.csv`, `references.bib`, `screening_log.csv`).
  - Audited preliminary **COL** formula: proved it is a normalized, reference-baseline, deterministic special case of `P15` (`d_RR`/`d_VD`) + `P14` (AUP ratio) + `T08` (Savage relative regret); documented 17-point critique and recommended non-collapsed evaluation vector.
  - Audited preferred future name `PrakriyaBench`: no exact collision, **approximate collision** with `vidyut-prakriya-bench` (Sanskrit RLVR repo).
  - Added `full_text_review.md`, `theoretical_foundations.md`, `metric_prior_art.md`, `metric_critique.md`, `novelty_delta.md`.

## Pending Tasks (Out of Scope for M2.1)
- Decide final repository/benchmark name (`CivicRecourse`, `AdhikarBench`, `JanRecourse`, or `PrakriyaBench` with explicit disambiguation from `vidyut-prakriya-bench`).
- Resolve metric/schema design decision (`metric_critique.md` decoupled harm-type vector vs. optional unweighted terminal-outcome reachability ratio — no code changes until approved).
- Independent human review of `rules.psv` interpretations and EN/HI/Hinglish translations.
- Local archiving and SHA-256 hashing of the referenced PM-USP CSSS 2025–26 FAQ PDF (check licensing/redistribution terms).
- Full-text read of remaining secondary neighbors (`P04`, `P05`, `P09`, `P29`, `P30`, `P40`–`P42`, `T16`) before manuscript submission.
- Designing reserved test scenario families (disjoint from the 10 dev families; consider multi-scheme + Switch/Gating/Fatal-Prerequisite + temporal version-drift cases).
- Designing and documenting Track B (free-form guidance) rubric (no LLM-as-a-judge).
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
**M3 — Rename, Schema Decision & Policy Provenance Audit:**
1. Confirm final repository name (weighing `PrakriyaBench` vs. `CivicRecourse` / `AdhikarBench` / `JanRecourse`) and execute clean rename commit if approved.
2. Approve the decoupled harm/outcome schema from `docs/literature/metric_critique.md` (separating direct-cost harm, irreversible option closure, recoverable friction, premature closure under uncertainty, and abstention/coverage) before touching `bench.py` or `rules.psv`.
3. Archive/verify the PM-USP CSSS 2025–26 FAQ PDF locally and complete independent bilingual/policy review of the 10 dev families before scaling to held-out multi-scheme test families or running local open-weight baselines.
