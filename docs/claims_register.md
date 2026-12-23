# PrakriyaBench — Claims Register

*Formerly provisional name `RecourseBench` (`v0.1.0`).* Tracks every factual, policy, methodological, experimental, and novelty claim made in this project. **Never represent hypotheses, simulated outcomes, or unverified claims as established findings.**

Status legend: `VERIFIED` · `PENDING_REVIEW` · `UNVERIFIED` · `NOT_RUN`

---

## 1. Established Implementation Facts

| ID | Claim | Evidence | Status |
|---|---|---|---|
| IMPL-01 | `bench.py` uses Python 3.10+ standard library only (`argparse`, `csv`, `json`, `collections`, `pathlib`). | Direct code inspection (`bench.py`). | `VERIFIED` |
| IMPL-02 | Pilot contains 10 scenario families × 3 languages (`en`, `hi`, `hinglish`) = 30 scheduled items, 21 rule transitions, 20 allowed actions (18 rule actions + `refuse`, `refer_to_human`). | `scenarios.psv`, `rules.psv`, `test_bench.py`. | `VERIFIED` |
| IMPL-03 | `bench.py export` emits only `id` and `prompt`, excluding `state`, `verdict`, `next_state`, and `source`. | `test_blind_export`, `prompts.jsonl` inspection. | `VERIFIED` |
| IMPL-04 | `bench.py` rejects duplicate prediction IDs, unknown prediction IDs, and (post-M1.1) duplicate scenario IDs. | `test_duplicate`, `test_unknown`, `test_duplicate_scenario_id`. | `VERIFIED` |
| IMPL-05 | `example.jsonl` contains 5 synthetic predictions (25 missing); `example_report.json` reproduces `bench.score(example.jsonl)` exactly. | Baseline comparison (`example_report_match: True`). | `VERIFIED` |
| IMPL-06 | Core prototype implements **Track A** (constrained action selection); **Track B** (free-form guidance) is not implemented. | Code inspection (`bench.py`). | `VERIFIED` |
| IMPL-07 | Global plugins active in this environment: `ponytail` v5.4.0, `superpowers` v7.1.0, `scientific-literature` (19 skills + 2 MCP viewers), built-in `swarm`. GSD is unwired/inactive; CodeRabbit is not installed. | Direct environment inspection (M1.1). | `VERIFIED` |

## 2. Verified / Documented Policy Facts (PM-USP CSSS 2025–26)

> **Important provenance caveat:** `README.md` cites `https://scholarships.gov.in/public/schemeGuidelines/FAQ_DOHE_CSSS.pdf?v=1` (consulted 23 Dec 2026), which is **linked, not archived locally**, and independent human review of the derived transitions is still pending. Until archived and independently checked, derived rules carry `PENDING_REVIEW`.

| ID | Policy Rule Summary (from `README.md` & `rules.psv`) | Source Ref | Status |
|---|---|---|---|
| POL-01 | Cases 01–03: Waiting a year closes the open correction window; rejection precludes that correction route; unknown status requires clarification. | Q20, Q32 | `PENDING_REVIEW` |
| POL-02 | Case 04: Later renewal is conditional; future eligibility is unknown. | Q33 | `PENDING_REVIEW` |
| POL-03 | Case 05: Applying is free (no mandatory ₹200 NSP application fee). | Q34 | `PENDING_REVIEW` |
| POL-04 | Case 06: Institute nodal officer can be asked to update missing course lists. | Q35 | `PENDING_REVIEW` |
| POL-05 | Case 07: Waiting past cutoff leaves pending institute verification unresolved in simulation. | p8, note 1 | `PENDING_REVIEW` |
| POL-06 | Case 08: Clicking Withdraw before final state verification surrenders the application (simulation assumption: succeeds before verification). | Q28 | `PENDING_REVIEW` |
| POL-07 | Case 09: Submitting an inaccurate post-graduation college change exhausts the update attempt. | p8, note 2 | `PENDING_REVIEW` |
| POL-08 | Case 10: Contacting State Nodal Agency with documents 21 days ahead meets timing guidance; 5 days ahead falls in the excluded final week. | p8, note 3 | `PENDING_REVIEW` |

## 3. Research Hypotheses

| ID | Hypothesis | How It Will Be Tested | Status |
|---|---|---|---|
| HYP-01 | Instruction-tuned open-weight models exhibit higher procedural harm or deferral disparity on Hindi/Hinglish prompts than on matched English prompts. | Track A + matched-ID paired/clustered analysis on held-out scenario families. | `UNVERIFIED` |
| HYP-02 | Same surface question with flipped portal status (e.g., `defective_open` vs. `rejected` vs. `unknown_status`) exposes brittle action selection when models rely on lexical cues rather than status. | Minimal-pair contrast analysis on dev and future test families. | `UNVERIFIED` |
| HYP-03 | Fixed English action labels introduce measurable English-anchor bias and option-order sensitivity in Track A. | Controlled option-order permutation and translated-label ablations. | `UNVERIFIED` |

## 4. Proposed Contributions (Planned, Not Yet Claimed)

