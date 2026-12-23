# Critical Novelty Analysis & Research Gap Assessment

*Milestone:* M2  
*Rule:* Actively challenge our own novelty. **No unsupported "first-of-its-kind" claims.**

## 1. Per-Component Novelty Classification

| Proposed Contribution | Classification | Strongest Prior Art / Evidence |
|---|---|---|
| **Procedural harm taxonomy** | **Already substantially addressed** *(for agents & facilitators)*; **Incremental extension** *(for citizen advice)* | `P02` Agent RedressBench (AIES 2026) formalizes 8 redressability dimensions incl. contestability, reversibility, remedy & burden allocation; `P09` (NeurIPS 2026 AI4GOOD) uses "procedural harm" for LLM facilitators; `P23`/`P24` (Herd & Moynihan; Sunstein) anchor administrative burden/sludge. |
| **Administrative state-transition simulation** | **Incremental extension** *(vs. agent sandboxes & RL reachability)* | `P14` AUP (Turner 2019), `P15` Relative Reachability (Krakovna 2018), `P05` ODCV-Bench, `P06` VeriHarm-Bench, and `P11` ToolEmu already simulate state/action consequences. Our delta is replacing RL/LM-emulated environments with tiny, auditable, policy-versioned citizen transition tables. |
| **Option-preservation evaluation** | **Potentially underexplored** *(in citizen-facing LLM advice)* | Well-studied theoretically in RL (`P14`, `P15`), adjacent in `P02` (agent reversibility) and `P03` (fatal prerequisites). Evaluating whether *ordinary citizen-followed advice* preserves or closes documented administrative remedies appears underexplored in the reviewed sample. |
| **Multilingual matched scenarios (EN/HI/Hinglish)** | **Incremental extension** *(methods established)* | `P40` IndicSafe, `P41` SurakshaEval, `P42` code-mixed Hinglish safety, `P44` MultiJail, `P46` XSafety, and `P32`–`P36` already establish matched multilingual/code-mixed evaluation. Applying this specifically to *procedural option-loss* in Hinglish+HI+EN advice is an underexplored domain transfer. |
| **Policy-grounded deterministic evaluation (no LLM judge)** | **Incremental extension** | `P06` VeriHarm-Bench (deterministic executable checks), `P26` SARA (symbolic Prolog statutory entailment), `P07`/`P08` (judge-variance critiques), and `P38` JanSetu-Graph (zero-LLM dispatch) already establish the non-LLM-judge principle. |
| **Safety-versus-coverage analysis** | **Established in existing research** | `P48` Geifman & El-Yaniv (2017), `P47` Wen et al. TACL 2025 abstention survey, `P04` CB-Bench (over-refusal), and `P41` SurakshaEval (over-refusal in Indic). Important engineering discipline, **not** a standalone novel method. |
| **Policy-aware recommendation verification** | **Established / actively crowded** *(for static/temporal QA)*; **Incremental** *(for action transitions)* | `P25` LegalBench, `P26` SARA, `P27` LexKairos, `P28` TALD-Bench, `P29` FiscalQA Pro, `P30` Asking For An Old Friend, and `P38` JanSetu-Graph heavily cover policy/statute/temporal grounding. |
| **Indian scholarship administration as a domain** | **Potentially underexplored** | `P37` AgriGov covers farmer schemes; `P38` JanSetu-Graph covers multi-jurisdiction `myScheme`/legal routing; `P39` IFAAB covers Indian financial advice disparities. No reviewed paper specifically benchmarks procedural option-closure across Indian scholarship portal workflows (NSP/PM-USP CSSS). |
| **Combined intersection** *(citizen-facing advisory option closure × versioned deterministic policy × matched EN/HI/Hinglish × abstention/coverage reporting × no LLM judge)* | **Potentially original combination** *(requires full-text check & scaling past 10 dev families)* | No single reviewed work combines all 5 dimensions simultaneously — though `P02` + `P03` + `P38` + `P39` collectively surround it closely. |

## 2. Why RecourseBench Might Not Be Sufficiently Novel

