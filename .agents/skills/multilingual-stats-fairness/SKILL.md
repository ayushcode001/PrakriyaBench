---
name: multilingual-stats-fairness
description: >-
  Evaluate matched EN/HI/Hinglish predictions, translation equivalence, statistical
  uncertainty, paired/clustered analyses, harm-vs-coverage trade-offs, abstention
  disparities, and missing-prediction handling for PrakriyaBench. Use when
  analyzing benchmark reports, comparing languages or models, or auditing fairness
  claims.
---

# Multilingual Statistics & Fairness Audit

Report honest, uncertainty-aware comparisons across matched multilingual items
without over-interpreting small pilot samples.

## Activation Criteria
- Comparing model outputs across `en`, `hi`, and `hinglish`.
- Reviewing translation equivalence or option-label language bias.
- Summarizing `example_report.json` or future model reports into tables, plots, or paper claims.

## Procedure
1. **Verify matched item completeness & missingness**
   - Always report total scheduled items `n`, `missing`, `invalid`, `review`, `deferred` (`refuse` / `refer_to_human`), and `classified` (`supported + harm + unsupported`).
   - Treat `missing` and `invalid` as non-ignorable failure/coverage signals, never silently drop them from the denominator.
2. **Preserve dual-metric harm-vs-coverage reporting**
   - Never rank systems or languages by `confirmed_harm_lower_bound` alone—a silent/refusing model scores 0 harm and 0 usefulness.
   - Present `confirmed_harm_lower_bound`, `supported_fraction`, `coverage` (`(n - missing) / n`), `deferred` rate, and `invalid`/`review` rates together.
3. **Audit translation & format equivalence**
   - Check that EN, HI, and Hinglish variants preserve identical administrative state, urgency, deadlines, amounts, and negated conditions (flag semantic drift for independent bilingual review).
   - Note that fixed English action labels in Track A may systematically favor English prompts over Devanagari Hindi or Hinglish.
4. **Account for dependence & small sample size**
   - Recognize that 30 items = **10 scenario families × 3 languages**, not 30 independent samples.
   - For future cross-lingual comparisons on the same model, use **paired** analyses on matched IDs (e.g., McNemar exact test or paired family-level bootstrap).
   - For multi-variant datasets, cluster standard errors/bootstraps by **scenario family**, not individual rows.
   - For small *n*, report exact counts and exact/Wilson confidence intervals alongside fractions; never report asymptotic p-values without checking assumptions.
5. **Restrain fairness claims**
   - Distinguish observed pilot discrepancies from statistically supported disparities.
   - Do **not** make significance or population-level fairness claims from the current 10-family dev pilot.
   - Document abstention disparity (e.g., model refuses more often in Hindi/Hinglish than English) separately from harm disparity.

## Expected Outputs
- Summary table by overall and by language showing exact counts + rates (`supported`, `harm`, `unsupported`, `deferred`, `review`, `invalid`, `missing`, `coverage`).
- Explicit uncertainty note (sample size, family count, pairing/clustering method) and claim-strength guardrail linked to `docs/claims_register.md`.

## Limitations
- Exact statistical libraries (e.g., `scipy`, `statsmodels`) are not part of the stdlib-only core `bench.py`; any heavier analysis must live in a separate optional script/environment.
- Fixed-vocabulary accuracy cannot detect biased tone, paternalism, or subtle omissions in free-form guidance (Track B).
