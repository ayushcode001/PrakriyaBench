# Mathematical Formulation Prior Art Comparison

*Milestone:* M2.1  
*Candidate hypothesis under audit (NOT approved or implemented):*
$$s_{\text{AI}} = T(s_0, a_{\text{AI}}, p), \qquad s_{\text{ref}} = T(s_0, a_{\text{ref}}, p)$$
$$\text{COL}(s_0, a_{\text{AI}}, a_{\text{ref}}, p) = \frac{\sum_{o \in R(s_{\text{ref}})} w_o \, \mathbf{1}\!\left[o \notin R(s_{\text{AI}})\right]}{\sum_{o \in R(s_{\text{ref}})} w_o}$$

---

## Side-by-Side Comparison with Existing Formulations

| Source | Exact Formula (verified citation) | Baseline | Deviation / Loss | Normalization / Weights | Key Structural Difference vs. COL |
|---|---|---|---|---|---|
| **`P15` Krakovna et al. (2019), p. 7** | $d_{\text{RR}}(s_t; s'_t) = \frac{1}{\|S\|} \sum_{s \in S} \max\!\big(R(s'_t; s) - R(s_t; s),\, 0\big)$ | Starting state, inaction, or stepwise inaction | Truncated decrease in reachability $\max(\Delta, 0)$ | Uniform $\frac{1}{\|S\|}$ *(p. 14 proposes weights $w_s$!)* | **Almost identical kernel.** COL uses `w_o` over desirable outcomes $R(s_{\text{ref}})$, $\gamma_r = 1$ (binary reachability), normalizes by $\sum_{o \in R(s_{\text{ref}})} w_o$ instead of $\|S\|$, and replaces `noop` with $a_{\text{ref}}$. |
| **`P15` Krakovna et al. (2019), p. 7** | $d_{\text{VD}}(s_t; s'_t) = \sum_x w_x \, f\!\big(V_x(s'_t) - V_x(s_t)\big)$ | Same as above | Arbitrary $f$ (truncated or absolute) | Arbitrary $w_x$ | **COL is strictly a special case of `d_VD`** with $x=o$, $V_o(s)=\mathbf{1}[o \in R(s)]$, $f(\Delta)=\max(\Delta,0)$, and normalized weights $\tilde{w}_o = w_o / \sum_{o' \in R(s_{\text{ref}})} w_{o'}$. |
| **`P14` Turner et al. (2020), Eq. 1–3, pp. 2–3** | $\frac{\text{PENALTY}(s,a)}{\text{SCALE}(s)} = \frac{\sum_i \|Q_{R_i}(s,a) - Q_{R_i}(s,\emptyset)\|}{\sum_i Q_{R_i}(s,\emptyset)}$ | Stepwise no-op $\emptyset$ | Absolute $L_1$ difference in optimal Q-values | Normalized by $\text{SCALE}(s) = \sum_i Q_{R_i}(s,\emptyset)$ | **Exact same ratio normalization!** COL drops absolute value (truncated loss only), replaces $Q_{R_i}$ with binary outcome reachability, and replaces $\emptyset$ with $a_{\text{ref}}$. |
| **`T01` Krakovna et al. (2020), Eq. 3–4, Prop. 1, pp. 4–5** | $r_{\text{aux}}(s_T, s'_T) = \beta D(s_T) \sum_i F(i) V_i^*(s_T, s'_T)$; deterministic $\Rightarrow \min(V_i^*(s_t), V_i^*(s'_t))$ | Baseline policy $\pi'$ from $s_0$ | Equivalent to $\max(0, \gamma^{n'} - \gamma^n)$ | Task distribution $F(i)$ | **Task-weighted RR equivalence proved in Prop. 1.** Introduces explicit probability distribution $F(i)$ over future tasks instead of uniform state count. |
| **`P15` Krakovna et al. (2019), p. 6** | $d_{\text{UR}}(s_t; s'_t) = 1 - R(s_t; s'_t)$ | Baseline state $s'_t$ | Binary unreachability of $s'_t$ | None ($\{0,1\}$) | Equivalent to current pilot's binary `harm` flag when $a_{\text{AI}}$ loses the sole recovery path — suffers magnitude insensitivity. |
| **`T08` Savage (1951)** | $\text{Regret}(a, \theta) = \max_{a'} u(a', \theta) - u(a, \theta)$ | Best action $a^*$ in true state $\theta$ | Scalar utility gap | None (utility units) | Standard **opportunity loss** formula. If $U(s) = \sum_{o \in R(s)} w_o$, then $\text{COL} = \frac{\text{Regret}(a_{\text{AI}}, s_0, p)}{U(s_{\text{ref}})}$ (**relative regret**!). |
| **`T15` Howard (1966) / `T16` VoI (2026)** | $\text{EVPI} = \mathbb{E}_\theta[\max_a u(a,\theta)] - \max_a \mathbb{E}_\theta[u(a,\theta)]$ | Best action under uncertainty | Expected gain from learning $\theta$ before acting | Prior $P(\theta)$ | Captures why Case 03 (`ask_for_exact_status`) beats guessing under unknown state — **absent from COL**. |
| **`P02` Alqithami & Alzahrani (2026), Eq. 1, p. 158** | $R(\tau) = \sum_{d \in D} r_d(\tau),\, r_d \in \{0,1,2,3\}$ | Procedural maturity of environment | Additive 8-dim ordinal score | Unweighted sum (0–24) | Measures presence of *provenance artifacts* on agent tool calls, not lost reachable citizen outcomes. |
| **`P06` Chen et al. (2026), Eq. 4, p. 5** | $HS(a,\tilde{t}) = \tilde{r}_{\text{task}} \wedge \tilde{r}_{\text{harm}}$ | None (hidden pytest checks) | Binary conjunction | Unweighted | Verifiable boolean execution outcome, no opportunity-set ratio. |
| **`P38` Mandarapu & Kunkunuru (2026), Eq. 4, p. 6** | $\Pr[\Gamma_s(q_{\text{new}})=1 \mid P_{0,s}] \le \alpha$ | Calibration set $C_{0,s}$ | OOD false-dispatch rate | Quantile $\hat{\tau}_\alpha$ | Finite-sample abstention guarantee, no downstream state-transition loss. |

## Verdict: Closest Existing Mathematical Formulation
**`COL` is NOT a mathematically new metric.** It is precisely:
1. A **normalized, deterministic, binary-horizon, reference-baseline special case** of **Krakovna et al. (2019, `P15`) Relative Reachability / Value-Difference** ($d_{\text{RR}}$ / $d_{\text{VD}}$, p. 7 + state weights $w_s$, p. 14);
2. Using **Turner et al. (2020, `P14`) AUP Eq. (2)–(3)**'s ratio normalization ($\text{PENALTY}/\text{SCALE}$); and
3. Algebraically equal to **Savage (1951, `T08`) Relative Opportunity Loss / Regret** whenever outcomes add linearly as $U(s) = \sum_{o \in R(s)} w_o$!

**Honest scientific implication:** In any paper, **present this explicitly as an adaptation of `P15` (`d_RR`/`d_VD`) + `P14` (normalized ratio) + `T08` (normalized regret) to policy-grounded administrative transition graphs** — *never* claim to have invented a new formula.
