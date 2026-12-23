# Mathematical Formulation Prior Art Comparison (Revised M3)

*Milestone:* M3 — Corrected precision on mathematical equivalence vs. similarity  
*Candidate hypothesis under audit (NOT approved or implemented):*
$$s_{\text{AI}} = T(s_0, a_{\text{AI}}, p), \qquad s_{\text{ref}} = T(s_0, a_{\text{ref}}, p)$$
$$\text{COL}(s_0, a_{\text{AI}}, a_{\text{ref}}, p) = \frac{\sum_{o \in R_H(s_{\text{ref}})} w_o \, \mathbf{1}\!\left[o \notin R_H(s_{\text{AI}})\right]}{\sum_{o \in R_H(s_{\text{ref}})} w_o}$$

---

## 1. Relationship Taxonomy (Strict Definitions)

We classify every comparison into one of five distinct relationships rather than loosely claiming equivalence:
1. **Exact mathematical equivalence** — produces the same value for all inputs without restricting parameters, baselines, or outcome sets.
2. **Special-case equivalence** — matches identically *only* when explicit parameter/domain restrictions hold.
3. **Structural similarity** — shares formula shape (e.g., sum of indicator/value drops) with distinct semantics or inputs.
4. **Shared normalization** — uses an analogous ratio scaling ($\text{loss} / \text{reference scale}$) without sharing the underlying numerator or baseline.
5. **Conceptual inspiration** — motivates the construct (e.g., preserving future options) without matching formulas.

---

## 2. Counterexample: Preliminary `COL` ≠ Additive Utility Regret

Consider a state where:
- Reference reachable outcomes: $R_H(s_{\text{ref}}) = \{A, B\}$
- AI-advised reachable outcomes: $R_H(s_{\text{AI}}) = \{B, C\}$
- Uniform weights: $w_A = w_B = w_C = 1$

Computing both quantities:
- **Preliminary `COL`:** $\frac{w_A}{w_A + w_B} = \frac{1}{2} = \mathbf{0.5}$ *(truncates the newly gained outcome $C$).*
- **Additive utility regret (`T08`):** $U(s_{\text{ref}}) = w_A + w_B = 2$, $U(s_{\text{AI}}) = w_B + w_C = 2 \implies U(s_{\text{ref}}) - U(s_{\text{AI}}) = \mathbf{0}$ *(relative regret $= 0$).*

**Why they differ:** `COL` is an *asymmetric set-loss* measure over outcomes present in $R_H(s_{\text{ref}})$ that are absent in $R_H(s_{\text{AI}})$. It **ignores gains** outside $R_H(s_{\text{ref}})$. Classical additive utility regret offsets lost $A$ with gained $C$. Therefore, `COL` is **not** universally identical to additive regret (nor to absolute-deviation AUP).

---

## 3. Corrected Comparison with Existing Formulations

