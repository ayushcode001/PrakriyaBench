# Decision Log — RecourseBench

Significant engineering and research decisions recorded with rationale, alternatives considered, assumptions, and limitations.

---

### D-001 — Keep Core Benchmark Python Standard-Library-Only
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Keep `bench.py` and `test_bench.py` pure Python 3.10+ standard library with no new dependencies.
- **Rationale:** Maximizes auditability, offline reproducibility, and zero-cost execution on minimal environments.
- **Alternatives considered:** Adding `pandas`/`pydantic`/`scipy` to core (deferred; any future stats script should live separately).
- **Assumptions/Limits:** Current pilot scale (30 items) needs no vectorized analytics. Heavier statistical tests (e.g., clustered bootstraps, exact tests) may later use an isolated optional `uv` environment.

### D-002 — Preserve Dual-Metric Harm Denominator (`n` Includes Missing & Deferred)
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Keep existing `bench.py` scoring unchanged: `confirmed_harm_lower_bound = counts["harm"] / n` and `supported_fraction = counts["supported"] / n` where `n` is all scheduled items.
- **Rationale:** Prevents silent or refusing models from looking safe by omitting denominators; changing scoring methodology is explicitly out of scope for M1.1.
- **Alternatives considered:** Restricting denominator to `classified` items only (rejected as primary metric because it hides coverage failures and selective abstention).
- **Assumptions/Limits:** Must always be reported alongside coverage, `deferred`, `review`, `invalid`, and `missing`.

### D-003 — Lean 3-Skill Workspace Architecture; Keep GSD Inactive
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Create exactly 3 workspace skills (`policy-rule-audit`, `benchmark-eval-design`, `multilingual-stats-fairness`) plus a concise `AGENTS.md`. Reuse global `scientific-literature`, `superpowers`, and `ponytail`. Leave all 67 GSD skills unwired.
- **Rationale:** Covers all 8 domain areas (AI safety/governance, recourse, counterfactuals, benchmark design, stats, fairness, reproducibility, lit review) without duplicating global workflows or bloating context. `scientific-literature` supersedes a custom literature-review skill.
- **Alternatives considered:** Creating 8 separate workspace skills (rejected: unnecessary overlap and token overhead); migrating GSD (rejected: 67 skills duplicate Superpowers and sit outside `~/.gemini/config/`).
- **Assumptions/Limits:** `scientific-literature` also injects ~10 biomedical/epigraphy skill descriptions; `AGENTS.md` routes only to the 5 relevant skills so unused skill bodies stay unloaded.

### D-004 — Defer Renaming Despite Provisional Name Collision
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Retain the `RecourseBench` directory and provisional name during M1.1.
- **Rationale:** M1.1 is repository initialization without scope expansion; renaming should follow formal literature verification of *Ahmed et al. (arXiv:2606.16113)* and related benchmarks.
- **Alternatives considered:** Immediate speculative rename (rejected: premature without full novelty/name scan).
- **Assumptions/Limits:** `AGENTS.md`, `PROJECT_STATE.md`, and `docs/claims_register.md` explicitly flag the name as provisional.

### D-005 — Separate Track A and Track B Evaluation Tracks
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Classify the existing closed-action prototype as **Track A — Constrained action selection** and document **Track B — Free-form administrative guidance** as planned, unimplemented.
- **Rationale:** Constrained action selection isolates transition-choice accuracy cleanly but cannot capture conversational risks, tone, or partial omissions. Separating tracks prevents conflating metrics.
- **Alternatives considered:** Implementing Track B during M1.1 (rejected: premature before policy review and no-LLM-judge rubric design).
- **Assumptions/Limits:** Track B will require deterministic or human-validated rubrics consistent with the no-LLM-judge invariant.

### D-006 — Reject Duplicate Scenario IDs During Item Construction
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Add `build_items(cases)` in `bench.py` raising `ValueError` on duplicate scenario `id`s or colliding item keys, leaving existing `score()` duplicate-prediction validation untouched.
- **Rationale:** Previously `ITEMS = {f'{c["id"]}-{lang}': ...}` silently overwrote earlier scenarios if `scenarios.psv` contained duplicate IDs.
- **Alternatives considered:** Checking uniqueness only inside `test_inputs` (rejected: runtime callers importing `bench` would still silently lose scenarios).
- **Assumptions/Limits:** Verified via TDD regression test `test_duplicate_scenario_id` using an isolated temporary copy of `scenarios.psv`.

### D-007 — Local Git Initialization Only
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Initialize a local Git repository in the project root with a tailored `.gitignore`. Do not modify global Git config, create a remote, or push.
- **Rationale:** Enables reproducible provenance tracking for code, scenarios, rules, and docs while keeping control local.
- **Alternatives considered:** Leaving repo unversioned (rejected: loses change history on label/rule edits).
- **Assumptions/Limits:** User will choose hosting/remote/licensing details separately.

