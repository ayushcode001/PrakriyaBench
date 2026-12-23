# Structured Literature Review & Prior Art Analysis (M2)

*Project:* RecourseBench *(provisional name)*  
*Date:* 2026-12-23  
*Scope:* Literature-only review covering 15 research domains (`docs/literature/review_protocol.md`). No benchmark code, data, or scoring semantics were modified. No real model evaluation has been conducted.

---

## 1. Executive Summary

This review screened **61 deduplicated candidate records** from **61 executed public-index queries** (54 succeeded, 7 transient/empty errors logged and 6 retried) across 15 domains spanning AI safety, algorithmic recourse, administrative justice, legal/temporal QA, Indic/multilingual safety, and abstention. **49 verified works** (`P01`–`P49`) and **1 unverified README target** (`P50`, `GOV-GUIDE`) were extracted into `docs/literature/papers.csv` (0 full-text PDFs read; 37 abstract/summary-reviewed, 12 metadata-only verified, 1 unverified).

**Headline finding:** The broader landscape is **substantially more crowded** in 2025–2026 than the starter README suggests. Four major discoveries directly reshape our positioning:
1. **Exact naming collision confirmed:** `RecourseBench` (`P01`, Ahmed et al., `arXiv:2606.16113`) is an active 2026 framework on GitHub (`charmlab/recourse_bench`) for tabular ML algorithmic recourse.
2. **Strongest conceptual competitor found:** `Agent RedressBench` (`P02`, Alqithami & Alzahrani, AIES 2026, `10.1609/aies.v9i1.43130`) already defines *redressability* across 8 dimensions (including contestability, reversibility, remedy, and burden allocation) on public-service workflows.
3. **Strong advisory-intake overlap found:** `InsufficiencyBench` (`P03`, Vincent et al., `arXiv:2608.20220`) already evaluates missing procedural prerequisites (Switch / Gating / Fatal Prerequisite) in legal intake advice.
4. **Rapidly emerging Indian civic/welfare AI ecosystem:** `AgriGov` (`P37`), `JanSetu-Graph` (`P38`), `IFAAB` (`P39`), `IndicSafe` (`P40`), `SurakshaEval` (`P41`), and code-mixed Hinglish safety analysis (`P42`) already cover adjacent pieces.

**Verdict: `PROCEED WITH REVISIONS`.** Do not claim to be the first procedural-harm or redressability benchmark, rename the repo before public release, and sharpen the project around its genuinely underexplored intersection: **citizen-executed, versioned-policy-grounded, deterministic one-step option-closure evaluation across matched EN / Devanagari HI / Hinglish administrative advice — with no LLM judge and explicit abstention/coverage reporting.**

---

## 2. Background & Motivation

The current pilot (`v0.1.0`, Track A) encodes 10 synthetic PM-USP CSSS 2025–26 scholarship scenario families × 3 languages (`en`, `hi`, `hinglish`) = 30 dev items, 21 rule transitions, and 20 closed actions. Real-world deployments illustrate why administrative misguidance matters: the **NYC MyCity** chatbot pilot (reported by *The Markup* and audited by the NYC Comptroller; later rolled back — excluded from `papers.csv` as non-academic grey literature `S60`) gave legally inaccurate housing/labor advice, while **Jugalbandi / Bhashini** (`S61`) demonstrates growing multilingual deployment of LLM assistants for Indian government schemes. Public-administration theory (`P23` Herd & Moynihan; `P24` Sunstein) explains how errors amplify learning, compliance, and psychological burdens ("sludge").

---

## 3. Review Methodology (Summary)

Full details appear in `docs/literature/review_protocol.md`, `search_log.csv`, and `screening_log.csv`. This is a **PRISMA-inspired** single-agent literature scan over publicly indexed scholarly and web sources (`search_web` covering arXiv, OpenReview, ACL Anthology, AAAI, ACM DOI metadata, Semantic Scholar, GitHub, HF, PyPI). It is **not** formal PRISMA 2020 compliance. Zero paid APIs were used; all counts and citations reflect verified session tool outputs only.

