# M2 Literature Review Protocol

*Milestone:* M2 — Structured Literature Review and Prior Art Analysis  
*Search date:* 2026-12-23  
*Framework:* PRISMA-inspired search, screening, and extraction protocol *(not a claim of formal PRISMA 2020 compliance — no independent dual-reviewer screening, no institutional subscription databases, and abstract/metadata-level access for most items).*

## 1. Research Questions
- **RQ1 (Competing frameworks):** Do existing benchmarks already measure **procedural harm**, **option closure**, or **loss of administrative remedies** resulting from following AI-generated advice?
- **RQ2 (Consequence-based evaluation):** How do recent LLM safety and agent benchmarks evaluate downstream consequences, reversibility, and deterministic verifiable outcomes without LLM-as-a-judge?
- **RQ3 (Administrative, legal & welfare context):** What prior art covers public-benefit eligibility, government-scheme QA, temporal policy staleness, contestability, and Indian/Indic multilingual governance?
- **RQ4 (Multilingual & selective prediction):** How are cross-lingual/code-mixed (Hindi/Hinglish) safety disparities, abstention/refusal trade-offs, and counterfactual advice audits currently evaluated?
- **RQ5 (Naming & novelty):** Is the provisional name `RecourseBench` already claimed, and which proposed contributions remain genuinely defensible?

## 2. Search Sources & Coverage
- **Accessed via public web-grounded academic search (`search_web`):** arXiv, OpenReview, ACL Anthology, AAAI Digital Library (`ojs.aaai.org` / `aaai.org`), ACM/DOI landing metadata, Semantic Scholar, NeurIPS/ICML/COLM workshop indices, GitHub, Hugging Face, PyPI, and public institutional reports (ACUS, NYC Comptroller).
- **Not directly accessed / paid / unavailable:** Subscription-only IEEE Xplore / ACM DL full-text PDFs, Westlaw/HeinOnline, private/unindexed repositories, and full-text PDF downloads via `literature-search-arxiv` / `literature-search-openalex` CLI scripts (not invoked in this offline-sandboxed turn to keep changes minimal and avoid extra `.licenses/` artifacts).
- **Date range:** Prioritized **2020–2026**, retaining foundational pre-2020 works (e.g., Wachter 2017, Geifman & El-Yaniv 2017, Krakovna et al. 2018, Herd & Moynihan 2018, Ustun et al. 2019, Almada 2019, Turner et al. 2019).

## 3. Research Areas Covered (15 Domains)
1. Consequence-based LLM evaluation
2. Outcome-based AI safety evaluation
3. Algorithmic recourse & actionable explanations
4. Procedural fairness & administrative justice
5. Administrative burden & public service accessibility ("sludge")
6. AI-assisted public benefit eligibility
7. Government scheme question answering
8. Indian government & Indic language benchmarks
9. Multilingual safety & cross-lingual / code-mixed disparities
10. Selective prediction, abstention & calibration
11. Policy-grounded recommendation verification
12. Counterfactual evaluation & decision simulation
13. Temporal policy reasoning & outdated regulations
14. Human oversight & contestability
15. Loss of options, opportunity preservation & irreversible decision-making

Exact executed queries and results counts are logged in `docs/literature/search_log.csv`.

## 4. Inclusion & Exclusion Criteria
**Include if:**
- Peer-reviewed paper, established conference/workshop paper, arXiv/OpenReview preprint, foundational book/institutional report, or documented public benchmark/dataset addressing ≥1 of the 15 domains; AND
- Provides verifiable metadata (title, authors, year, and authoritative URL/DOI/arXiv ID) — *exception:* explicitly flagged unverified README targets (e.g., `P50`, `GOV-GUIDE`) are retained solely to document verification outcome.

**Exclude if:**
- Purely commercial marketing pages, unreferenced blog posts, or duplicate preprint/proceedings versions (keep the canonical latest record and note alternate IDs).
- Off-topic keyword collisions (e.g., bioinformatics `MARGBench`, video-editing `ReCo-Bench`, recommender-system `rec-benchmark`, commercial domain `SevaGuard`, unrelated advocacy site `CivicRedress`).
- Papers whose existence or metadata cannot be verified from tool outputs.

## 5. Screening & Deduplication Procedure
1. **Identification:** Execute structured boolean/topic queries across 7 search waves (logged in `search_log.csv`, 43 executed queries including 6 transient-network failures retried).
2. **Deduplication:** Collapse repeated hits across waves by canonical arXiv ID, DOI, or normalized title.
3. **Screening:** Screen every candidate record against inclusion/exclusion criteria (`screening_log.csv`), recording reason for `include` vs. `exclude` vs. `unverified_retained`.
4. **Targeted deep check:** Run follow-up verification queries on the closest overlapping systems (`RecourseBench`, `Agent RedressBench`, `InsufficiencyBench`, `CB-Bench`, `ODCV-Bench`, `VeriHarm-Bench`, `AgriGov`, `JanSetu-Graph`, `IFAAB`, `Asking For An Old Friend`, `IndicSafe`, `SurakshaEval`, `GOV-GUIDE`).

## 6. Evidence Extraction Methodology
Extract all 27 fields defined for `docs/literature/papers.csv`. Strictly record `access_level` and `verification_status`:
- `Full-text reviewed` — complete PDF/HTML read end-to-end (none in this session).
- `Abstract-only reviewed` — abstract and/or grounded summary snippets verified from authoritative landing pages (arXiv, ACL Anthology, OpenReview, AAAI).
- `Metadata-only verified` — bibliographic metadata (title, authors, year, venue, DOI/arXiv ID) confirmed without detailed methodology text.
- `Inaccessible` — behind paywall or not retrievable.
- `Unverified` — cited in existing repo README but not confirmed in indexed public sources.

**Anti-fabrication rule:** Never infer metrics, languages, or missing features from titles alone. Leave unavailable fields blank or explicitly marked `Unknown` / `Not reported`.

## 7. Limitations
- **No full-text PDF reading:** Zero papers were read cover-to-cover in PDF; detailed methodological checks rely on grounded abstracts/snippets from authoritative pages. Full-text verification of the top 8–12 closest papers is required before submitting any manuscript.
- **Single-agent screening:** No independent second human screener; inter-rater screening reliability not computed.
- **Web-index bias:** Search coverage reflects publicly indexed sources on 2026-12-23; non-indexed workshop papers, grey literature, or private Indian government evaluations may be missed.
- **Transient network failure:** One wave (Wave 7 initial attempt) experienced host connection aborts; 4 of 6 queries were retried successfully, while `IFAAB` and Inspect-welfare queries were rerun cleanly in Wave 8.