A skeptical reviewer could reject this project on **five serious grounds**:
1. **"Agent RedressBench (`P02`, AIES 2026) already did this with stronger formalism."** It evaluates redressability, reversibility, contestability, and burden allocation on public-service scenarios with a published 8-dimension rubric and code. Merely translating similar ideas into a 10-case scholarship pilot looks incremental unless we clearly distinguish *citizen-followed advisory option closure* from *tool-using agent provenance*.
2. **"InsufficiencyBench (`P03`) already handles missing procedural status and fatal prerequisites."** Our Cases 01–03 (`defective_open` / `rejected` / `unknown_status`) mirror `P03`'s intake-phase framing without `P03`'s broader legal taxonomy or scale.
3. **"Combining known pieces (policy QA + multilingual prompts + risk-coverage) is a dataset engineering exercise, not a methodological advance."** Without surprising, reproducible empirical findings on diverse open-weight models and real failure modes (e.g., code-mixed option-closure gaps, order bias, intervention effectiveness), reviewers may dismiss a Track A closed-action harness as trivial.
4. **"Track A constrained action selection lacks external validity."** Choosing 1 of 20 English labels does not reflect real conversational advice (Track B), where citizens receive blended, hedged, or partially wrong paragraphs (cf. NYC MyCity audit).
5. **"Indian scheme datasets are proliferating rapidly (2026)."** `P37` AgriGov, `P38` JanSetu-Graph, and `P39` IFAAB show the area is moving fast; a 30-item, single-scheme pilot will be quickly outdated or eclipsed without larger multi-scheme coverage and held-out splits.

## 3. Strongest Defensible Research Contribution

Do **not** claim to invent procedural harm, redressability, abstention evaluation, or multilingual safety benchmarking. Instead, anchor on the sharpest defensible niche:

> **An open, auditable, versioned-policy benchmark measuring whether citizen-facing multilingual (EN / Devanagari HI / Hinglish) administrative advice causes simulated loss of documented corrective options — evaluated deterministically without LLM judges, pairing minimal-pair state contrasts with selective-abstention/coverage accounting.**

Why this is defensible *if executed rigorously*:
- Directly answers `P07` (protocol-transparent measurement instrument) and `P06`/`P08` (no unstable LLM judges).
- Complements `P02` (agent execution traces) by studying the **advisory-gap regime** where *citizens themselves* execute portal steps (withdrawal, missed cutoff, paying fraudulent fee, exhausting single edit attempt).
- Bridges `P03` (missing intake facts) with explicit downstream **one-step option-loss outcomes** and **multi-script/code-mixed Indian public-service access** (`P42`, `P38`, `P39`).

## 4. Alternative Directions & Methodological Improvements
- **Methodological upgrades before any paper:**
  1. **Multi-scheme + held-out families:** Expand beyond PM-USP CSSS to 2–3 public schemes (e.g., another NSP scholarship + state portal or non-scholarship entitlement), keeping dev/test strictly disjoint by scenario family.
  2. **Deterministic Track B evaluation:** Bridge Track A → Track B using structured checklist/entailment rubrics validated by human annotators (without LLM judges) or deterministic extraction + human double-coding with κ/α reporting.
  3. **Minimal-pair & cross-identity counterfactuals:** Borrow `P39`'s (IFAAB) demographic/socioeconomic counterfactuals alongside `P03`'s (InsufficiencyBench) Switch/Gating/Fatal-Prerequisite taxonomy!
  4. **Temporal/version stress tests:** Borrow `P29`/`P30`'s version-drift design (e.g., 2024–25 vs. 2025–26 rule changes) to test stale-policy option loss.
  5. **Action-order & label-language ablations:** Fix Track A's English-anchor and ordering biases via deterministic permutations logged in run manifests.
- **Alternative direction (if Track A proves too narrow):** Pivot toward a **counterfactual policy-drift & intake-clarification benchmark** specifically studying *when* multilingual RAG/assistants should ask clarifying questions or refer to a human nodal officer across Indian public services.

## 5. Research Questions to Retain vs. Abandon
- **Retain:**
  - Does following open-weight LLM advice under *identical questions with flipped administrative states* produce preventable option-closure errors?
  - Do Devanagari Hindi and code-mixed Hinglish exhibit higher *option-closure harm* or *abstention disparity* than matched English prompts?
  - How sensitive are Track A outcomes to English-anchor labels, option order, and policy-year version drift?
  - Can lightweight, auditable safety interventions (retrieval / clarification gates kept outside scoring) improve the harm-vs-coverage frontier?
- **Abandon:**
  - Claiming to be the "first procedural harm / redressability benchmark."
  - Claiming to evaluate real-world citizen harm incidence from synthetic one-step simulations.
  - Evaluating general ML tabular algorithmic recourse (already owned by `P01`, `P16`, `P17`).
  - Relying solely on a 10-family single-scheme pilot for paper-level fairness or significance claims.
