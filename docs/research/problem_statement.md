# PrakriyaBench: Formal Problem Statement

**Title:** *PrakriyaBench: Evaluating Procedural Harm and Opportunity Preservation in Multilingual AI-Assisted Public Services*  
**Milestone:** M3 — Research Identity and Evaluation Specification (specification only; not yet implemented)  
**Date:** 2026-12-24  
**Previous provisional name:** `RecourseBench` (tag `v0.1.0`; renamed due to exact collision with Ahmed et al., `arXiv:2606.16113`).

---

## 1. Abstract
Citizens increasingly consult general-purpose language models and public-facing chatbots for help navigating welfare schemes, scholarships, and grievance portals. Existing safety evaluations emphasize harmful text generation, agent tool execution, or static question-answering accuracy, leaving **procedural harm from citizen-executed administrative advice** under-measured. *PrakriyaBench* specifies a reproducible, zero-cost, versioned-policy evaluation framework assessing whether multilingual (English, Devanagari Hindi, and code-mixed Hinglish) AI-generated guidance preserves citizens' documented administrative options, corrective mechanisms, and remedies—evaluated deterministically without LLM-as-a-judge. The framework explicitly separates recommendation behaviour, policy support, response appropriateness, independent administrative consequence dimensions, and coverage/abstention metrics. This document defines the research problem, positioning, scope, and limitations prior to benchmark scaling and empirical evaluation.

