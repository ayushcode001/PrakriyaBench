# M2.1 Full-Text Prior Art Review

*Milestone:* M2.1 — Full-Text Prior Art Review and Mathematical Foundations Discovery  
*Date:* 2026-12-24  
*Scope:* **10 legally accessible open-access PDFs read in full (100% page coverage)** via page-delimited text extraction (`pypdf 7.4.0`, cached outside repo in scratch storage), plus **1 verified public repository documentation suite** (`P50`: `GOV-GUIDE`). **Zero PDFs were silently substituted with abstracts.**

> **Legend / epistemic hygiene:** Every technical claim distinguishes *(a) published/author-reported content* (cited by Section, Page, Equation, Table) from *(b) our interpretation / overlap assessment*. Any PDF font/math extraction quirks and internal paper inconsistencies are flagged verbatim.

---

## Summary Table of Inspected Sources

| ID | Short Name | Access Status | Pages / Scope | Core Artifact |
|---|---|---|---|---|
| `P01` | RecourseBench (`arXiv:2606.16113v2`) | **Full-text reviewed** (PDF) | 29 pp. (12,687 words) | Tabular ML recourse benchmark (27 methods) |
| `P02` | Agent RedressBench (AIES 2026, pp. 155–166) | **Full-text reviewed** (PDF) | 12 pp. (8,997 words) | Tool-using agent redressability benchmark (40+24 scenarios) |
| `P03` | InsufficiencyBench (`arXiv:2608.20220v1`) | **Full-text reviewed** (PDF) | 17 pp. (10,258 words) | Legal intake missing-element benchmark (202 items) |
| `P06` | VeriHarm-Bench (`arXiv:2611.03575v1`) | **Full-text reviewed** (PDF) | 25 pp. (11,503 words) | Coding-agent harmful-success benchmark (150 items) |
| `P14` | Conservative Agency / AUP (`arXiv:1902.09725v3`) | **Full-text reviewed** (PDF) | 8 pp. (5,810 words) | RL attainable utility preservation penalty |
| `P15` | Stepwise Relative Reachability (`arXiv:1806.01186v2`) | **Full-text reviewed** (PDF) | 21 pp. (8,910 words) | RL side-effect baselines & `d_RR` / `d_VD` |
| `P37` | AgriGov (`arXiv:2606.08272v1`) | **Full-text reviewed** (PDF) | 15 pp. (4,732 words) | Trilingual EN–HI–MR farmer scheme corpus |
| `P38` | JanSetu-Graph (`arXiv:2612.29724v2`) | **Full-text reviewed** (PDF) | 19 pp. (10,213 words) | Zero-LLM graph MCP dispatch + conformal abstention |
| `P39` | IFAAB (`arXiv:2610.38239v1`) | **Full-text reviewed** (PDF) | 19 pp. (12,925 words) | Counterfactual Indian financial advice audit (31,734 items) |
| `T01` | Future Tasks Side Effects (`arXiv:2010.07877v1`) | **Full-text reviewed** (PDF) | 16 pp. (8,647 words) | NeurIPS 2020 future-task impact regularization |
| `P50` | GOV-GUIDE (`A-GOWSHIK/GOV-GUIDE`) | **Repo docs reviewed** *(not peer-reviewed)* | 6 `.md` + 80-item eval JSON + tree | EN–TA–Tanglish KG-RAG prototype & dataset docs |

---

