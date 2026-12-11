# PLANT-001 — bounded adoption roadmap (proposed; not allocated missions)

**2026-12-11 / discovery only.** Do not allocate any future mission identifier before verifying the live `AGENTS.md` preflight and competing draft pull requests.

| Priority | Next research package | Precise exit criteria | Dependency / no-overlap constraint |
|---|---|---|---|
| 1 | Reference ontology release lock | Fetch PO/TO/PECO/PSO tagged **release** assets, calculate checksums, record source IRI/version/term statuses; evidence and source-specific rights resolved before publication | new source-intake path; avoid changing crop candidate record-locks |
| 2 | CO–TO mapping audit | Inspect mapping `v1-14-26` and selected mappings for cotton, groundnut, wheat, rice, maize, chickpea; for each keep upstream IDs, source version, relation/confidence, accepted/rejected status | PR #54 cotton reconciliation and PR #53 comparability engine remain separate; no silently asserted equivalence |
| 3 | PECO / PSO demonstration | 2–3 synthetic studies showing treatment vs disease/stress vs observed trait distinctions, with stage, organ, dose, time and method evidence | no modification to Bayesian tissue culture (BTO) numerical contracts or phenotyping production data |
| 4 | Crop source freshness service design | Snapshot-and-diff specification with retired/obsolete term handling, attribution ledger, deterministic rebuild and source-release rollback | platform/runtime implementation deferred to AuMatiKaya and separately authorized |
| 5 | Curator & legal gate | Review Creative Commons Attribution 4.0 license obligations, contributor-specific exceptions, adapted identity policy, external gene annotations and imported ontology licenses | cannot mark any source or relation globally approved without human signoff |

## Scientific assertions that MUST remain unapproved

- A Plant Trait Ontology broader class is **not** necessarily equivalent to a crop-specific trait+method+scale variable.
- Identically named traits from two crops are **not** necessarily the same measurable biological endpoint.
- PECO exposure labels are **not** recorded trial events or treatment protocol specification; PSO stress labels are **not** severity measurements.
- Downloadable, accessible and versioned material is **not** automatically licensed for every derivative use.
- Existing draft PR #54 contains cotton-specific reconciliation; do not re-import `CO_358.xlsx` under this workstream.

**Success measure:** a verifiable, license-aware scientific source graph that augments existing candidate packs without turning suggested semantic relations into asserted equivalences.