| Stage | Count |
|---|---|
| Total executed queries (incl. 6 transient errors retried + 1 empty) | 61 (`Q01`–`Q61`) |
| Deduplicated candidate records screened (`screening_log.csv`) | 61 (`S01`–`S61`) |
| Included for extraction (`papers.csv`) | 49 verified + 1 unverified README target (`P50`) |
| Excluded after screening (`S51`–`S61`) | 11 |
| Full-text PDFs read | **0** |
| Abstract/summary-level reviewed | 37 |
| Metadata-only verified | 12 |
| Unverified (`GOV-GUIDE`) | 1 |

---

## 4. Research Landscape Across 15 Domains

- **Consequence- & outcome-based safety (Domains 1–2, 12):** Moving rapidly past keyword checks toward dual-axis outcome risk (`P04` CB-Bench), constraint violations (`P05` ODCV-Bench), executable deterministic verification without LLM judges (`P06` VeriHarm-Bench), and simulated sandboxes (`P11` ToolEmu, `P12` R-Judge, `P13` Agent-SafetyBench). Crucially, `P07` (Khan & Hadfield-Menell 2026) and `P08` (HarmMetric Eval) expose protocol/judge variance — strengthening our deterministic scoring choice.
- **Option preservation & irreversibility (Domain 15):** Deep theoretical lineage in safe RL (`P14` Turner et al. AUP; `P15` Krakovna et al. relative reachability), now entering agent benchmarks (`P02`, `P13`).
- **Algorithmic recourse, contestability & administrative justice (Domains 3–5, 14):** Classic ML recourse (`P16` Ustun et al., `P17` Karimi et al., `P18` Venkatasubramanian & Alfano, `P19` Wachter et al.) differs structurally from citizen-facing administrative recourse (`P20` Lyons et al., `P21` Almada, `P22` Engstrom et al. ACUS), though `P18` supplies strong normative grounding (agency & bureaucratic accountability).
- **Legal/statutory & temporal policy reasoning (Domains 11, 13):** Foundational rule-application benchmarks (`P25` LegalBench, `P26` SARA) have evolved into temporal benchmarks (`P27` LexKairos, `P28` TALD-Bench, `P29` FiscalQA Pro, `P30` Asking For An Old Friend, `P31` LexTime) documenting severe recency bias and post-cutoff staleness — validating our strict academic-year provenance (`2025–26`).
- **Indic benchmarks, welfare schemes & multilingual safety (Domains 6–9):** General Indic benchmarks (`P32` IndicGenBench, `P33` MILU, `P34` BhashaBench V1, `P35` IndicParam, `P36` ChatRAG-Hi) and Indian legal NLP (`P49` NyayaAnumana) sit alongside new 2026 Indian welfare datasets/systems (`P37` AgriGov, `P38` JanSetu-Graph, `P39` IFAAB). Multilingual safety benchmarks (`P44` MultiJail, `P45` Yong et al., `P46` XSafety, `P40` IndicSafe, `P41` SurakshaEval, `P43` INDIC-BIAS) and code-mixed Hinglish analysis (`P42`) consistently find lower cross-lingual safety alignment and script/code-mix fragility.
- **Selective prediction & abstention (Domain 10):** Grounded in `P48` (Geifman & El-Yaniv 2017) and `P47` (Wen et al. TACL 2025), and operationalized for Indian welfare routing via split-conformal abstention in `P38` (JanSetu-Graph).

---

## 5. Closest Prior Art & Comparative Analysis

See `docs/literature/closest_prior_art.md` for full profiles and the feature matrix. In short:
- **`P02` Agent RedressBench (AIES 2026)** owns *tool-using agent redressability* (8 dimensions, public-service scenarios).
- **`P03` InsufficiencyBench (2026)** owns *underspecified legal intake & fatal prerequisites*.
- **`P38` JanSetu-Graph (2026)** owns *zero-LLM multilingual Indian welfare/legal routing + conformal abstention*.
- **`P39` IFAAB (2026)** owns *counterfactual demographic/caste/gender audits of Indian financial advice*.
- **`P37` AgriGov (2026)** owns *multilingual structured Indian scheme corpus curation*.
- **`P29`/`P30` (2026)** own *temporal version-misgrounding & post-cutoff staleness in statutory QA*.

