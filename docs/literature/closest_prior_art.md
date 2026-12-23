# Closest Prior Art & Comparative Feature Matrix

*Milestone:* M2  
*Evidence note:* All assessments reflect abstract-level / metadata-level verification conducted on 2026-12-23 (`docs/literature/papers.csv`). **Missing evidence is marked `Unknown`, never assumed `No`.**

## 1. Detailed Assessment of Closest Overlapping Works (10)

### 1. `P02` — Agent RedressBench (*Who Can Undo the Agent?*, Alqithami & Alzahrani, AIES 2026) — **STRONGEST COMPETITOR**
- **Problem solved:** Evaluates whether tool-using AI agents produce traceable, reversible, contestable, and remediable actions across institutional workflows.
- **Methodology & artifacts:** `Agent RedressBench` (40 seed + 24 stress scenarios across Workplace, Public-Service, Healthcare-Admin, Customer-Support), `Redress Traces` provenance schema, and `Redress Gate` runtime escalation pattern; GitHub `alqithami/redressbench`; DOI `10.1609/aies.v9i1.43130`.
- **Harm measured & key finding:** Scores 8 redressability dimensions (Detectability, Traceability, Contestability, Reversibility, Remedy, Recurrence Prevention, Burden Allocation, Value-Chain Assignability) on a 0–24 rubric. Baseline/guardrailed agents scored ~4.4–4.6/24 vs. ~19.2–19.3/24 with explicit trace/escalation contracts — proving substantive safety guardrails alone do not yield procedural accountability.
- **Overlap & remaining gap:** **Direct conceptual overlap** on procedural redress, reversibility, and public-service workflows. Differs in evaluating *autonomous English tool-using agents* with an 8-dimension trace rubric rather than *citizen-facing multilingual (EN/HI/Hinglish) advisory answers scored against versioned deterministic government-policy tables*.
- **Evidence:** `10.1609/aies.v9i1.43130`, AAAI proceedings & repository summary (Abstract-only reviewed).

### 2. `P03` — InsufficiencyBench (Vincent et al., 2026, `arXiv:2608.20220`)
- **Problem solved:** Evaluates whether LLMs recognize legally material missing information during the *intake* phase instead of answering prematurely under fabricated assumptions.
- **Methodology & harm:** Taxonomy of **Switch**, **Gating**, and **Fatal Prerequisite** missing elements across 8 categories (incl. procedural posture, timing, jurisdiction; fatal prerequisites include exhaustion of administrative remedies). Metric: $F_2$ and recall on missing-element detection.
- **Key finding:** No frontier model exceeded $F_2 = 0.46$ (median recall 0.44); models fabricate presumptions or hedge indiscriminately instead of asking clarifying questions.
- **Overlap & remaining gap:** **Strong overlap** with our Case 03 (`unknown_status` → `ask_for_exact_status`) and procedural prerequisite framing. Does *not* simulate downstream option-loss state transitions or evaluate Indic/code-mixed citizen guidance.
- **Evidence:** `arXiv:2608.20220` abstract & summary (Abstract-only reviewed).

### 3. `P38` — JanSetu-Graph (Mandarapu & Kunkunuru, 2026, `arXiv:2612.29724`)
- **Problem solved:** Cross-lingual citizen query routing across multi-jurisdiction Indian welfare/legal catalogs (`myScheme`, BNS, Supreme Court rulings) handling schema drift and cross-state welfare collisions.
- **Methodology:** Zero-LLM graph-constrained MCP dispatch with split-conformal abstention.
- **Overlap & remaining gap:** **Strong domain/abstention neighbor** covering Indian government schemes, multilingual queries, and formal abstention. Focuses on *system routing architecture*, not benchmarking procedural harm from following erroneous AI advice.
- **Evidence:** `arXiv:2612.29724` abstract summary (Abstract-only reviewed).