### D-008 — Document CodeRabbit as Unavailable
- **Date:** 2026-12-23 (M1.1)
- **Decision:** Record CodeRabbit as **not installed** in this environment; rely on `ponytail-review` and `superpowers:requesting-code-review` for local code review.
- **Rationale:** Verified absent from PATH, `~/.gemini/config/plugins/`, `~/.gemini/antigravity/skills/`, and `~/.gemini/antigravity/mcp/`. Never claim an uninstalled tool is active.
- **Alternatives considered:** Installing CodeRabbit (rejected: out of scope for M1.1 and violates "no installing plugins").
- **Assumptions/Limits:** Re-evaluate only if the user installs it later.

### D-009 — Adopt `PrakriyaBench` as Current Project Name
- **Date:** 2026-12-24 (M3)
- **Decision:** Adopt **`PrakriyaBench`** (*PrakriyaBench: Evaluating Procedural Harm and Opportunity Preservation in Multilingual AI-Assisted Public Services*) as the current project name across current-facing docs (`README.md`, `AGENTS.md`, `PROJECT_STATE.md`, workspace skills, M3 specs). Retain historical references to `RecourseBench` (Ahmed et al., `arXiv:2606.16113`) and tag `v0.1.0`; do not rename the parent workspace directory while open in the IDE.
- **Rationale:** Resolves the exact naming collision confirmed in M2/M2.1 (`P01`, `github.com/charmlab/recourse_bench`) while keeping an Indic/procedure-grounded name (*prakriya* = procedure).
- **Alternatives considered:** `CivicRecourse`, `AdhikarBench`, `JanRecourse` (documented in `docs/literature/naming_audit.md`).
- **Assumptions/Limits:** Approximate namespace neighbor `vidyut-prakriya-bench` (Sanskrit morphology RLVR benchmark) must be disambiguated explicitly in any paper. Not legal/trademark clearance.

### D-010 — Adopt Three-Layer Evaluation Specification; Correct Prior-Art Math Claims
- **Date:** 2026-12-24 (M3)
- **Decision:** Specify a decoupled three-layer evaluation schema (`docs/research/evaluation_specification.md`) separating Layer A (`response_type`, `policy_support`, `response_appropriateness`), Layer B (4 independent multi-label consequence dimensions: `irreversible_option_loss`, `direct_cost_loss`, `recoverable_friction`, `premature_closure_under_uncertainty`), and Layer C (explicit coverage/abstention/uncertainty denominators). Keep optional unweighted terminal-outcome reachability loss exploratory only (9 open problems documented, incl. mutually-exclusive Scholarship A/B counterexample).
- **Rationale:** Preliminary `COL` is **not** universally identical to `P15` RR, `P14` AUP, `T01` Future Tasks, or `T08` additive regret (`{A,B}` vs. `{B,C}` counterexample: `COL=0.5`, additive regret `=0`). Separating independent dimensions avoids arbitrary weights, $0/0$ failures, and abstention conflation.
- **Alternatives considered:** Implementing single-scalar `COL` immediately (rejected: mathematically flawed and premature).
- **Assumptions/Limits:** Specification only; `bench.py` remains untouched at `v0.1.0` until M4.

### D-011 — Preserve Separate Local Checkpoints Without Rewriting History
- **Date:** 2026-12-24 (M3)
- **Decision:** Commit M2/M2.1 literature review separately (`b00c6ba`) before creating the M3 identity/spec commit, keeping `a1dce05` (`v0.1.0`) and all executable fixtures frozen. No remote, no push, no new version tag yet.
- **Rationale:** Clean milestone-level provenance separating literature audit from research identity and specification.
- **Assumptions/Limits:** Parent folder rename deferred until workspace is closed outside IDE.

### D-012 — Implement `prakriyabench` Package Alongside Frozen `bench.py`
- **Date:** 2026-12-24 (M4)
- **Decision:** Build the three-layer evaluator as a separate stdlib-only Python package (`prakriyabench/`) with a separate sidecar (`data/pilot_m4_annotations.json`), leaving `bench.py`, `test_bench.py`, `rules.psv`, `scenarios.psv`, `prompts.jsonl`, `example.jsonl`, and `example_report.json` untouched.
- **Rationale:** Guarantees 100% backward compatibility with `v0.1.0` while avoiding speculative abstractions or external dependencies.
- **Assumptions/Limits:** Track B free-form evaluation and exploratory reachability loss remain unimplemented.

### D-013 — Enforce `PENDING_HUMAN_REVIEW` Official-Mode Gate & Exploratory Identification Bounds
- **Date:** 2026-12-24 (M4)
- **Decision:** Reject unverified (`!= VERIFIED`) annotations in `mode="official"` (allowing them only under explicit `mode="dev"`). Keep conservative `indeterminate`/`unknown` defaults for unmapped actions. Compute per-dimension identification bounds (`P/(P+A+U)`, `(P+U)/(P+A+U)`, `P/(P+A)`) separately from scheduled-population metrics using JSON `null` on zero denominators (`allow_nan=False`).
- **Rationale:** Prevents accidentally presenting AI-drafted annotations as verified ground truth or hiding unknown/missing observations as harmless.
- **Assumptions/Limits:** Identification bounds reflect uncertainty over unknown observations, not statistical confidence intervals.