| Source | Prior Formulation (cited) | Relationship to Preliminary `COL` | Explicit Assumptions Required (for Special-Case Match) | Where They Differ Generally |
|---|---|---|---|---|
| **`P15` Krakovna et al. (2019), pp. 7, 14** | $d_{\text{VD}}(s_t; s'_t) = \sum_x w_x f(V_x(s'_t) - V_x(s_t))$; $d_{\text{RR}}$ sets $V_s = R(\cdot;s)$, $w_s = 1/\|S\|$, $f = \max(\cdot, 0)$ | **Special-case equivalence** *(to `d_VD`)*; **Structural similarity** *(to `d_RR`)* | All 5 required: (1) deterministic transition; (2) baseline $s'_t := s_{\text{ref}}$ (replacing `noop`); (3) undiscounted binary reachability $V_o(s) = \mathbf{1}[o \in R_H(s)]$; (4) truncated $f(\Delta) = \max(\Delta, 0)$; (5) normalized weights $\tilde{w}_o = w_o / \sum_{o' \in R_H(s_{\text{ref}})} w_{o'}$ on $R_H(s_{\text{ref}})$ and $0$ elsewhere, with denominator $> 0$. | `d_RR` uses uniform $1/\|S\|$ over all states, inaction/stepwise-inaction baseline, and optionally $\gamma_r < 1$. `P15` p. 14 *suggests* state weights $w_s$ conceptually. |
| **`P14` Turner et al. (2020), Eq. 1–3, pp. 2–3** | $\text{PENALTY}(s,a)/\text{SCALE}(s) = \frac{\sum_i \|Q_{R_i}(s,a) - Q_{R_i}(s,\emptyset)\|}{\sum_i Q_{R_i}(s,\emptyset)}$ | **Shared normalization & structural similarity** *(NOT equivalent)* | Not directly reducible without altering absolute deviation $|\cdot| \to \max(\cdot, 0)$, changing $\emptyset \to a_{\text{ref}}$, replacing auxiliary $Q_{R_i}$ with binary reachability, and restricting sum to $R_H(s_{\text{ref}})$. | `P14` penalizes *increases* in value (for corrigibility/shutdown), uses discounted optimal $Q$-values over arbitrary auxiliary rewards $\mathcal{R}$, and normalizes by `noop` baseline utility. |
| **`T01` Krakovna et al. (2020), Eq. 3–4, Prop. 1, pp. 4–5** | $r_{\text{aux}}(s_T, s'_T) = \beta D(s_T)\sum_i F(i) V_i^*(s_T, s'_T)$; deterministic $\Rightarrow \min(V_i^*(s_t), V_i^*(s'_t))$ | **Conceptual inspiration & incentive similarity** *(NOT numeric equivalence)* | `T01` Prop. 1 establishes *same optimization incentives* as $\max(0, \gamma^{n'} - \gamma^n)$ in deterministic MDPs under fixed distribution $F(i)$ and baseline policy $\pi'$. | Does not output a normalized $[0,1]$ ratio over $R_H(s_{\text{ref}})$; operates as an RL auxiliary reward with discounted steps $n, n'$. |
| **`T08` Savage (1951)** | $\text{Regret}(a, \theta) = \max_{a'} u(a', \theta) - u(a, \theta)$ | **Special-case equivalence** *(relative regret ONLY under strict conditions)* | All 4 required: (1) additive utility $U(s) = \sum_{o \in R_H(s)} w_o$; (2) **subset condition** $R_H(s_{\text{AI}}) \subseteq R_H(s_{\text{ref}})$ (or $w_o=0$ for $o \notin R_H(s_{\text{ref}})$); (3) $a_{\text{ref}} \in \arg\max_{a'} U(T(s_0,a',p))$; (4) divide by $U(s_{\text{ref}}) > 0$. | Fails immediately on the $\{A,B\}$ vs. $\{B,C\}$ counterexample above (`COL = 0.5` vs. regret `= 0`). Also Savage regret is unnormalized in utility units. |
| **`P02` Alqithami & Alzahrani (2026), Eq. 1, p. 158** | $R(\tau) = \sum_{d \in D} r_d(\tau),\, r_d \in \{0,1,2,3\}$ | **Conceptual inspiration** *(distinct construct)* | None (measures provenance-trace completeness, not lost reachable outcomes). | Evaluates autonomous tool-calling agents; **explicitly excludes recommendation-drafting systems (p. 156, *Terminology*)**. |
| **`P15` `d_UR` (p. 6)** | $d_{\text{UR}}(s_t; s'_t) = 1 - R(s_t; s'_t)$ | **Structural similarity** *(to binary `harm` flag)* | Only binary when a single irrecoverable target $s'_t$ is checked with $\gamma_r = 1$. | Suffers magnitude insensitivity (`P15` Box environment, pp. 6–7). |

## 4. Corrected Scientific Conclusion
`COL` is **not** universally identical to Relative Reachability, AUP, Future Tasks, or additive regret. Rather, it **adapts existing reachability, normalization, and decision-theoretic concepts** (`P15`, `P14`, `T01`, `T08`) and matches `P15`'s `d_VD` or normalized `T08` regret **only under the explicit assumptions stated above**. We must claim **adaptation and empirical operationalization**, never invention of reachability theory.
