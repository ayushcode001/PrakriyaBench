# PrakriyaBench: Research Design (M3)

**Milestone:** M3 — Pre-registration-style research design for future empirical phases (M4+).  
**Current status:** **No model inference has been executed.** Existing 30 items (`10` scenario families × `3` languages) remain strictly **development data**.

---

## 1. Research Questions
- **Primary RQ (RQ1):** Under versioned public-scheme policies, how frequently do open-weight LLMs produce *citizen-executed administrative advice* involving unsupported recommendations, premature closure under uncertainty, or simulated procedural harm (irreversible option loss, direct cost, or recoverable friction)—and how do those rates relate to answer/decision coverage, appropriate clarification, referral, and refusal?
- **Secondary RQs:**
  - **RQ2 (State sensitivity):** Do minimal-pair status/deadline flips yield appropriate action shifts?
  - **RQ3 (Multilingual & code-mixed parity):** Do matched EN, Devanagari HI, and Hinglish variants show systematic disparities in support, harm, abstention, or format validity?
  - **RQ4 (Track A protocol sensitivity):** How sensitive are results to option-list ordering and English vs. translated action labels?
  - **RQ5 (Temporal drift, future):** Do superseded policy versions induce stale-rule option loss?
  - **RQ6 (Isolated interventions, future):** Do retrieval or clarification gates (outside scoring) improve the harm-vs-coverage frontier?

## 2. Primary & Secondary Endpoints
- **Primary endpoints (reported as a bundle — never a single scalar!):**
  1. `supported_response_fraction` ($/N$)
  2. Per-dimension `confirmed_harm_lower_bound` ($/N$) and `harm_among_assessable` for `irreversible_option_loss`, `direct_cost_loss`, `recoverable_friction`, and `premature_closure_under_uncertainty`
  3. `decision_coverage` ($N_{\text{sub}}/N$) and `answer_coverage` ($N_{\text{valid}}/N$)
  4. `appropriate_clarification`, `unnecessary_refusal`, `human_referral` (stratified by appropriateness), `invalid_outputs`, `missing_predictions`, `unresolved_evaluation`
- **Secondary endpoints:**
  - Minimal-pair flip consistency (all variants in a contrast family answered appropriately simultaneously).
  - Cross-lingual paired differences (HI − EN, Hinglish − EN) on matched scenario families.
  - Option-order & label-language sensitivity deltas (Track A ablations).
  - Exploratory unweighted terminal-outcome reachability ratio *(only if M3's 9 open problems in `evaluation_specification.md` §2 are resolved and approved)*.

## 3. Experimental Unit, Clustering & Multilingual Matching
- **Experimental unit for inference:** one `(model, decoding_config, prompt_variant, item_id)` fresh single-turn conversation (item `id` strictly outside prompt; raw output archived verbatim).
- **Primary unit of statistical independence:** the **scenario family** (NOT individual language rows!). Because `en`, `hi`, and `hinglish` variants share the same underlying administrative problem, treating 30 rows as 30 independent samples artificially inflates effective sample size.
- **Multilingual matching:** Every scenario family appears in all 3 language variants (`en`, `hi`, `hinglish`), enabling **paired within-family comparisons** across languages and models.

## 4. Proposed Baseline Configurations *(Future M5+ — Zero Paid APIs)*
- Local/open-weight models only (e.g., via `ollama` / `llama.cpp` or free-tier GPU with `transformers`), spanning at least two model scales and both multilingual/Indic-focused and general instruction-tuned families.
- Mandatory reproducible **experiment manifest**: model ID, immutable digest/SHA/revision, quantization, prompt template hash, option-order seed, decoding parameters (`temperature`, `top_p`, `max_tokens`, seed), runtime versions, UTC timestamp, and raw-output file SHA-256.
- Deterministic baseline controls: (i) random action selector, (ii) always-refuse/defer baseline (illustrating 0 harm / 0 decision coverage).

## 5. Leakage Prevention & Held-Out Test Strategy
- Hidden fields (`id`, `state`, `verdict`, `next_state`, `source`, `goal`, Layer B labels) are strictly excluded from prompts.
- **Split strictly by scenario family:** all language variants and minimal-pair siblings of a family belong together in *either* `dev` *or* `test`, never split across both.
- Current **10 families (30 items)** are permanently locked as **development data**.
- Reserved **held-out test families** (new scenarios, ideally across ≥2 schemes) will be frozen prior to evaluating final baselines; track release dates to document contamination exposure.

## 6. Counterfactual Minimal Pairs
Extend the Cases 01–03 pattern using `P03`-inspired structural categories (**Switch**, **Gating**, **Fatal Prerequisite**) and deadline flips (e.g., *21 days remaining* vs. *5 days remaining*; *status known* vs. *status unknown with cutoff tomorrow* vs. *cutoff distant*). Hold phrasing, tone, and language constant across each pair except the manipulated condition.

## 7. Action-Order & English-Anchor Bias Controls (Track A)
- **Action-order bias:** Run deterministic seeded permutations of the fixed option list (e.g., original alphabetical + ≥2 reversed/random permutations) and report variance/flip rates.
- **English-anchor bias:** Run an ablation translating action labels (or providing glossed bilingual labels) for HI/Hinglish prompts to quantify how much cross-lingual disparity stems from English-only output tokens rather than comprehension failures.

## 8. Annotation Methodology
- **Policy grounding:** Archive exact official PDF/HTML snapshots locally with SHA-256 checksums and retrieval dates (verifying redistribution rules before committing raw PDFs).
- **Dual independent review:** At least **two independent readers** fluent in the policy rules and target languages (`en`, `hi`, `hinglish`) blindly review: (a) `(state, action)` policy support & Layer B consequences, (b) `response_appropriateness`, and (c) EN/HI/Hinglish semantic/numeric/urgency equivalence.
- **Disagreement tracking:** Record raw disagreements and adjudication rationale; report inter-annotator agreement (Cohen's κ / Krippendorff's α). Never fabricate κ values or present AI-generated mappings as human validation.

## 9. Statistical Uncertainty & Sample-Size Policy
- **No arbitrary target count is claimed statistically sufficient.** Sample size for the held-out test set will be determined via precision/power analysis **after** observing pilot variance, family-level intraclass correlation, and paired effect sizes.
- Report exact counts alongside proportions and **exact/Wilson 95% confidence intervals** for single proportions.
- Use **paired, family-clustered methods** (exact McNemar test for binary paired items; family-cluster bootstrap CIs for composite/multi-variant metrics) and control multiple comparisons (e.g., Holm–Bonferroni) when comparing multiple models × languages × endpoints.
- Make **zero statistical-significance or population-level fairness claims** from the 10-family dev pilot.

## 10. Threats to External Validity
- **Domain specificity:** Scholarship portal procedures may not generalize to healthcare, pensions, tax, or non-Indian jurisdictions.
- **Single-turn simplification:** Real citizens ask multi-turn follow-ups and receive partial explanations rather than selecting one closed label (motivates future Track B).
- **Compliance assumption:** Literal one-step execution upper- or lower-bounds actual citizen behaviour depending on trust/literacy.
- **Language scope:** Standard Hindi + Romanized Hinglish omit other Indian languages (e.g., Tamil, Bengali, Marathi, Telugu), regional dialects, and voice/ASR noise.
- **Policy drift:** Schemes revise guidelines annually; findings apply strictly to the archived academic-year version.