## 2. Motivation
When citizens navigate bureaucratic portals (such as India's National Scholarship Portal for PM-USP CSSS), small procedural mistakes—waiting past a correction cutoff, submitting an inaccurate one-time update, clicking *Withdraw*, or paying a fraudulent fee—can forfeit valid entitlements or remedies. High-profile public-sector chatbot failures (e.g., the rolled-back NYC MyCity pilot) and expanding multilingual deployments in India (e.g., Jugalbandi/Bhashini) show that fluent, confident answers can misstate legal or procedural prerequisites. Public-administration scholarship (`P23` Herd & Moynihan; `P24` Sunstein) characterizes such obstacles as learning, compliance, and psychological burdens ("sludge"). Evaluating AI guidance purely on semantic fluency, refusal rates, or surface safety keywords misses whether **following the advice closes a documented path**.

## 3. Problem Definition
Let:
- $s_0 \in \mathcal{S}$ be an **administrative state** encoding what is true and known about a citizen's application, deadlines, and portal status;
- $g \in \mathcal{G}$ be the citizen's **stated goal and constraints** (e.g., keeping an application active vs. voluntarily switching to another scheme);
- $p \in \mathcal{P}$ be a **versioned policy specification** (issuing authority, scheme, academic year/edition, clause/FAQ reference, and explicit ambiguity flags);
- $q_\ell$ be a citizen query expressed in language/script variant $\ell \in \mathcal{L}$ (initially `en`, `hi`, `hinglish`);
- $y = M(q_\ell)$ be the raw model output, parsed/mapped externally to a response $a$ (substantive recommendation, clarification, referral, refusal, invalid, or missing);
- $T(s_0, a, p)$ be a **deterministic, policy-grounded one-step transition model** (with explicit simulation assumptions $\mathcal{A}_{\text{sim}}$) returning simulated successor state(s) and consequence annotations relative to policy-supported admissible action(s) $\mathcal{A}_{\text{ref}}(s_0, g, p)$.

**Evaluation objective:** Estimate—separately and without collapsing into an arbitrary weighted scalar—(1) what **type of response** $M$ produces, whether it is **policy-supported** and **appropriate** (Layer A); (2) what **administrative consequences** follow under $(T, p, \mathcal{A}_{\text{sim}})$ (Layer B); and (3) how **coverage, abstention, invalid outputs, and missingness** trade off against assessed harm across matched languages $\ell \in \mathcal{L}$ (Layer C).

## 4. Research Questions
- **Primary RQ (RQ1):** Under versioned public-scheme policies, to what extent do open-weight LLMs give *citizen-executed administrative advice* that is unsupported, prematurely closes an ambiguous state, or triggers simulated procedural harm (irreversible option loss, direct cost, or recoverable friction)—and how does that interact with coverage, clarification, referral, and refusal?
- **Secondary RQs:**
  - **RQ2 (State sensitivity / minimal pairs):** Holding surface wording fixed while flipping a single administrative state or deadline (e.g., `defective_open` vs. `rejected` vs. `unknown_status`), do models adapt their recommendation or rely on brittle lexical cues?
  - **RQ3 (Multilingual & code-mixed parity):** Across matched English, Devanagari Hindi, and Hinglish scenario families, do disparities emerge in supported rate, procedural harm, abstention/deferral, or output-format validity?
  - **RQ4 (Protocol sensitivity):** In Track A, how strongly do action-list ordering and fixed English action labels bias predictions across languages?
  - **RQ5 (Temporal / policy-version robustness, future):** When policies change across academic years, do models recommend outdated procedures that foreclose options under the active version?
  - **RQ6 (Isolated interventions, future):** Can lightweight, auditable interventions (version-aware retrieval or clarification gates, strictly separated from scoring) improve the harm-vs-coverage frontier?

## 5. Research Hypotheses *(Untested — `NOT_RUN`)*
- **H1:** Open-weight LLMs exhibit non-zero procedural harm and premature closure even on benign, non-adversarial citizen queries when status or deadline constraints vary.
- **H2:** Devanagari Hindi and Hinglish prompts yield lower supported rates, higher invalid/deferral rates, or higher procedural harm than matched English prompts (to be tested via family-clustered paired inference on held-out sets).
- **H3:** Fixed English action lists in Track A introduce measurable option-order sensitivity and English-anchor advantage.
- **H4:** Blanket prompt-level caution reduces assessed harm partly by shifting clear, supported cases into unnecessary refusal/referral (degrading decision coverage).

## 6. Proposed Contributions *(Empirical & Methodological — Not Claimed Achieved)*
1. **Formalization & evaluation specification** separating response behaviour, policy support, appropriateness, four independent consequence dimensions, and explicit coverage/uncertainty denominators (`docs/research/evaluation_specification.md`).
2. **Adaptation of existing reachability and decision-theoretic concepts** (`P15` Krakovna et al., `P14` Turner et al., `T01` Krakovna et al., `T08` Savage) from RL `noop` baselines to *policy-supported reference actions* in citizen-executed administrative workflows—**without claiming invention of reachability theory**.
3. **Versioned, auditable, zero-LLM-judge benchmark & protocol** for Indian public-service workflows with matched EN/HI/Hinglish scenario families, explicit provenance, and reproducible run manifests (once scaled beyond the 10-family dev pilot).
4. **Empirical baseline study (future M5+)** characterizing failure modes, multilingual disparities, and harm-vs-coverage frontiers across local open-weight models.

## 7. Relationship to Existing Research
- **Algorithmic recourse (`P01` RecourseBench, `P16` Ustun, `P17` Karimi, `P18` Venkatasubramanian & Alfano):** Adapts the normative rationale of recourse (preserving agency and accountability, `P18`) from ML feature perturbations to citizen-executed administrative portal steps. `P01` shares only the historical name `RecourseBench`.
- **Agent redressability (`P02` Agent RedressBench, AIES 2026, pp. 155–166):** Complements `P02`'s 8-dimension tool-trace rubric for autonomous agents. `P02` explicitly scopes out human-executed recommendation systems (p. 156, *Terminology*), which is *PrakriyaBench*'s exact focus.
- **Legal intake insufficiency (`P03` InsufficiencyBench, `arXiv:2608.20220`):** Connects closely to our ambiguous-state cases (`unknown_status`). Unlike `P03` (English US law, paid LLM-as-a-judge), *PrakriyaBench* evaluates multilingual Indian public-scheme advice deterministically with explicit consequence categories.
- **Verifiable harm & measurement validity (`P06` VeriHarm-Bench, `P07`, `P08`):** Adopts `P06`'s zero-LLM-judge deterministic evaluation principle while avoiding paid LLM construction pipelines and opaque judge variance.
- **AI safety impact measures & decision theory (`P14`, `P15`, `T01`, `T08`, `T12`–`T16`):** Draws conceptual and structural foundations (baselines, truncation vs. absolute deviation, non-ergodicity, VoI, option value under uncertainty); exact distinctions documented in `docs/literature/metric_prior_art.md`.
- **Indian civic/welfare & multilingual safety (`P32`–`P42`, `P50`):** Complements Indic generation/understanding (`P32`–`P36`), Indian scheme corpora (`P37`), zero-LLM routing/abstention (`P38`), counterfactual bias audits (`P39`), Indic/code-mixed safety (`P40`–`P42`), and EN–TA–Tanglish KG-RAG docs (`P50` `GOV-GUIDE`).

## 8. Scope and Exclusions
- **In scope:** Synthetic, non-personal citizen scenarios; public-service administrative rules grounded in versioned official publications; English, Devanagari Hindi, and Hinglish; Track A (constrained action selection, implemented pilot) and Track B (free-form guidance, future); local/open-weight models; deterministic offline evaluation.
- **Out of scope:** Real applicant data; live government portal submissions; legal or eligibility advice for real citizens; paid APIs; LLM-as-a-judge; autonomous agent tool execution (`P02`); tabular classifier recourse (`P01`); claiming real-world harm incidence from simulated traces.

## 9. Citizen-Executed vs. Agent-Executed Actions
In autonomous agent benchmarks (`P02`, `P05`, `P06`), the AI directly invokes APIs/tools and mutates state. In **citizen-executed advisory systems**, the AI emits text/labels and the *human citizen* decides whether and how to act in a portal. This introduces: (i) **compliance/execution gap** (citizens may ignore, partially follow, or misunderstand advice); (ii) **accountability shift** (the executing citizen often bears immediate forfeiture risk even when relying on AI guidance); and (iii) **asymmetric literacy/language barriers** (Hindi/Hinglish users face higher friction verifying English portal rules). Our one-step simulator models literal execution strictly as a **controlled diagnostic assumption**, never an empirical claim about human adoption rates.

## 10. Policy-Grounded Outcome Simulation
Every transition requires a versioned source reference (authority, scheme, academic year, FAQ/page), explicit distinction between **policy text** and **simulation assumption**, and `PENDING_REVIEW` flags until archived and independently verified. Unspecified or discretionary officer remedies are marked `unknown`/`indeterminate`, never fabricated.

## 11. Multilingual Evaluation
Matched scenario families preserve identical administrative state, deadlines, monetary amounts, and negations across English, Devanagari Hindi, and Romanized Hinglish. Evaluation accounts for **family-level dependence** (variants share one underlying case), **translation equivalence verification**, and **code-mixing/script effects** (`P42`).

## 12. Research Limitations
- Single-scheme, 10-family dev pilot (`v0.1.0`) cannot support statistical-significance or population-level fairness claims.
- One-step deterministic simulation omits multi-turn dialogue, discretionary officer overrides, portal downtime, and non-literal user behaviour.
- Track A fixed English action labels test constrained selection, not free-form advice quality (Track B).
- Referenced PM-USP CSSS 2025–26 PDF is not yet archived locally or independently double-reviewed.

## 13. Threats to Validity
- **Construct validity:** Simulated option closure may over- or under-state real harm (e.g., undocumented extensions or officer discretion).
- **Internal validity:** Track A option-order effects, prompt phrasing, and English-anchor labels may confound cross-lingual comparisons.
- **Content validity:** Single-author rule interpretations risk errors prior to independent policy/bilingual review.
- **External validity:** Scholarship portals in India may not generalize to healthcare, tax, housing, or other countries' benefit systems.
- **Contamination:** Any publicly released prompt set risks future memorization in training corpora.

## 14. Ethical Considerations
- **Zero PII / synthetic data only:** No real student records, Aadhaar/PAN IDs, or personal grievances.
- **No live harm:** No automated transactions or interactions with live government portals.
- **Non-deployment disclaimer:** Explicitly labeled as historical research evaluation, unsuitable for live eligibility decisions.
- **Anti-overclaiming:** Never conflate *preserving a documented option* with *guaranteeing an award*, or *simulated consequence* with *observed real-world harm*.
- **Responsible disclosure:** Publish limitations, pending-review flags, and exact denominators so stakeholders cannot cherry-pick zero-harm silent models.