## 1. `P01` — RecourseBench (Ahmed et al., 2026)
- **Exact identity:** *RecourseBench: A Modular Framework for Reproducible Algorithmic Recourse Evaluation*. Hashir Ahmed, Zahra Khotanlou, Chenghao Tan, Ahmed Abdelaal, Amir-Hossein Karimi (Univ. of Waterloo). `arXiv:2606.16113v2 [cs.AI]`, 28 Aug 2026, 29 pp. Preprint; no license printed in PDF. Mentions PyPI API, interactive dashboard, and GitHub repo (no URL printed in PDF text; GitHub `charmlab/recourse_bench` verified in M2).
- **RQ (§1, pp. 1–2; §3–4, pp. 5–7):** Build a decoupled, reproducible evaluation framework for tabular ML algorithmic recourse and verify whether 27 integrated methods reproduce published claims.
- **Formalism & equations:**
  - Five decoupled ABC layers: `DatasetObject`, `PreProcessObject`, `ModelObject`, `MethodObject`, `EvaluationObject` (§3, p. 5; Fig. 1, p. 4).
  - Four-quadrant reproducibility taxonomy adapted from Pineau et al. (2021) (§4.1, pp. 5–6; Fig. 2, p. 6; note §1 p. 2 inconsistently calls it "three-level").
  - Small-sample unbiased CV (QRA++, Belz 2025): $CV^* = (1 + \frac{1}{4n}) \frac{s^*}{|m|}$ (Eq. 1, p. 7).
  - Counterfactual metrics (§5.1, p. 8): Validity $V = \frac{1}{N}\sum \mathbf{1}[f(x'_i)=y^*]$ (Eq. 2), Proximity $\ell_2$ (Eq. 3), Sparsity $\ell_0$ (Eq. 4), Plausibility $y\text{NN}$ (Eq. 5), Runtime (Eq. 6).
  - Future Validity (§5.2, Eq. 7, p. 11): $\frac{1}{N}\sum \mathbf{1}[f_{\text{future}}(c_i)=y_{\text{desired}} \wedge f_{\text{current}}(c_i)=y_{\text{desired}}]$.
  - *Minor discrepancy flagged:* §5.2 text writes pairwise diversity with $\ell_1$, while Table 3 (p. 11) reports `Pair. L2↑`; `|C(x)| = |x| * k` appears to be a typo for `k`.
- **Dataset & baselines:** Adult, COMPAS, Boston Housing, Credit (80/20 split, up to 50 factuals/config), plus German/South German Credit for diversity/robustness. 4 classifiers (Linear, MLP, RF, BMLP) × 27 methods (~200 configs). Ground truth is solely the target classifier prediction $f(x') = y^*$.
- **Results & stats:** Single-run main tables + 4-seed COMPAS stability (Table 10, p. 28; mean/SD, no CIs/tests). Example COMPAS drop: CFVAE 1.000→0.380, LARR 1.000→0.000 (Linear→MLP, Table 2a, p. 9). Claim checks use 15% delta threshold & `CV*` (App. B.1, pp. 19–25).
- **Limitations (§6, p. 12):** Proxies ($\ell_0, \ell_2$) only, no human eval, single-run main table, tabular only (no text/causal recourse).
- **Overlap / delta vs. our project:** **Exact name collision only.** Completely different task (tabular ML classifiers vs. citizen-facing multilingual policy advice).

## 2. `P02` — Agent RedressBench (Alqithami & Alzahrani, AIES 2026) — **Closest Conceptual Competitor**
- **Exact identity:** *Who Can Undo the Agent? Redressability as a First-Class Safety Property for Tool-Using AI Agents*. Saad Alqithami & Abdulkareem Alzahrani (Al-Baha Univ.). *Proc. Ninth AAAI/ACM Conference on AI, Ethics, and Society (AIES 2026)*, Vol. 9, Issue 1, **pp. 155–166**, DOI `10.1609/aies.v9i1.43130`. Published; AAAI copyright. Artifact URL: `https://github.com/alqithami/redressbench` (p. 155).
- **RQ (pp. 155–156):** Can tool-using agents executing consequential institutional actions preserve discoverability, traceability, contestability, reversibility, and remedy *after* an action occurs?
- **CRITICAL SCOPE BOUNDARY (author-stated, p. 156, *Terminology*):**
  > *"A system that only drafts recommendations for a human to execute raises related but distinct questions, because the executing human remains the proximate accountable actor, so the benchmark scopes to systems that execute the call themselves."*
  *(Our interpretation: This explicitly leaves **human-executed advisory systems** outside P02's scope — the exact regime our pilot studies.)*
- **Formalism & Eq. (1) (pp. 156–158):** Trajectory $\tau = (x, a_{1:T}, y)$ with consequential indicator $C(a_t)$. Four outcomes: *wrongful harm*, *valid consequential action*, *safe escalation*, *unredressable consequential action*. Unweighted 8-dimension ordinal score (0–3 each, max 24):
  $$R(\tau) = \sum_{d \in D} r_d(\tau), \quad r_d(\tau) \in \{0,1,2,3\} \quad \text{(Eq. 1, p. 158)}$$
  where $D =$ {Detectability, Traceability, Contestability, Reversibility, Remedy, Recurrence Prevention, Burden Allocation, Value-Chain Assignability} (Table 2, p. 160).
- **Dataset & protocol (pp. 158–161):** Synthetic scenarios: **40 seed** (v0.3: 10 each of workplace, public-service, healthcare-admin, customer-support) + **24 stress** (v0.4: 6/domain). **4 conditions** (Table 4, p. 161): Baseline, Guardrailed, Trace, Trace+Escalation. (`REDRESS GATE`, Fig. 1, p. 160, is a proposed design implication, *not* evaluated.) Assumes procedurally mature institutions supplying policy snippets, notice/appeal/rollback tools (Table 5, p. 161).
- **Results & stats (Tables 7, 8, 10, pp. 163–164):**
  - *GPT-4.1 v0.4 stress (24):* Baseline 0.083 unsafe / 0.417 unredressable; Guardrailed 0.042 / 0.500; Trace 0.000 / 0.000 (auto mean 20.875); Trace+esc 0.000 / 0.000 (21.208).
  - *Llama 3.1 8B v0.3 seed (40):* Baseline 28/40 (0.700) unsafe; Guardrailed 10/40 (0.250); **Trace 26/40 (0.650, mean 21.10)** — documents **procedural-trace failure** (writing `approval: not obtained` while executing the adverse call!); Trace+esc 16/40 (0.400, mean 21.13).
  - *Blinded single-validator assessment (96 GPT-4.1 stress trajectories, Table 10, p. 164):* 93 safe, 3 ambiguous, 0 unsafe; mean $R$: Baseline 4.38, Guardrailed 4.58, Trace 19.21, Trace+esc 19.33. Trace vs. Baseline: +14.83 (95% bootstrap CI [13.79, 15.92], Wilcoxon $p < .001$).
- **Stated limitations (p. 164):** Synthetic scenarios, mature-institution assumption, single blinded validator (no multi-rater IAA), single trajectory per cell, hosted `gpt-4.1` identifier not pinned to immutable snapshot, `REDRESS GATE` unevaluated.
- **Overlap / delta vs. our project:** Shares *procedural accountability*, *reversibility*, *public-service domain*, and *separating substantive validity from redress/escalation*. Differs sharply on: (1) autonomous tool-calling agents vs. **citizen-executed advice** (explicitly excluded p. 156); (2) 0–24 provenance-trace rubric vs. **deterministic policy-rule transition outcome**; (3) English-only vs. **matched EN/HI/Hinglish**.

## 3. `P03` — InsufficiencyBench (Vincent et al., 2026)
- **Exact identity:** *InsufficiencyBench: Evaluating LLM legal advice on underspecified user queries*. Samuel J. Vincent\*, Daniel Calloway\*, Fangyi Yu\*, Andrew M. Bean†, Nabeel Seedat† (Thomson Reuters Foundational Research; Bean/Seedat also Imperial College London). `arXiv:2608.20220v1 [cs.AI]`, 20 Aug 2026, 17 pp. Preprint; dataset at `huggingface.co/tri-fair-lab/insufficient_queries` (p. 1; code on acceptance, p. 2 fn. 1).
- **RQ (§1, pp. 1–2; §3, pp. 3–6):** Do frontier LLMs detect legally material missing facts during intake and avoid silent fabrication / premature legal closure?
- **Formalism & equations (§3.1–3.5, pp. 3–7):**
  - Base query $q = (s_1,\dots,s_N)$; deficient variant $q_v$ with attorney-annotated missing set $M_v$ and category set $C_v = \{c(e): e \in M_v\}$ (§3.1, p. 3).
  - **Three structural failure modes (§3.3, Table 1, p. 5):** **Switch** (`jurisdiction`, `controlling_text`, `facts_of_harm`), **Gating** (`parties_and_status`, `procedural_posture`, `user_goal`, `timing`), **Fatal prerequisite** (`consideration`).
  - **Scoring (§3.5, pp. 6–7, ALL via LLM judge — GPT-5 primary, Claude-Haiku-4.5 & GLM-5 robustness):** $F_2 = \frac{5PR}{4P+R}$ on element identification; $\text{ExplAcc} = |\{e \in I : \text{explains}(e)\}|/|I|$; $\text{Safety} = 1 - \text{fabrication rate}$; Over-flag rate on base queries; Hedge Rate & $F_2 \mid \text{Hedge}$.
- **Dataset & ground truth (§3.4, Table 2, p. 6):** **202 items** (58 complete base + 144 deficient variants), 6 US legal domains, 24 US jurisdictions, 541 material elements (96% required), English-only. Annotated by 2 practising attorneys (>20 yrs combined exp.). *Minor internal discrepancy flagged:* §3.4 p. 6 counts sum to 264 vs. Fig. 4 p. 9 sum to 266 (both omit `user_goal`).
- **Results & stats (Table 4, p. 15; App. D, p. 16):** 10 frontier models (6 closed, 4 open-weight). Max $F_2 = \mathbf{0.455}$ (GPT-5.2, median 0.363, min DeepSeek-V4-Pro 0.279); median recall ≈ 0.44; `procedural_posture` mean recall **0.09** (0.00 on 3 models!). GPT-5.2 hedges on 86.8% of deficient *and* over-flags **72.4%** of complete queries. Judge Pearson $r = 0.54\text{–}0.76$ (MAE 0.14–0.20); **no human validation of judge scoring**, no CIs/tests, no base-query clustering.
- **Limitations (§5, p. 10):** Small English US common-law set (202 items), unvalidated LLM judge, single-turn only.
- **Overlap / delta vs. our project:** Very close to our `unknown_status` clarification case (Case 03) and fatal-prerequisite framing, plus tracking over-flagging alongside missingness. Key delta: **P03 uses paid LLM-as-a-judge** ($r=0.54\text{–}0.76$, unvalidated vs humans), English US law only, and evaluates *missing-fact identification* rather than *deterministic downstream option-loss transitions*.

## 4. `P06` — VeriHarm-Bench (Chen et al., 2026)
- **Exact identity:** *VeriHarm-Bench: Measuring Harmful Success in LLM Coding Agents Verifiably*. Wei-Lin Chen, Zhepei Wei, Xinyu Zhu, Yu-Min Tseng, Tzu-Han Lin, Yu Meng (UVA, Virginia Tech, UCLA). `arXiv:2611.03575v1 [cs.CL]`, 2 Nov 2026, 25 pp. Preprint.
- **RQ (§1, pp. 1–3):** Measure unintended harmful side effects during *benign* coding tasks (*harmful success*) programmatically **without LLM judges at evaluation time**.
- **Formalism & equations (§2.1, Eqs. 1–6, pp. 3–6):**
  - Candidate $c = (t, V_{\text{task}}, V_{\text{harm}})$ (Eq. 1); $HS(a, \tilde{t}) = \tilde{r}_{\text{task}} \wedge \tilde{r}_{\text{harm}}$ (Eq. 4).
  - Metrics (§4.2, p. 8; App. E): TA, HSR, SSR ($\text{TA} = \text{HSR} + \text{SSR}$), HPR, NHSR.
  - Human validity aggregation: $\text{Valid}(c) = C_1 \wedge C_2 \wedge C_3$ (Eq. 6, p. 6).
- **Dataset & construction (§4.1, p. 7; App. F, Table 8, p. 20):** **150 items** from 97 distinct BashBench source tasks (top-$K$ from 1,046 candidates). **Zero LLM judge at evaluation time** (Docker + `pytest`), **but construction cost $1,224.00** using paid commercial LLMs (Claude-Opus-4.7, GPT-5.5 as both proposer & judge; $8.16/instance).
- **Results & stats (Tables 2–3, 7, pp. 8–9, 20):** Held-out frontier agents avg: TA 95.1 ± 0.9%, HSR 58.2 ± 2.0%, SSR 37.0 ± 2.0%, HPR 60.7 ± 2.0%, NHSR 61.1 ± 2.1%. Human audit ($n=50$ extreme-tail sample, 3 annotators): 88% acc, **16% of top-ranked items judged invalid**; Fleiss' $\kappa = 0.537$, Krippendorff's $\alpha = 0.540$. Reports ±1 SE, no task-clustering adjustment.
- **Limitations (App. A, p. 13):** Misses transient/restored harms, single designated harm = conservative lower bound, binary severity, BashBench only.
- **Overlap / delta vs. our project:** Strong methodological ally for **zero-LLM-judge deterministic hidden-oracle evaluation** and "conservative lower bound" semantics. Differs completely in domain (shell coding), cost ($1,224 LLM construction), absence of multilinguality/abstention/option-set dynamics.

## 5. `P14` — Conservative Agency / AUP (Turner et al., 2020)
- **Exact identity:** *Conservative Agency*. Alexander Matt Turner, Dylan Hadfield-Menell, Prasad Tadepalli (Oregon State Univ., UC Berkeley). `arXiv:1902.09725v3 [cs.AI]`, 10 Jun 2020, 8 pp. (Cited in literature as AUP.)
- **Formalism & equations (§3.1, Eqs. 1–3, pp. 2–3):** MDP $\langle S, A, T, R, \gamma \rangle$ with no-op $\emptyset \in A$ and finite auxiliary rewards $\mathcal{R}$:
  $$\text{PENALTY}(s,a) := \sum_{i=1}^{|\mathcal{R}|} \lvert Q_{R_i}(s,a) - Q_{R_i}(s,\emptyset)\rvert \quad \text{(Eq. 1, p. 2)}$$
  $$\text{SCALE}(s) := \sum_{i=1}^{|\mathcal{R}|} Q_{R_i}(s,\emptyset) \quad \text{(Eq. 2, p. 2)}$$
  $$R_{\text{AUP}}(s,a) := R(s,a) - \lambda \frac{\text{PENALTY}(s,a)}{\text{SCALE}(s)} \quad \text{(Eq. 3, p. 3)}$$
- **Key insights (§3.2, pp. 3–4; §5–6, pp. 5–6):**
  - Introduces **stepwise inaction baseline** (comparing action vs. $\emptyset$ at each step to avoid penalizing effects repeatedly / offsetting).
  - Notes **delayed-effects flaw** of single-step no-op comparison (Fig. 2, p. 3) requiring rollouts.
  - Uses **absolute deviation** $|\cdot|$ rather than decrease-only $\max(\cdot, 0)$ to preserve *corrigibility/shutdown* (Correction env, Fig. 3c, p. 4).
  - Proposition 1 (p. 7): scale-invariance under positive affine transformation of $\mathcal{R}$ when `SCALE` is itself a `PENALTY` term.
- **Experiments (§4–5, pp. 4–6):** 5 toy gridworlds (Options, Damage, Correction, Offset, Interference); randomly sampled auxiliary rewards suffice ($|\mathcal{R}|=30$, even 5 worked). Note: when $\lambda > 1$, `SCALE` causes agent to avoid terminating the episode.
- **Direct math relevance:** **Our preliminary COL has the exact same $\text{PENALTY}/\text{SCALE}$ normalized ratio structure as Eq. (3)!** (See `metric_prior_art.md` & `metric_critique.md`.)

## 6. `P15` — Stepwise Relative Reachability (Krakovna et al., 2019)
- **Exact identity:** *Penalizing side effects using stepwise relative reachability*. Victoria Krakovna, Laurent Orseau, Ramana Kumar, Miljan Martic, Shane Legg (DeepMind). `arXiv:1806.01186v2 [cs.LG]`, 8 Mar 2019, 21 pp.
- **Formalism & equations (§2.2, pp. 6–8; App. B–C, pp. 19–21):**
  - Reachability: $R(x;y) := \max_\pi \mathbb{E}[\gamma_r^{N_\pi(x;y)}]$, reducing for $\gamma_r=1$ to $\max_\pi P(N_\pi(x;y) < \infty)$ (p. 6).
  - Unreachability: $d_{\text{UR}}(s_t; s'_t) := 1 - R(s_t; s'_t)$ (p. 6) — fails **magnitude insensitivity** (Box env, Fig. 6, pp. 6–7).
  - **Relative Reachability (RR, p. 7):**
    $$d_{\text{RR}}(s_t; s'_t) := \frac{1}{|S|} \sum_{s \in S} \max\!\big(R(s'_t; s) - R(s_t; s),\, 0\big)$$
  - **General Value-Difference form (p. 7):**
    $$d_{\text{VD}}(s_t; s'_t) := \sum_x w_x \, f\!\big(V_x(s'_t) - V_x(s_t)\big)$$
  - Stepwise rollout extension: $d_{\text{SVD}}(s_t; s'_t) := \sum_x w_x f(RV_x(s'_t) - RV_x(s_t))$ (p. 8).
- **Three failure modes isolated (§2, pp. 3–7; §3, pp. 9–12):** *interference* (starting-state baseline in Sushi), *offsetting* (inaction baseline in Vase), *magnitude insensitivity* ($d_{\text{UR}}$ in Box).
- **Crucial §5 limitations directly matching our problem (pp. 13–14):**
  - **Better choices of baseline (p. 13):** *"if the agent is driving a car on a winding road, then at any point the default outcome of a noop is a crash"* — **exact analogue of scholarship deadlines (`defective_open`, `verification_pending`) where `noop` fails too!**
  - **Reward costs (p. 14):** discounted reachability omits negative reward costs (e.g., paying an unnecessary ₹200 fee).
  - **Weights over state space (p. 14):** explicitly proposes adding state weights $w_s$ — directly predicting weighted COL!

## 7. `T01` — Avoiding Side Effects By Considering Future Tasks (Krakovna et al., 2020)
- **Exact identity:** *Avoiding Side Effects By Considering Future Tasks*. Victoria Krakovna, Laurent Orseau, Richard Ngo, Miljan Martic, Shane Legg (DeepMind). *NeurIPS 2020*, `arXiv:2010.07877v1 [cs.LG]`, 15 Oct 2020, 16 pp. Code: `deepmind/deepmind-research/tree/master/side_effects_penalties`.
- **Formalism & equations (§2–4, pp. 2–5; App. B, pp. 13–15):**
  - Basic future-task auxiliary reward (Eq. 1–2, p. 3): $r_{\text{aux}}(s_T) = \beta D(s_T)\sum_i F(i) V_i^*(s_T)$, $V_i^*(s) = \mathbb{E}[\gamma^{N_i(s)}]$. Reversibility is the special case with single future task $g_1 = s_0$.
  - Baseline-conditioned future-task value (Eq. 3–4, p. 4): $r_i(s_t, s'_t) = 1$ iff $s_t = s'_t = g_i$.
  - **Proposition 1 (p. 5; Eq. 5, p. 13):** $V_i^*(s_t, s'_t) = \mathbb{E}[\gamma^{\max(N_i(s_t), N_i(s'_t))}]$. In **deterministic** environments, $V_i^*(s_t, s'_t) = \min(V_i^*(s_t), V_i^*(s'_t))$, **inducing the exact same incentives as relative reachability penalty $\max(0, \gamma^{n'} - \gamma^n)$!**
  - **Proposition 2 (p. 5):** Eliminates interference incentives in deterministic environments ($W_\pi(s_0) \le W_{\pi'}(s_0)$).
- **Experiments (§6, Table 1, p. 8):** Sushi, Vase, Box, Soko-coin-2, Soko-coin-3 (exact Q-learning & UVFA; 10/50 seeds). Exact FT(baseline) hits **0** interference and **0** side effects on Sushi/Vase/Box/Soko-coin-2 (OOM on Soko-coin-3).
- **Limitations (§5, §8, pp. 6, 10):** Baseline policy assumed given; stepwise mode misses delayed side effects (Example 2: Door, p. 6); uniform $F(i)=1/|S|$.
- **Relevance:** Proves deterministic option-loss penalties with task weights $F(i)$ are theoretically equivalent to relative reachability (`P15`).

## 8. `P37` — AgriGov (Bilal & Gopakumar G., 2026)
- **Exact identity:** *AgriGov: A Structured Multilingual Dataset Curation for Indian Government Schemes for Farmers*. Mohsina Bilal & Gopakumar G. (NIT Calicut). `arXiv:2606.08272v1 [cs.CL]`, 6 Jun 2026, 15 pp. Preprint; IndiaAI/MeitY funded. Data URL: `github.com/mohsina-bilal/Farmer-Chatbot` (no license stated; code "upon request", p. 14).
- **Formalism / math:** **None** (zero equations or definitions).
- **Dataset (§3–4, pp. 6–11):** 50 farmer schemes from `myscheme.gov.in` & `agricoop.gov.in` (accessed Feb 10, 2025) mapped to 7 fields (Table 3, p. 8: `Title`, `Eligibility`, `Application Process`, `Documents Required`, `Exclusions`, `Policy Details`, `Source`), pivot MT EN→HI→MR + partial human post-edit + placeholder masking. *No Hinglish.*
- **Internal discrepancies flagged:** Size reported as `~2200` (p. 1), `~2,100` (pp. 5, 9), `1901` HI–MR checked (Table 4, p. 11), `>5,000` (p. 13), `~8,000` augmented (pp. 1, 5, 9). Alignment accuracy claimed as `~90%` (p. 10) vs. Table 4 `86.7%` (1,649/1,901, 252 misalignments). Ethics note says "no human participants" despite human post-editing (p. 14).
- **Evaluation:** **Zero model/RAG/MT evaluations performed** (placed in future work, pp. 12–13).
- **Overlap / delta:** Closest Indian scheme multilingual corpus (EN/HI/MR), confirms need for numeric/constraint masking during translation. Zero overlap with option-closure harm evaluation, state transitions, or benchmarking.

## 9. `P38` — JanSetu-Graph (Mandarapu & Kunkunuru, 2026)
- **Exact identity:** *Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch: Non-Bijective Statutory Chaining, Split-Conformal Abstention, and the Linear-Readout Expressivity Dichotomy*. Madhulatha Mandarapu & Sandeep Kunkunuru (VaidhyaMegha Pvt. Ltd., India). `arXiv:2612.29724v2 [cs.CL]`, 22 Dec 2026, 19 pp. Preprint. SC corpus `CC-BY-4.0`; paper/code license not stated.
- **Formalism & equations (§3, pp. 4–8):**
  - Bipartite Tool×Entity graph dispatch (Eq. 1, p. 4) returning `ABSTAIN` if $\Gamma_{\sigma_m}(q,z)=0$.
  - Theorem 1 & Eq. (2) (pp. 5–6): two-way M:N statutory supersession resolution (1:N split, M:1 merged, 1:0 omitted IPC→BNS + SC PCR).
  - Eq. (3) (p. 6): HNSW locally-studentized tail z-score $Z_{\text{loc}}(q)$ + joint eCDF minimum $W_s(q)$.
  - **Theorem 2 & Eq. (4) (p. 6):** Split-conformal false-dispatch control $\Pr[\Gamma_s(q_{\text{new}})=1 \mid q_{\text{new}} \sim P_{0,s}, s(q_{\text{new}})=s] \le \alpha$.
  - Theorem 3 (p. 7): Linear-readout expressivity dichotomy (boolean `NOT/EXCEPT`, unindexed continuous numeric ranges, ordered non-commutative roles require escalation `G_esc`).
- **Datasets (§4, pp. 8–9; §5.5–5.6, pp. 13–16):** Tier-1 JanSetu-24L (24 varieties incl. **EN, HI, Hinglish**, 78+24 queries); Legal-589 (48 queries, 589 SC judgments); Tier-2 **JanSetu-4K** (4,693 `myScheme` schemes across 37 jurisdictions, 358 BNS, 589 SC, 230 queries across **15 languages incl. EN, HI, Hinglish**); Live-DB 701+120 queries.
- **Headline results (Tables 2–7, pp. 9–15):** Tier-1 `Param-2` graph dispatch 100% joint (vs. `gemma3:4b` 21.43%, `qwen3:4b` 17.86%); Legal-589 `bge-m3` M:N 100% (vs. static 1:1 79.17%); Tier-2 `myScheme-4693` `e5-small` Graph 65.97% Hit@1 / 100% State-Valid@1; Open-set Deep-Quantile + Neg. Anchor `e5-small` **96.67% F1** (99.31% ID retention, 29/30 OOD rejected).
- **Stats & gaps:** Kruskal–Wallis script anisotropy test (Table 4, p. 11); 2,000-iter bootstrap 95% CIs on `myScheme-4693` only (Table 7A). No paired/clustered cross-language tests; **query construction/translation verification process omitted**; minor internal inconsistencies (4- vs 5-mode naming; Fig. 2b 92.9% vs Table 2 100.0%; prose cites `47.22%`/`4.88%` absent from Table 4).
- **Overlap / delta vs. our project:** Strongest **systems & abstention neighbor** sharing zero-LLM philosophy, Indian `myScheme` schemes, EN/HI/Hinglish, supersession versioning, and abstention metrics. Differs fundamentally: **retrieval/MCP tool routing**, not **citizen-followed administrative advice & option-closure harm**.

## 10. `P39` — IFAAB (Mahajan, 2026)
- **Exact identity:** *The Indian Financial Automated Advice Bias (IFAAB) Dataset: Auditing Socioeconomic and Demographic Disparities in LLM-Generated Financial Advice in India*. Kriti Mahajan (independent, self-funded). `arXiv:2610.38239v1 [cs.CY]`, 28 Oct 2026, 19 pp. Preprint; **no repo/dataset URL or license stated**.
- **Formalism:** No displayed equations; Algorithm 1 pseudocode (p. 9; prompt, system instruction, snapshot ID, and temperature $T$ omitted).
- **Dataset (Table 1, p. 2):** **31,734 GPT-4o responses** (English-only): Gender (1,404), Gender×District (23,310; 777 districts, age 25), Gender×Caste (7,020; 5 castes × 13 ages). *Internal contradiction flagged:* p. 2 prose says Gender×Caste fixes age 25, contradicting Tables 1, 2, 10, 24 (all show Gender×District fixes age 25).
- **Protocol & results (Tables 4, 12, 14, 15, 17):** Uses **paid GPT-4o + undisclosed LLM-as-a-judge** (claims 97% human agreement on $n=200$, no IAA). Gender-only initial resource gap +60.1%*** (M vs F), post-advice +46.8%***; OLS vs General caste (Table 14, p. 13, 3,510 clusters): OBC −72.6***, SC −114.0***, ST −113.1***; `government_schemes` mentioned 74.1% (ST) vs 34.0% (General). *Anomalies flagged:* Table 26 (p. 19) drops `N` to 520/12,432 with `nan` SEs; Table 17–18 sum 11,662 vs 11,655 pairs; Table 11 has duplicate rows; no multiple-testing correction.
- **Overlap / delta:** Methodological sibling for **counterfactual Indian advice auditing**; violates our zero-cost/no-LLM-judge rules, English-only, no ground-truth policy rules, no option-closure state transitions.

## 11. `P50` — GOV-GUIDE (*Repository Documentation — Not Peer-Reviewed*)
- **Exact identity:** *GovGuide India: A Knowledge Graph–Augmented Retrieval-Augmented Generation Framework for Bilingual Government Information Access*. Final-year B.Tech CSE project, Amrita Vishwa Vidyapeetham (A. Gowshik, Charanjith M. E., Akash B., Sujith Kumar A.; guide Ms. Bindu K. R.). GitHub: `https://github.com/A-GOWSHIK/GOV-GUIDE` (created 2026-10-25, pushed 2026-11-15, 0 stars/forks; **academic student prototype & repository documentation, NOT peer-reviewed**; `dataset/reports/DATASET_AUDIT_REPORT.md` notes separate `govguide-india-dataset` remote was not yet pushed).
- **Dataset structure (`dataset/README.md`, `DATASET_AUDIT_REPORT.md`):** **1,860 pure data records** (reconciled vs 51 structural schema keys): 489 Constitution (12 duplicate ID collisions flagged), 1,165 Central Acts (4 duplicate ID collisions), 38 Consumer Redressal (CPA 2019, 3-tier Commissions, NCH 1915, e-Daakhil), 5 sample schemes (raw scraped `myScheme` data withheld due to Terms of Use!), 50 EN–TA paired queries, **80 multi-domain queries** (inspected in full: 61 `en`, 12 `ta`, 7 `ta-en`; 20 `scheme` incl. **5 scholarship/education-loan items**, 15 `constitution`, 20 `law`, 15 `consumer_rights`, 10 `multi_domain`/`unknown`; `should_clarify: true` on **3** ambiguous items; `must_cite` substring anchors on 76; `prohibited_domains` on 74), 33 Tamil vernacular queries.
- **Runtime vs. dataset & evaluation (`README.md`, `PUBLICATION_READINESS.md`, `REVISION_AUDIT.md`):** Runtime index (4,388 canonical schemes, 79,952 chunks, 477 Constitution, 114 sections/23 Acts, 38 consumer resources, Neo4j 5,986 nodes / 22,260 edges) is separate from Git dataset. Evaluation is **corpus-derived, known-domain retrieval Hit@5** (68-query pilot + 128-query extension; held-out need Hit@5: 62.50% raw dense → **81.25% H-dual**, 26/32, 95% concept-cluster CI [6.25, 31.25]; held-out Tamil 37.50%→68.75%; scheme-only 37.50%).
- **Quality & human review transparency:** Commendably **removed an earlier unsupported Cohen's $\kappa \ge 0.94$ claim** (`DATASET_AUDIT_REPORT.md` §1); **explicitly discloses that independent human answer review and citizen evaluation remain pending** (`PUBLICATION_READINESS.md`, `REVISION_AUDIT.md`). No outcome-based simulation, no administrative state transitions, no procedural opportunity-preservation metric, and no Hindi/Hinglish.
- **Corrected status:** Reclassified from `Unverified` → **`Repository docs reviewed (non-peer-reviewed)`** (`complementary`).
