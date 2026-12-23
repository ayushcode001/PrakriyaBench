# Theoretical Foundations Across 15 Research Areas

*Milestone:* M2.1  
*Scope:* Maps the mathematical and normative foundations supporting (or superseding) option-preservation and procedural-harm evaluation when human users follow AI advice. Only verified citations from M2/M2.1 tool outputs are included; exact reading depth (`full-text` vs `abstract/metadata`) is flagged.

---

## 1. Foundational Theoretical Literature (`T01`–`T18`, plus Existing M2 IDs)

| ID | Citation & Identifier | Reading Depth | Core Theoretical Area(s) | Key Formal Contribution Relevant to Us |
|---|---|---|---|---|
| `P15` | Krakovna et al. (2019), *Penalizing side effects using stepwise relative reachability*, `arXiv:1806.01186v2` | **Full-text** | Relative reachability; impact measures; side effects; irreversibility | Decomposes penalties into `(baseline, deviation)`. Defines $d_{\text{UR}}$, $d_{\text{RR}}$, $d_{\text{VD}}$, $d_{\text{SVD}}$ (pp. 6–8). Exposes *interference*, *offsetting*, *magnitude insensitivity*, and the *noop-crash* flaw (p. 13). |
| `P14` | Turner, Hadfield-Menell & Tadepalli (2020), *Conservative Agency* (AUP), `arXiv:1902.09725v3` | **Full-text** | AUP; impact measures; safe RL | Normalizes $\text{PENALTY}/\text{SCALE}$ (Eq. 1–3, pp. 2–3); stepwise inaction baseline; absolute deviation for corrigibility; delayed-effect rollouts (Fig. 2, p. 3). |
| `T01` | Krakovna, Orseau, Ngo, Martic & Legg (2020), *Avoiding Side Effects By Considering Future Tasks*, NeurIPS 2020, `arXiv:2010.07877v1` | **Full-text** | Future tasks; reachability; side effects | Task-distribution auxiliary reward $F(i)$; **Prop. 1 (p. 5)** proves deterministic baseline-conditioned value equals $\min(V_i^*(s_t), V_i^*(s'_t))$, matching RR incentives. |
| `T02` | Amodei et al. (2016), *Concrete Problems in AI Safety*, `arXiv:1606.06565` | Metadata-only | Negative side effects; safe exploration | Frames avoiding negative side effects (misspecified objective causing collateral damage) as one of five core AI safety problems. |
| `T03` | Moldovan & Abbeel (2012), *Safe Exploration in Markov Decision Processes*, ICML 2012, `arXiv:1205.4810` | Metadata-only | Safe RL; irreversibility; reachability | Challenges ergodicity assumption; formalizes safe exploration as preserving returnability/reachability in MDPs. |
| `T04` | Eysenbach, Gu, Ibarz & Levine (2018), *Leave No Trace*, ICLR 2018, `arXiv:1711.06782` | Metadata-only | Safe RL; reversibility | Forward + reset policy avoiding irreversible states requiring manual human reset. |
| `T05` | García & Fernández (2015), *A Comprehensive Survey on Safe Reinforcement Learning*, JMLR 16(42):1437–1480 | Metadata-only | Safe RL | Foundational taxonomy separating optimality-criterion modifications from exploration-process constraints. |
| `T06` | Alshiekh et al. (2018), *Safe Reinforcement Learning via Shielding*, AAAI 2018, `arXiv:1708.08611` | Metadata-only | Finite-state reachability; runtime safety | Synthesizes temporal-logic reactive "shields" blocking unsafe transitions — conceptual kin to `P02`'s `REDRESS GATE` and isolated safety interventions. |
| `T07` | Baier & Katoen (2008), *Principles of Model Checking*, MIT Press | Metadata-only | Reachability in finite-state transition systems | Canonical treatment of finite transition systems, CTL/LTL temporal properties, and bounded/unbounded reachability sets. |
| `T08` | Savage (1951), *The Theory of Statistical Decision*, JASA 46(253):55–67, `10.1080/01621459.1951.10500768` | Metadata-only | Opportunity loss; minimax regret | Defines **regret / opportunity loss** as difference between best achievable payoff in true state of nature and chosen action's payoff; minimax regret criterion. |
| `T09` | Bell (1982), *Regret in Decision Making under Uncertainty*, Operations Research 30(5):961–981, `10.1287/opre.30.5.961` | Metadata-only | Counterfactual regret; decision theory | Formalizes behavioral regret from comparing realized outcome against foregone alternative outcome. |
| `T10` | Loomes & Sugden (1982), *Regret Theory*, Economic Journal 92(368):805–824, `10.2307/2232669` | Metadata-only | Counterfactual regret; decision theory | Regret/rejoice utility over `(chosen, foregone)` action pairs under uncertainty. |
| `T11` | Zinkevich, Johanson, Bowling & Piccione (2007), *Regret Minimization in Games with Incomplete Information*, NeurIPS 2007 | Metadata-only | Counterfactual regret (CFR) | Defines *counterfactual regret* in extensive-form imperfect-information games (distinct from static one-step loss!). |
| `T12` | Arrow & Fisher (1974), *Environmental Preservation, Uncertainty, and Irreversibility*, QJE 88(2):312–319, `10.2307/1883074` | Metadata-only | Option value under uncertainty; irreversibility | Proves irreversible commitment under future information arrival carries a positive **irreversibility effect** favoring preserving options / waiting to learn. |
| `T13` | Henry (1974), *Option Values in the Economics of Irreplaceable Assets* (*Rev. Econ. Stud.* 41:89–104) / *Investment Decisions Under Uncertainty* (*AER* 64(6):1006–1012) | Metadata-only | Option value; irreversibility | Formalizes **quasi-option value** of retaining flexibility when actions foreclose future choices. |
| `T14` | Dixit & Pindyck (1994), *Investment under Uncertainty*, Princeton Univ. Press, `10.1515/9781400830176` | Metadata-only | Option value; timing/deadlines | Standard textbook on irreversible choice timing, option value of waiting, and opportunity cost of premature commitment. |
| `T15` | Howard (1966), *Information Value Theory*, IEEE TSSC 2(1):22–26, `10.1109/TSSC.1966.300074` | Metadata-only | Value of information (VoI / EVPI) | Formalizes **Expected Value of Perfect Information**: rational value of asking/learning before acting (directly relevant to Case 03 `ask_for_exact_status`!). |
| `T16` | Nguyen-Hien et al. (2026), *REVOIR: Rational Clarification via Value-of-Information*, `arXiv:2609.37588`; Dong et al. (2026), *VoI for Human–Agent Communication*, ACL 2026, `arXiv:2601.06407` | Abstract-only | VoI; active clarification in LLMs | Applies Howard (1966) to decide whether an assistive LLM should act now vs. ask a clarifying question weighing interaction cost/delay against error risk. |
| `T17` | Sen (1999), *Development as Freedom* (OUP); London & Heidari (2024), *Beneficent Intelligence*, *Minds and Machines* 34(41), `10.1007/s11023-024-09696-8` (`arXiv:2308.00868`) | Metadata/abstract | Capability approach in welfare economics & AI | Reframes welfare from realized outcomes to a person's **capability set** (substantive freedoms/opportunities) and flags *paternalism, coercion, deception* — ideal normative anchor for why *keeping valid options open* matters without mandating a choice! |
| `T18` | Lundgard (2020), *Measuring Justice in Machine Learning* (FAccT); Athey & Wager (2021), *Policy Learning with Observational Data*, *Econometrica* | Metadata-only | Capability critique; counterfactual evaluation of human decisions | Lundgard critiques resourcist Fair-ML vs. capabilities; Athey & Wager ground counterfactual regret-bounded policy evaluation (alongside Pearl's SCMs). |

*(Cross-referenced existing M2 items completing the 15 areas: `P23` Herd & Moynihan 2018 & `P24` Sunstein 2021 for **Area 12: Administrative burden**; `P48` Geifman & El-Yaniv 2017 & `P47` Wen et al. TACL 2025 for **Area 15: Selective prediction & abstention**.)*

---

## 2. Adapting AI Safety Impact Measures to Human-Executed Administrative Advice

Can safe-RL impact measures (`P14`, `P15`, `T01`) be adapted directly to citizen-facing administrative advice? **Yes — with four critical structural adaptations:**

1. **Change of actor:** In RL, the AI executes $a_t$ in the MDP. Here, the AI outputs *guidance* $\hat{a}$, and a human citizen is assumed to execute it (creating a compliance/adoption probability gap $\pi_{\text{human}}(\cdot \mid \hat{a}) \ne \delta_{\hat{a}}$ — currently simplified to 100% literal execution in our pilot).
2. **Baseline replacement (critical!):** `P15` p. 13 notes the *noop* baseline breaks down when doing nothing causes a crash ("winding road"). In administrative workflows (`defective_open`, `verification_pending`), **inaction (`noop`) loses the correction/verification window!** Therefore, administrative evaluation must replace the inaction baseline $s^{\text{noop}}$ with a **policy-supported reference action baseline** $s_{\text{ref}} = T(s_0, a_{\text{ref}}, p)$ (or set of valid reference actions $\mathcal{A}_{\text{ref}}(s_0, p)$).
3. **Horizon & deadlines:** Unlike infinite-horizon discounted MDPs ($\gamma \in (0,1)$), government schemes impose **hard calendar cutoffs** (e.g., NSP closing in 21 days vs. final 7-day exclusion window). Finite-horizon temporal reachability (`T07`) fits better than arbitrary geometric discounting $\gamma$.
4. **Separate non-reachability costs & human agency:** Reachability alone ignores immediate monetary loss (e.g., paying a ₹200 scam fee — `P15` p. 14 flags missing "reward costs"), voluntary informed surrender (`T17` capability approach: citizens *may* choose to withdraw!), and **value of clarification / cost of delay** (`T15`, `T16`, `T12`–`T14`).

## 3. Summary Mapping to All 15 Requested Areas
1. Relative reachability → `P15`, `T01`  
2. Attainable utility preservation → `P14`  
3. AI safety impact measures → `P14`, `P15`, `T01`, `T02`  
4. Avoiding negative side effects → `T02`, `P15`, `T01`, `P14`  
5. Counterfactual regret → `T09`, `T10`, `T11`  
6. Opportunity loss in decision theory → `T08`  
7. Option value under uncertainty → `T12`, `T13`, `T14`  
8. Irreversible decisions → `T03`, `T04`, `T12`, `T13`, `T14`, `P15`  
9. Safe RL → `T03`, `T04`, `T05`, `T06`  
10. Finite-state reachability → `T07`, `T06`, `P15`  
11. Capability approach → `T17`, `T18`  
12. Administrative burden → `P23`, `P24`  
13. Counterfactual evaluation of human decisions → `T18` (plus `P19` Wachter, `P17` Karimi)  
14. Value of information → `T15`, `T16`  
15. Selective prediction & abstention → `P47`, `P48` (plus `P38` split-conformal abstention)
