# PrakriyaBench — Project State

*Last updated: 2026-12-24 (M3 identity & evaluation specification complete)*

## Project Overview
*PrakriyaBench: Evaluating Procedural Harm and Opportunity Preservation in Multilingual AI-Assisted Public Services.*

PrakriyaBench investigates **procedural harm** caused by AI-generated, **citizen-executed** administrative guidance—specifically whether advice preserves citizens' available options, corrective mechanisms, and redress pathways. Initial domain: Indian government scholarship systems (**PM-USP CSSS, 2025–26**). Long-term goal: reproducible open-source benchmark, evaluation framework, and research paper.

**Naming history:** Formerly provisional name `RecourseBench` (tag `v0.1.0`). Renamed to **PrakriyaBench** in M3 (`D-009`) due to exact collision with *RecourseBench* (Ahmed et al., `arXiv:2606.16113`). Parent directory remains named `RecourseBench` while open in the IDE.

## Current Milestone
**M3 — Research Identity and Evaluation Specification** (complete — awaiting user review)

*Git history on `main`:*
- `a1dce05` (tag `v0.1.0`) — M1.1 pilot & infrastructure
- `b00c6ba` — M2 + M2.1 literature review & theoretical foundations checkpoint
- *(M3 commit created at end of this phase; no remote, no push, no new version tag)*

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
- **M3 completed** (`docs/research/` + updated identity/corrections, committed after `b00c6ba`):
  - Adopted **PrakriyaBench** in current-facing docs (`README.md`, `AGENTS.md`, `PROJECT_STATE.md`, workspace skills, `docs/decision_log.md` `D-009`) while preserving historical citations and `v0.1.0`.
  - Corrected mathematical prior-art claims in `metric_prior_art.md`, `metric_critique.md`, `novelty_delta.md`, and `claims_register.md` (`{A,B}` vs. `{B,C}` counterexample; exact vs. special-case equivalence vs. structural similarity vs. shared normalization vs. conceptual inspiration).
  - Created `docs/research/problem_statement.md`, `docs/research/evaluation_specification.md` (3-layer schema + exploratory reachability with Scholarship A/B mutual-exclusivity counterexample), `docs/research/pilot_gap_analysis.md` (all 10 families / 21 transitions mapped as AI proposals), and `docs/research/research_design.md`.

## Pending Tasks (Out of Scope for M3 — Next Phases)
- **Implemented vs. proposed boundary:** `bench.py` still executes **`v0.1.0` Track A only**. The M3 three-layer evaluation schema is *specification only* and NOT implemented in code yet.
- Archive and SHA-256 hash the referenced PM-USP CSSS 2025–26 FAQ PDF (check redistribution terms) and resolve `Q20+32` composite citations.
- Independent dual-human review of `rules.psv` interpretations, proposed M3 Layer A/B mappings, and EN/HI/Hinglish translations.
- Resolve the 9 open problems for optional secondary reachability loss (if retained).
- Full-text read of remaining secondary neighbors (`P04`, `P05`, `P09`, `P29`, `P30`, `P40`–`P42`, `T16`) before manuscript drafting.
- Implement M3 schema cleanly in a separate module/versioned sidecar (preserving `v0.1.0` baseline fixtures).
- Design held-out multi-scheme test families (disjoint from the 10 dev families; sample size determined via pilot variance/effect-size analysis).
- Run local open-weight baseline inference with reproducible manifests, option-order permutations, and English-anchor ablations.
- Design Track B (free-form guidance) rubric (no LLM-as-a-judge).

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
**M4 — Policy Verification, Three-Layer Schema Implementation & Dev-Pilot Hardening:**
1. Archive/verify PM-USP CSSS 2025–26 official FAQ PDF (checking redistribution rules) and split/verify composite citations (`Q20+32`, p. 8 notes, Q28/Q33/Q34/Q35) with independent bilingual/policy review.
2. Implement the approved M3 three-layer schema (Layer A/B/C + reproducible run manifest validator) as pure-stdlib Python with TDD while preserving `v0.1.0` Track A fixtures and scoring compatibility.
3. Add deterministic Track A option-order permutation generator (preparation for M5 local open-weight baselines). Do not expand held-out test claims until dual human annotation completes.