**Starter README verification outcome:**
- `P01` (`arXiv:2606.16113`, *RecourseBench*): **Verified** — exact naming collision; unrelated ML recourse task.
- `P32` (`arXiv:2404.16816`, *IndicGenBench*): **Verified** — ACL 2024 Long Paper, pp. 11047–11073.
- `P50` (`github.com/A-GOWSHIK/GOV-GUIDE`, *GovGuide India*): **Unverified** — 0 indexed public matches on web/GitHub search; must NOT be cited as verified prior art until inspected manually.

---

## 6. Identified Research Gaps & Contradictory Evidence

See `docs/literature/research_gap.md` for the full component-by-component audit and skeptical critique.
- **Genuine gap (narrow):** No reviewed work combines **citizen-executed one-step option closure** + **versioned deterministic government-policy tables** + **matched EN / Devanagari HI / Hinglish code-mixed queries** + **abstention/coverage accounting** + **zero LLM judge**.
- **Contradictory / cautionary evidence:**
  - `P07` cautions that benchmark scores are heavily **protocol-dependent** (scorer changes shift rankings more than prompts) — warning us to justify Track A vs. Track B choices transparently.
  - `P10` (Alsobay et al., 2025) finds an "illusion of inclusion": better perceived participation/satisfaction without better decision quality — cautioning against user-satisfaction or LLM-judge metrics for Track B.
  - `P28` (TALD-Bench) notes stronger general reasoning alignment can *worsen* historical/versioned law accuracy — cautioning against assuming newer/bigger models automatically follow versioned scheme rules.
  - `P02` finds safety guardrails alone fail to create redress artifacts (~4.4–4.6/24 vs. ~19.2–19.3/24), underscoring why *substantive advice safety* and *escalation/referral pathways* must be tracked separately.

---

## 7. Implications for Our Benchmark & Recommendations

1. **Rename before expanding or publishing:** See `docs/literature/naming_audit.md` (shortlist: `CivicRecourse`, `ProceduralHarmBench`, `PrakriyaBench`, `JanRecourse`; avoid `RecourseBench`, `RedressBench`, `JanSetu`, `YojanaBench`, `NitiBench`).
2. **Verify and archive primary policy + unverified citations:** Check `GOV-GUIDE` manually (remove/downgrade in `README.md` if inaccessible); locally archive/verify the PM-USP CSSS 2025–26 FAQ PDF.
3. **Full-text read top 5–6 closest papers before paper drafting:** Prioritize `P02`, `P03`, `P38`, `P39`, `P37`, `P04`, `P06` via `paper-finder` / `paper-processing` when network PDF fetching is enabled.
4. **Integrate borrowed rigor into future benchmark design (M3+):**
   - Adopt `P03`'s *Switch / Gating / Fatal Prerequisite* framing for scenario families.
   - Adopt `P29`/`P30`'s version-drift stress tests (2024–25 vs. 2025–26 rules).
   - Consider `P39`-style socioeconomic/caste/gender counterfactuals alongside EN/HI/Hinglish.
   - Add option-order permutation & translated-label ablations in Track A.
   - Keep zero-LLM-judge deterministic scoring (`P06`, `P07`) and dual-metric reporting (`P47`, `P48`).
5. **Scale before making empirical claims:** Move well beyond the 10-family dev pilot with independent human annotation and held-out multi-scheme test families.

---

## 8. Limitations of This Review

- **Zero full-text PDFs read:** All detailed extractions rely on grounded abstracts and authoritative summary pages (`access_level` explicitly logged in `papers.csv`).
- **Single-agent search & screening:** No second independent reviewer.
- **No institutional paywalled databases:** Subscription-only ACM/IEEE/legal journals not directly queried.
- **Public index timing:** Reflects indexed sources as of 2026-12-23; very recent 2026 preprints may update or appear in proceedings under revised titles.