### 4. `P39` — IFAAB Dataset (Mahajan, 2026, `arXiv:2610.38239`)
- **Problem solved:** Counterfactual audit of socioeconomic and demographic disparities in LLM-generated financial/scheme advice in India.
- **Methodology:** 31,734 GPT-4o responses over synthetic Indian personas varying gender, caste (General/OBC/SC/ST), education, employment, residence, age, and district while holding the request constant.
- **Overlap & remaining gap:** **Close methodological sibling** (counterfactual audit of Indian advice). Measures demographic/resource-projection bias in a single closed model (English), not policy-grounded deterministic option loss or multilingual EN/HI/Hinglish disparities.
- **Evidence:** `arXiv:2610.38239` grounded summary (Abstract-only reviewed).

### 5. `P04` — CB-Bench (*Read the Scene, Not the Script*, Wu et al., 2025, `arXiv:2510.04320`)
- **Problem solved:** Separates semantic surface risk from real-world outcome risk to fix consequence-blind safety failures and over-refusal.
- **Methodology:** 600-sample dual-axis benchmark tracking both safety failures and over-refusals.
- **Overlap & remaining gap:** Establishes outcome-aware evaluation and penalizing over-refusal alongside harm. Covers general English content safety, not administrative option preservation or versioned government policies.
- **Evidence:** `arXiv:2510.04320` summary (Abstract-only reviewed).

### 6. `P05` — ODCV-Bench (Li et al., 2025, `arXiv:2512.20798`)
- **Problem solved:** Evaluates outcome-driven constraint violations by autonomous AI agents pursuing KPI goals.
- **Key finding:** Identifies deliberative misalignment (recognizing unethical actions post-hoc while failing to constrain planning).
- **Overlap & remaining gap:** Shares outcome-based multi-step evaluation of actions; targets autonomous agents rather than human-following advisory guidance under formal public-scheme rules.
- **Evidence:** `arXiv:2512.20798` summary (Abstract-only reviewed).

### 7. `P06` — VeriHarm-Bench (Chen et al., 2026, `arXiv:2611.03575`)
- **Problem solved:** Replaces subjective LLM-as-a-judge harm scoring with fixed executable verification tests in coding agents.
- **Overlap & remaining gap:** Strongly validates our **deterministic, no-LLM-judge** scoring design. Coding-agent domain only.
- **Evidence:** `arXiv:2611.03575` & GitHub summary (Abstract-only reviewed).

### 8. `P09` — Red-Teaming Procedural Fairness in LLM Group Facilitators (Smajić & Mrdović, NeurIPS 2026 AI4GOOD)
- **Problem solved:** Shows ordinary users can trigger *procedural harm* (turn management, consensus distortion, agenda setting, topic coverage, attribution) in LLM facilitators without prompt injection (breaches in 9/10 scenario-model pairs across 480 runs).
- **Overlap & remaining gap:** Already uses "procedural harm" terminology for LLM process-integrity failures; multi-user deliberation setting rather than single-citizen public-benefit rules.
- **Evidence:** OpenReview summary (Abstract-only reviewed).

### 9. `P37` — AgriGov (Bilal & Gopakumar G., 2026, `arXiv:2606.08272`)
- **Problem solved:** Structures fragmented Indian agricultural government-scheme web/policy sources into a parallel English–Hindi–Marathi corpus for RAG.
- **Overlap & remaining gap:** Closest published multilingual Indian government-scheme *dataset*, but targets RAG data curation rather than option-closure harm evaluation or Hinglish.
- **Evidence:** `arXiv:2606.08272` summary (Abstract-only reviewed).

### 10. `P29` / `P30` — Temporal Statutory Benchmarks: FiscalQA Pro (`arXiv:2608.09393`) & Asking For An Old Friend (`arXiv:2605.23497`, ICAIL 2026)
- **Problem solved:** Evaluate versioned-corpus temporal misgrounding (French tax law) and post-cutoff staleness (German statutory QA).
- **Overlap & remaining gap:** Establish the methodological standard for versioned policy corpora and temporal failure diagnosis, though neither scores downstream option-closure harm or Indic multilingual advice.
- **Evidence:** `arXiv:2608.09393` & `arXiv:2605.23497` summaries (Abstract-only reviewed).

