# Claims Register — RecourseBench

Tracks every factual, policy, methodological, experimental, and novelty claim made in this project. **Never represent hypotheses, simulated outcomes, or unverified claims as established findings.**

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

## 6. Unverified Novelty Claims & Naming Collisions

| ID | Claim / Issue | Source to Verify | Status |
|---|---|---|---|
| NOV-01 | **Naming collision:** *RecourseBench (Ahmed et al., `arXiv:2606.16113`)* already uses this name for algorithmic recourse evaluation. This repo uses `RecourseBench` provisionally pending renaming. | Full text / metadata check via `literature-search-arxiv` & `citation-checker`. | `UNVERIFIED` |
| NOV-02 | Overlap/differentiation vs. *IndicGenBench (`arXiv:2404.16816`)* (multilingual generation). | Systematic comparison in M1.2 literature review. | `UNVERIFIED` |
| NOV-03 | Overlap/differentiation vs. *GovGuide India (`github.com/A-GOWSHIK/GOV-GUIDE`)* (government information benchmark). | Systematic comparison in M1.2 literature review. | `UNVERIFIED` |
| NOV-04 | Claim that no existing benchmark specifically measures one-step procedural option closure in Indian scholarship workflows. | Comprehensive scholarly search across arXiv, OpenAlex, ACL/EMNLP/FAccT/NeurIPS. | `UNVERIFIED` |
