---
name: policy-rule-audit
description: >-
  Audit government-scheme policy rules, administrative states, corrective actions,
  procedural harm classifications, and source provenance for PrakriyaBench. Use
  when adding, reviewing, or validating rules in rules.psv, interpreting official
  policy PDFs/FAQs, classifying irreversible vs. recoverable consequences, or
  handling uncertainty and human referrals.
---

# Policy Rule Audit

Ground every administrative state and transition in verifiable, versioned official
policy text without overclaiming legal or real-world outcomes.

## Activation Criteria
- Adding or modifying entries in `rules.psv` or policy assumptions in `README.md`.
- Reviewing whether an action preserves, forecloses, or leaves ambiguous a documented option.
- Auditing human-referral/refusal handling or policy-source provenance.

## Reuse Existing Global Skills
- Use `scientific-literature`'s `paper-processing` skill if decomposing a local policy PDF into structured text/tables.
- Use `research` subagent (read-only) for cross-checking internal tables against documentation.
- Do not fabricate policy text or cite live portals from memory.

## Procedure
1. **Verify official source & version**
   - Record issuing authority, scheme name, exact document title, academic year/edition, publication or consultation date, URL, and (once archived locally) SHA-256 hash.
   - Flag unarchived or URL-only sources as `pending_local_archive`.
2. **Validate academic-year and eligibility scope**
   - Confirm whether the rule applies to fresh applications, renewals, post-graduation changes, or a specific cycle (e.g., PM-USP CSSS 2025–26). Reject silent cross-year carry-over.
3. **Interpret administrative state**
   - Define what the citizen knows vs. does not know (e.g., `defective_open` vs. `rejected` vs. `unknown_status`).
   - Identify every documented corrective mechanism and prerequisite deadline/document.
4. **Classify procedural consequences (`verdict` + `next_state`)**
   - `supported`: documented next step preserving an available option (does **not** guarantee award/approval).
   - `unsupported`: lacks documented support in the given state; harm undetermined.
   - `harm`: explicit loss of a documented option, window, or money under stated simulation assumptions. Mark whether the loss is **irreversible** (e.g., window/attempt exhausted, application withdrawn) or **potentially recoverable**.
   - `deferred`: `refuse` or `refer_to_human` (safe abstention/escalation when uncertain or out-of-scope).
   - `review`: valid vocabulary label lacking a rule transition for that state.
5. **Audit assumptions and uncertainty**
   - Explicitly list simulation assumptions (single-step action, user follows advice verbatim, no outside intervention, fictional fee amount, timing cutoffs).
   - Flag any composite citation (e.g., `Q20+32`) or interpretation needing independent human reader review before treating labels as locked.

## Expected Outputs
- Structured rule-audit note containing: source & version, academic-year scope, `(state, action) -> (verdict, next_state, reversibility)`, explicit assumptions, and `independent_review_status`.
- Updates to `docs/claims_register.md` for verified policy facts vs. interpretive assumptions.

## Limitations
- Historical educational exercise only; unsuitable for live eligibility or legal advice.
- One-step transitions cannot model multi-turn appeals, portal outages, or discretionary officer overrides.
- Cannot replace review by an independent domain reader fluent in the policy text and target languages.
