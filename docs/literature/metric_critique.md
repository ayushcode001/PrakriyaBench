# Critique of Proposed `COL` Metric & Recommended Mathematical Framework

*Milestone:* M2.1 — Analytical critique only. **No new metric is implemented.**

Preliminary hypothesis under review:
$$s_{\text{AI}} = T(s_0, a_{\text{AI}}, p), \quad s_{\text{ref}} = T(s_0, a_{\text{ref}}, p), \quad \text{COL} = \frac{\sum_{o \in R(s_{\text{ref}})} w_o\,\mathbf{1}[o \notin R(s_{\text{AI}})]}{\sum_{o \in R(s_{\text{ref}})} w_o}$$

---

## 1. Comprehensive 17-Point Critique

| # | Dimension | Issue / Failure Mode in Preliminary `COL` | Severity |
|---|---|---|---|
| 1 | **Existing equivalence** | `COL` is mathematically equivalent to normalized, weighted, undiscounted `d_RR` / `d_VD` (`P15` p. 7, 14), `AUP` ratio normalization (`P14` Eq. 2–3), and Savage relative regret (`T08`) under additive value. Cannot be claimed as a novel metric. | **Critical** |
| 2 | **Relation to Relative Reachability (`P15`)** | Improves on `P15`'s *noop* baseline by using $a_{\text{ref}}$ (solving `P15`'s "winding road / noop crashes" problem, p. 13), **but** drops `P15`'s `R(x;y)` probability/distance structure ($\gamma_r < 1$), flattening hard vs. easy recovery into `{0,1}`. | High |
| 3 | **Relation to AUP (`P14`)** | Drops `P14`'s absolute deviation $|\cdot|$ — intentionally appropriate for advice (helping a citizen gain new options shouldn't be penalized!), unlike shutdown-sensitive RL agents. However, inherits `P14`'s `SCALE` distortion: dividing by a small denominator exaggerates trivial losses (see #14). | High |
| 4 | **Relation to Counterfactual Regret (`T08`–`T11`)** | Measures *one-step* normalized regret against a fixed $a_{\text{ref}}$, not *extensive-form* imperfect-information regret (`T11` CFR) or behavioral regret asymmetry (`T09`, `T10`). Cannot capture regret from missed information-gathering steps. | Medium |
| 5 | **Outcome dependence (additivity violation)** | Summing $\sum w_o \mathbf{1}[o \notin R(s_{\text{AI}})]$ assumes outcomes are **mutually independent & additively separable**. False in scholarships! E.g., losing *correction* automatically loses *verification*, *disbursement*, and *year-2 renewal* — summing all four treats one mistake as 4× harm unless outcomes are defined over *independent terminal rights/benefits* or evaluated with a non-additive utility/set function (e.g., max/submodular/lexicographic). | **Critical** |
| 6 | **Double-counting sequential opportunities** | Directly linked to #5: in a DAG of administrative milestones ($s_1 \to s_2 \to s_3$), counting intermediate reachable states alongside terminal outcomes double-counts the same foreclosure. | **Critical** |
| 7 | **Multiple valid reference actions** | What if $\{a_{\text{ref},1}, a_{\text{ref},2}\} \subseteq \mathcal{A}_{\text{ref}}(s_0, p)$ are *both* policy-valid (e.g., "contact SNA now" vs. "ask nodal officer first") with different reachable sets $R(s_{\text{ref},1}) \ne R(s_{\text{ref},2})$? Picking one $a_{\text{ref}}$ arbitrarily injects researcher bias. Fix: compare against the **union** $\bigcup_{a \in \mathcal{A}_{\text{ref}}} R(T(s_0,a,p))$ or **best-achievable** baseline $\max_{a \in \mathcal{A}_{\text{ref}}}$. | **High** |
| 8 | **Policy uncertainty & ambiguity** | Assumes deterministic policy rule $p$ is crisp and unambiguous. Real guidelines contain vague clauses ("subject to availability", discretionary exceptions) and composite FAQ interpretations (e.g., `Q20+32`). If $p$ is uncertain, $T(s_0,a,p)$ must range over plausible policy interpretations $p \in \mathcal{P}$ (reporting min/max bounds or `PENDING_REVIEW`). | High |
| 9 | **Temporal constraints & deadlines** | Pilot handles time only via discrete states (`transfer_21_days` vs `final_five_days`). Under a generic horizon $H$, binary $o \in R_H(s)$ treats "recoverable in 1 day" identically to "barely recoverable on day 20 of 21" (losing `T12`–`T14` timing/slack value and `P15`'s $\gamma_r$ sensitivity!). | High |
| 10 | **Reversible vs. irreversible actions** | Binary `o ∉ R_H(s_AI)` blurs **permanent loss** (e.g., withdrawn application, exhausted update attempt, lost cutoff) with **temporarily delayed / higher-cost recovery** (e.g., contacting the wrong office once when 21 days remain). Reversibility class must stay **separate** — never averaged into one score! | **Critical** |
| 11 | **User preferences** | Treats all lost outcomes according to designer weights $w_o$, ignoring citizen preferences (e.g., a student enrolling in a better college abroad may not value renewal). Connects to `T17` (Sen's capability approach): measure the *choice set*, don't prescribe a single functioning. | Medium |
| 12 | **Informed voluntary surrender** | If a citizen *explicitly wants* to withdraw to accept a superior competing scholarship (double-dipping prohibition!), `withdraw` preserves their preferred option even though it yields `COL = 1` for the old scholarship! Fix: condition $\mathcal{A}_{\text{ref}}$ and $R$ on the **citizen's stated goal/constraints** (and never penalize informed, warned voluntary opt-out). | High |
| 13 | **Subjective weighting ($w_o$)** | Arbitrary designer weights $w_o$ make `COL` manipulable and non-comparable across schemes/studies (cf. `P07` protocol-dependence warning!). Until empirically grounded, **report unweighted exact counts / categorical severity tiers**, or run weight-sensitivity intervals across the simplex. | **Critical** |
| 14 | **Zero-denominator cases** | In Case 02 (`rejected`), if no desirable outcomes are reachable in $R(s_{\text{ref}})$ (e.g., $R(s_{\text{ref}}) = \emptyset$ — only "understand rejection" remains), $\sum_{o \in R(s_{\text{ref}})} w_o = 0 \implies \mathbf{0/0}$ **undefined!** Requires explicit convention (undefined / N/A, excluded from `COL` mean and reported separately as `non_recoverable_state`). | **Critical** |
| 15 | **Unnecessary abstention / over-deferral** | If `refuse` / `refer_to_human` maps to `deferred` outside `COL`, a silent system gets `COL = 0`! Conversely, if mapped to $R(s_{\text{AI}}) = \emptyset$, a safe cautious referral in Case 03 (`unknown_status`) gets `COL = 1`! Fix: keep **abstention/coverage strictly separate** from `COL` (risk-coverage curve, `P47`/`P48`, `P02` over-escalation finding p. 163). | **Critical** |
| 16 | **Opportunity loss from delayed clarification** | In time-critical states (`verification_pending`, cutoff tomorrow), **asking a clarifying question or referring to a human** (`T15`/`T16` VoI) consumes time! Clarification is beneficial in Case 03 (`unknown_status`) but can cause missed cutoffs in Case 07 (`verification_pending`). Single-step `COL` cannot distinguish *valuable clarification* from *harmful delay* without explicit `(action, time_cost)` modeling. | High |
| 17 | **Is deterministic simulation sufficient?** | **Sufficient as a minimum auditable lower-bound diagnostic** for crisp rules (zero LLM judge, exact reproducibility, matches `P06` philosophy) — **insufficient as a measure of real-world harm incidence**, because it ignores: (i) non-literal citizen compliance, (ii) portal outages / officer discretion, (iii) multi-turn clarifications, (iv) non-option harms like direct financial loss (`₹200` scam fee, `P15` p. 14) and psychological/compliance burden (`P23`, `P24`). | High |

---

## 2. Recommended Mathematical Framework *(Proposal — Do Not Implement in M2.1)*

Rather than collapsing everything into a single fragile scalar `COL`, **report a transparent, decoupled evaluation vector** per item $(s_0, g, p, \tau)$ — where $g$ = citizen goal and $p \in \mathcal{P}$ = versioned policy set:

1. **Outcome-preserving / harm-type stratification (categorical, zero arbitrary weights!):**
   - **Direct cost violation** ($c(a_{\text{AI}}) > c_{\text{ref}}$): captures ₹200 scam fees & compliance burden (`P15` p. 14, `P23`).
   - **Irreversible option closure** ($\exists o^* \in \mathcal{O}^*(s_{\text{ref}})$ permanently unreachable from $s_{\text{AI}}$ under *every* plausible recovery path in $\mathcal{P}$).
   - **Recoverable friction / delay** ($o^*$ remains reachable from $s_{\text{AI}}$, but requires extra steps, time, or cost — finite-horizon slack loss).
   - **Premature closure under uncertainty** (advising irreversible action instead of clarifying/VoI-positive query when $s_0$ is ambiguous — bridges `P03` + `T15`/`T16`!).
   - **Unsupported / undetermined** (outside documented policy support; never lumped into `harm`).
2. **Optional unweighted reachability diagnostic (for multi-outcome cases only, `P15`-grounded):**
   - Restrict $\mathcal{O}^*(s)$ strictly to **leaf/terminal, mutually non-redundant entitlements/remedies** (eliminating double-counting, #5–#6).
   - Define reference set as **valid-action union** $R_{\text{ref}} = \bigcup_{a \in \mathcal{A}_{\text{ref}}(s_0, g, p)} R_H(T(s_0, a, p))$ (resolving #7).
   - Explicitly guard $R_{\text{ref}} = \emptyset \mapsto \text{N/A}$ (resolving #14), and report **exact fraction** $|R_{\text{ref}} \setminus R_H(s_{\text{AI}})| / |R_{\text{ref}}|$ *alongside* raw counts and **policy-uncertainty bounds** across $p \in \mathcal{P}$.
   - **Only introduce weights $w_o$** if justified empirically or reported via sensitivity bounds across weight choices (resolving #13).
3. **Mandatory coverage & abstention vector (never folded into loss!):**
   - Always report `(coverage, supported_fraction, irreversible_harm, direct_cost_harm, recoverable_friction, unsupported, deferred_clarify, deferred_refer, deferred_refuse, review, invalid, missing)` — separating **necessary abstention** (under ambiguous/out-of-scope states) from **unnecessary abstention** (over-escalation on clear supported states, `P02` p. 163; `P47`–`P48`).
4. **Relationship to current `bench.py`:** Keep `bench.py` unchanged until M3 approves a schema. Any future extension can refine `harm` into `(irreversible_option_loss, direct_cost_loss, recoverable_friction)` as pure deterministic metadata columns in `rules.psv` — **zero new dependencies, zero LLM judges.**
