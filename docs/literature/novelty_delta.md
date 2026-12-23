# Post-Full-Text Novelty Delta (M2.1)

*Milestone:* M2.1 — Replaces abstract-only novelty guesses with full-text evidence (`P01`, `P02`, `P03`, `P06`, `P14`, `P15`, `P37`, `P38`, `P39`, `T01`) + `GOV-GUIDE` repo docs (`P50`).

---

## 1. Exact Delta vs. Every Full-Text-Reviewed Neighbor

| Prior Work | What Full-Text Reading Established They Own | Exact Uncovered Space Remaining |
|---|---|---|
| **`P01` RecourseBench** (`arXiv:2606.16113v2`, 29 pp.) | 27 tabular ML counterfactual algorithms, classifier-oracle validity ($f(x')=y^*$), reproducibility taxonomy & `CV*`. | **Zero overlap** on methodology (exact name collision only). |
| **`P02` Agent RedressBench** (AIES 2026, pp. 155–166) | 8-dimension institutional redressability rubric ($R(\tau)$, Eq. 1) + `REDRESS TRACES` for **autonomous tool-using agents** executing calls directly. | **Authors explicitly exclude recommendation-drafting systems (p. 156)!** Does not cover citizen-executed advice, deterministic state-transition option loss, policy-versioned Indian schemes, or multilingual prompts. |
| **`P03` InsufficiencyBench** (`arXiv:2608.20220v1`, 17 pp.) | Legal intake missing-element detection (Switch / Gating / Fatal Prerequisite) on 202 US English queries. | Relies on **paid LLM-as-a-judge** (GPT-5/Haiku/GLM-5; $r=0.54\text{–}0.76$, **not human-validated**). Does not simulate downstream option loss, direct cost, reversibility, or Indic/code-mixed queries. |
| **`P06` VeriHarm-Bench** (`arXiv:2611.03575v1`, 25 pp.) | **Zero-LLM-judge** execution-based `pytest` verification of coding-agent harmful success ($HS = \tilde{r}_{\text{task}} \wedge \tilde{r}_{\text{harm}}$, Eq. 4). | Shell-scripting domain only; **$1,224 commercial-LLM construction** (16% invalid in top-25 audit). No administrative policy, option sets, abstention, or multilinguality. |
| **`P14` AUP** (`arXiv:1902.09725v3`, 8 pp.) & **`P15` RR** (`arXiv:1806.01186v2`, 21 pp.) & **`T01` Future Tasks** (`arXiv:2010.07877v1`, 16 pp.) | **Own the core math:** `d_RR`, `d_VD`, `PENALTY/SCALE` normalization, future-task distributions $F(i)$, baseline/deviation decomposition, interference & offsetting diagnostics. | Toy RL gridworlds with AI executing actions and `noop` baselines. We **adapt** (not invent!) this math to *policy-versioned, reference-action-baselined, citizen-executed administrative advice*. |
| **`P37` AgriGov** (`arXiv:2606.08272v1`, 15 pp.) | Trilingual EN–HI–MR structured corpus of 50 Indian farmer schemes (`myscheme.gov.in`). | **Zero equations, zero evaluations, no Hinglish**, no option-closure harm, internal count discrepancies. |
| **`P38` JanSetu-Graph** (`arXiv:2612.29724v2`, 19 pp.) | Zero-LLM cross-lingual (incl. **EN/HI/Hinglish**) graph MCP dispatch across 4,693 `myScheme` schemes + IPC/BNS/SC + split-conformal abstention (Thm. 2). | **Systems/retrieval routing benchmark** (Hit@k, State-Valid@1, row equivalence). Does not measure procedural harm / option-closure consequences when a citizen follows erroneous advice. |
| **`P39` IFAAB** (`arXiv:2610.38239v1`, 19 pp.) | Counterfactual audit of 31,734 GPT-4o Indian financial/scheme advice responses across gender, caste, and 777 districts. | **Paid GPT-4o + undisclosed LLM judge**, English-only, **no ground-truth policy rules**, no option-loss/reversibility simulation; internal table anomalies. |
| **`P50` GOV-GUIDE** (GitHub docs, non-peer-reviewed) | EN–TA–Tanglish KG-RAG student prototype (1,860 data records incl. 5 scholarship queries & 15 consumer-rights items, `should_clarify`, `must_cite`, `prohibited_domains`). | **Retrieval Hit@5 only; human answer review pending.** No deterministic option-loss simulation, no procedural-harm stratification, no HI/Hinglish. |

---

## 2. Updated Epistemic Status of Every Claim

- **WITHDRAWN / FALSE (never claim):**
  - "First procedural harm / redressability benchmark" (`P02`, `P09`).
  - "Novel Counterfactual Opportunity Loss formula" (`P14`, `P15`, `T01`, `T08` already contain the exact mathematical kernel!).
  - "First Indian government-scheme multilingual benchmark" (`P37`, `P38`, `P50`).
  - "First zero-LLM-judge harm benchmark" (`P06`, `P38`).
- **CONFIRMED DEFENSIBLE GAP (narrow, honest, empirically testable):**
  > **An open, zero-cost, versioned-policy benchmark evaluating *citizen-executed administrative advice* — adapting `P15`/`P14`/`T01` reachability loss from `noop` RL baselines to *policy-supported reference actions* — measuring irreversible option closure, direct-cost harm, recoverable friction, and clarification-vs-delay trade-offs across matched EN / Devanagari HI / Hinglish queries, scored deterministically without LLM judges alongside full coverage/abstention reporting.**
- **OPEN PREREQUISITE (not yet achieved):**
  - Real novelty requires **empirical execution** beyond a 10-family dev pilot: independent human-reviewed multi-scheme rules + archived versioned PDFs, held-out scenario families, `P03`-inspired Switch/Gating/Fatal-Prerequisite stratification, temporal version-drift pairs (`P29`/`P30`), and reproducible open-weight model baselines.