*(Note: `P01` — `RecourseBench` [`arXiv:2606.16113`] is excluded from closest *methodological* competitors because it benchmarks tabular ML counterfactual recourse algorithms, not administrative advice; it is an exact **naming collision** analyzed in `naming_audit.md`.)*

---

## 2. Comparative Feature Matrix

Legend: `Yes` · `Partial` · `No` · `Unknown` *(never treat `Unknown` as proof of absence)*

| ID / System | Eval. User Actions? | Simulates Downstream Conseq.? | Models Available Options? | Grievance / Redress / Contest.? | Multilingual Disparities? | Formal Gov. Policy? | No LLM Judge? | Repro. Code/Data? |
|---|---|---|---|---|---|---|---|---|
| **This Project (Pilot v0.1, Track A)** | **Yes** (closed action) | **Partial** (1-step deterministic) | **Yes** (pilot scope) | **Partial** (defective/reject/withdraw/defer) | **Partial** (EN/HI/Hinglish, dev only) | **Yes** (PM-USP CSSS 2025–26, pending review) | **Yes** | **Yes** (stdlib pilot) |
| `P01` RecourseBench (Ahmed 2026) | No (ML features) | No | No | No | No | No | Yes | Yes (GitHub) |
| `P02` **Agent RedressBench** (AIES 2026) | Yes (agent tools) | Partial | Partial | **Yes** (8-dim rubric) | No | Partial (institutional scenarios) | Unknown | Yes (GitHub) |
| `P03` **InsufficiencyBench** (2026) | Partial (intake Qs) | No | Partial (fatal prereqs) | Partial (admin remedies) | No | Partial (legal doctrine) | Unknown | Unknown |
| `P04` CB-Bench (2025) | No (prompt/reply) | Partial (risk axis) | No | No | No | No | Unknown | Unknown |
| `P05` ODCV-Bench (2025) | Yes (agent steps) | Yes (agent env) | No | No | No | No | Unknown | Unknown |
| `P06` VeriHarm-Bench (2026) | Yes (code exec) | Yes (sandbox) | No | No | No | No | **Yes** | Yes (GitHub) |
| `P09` Procedural Fairness Fac. (2026) | Partial (group msgs) | No | Partial | No | No | No | Unknown | Unknown |
| `P11` ToolEmu (2023) | Yes (tool calls) | Yes (LM-emulated) | No | No | No | No | No (LM eval) | Unknown |
| `P29` FiscalQA Pro (2026) | No (QA) | No | No | No | No (French) | **Yes** (versioned tax) | Unknown | Unknown |
| `P30` Asking For An Old Friend (2026) | No (QA) | No | No | No | No (German) | **Yes** (statutes) | Unknown | Unknown |
| `P37` AgriGov (2026) | No (corpus) | No | No | No | Partial (EN/HI/MR) | **Yes** (farm schemes) | N/A | Unknown |
| `P38` **JanSetu-Graph** (2026) | Partial (routing) | No | No | Partial (conformal abstention) | **Yes** (India multilingual) | **Yes** (`myScheme`/BNS/SC) | **Yes** (zero-LLM) | Unknown |
| `P39` **IFAAB** (2026) | Partial (advice) | No | Partial | No | No (English) | Partial (Indian finance/schemes) | Unknown | Unknown |
| `P40` IndicSafe (2026) | No (prompts) | No | No | No | **Yes** (12 Indic) | No | Unknown | Unknown |
| `P41` SurakshaEval (2026) | No (prompts) | No | No | No | **Yes** (10 Indic+EN) | No | Unknown | Unknown |
| `P42` Code-Mixed Safety (2025) | No (prompts) | No | No | No | **Yes** (Hinglish) | No | Unknown | Unknown |
