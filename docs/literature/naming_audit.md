# Naming Collision Audit

*Milestone:* M2  
*Audit date:* 2026-12-23  
*Legal disclaimer:* This audit checks public technical and academic indexing only. **It is NOT trademark clearance or legal advice.** Do not rename the repository during M2.

## 1. Existing Use of `RecourseBench`

| Platform | Query Result | Status |
|---|---|---|
| **arXiv / Academic** | *RecourseBench: A Modular Framework for Reproducible Algorithmic Recourse Evaluation* — Hashir Ahmed, Zahra Khotanlou, Chenghao Tan, Ahmed Abdelaal, Amir-Hossein Karimi (`arXiv:2606.16113`, cs.AI, 2026). | **EXACT COLLISION** |
| **GitHub** | `charmlab/recourse_bench` (plus docs at `charmlab.github.io/recourse_bench/docs/`). | **EXACT COLLISION** |
| **Hugging Face** | No official `RecourseBench` repo found; unrelated `HiDream-ai/ReCo-Bench` (video editing). | Clear (unrelated neighbor) |
| **PyPI** | No official `RecourseBench` package found; unrelated `rec-benchmark` (recommender systems). | Clear (unrelated neighbor) |

**Conclusion:** Continuing to use `RecourseBench` creates unavoidable bibliographic and GitHub confusion with an active 2026 paper by an established algorithmic recourse group. **Renaming is strongly recommended before any public release, preprint, or dataset expansion.**

## 2. Candidate Alternative Names Checked

| Candidate | Public Search Collision Check (2026-12-23) | Assessment / Notes |
|---|---|---|
| **`JanRecourse`** | No indexed academic/GitHub/HF/PyPI collisions found (`Q05`). | Strong Indian civic framing (*Jan* = people/public); clear link to recourse. |
| **`ProceduralHarmBench`** | No indexed collisions found (`Q05`). | Descriptive and venue-portable; minor overlap in *terminology* with `P09` ("procedural harm" in LLM facilitators) and `P02` (`Agent RedressBench` — close word *Bench* suffix). |
| **`CivicRecourse`** | No indexed collisions found (`Q05`). | Clean, concise, globally legible beyond India if benchmark expands internationally. Note: verify against `CivicRedress` (unrelated US advocacy site `civicredress.org`) to ensure no brand confusion. |
| **`OptionPreserveBench`** | No indexed collisions found (`Q05`). | Accurately names the core metric (option preservation); slightly awkward mouthful. |
| **`NivaranBench`** | No indexed collisions found (`Q05`). | *Nivaran* (Hindi: grievance redressal/resolution) — culturally fitting for India; less transparent to international reviewers without glossing. |

## 3. Additional Candidate Names Screened

| Candidate | Collision Check | Notes |
|---|---|---|
| **`AdhikarBench`** | No AI/civic benchmark collision (`Q58`). | *Adhikar* = rights/entitlements. Strong South Asian framing. |
| **`SahayBench`** | No AI/civic benchmark collision (`Q58`). | *Sahay* = assistance/help. |
| **`PrakriyaBench`** | No AI/civic benchmark collision (`Q58`). | *Prakriya* = procedure/process — maps cleanly to *procedural harm*. |
| **`CivicOptionBench`** | No AI/civic benchmark collision (`Q58`). | Explicit, unambiguous, globally readable. |
| **`MargBench`** | **Minor unrelated hit:** older bioinformatics system *MARGBench* (`uni-magdeburg.de`). | Avoid to keep search namespace clean. |
| **`RedressBench`** | **BLOCKED — EXACT COLLISION** with `P02` (`Agent RedressBench`, `alqithami/redressbench`, AIES 2026). | Do **not** use. |
| **`JanSetu`** | **BLOCKED — NEAR COLLISION** with `P38` (`JanSetu-Graph`, `arXiv:2612.29724`). | Do **not** use. |
| **`YojanaBench`** | **BLOCKED — EXISTING USE** (non-archival IJRPR Indian welfare prototype, `S53`). | Avoid. |
| **`NitiBench`** | **BLOCKED — EXISTING USE** (Thai legal/tax RAG benchmark, `S54`). | Avoid. |
| **`CivicRedress`** | Existing US public-interest advocacy org (`civicredress.org`). | Avoid. |
| **`SevaGuard`** | Existing commercial domain (`sevaguard.com`). | Avoid. |

## 4. M2.1 Audit of Preferred Future Name: `PrakriyaBench` (2026-12-24)

| Candidate | Exact Collision? | Approximate / Neighbor Hits Found | Platform Checks | Notes |
|---|---|---|---|---|
| **`PrakriyaBench`** *(preferred)* | **No exact match** | **YES — approximate collision:** `vidyut-prakriya-bench` (VPB), a Sanskrit morphological-derivation (*prakriyā*) LLM benchmark inside [`anish-lakkapragada/sanskrit-rlvr`](https://github.com/anish-lakkapragada/sanskrit-rlvr) (also referenced on `sanskritaiuniverse.org`). | arXiv, GitHub, HF, PyPI, web | Same root word + `bench` in an **Indic LLM benchmark** context — risks confusion in searches/citations. Distinct meaning (grammar derivation vs. administrative procedure). |
| **`CivicRecourse`** | **No exact match** | Minor neighbor: `CivicRedress` (US public-interest advocacy org, `civicredress.org`). | arXiv, GitHub, HF, PyPI, web | Globally transparent; cleanly separates citizen recourse from ML feature recourse (`P01`). |
| **`AdhikarBench`** | **No exact match** | None indexed on academic/code registries. | arXiv, GitHub, HF, PyPI, web | *Adhikar* = rights/entitlements. Strong South Asian identity, clean search namespace. |
| **`JanRecourse`** | **No exact match** | None indexed on academic/code registries (note: avoid `JanSetu` due to `P38` `JanSetu-Graph`). | arXiv, GitHub, HF, PyPI, web | *Jan* = people/public; combines Indian civic framing with international *recourse* terminology. |

## 5. Shortlist Recommendation (Decision Deferred to User — Do NOT Rename Yet)
1. **`CivicRecourse`** *(or **`CivicRecourseBench`**)* — cleanest global namespace, zero Indic-benchmark near-collision.
2. **`AdhikarBench`** or **`JanRecourse`** — cleanest India-grounded namespaces without `prakriya-bench` overlap.
3. **`PrakriyaBench`** — usable (no exact match), *provided* the paper explicitly disambiguates it from `vidyut-prakriya-bench` (Sanskrit morphology).

*(Legal disclaimer: This is a public web/registry check only — **NOT trademark or legal clearance.** Re-verify exact GitHub org/repo, Hugging Face, PyPI, ACL/arXiv, and domain availability immediately prior to renaming.)*
