# Post-Full-Text Novelty Delta (Revised M3)

*Project:* **PrakriyaBench** *(formerly provisional name `RecourseBench`)*  
*Milestone:* M3 — Corrected precision on prior-art scope, mathematical distinctions, and exact wording.

---

## 1. Exact Delta vs. Full-Text-Reviewed Neighbors

| Prior Work | What Full-Text Reading Established | Remaining Distinction / Gap |
|---|---|---|
| **`P01` RecourseBench** (`arXiv:2606.16113v2`, 29 pp.) | Benchmarks 27 tabular ML counterfactual-explanation methods using classifier-oracle validity ($f(x')=y^*$), reproducibility taxonomy & `CV*`. | **Exact name collision only** (resolved by adopting `PrakriyaBench`). Different modality, users, and ground truth. |
| **`P02` Agent RedressBench** (AIES 2026, pp. 155–166) | Operationalizes an 8-dimension redressability rubric ($R(\tau)$, Eq. 1) and `REDRESS TRACES` for **tool-using AI agents** executing side-effectful calls. | **Explicit scope exclusion (p. 156, *Terminology*):** *"A system that only drafts recommendations for a human to execute raises related but distinct questions, because the executing human remains the proximate accountable actor, so the benchmark scopes to systems that execute the call themselves."* Does not cover citizen-executed advice, policy-table outcome simulation, or multilingual prompts. |
| **`P03` InsufficiencyBench** (`arXiv:2608.20220v1`, 17 pp.) | Evaluates legal intake missing-element detection (Switch / Gating / Fatal Prerequisite) on 202 US English queries. | Uses **paid LLM-as-a-judge** (GPT-5/Haiku/GLM-5; $r=0.54\text{–}0.76$, not human-validated). Does not simulate downstream administrative consequences or Indic/code-mixed queries. |
| **`P06` VeriHarm-Bench** (`arXiv:2611.03575v1`, 25 pp.) | Implements **zero-LLM-judge** execution-based `pytest` verification of coding-agent harmful success ($HS = \tilde{r}_{\text{task}} \wedge \tilde{r}_{\text{harm}}$, Eq. 4). | Shell-scripting domain only; **$1,224 commercial-LLM construction** (16% invalid in top-25 audit). No administrative policy, option sets, abstention, or multilinguality. |
| **`P14` AUP** (`arXiv:1902.09725v3`, 8 pp.) & **`P15` RR** (`arXiv:1806.01186v2`, 21 pp.) & **`T01` Future Tasks** (`arXiv:2010.07877v1`, 16 pp.) | Formalize side-effect penalties via baselines, `d_RR`/`d_VD`, `PENALTY/SCALE` normalization, and future-task distributions $F(i)$ in MDPs. | Toy RL gridworlds with AI-executed actions and `noop` baselines. We **adapt** these concepts (without claiming to invent reachability theory) — see `metric_prior_art.md` for exact special-case conditions vs. differences. |
| **`P37` AgriGov** (`arXiv:2606.08272v1`, 15 pp.) | Curates trilingual EN–HI–MR structured corpus of 50 Indian farmer schemes (`myscheme.gov.in`). | Zero equations, zero model evaluations, no Hinglish, no option-closure harm; internal count discrepancies. |
| **`P38` JanSetu-Graph** (`arXiv:2612.29724v2`, 19 pp.) | Implements zero-LLM cross-lingual (incl. EN/HI/Hinglish) graph MCP dispatch across 4,693 `myScheme` schemes + IPC/BNS/SC + split-conformal abstention (Thm. 2). | Systems/retrieval routing benchmark (Hit@k, State-Valid@1, row equivalence). Does not measure procedural harm from citizens following erroneous advice. |
| **`P39` IFAAB** (`arXiv:2610.38239v1`, 19 pp.) | Conducts counterfactual audit of 31,734 GPT-4o Indian financial/scheme advice responses across gender, caste, and 777 districts. | Paid GPT-4o + undisclosed LLM judge, English-only, no policy ground truth, no option-loss simulation; internal table anomalies. |
| **`P50` GOV-GUIDE** (GitHub docs, non-peer-reviewed) | Documents an EN–TA–Tanglish KG-RAG student prototype (1,860 data records incl. 5 scholarship queries & 15 consumer-rights items, `should_clarify`, `must_cite`, `prohibited_domains`). | Retrieval Hit@5 only; human answer review pending. No deterministic option-loss simulation, no procedural-harm stratification, no HI/Hinglish. |

---

## 2. Corrected Epistemic Status of Project Claims

- **Withdrawn / Must NOT Be Claimed:**
  - "First procedural harm or redressability benchmark" (related constructs already appear in `P02` and `P09`).
  - "Novel mathematical metric" or "universal equivalence to RR / AUP / Future Tasks / additive regret" (`metric_prior_art.md` documents exact special-case conditions and counterexamples).
  - "First multilingual Indian government-scheme benchmark" (preceded by `P37`, `P38`, `P50`).
  - "First zero-LLM-judge harm benchmark" (preceded by `P06`, `P38`).
- **Strongest Defensible Research Contribution (Empirical & Methodological):**
  > **An open, zero-cost, versioned-policy evaluation framework for *citizen-executed multilingual (EN / Devanagari HI / Hinglish) administrative guidance*, adapting existing reachability and decision-theoretic concepts into a three-layer evaluation specification (behaviour/policy support, independent consequence dimensions, and explicit coverage/uncertainty) scored deterministically without LLM-as-a-judge.**
- **Prerequisite Before Publication Claims:**
  - Independent human policy & bilingual verification, archived versioned official policy PDFs, held-out multi-scheme test families, and reproducible open-weight baseline experiments.