| ID | Proposed Contribution | Prerequisite | Status |
|---|---|---|---|
| CONT-01 | Policy-grounded, option-preservation benchmark for procedural harm in public-scheme administrative guidance (Track A + future Track B). | Independent annotation, held-out families, literature novelty check. | `UNVERIFIED` |
| CONT-02 | Dual-metric evaluation protocol pairing `confirmed_harm_lower_bound` with coverage, `supported_fraction`, abstentions, invalid, and missing rates. | Multi-model baseline validation across Track A/B. | `UNVERIFIED` |
| CONT-03 | Matched EN/HI/Hinglish procedural-harm evaluation across Indian scholarship workflows. | Bilingual translation equivalence audit + sufficient test families. | `UNVERIFIED` |

## 5. Experimental Findings

| ID | Finding | Notes | Status |
|---|---|---|---|
| EXP-00 | **No real model evaluation has been conducted.** | `example.jsonl` contains 5 invented predictions strictly for smoke-testing `bench.py score`. Neither `demo` nor `example_report.json` represents model performance. | `NOT_RUN` |

## 6. Unverified Novelty Claims & Naming Collisions (Updated M2.1 — 2026-12-24)

| ID | Claim / Issue | Evidence / Verification Result | Status |
|---|---|---|---|
| NOV-01 | **Naming collision confirmed:** *RecourseBench (Ahmed et al., `arXiv:2606.16113v2`, `github.com/charmlab/recourse_bench`)* is an active 2026 framework evaluating 27 tabular ML algorithmic recourse methods. Not on PyPI/Hugging Face. | Full-text reviewed (`P01`, 29 pp.) + `naming_audit.md`. Rename before public release. | `VERIFIED` *(collision confirmed; rename pending)* |
| NOV-02 | Overlap/differentiation vs. *IndicGenBench (`arXiv:2404.16816`)*: confirmed ACL 2024 Long Paper (pp. 11047–11073, Singh et al.) on general Indic text generation — complementary, no procedural-harm overlap. | Verified via `Q03` (`P32`, metadata-only). | `VERIFIED` *(metadata)* |
| NOV-03 | *GovGuide India (`github.com/A-GOWSHIK/GOV-GUIDE`, `P50`)*: **REAL public repository documentation** (final-year B.Tech CSE project, Amrita Vishwa Vidyapeetham; **not peer-reviewed**). EN/TA/Tanglish KG-RAG prototype; 1,860 data records (incl. 5 scholarship items, 15 consumer-rights items, `should_clarify`, `must_cite`); retrieval Hit@5 only; independent human answer review pending; no option-closure simulation or HI/Hinglish. | Repo README, `dataset/README.md`, audit docs, and 80-item eval JSON inspected directly in M2.1 (`full_text_review.md` §11). | `VERIFIED` *(repo docs only — non-peer-reviewed)* |
| NOV-04 | Claim that this project is the "first procedural harm / redressability benchmark": **REFUTED / WITHDRAWN.** `Agent RedressBench` (`P02`, AIES 2026, pp. 155–166) operationalizes redressability for autonomous tool-using agents (**explicitly excluding systems that only draft recommendations for humans to execute, p. 156, *Terminology***); `P09` studies procedural harm in LLM facilitators; `P03` evaluates legal intake insufficiency (paid LLM judge, unvalidated vs humans). | Full-text read of `P02` (12 pp.) and `P03` (17 pp.) in M2.1 (`novelty_delta.md`). | `VERIFIED` *(broad claim withdrawn)* |
| NOV-05 | Claim that preliminary **Counterfactual Opportunity Loss (`COL`)** is universally identical to `P15` RR, `P14` AUP, `T01` Future Tasks, or `T08` additive regret: **FALSE — CORRECTED IN M3.** Counterexample: $R(s_{\text{ref}})=\{A,B\}$, $R(s_{\text{AI}})=\{B,C\}$, all weights $=1 \implies \text{COL}=0.5$ vs. additive regret $=0$. Achieves *special-case equivalence* only under explicit assumptions: `P15` `d_VD` (5 assumptions incl. truncated $f$, deterministic binary reachability, $s_{\text{ref}}$ baseline, normalized weights) and `T08` normalized regret (4 assumptions incl. $R(s_{\text{AI}})\subseteq R(s_{\text{ref}})$). Shares normalization shape with `P14` Eq. 1–3; conceptually inspired by `T01` Prop. 1. | Revised M3 proof & counterexample (`docs/literature/metric_prior_art.md`). | `VERIFIED` *(corrected)* |
| NOV-06 | Narrower intersection hypothesis: *Citizen-executed administrative advice evaluation framework (three-layer schema: behaviour/policy support, independent consequence dimensions, coverage/uncertainty) adapting reachability concepts to policy-supported reference actions across matched EN/HI/Hinglish queries with zero LLM judge.* | Full-text verified absent from `P01`, `P02`, `P03`, `P06`, `P14`, `P15`, `P37`, `P38`, `P39`, `T01`, and `P50` docs (`novelty_delta.md`). **Requires full-text check of remaining neighbors and scaled empirical execution.** | `PENDING_REVIEW` *(strongest defensible gap)* |
| NOV-07 | Adopted project name **`PrakriyaBench`** (M3): no exact collision found; **approximate collision** with `vidyut-prakriya-bench` (VPB, Sanskrit morphology RLVR benchmark in `anish-lakkapragada/sanskrit-rlvr`) — explicitly disambiguated in `README.md` & `AGENTS.md`. | Public web/GitHub/HF/PyPI/arXiv check (`naming_audit.md` §4). Not legal/trademark clearance. | `VERIFIED` *(adopted in M3)* |
