# BTO-002 — AuMatiKaya authoritative-field integration mapping

**Read-only inspection:** AuMatiKaya main a3ec9531ea09a7348aab8b133640bc7205211ba3, 2026-12-10. No application code, migrations or production data modified.

Classification: **1 reusable existing**, **2 exists but needs adaptation**, **3 missing future implementation**, **4 research-only metadata**. These classifications are field-level and do not mean an end-to-end capability is implemented.

| Proposed contract field | Source / concrete existing contract | Class | Future owner and action |
| --- | --- | --- | --- |
| tenant_id | aum-contracts Observation.tenant_id; AnalysisRun.tenant_id; gateway AuthenticatedUser | 1 | Reuse authenticated tenant, never trust client-supplied tenant |
| campaign.study_id | aum-contracts Trial.study_id, ObservationUnit.study_id | 1 | F1 reference existing Study identity, verify study permissions |
| campaign.id/revision | No tissue-culture campaign API verified | 3 | F1 campaign extension with immutable plan history |
| campaign.species/genotype_id | Germplasm/Accession links exist; Observation.accession_id | 2 | Reuse verified germplasm ID when applicable; genotype/donor not inferred from name |
| campaign.protocol_ref / culture_stage | ProtocolLibrary.tsx in frontend contains example array; BrAPI Tissue Culture label only | 3 | F1 protocol lineage and explicit stage enumeration |
| objective.id/revision/estimand | analysis.rs method_version is method ID, not biological endpoint | 3 | F1 pre-registered objective; J1 consumes pin, cannot edit |
| factor.id/revision/level bounds | Generic field trial design UI exists, no proven PGR factor authority | 3 | F1 treatment-factor definition with evidence and constraints |
| recipe.id/revision/base_medium_id | No validated medium-formulation store verified | 3 | F1 medium formulation authority, G1 terminology references only |
| recipe.regulators/concentration | No validated lot/purity/unit mapping verified | 3 | F1 formulation registry; explicit dimensional checks |
| batch.id/reagent_lots/actual_levels | No preparation-batch traceability verified | 3 | F1 laboratory execution and lot traceability |
| biological_sources.* | Study/germplasm and accession identifiers partly reusable | 2 | F1 source donor and explant lineage with germplasm link |
| vessel.id + name + study | aum-contracts ObservationUnit id/tenant_id/name/study_id | 2 | F1 allocation references H1 ObservationUnit; confirm vessel semantics rather than treating plots as vessels |
| vessel.block_id/position | aum-contracts PlotGridPosition for field layout | 2 | F1 new lab block/position model; field grid is not a vessel rack |
| explant.parent_vessel_id | No verified hierarchical subsample linkage | 3 | F1 laboratory material lineage |
| assignment.vessel_id/recipe_ref | Field design frontend invokes layouts, backend lab allocation unverified | 3 | F1 assigned treatment, replicate and randomized manifest |
| observation.id, unit_id, variable_id, value, unit | aum-contracts Observation and ObservationStore | 1 | H1 holds observational write authority, not J1/library |
| observation observed_at/stage/day/status/numerator/denominator | Basic Observation value is optional text and unit optional string | 2 | H1 domain-specific typed measurement and missingness metadata; preserve existing wire compatibility |
| observation.correction_of, reason, actor | ObservationCorrection before/after/actor/reason/changed_at_ms and authenticated correction route | 2 | H1 provides historical lineage, map existing correction semantics rather than parallel write |
| variable.trait/method/scale | aum-phenotyping StandardVariable contains Trait, Method, Scale and external_reference | 1 | G1 catalog authority; H1 only uses authorized variable IDs |
| variable revision/pinned method and source licence | StandardVariable external_reference has id/source, not full revision+rights lock | 2 | G1 versioned scientific import only after rights review |
| snapshot.record_refs and content digest | aum-genx AnalysisRun.input_sha256 hashes request serialization, not dataset source | 2 | Future J1 input projection with H1 immutable event reads; no digest equivalence assumed |
| snapshot cutoff/exclusion log | No tissue-culture immutable training projection verified | 3 | J1 compute contract and H1 source curation |
| run ID/status/method versions/input hash | aum-genx AnalysisRun synchronous state and tenant scoped PostgreSQL rows | 1 | Reuse existing run authority pending approved ownership decision |
| suggestion and scientist decision audit | No BTO suggestion/approval write API verified | 3 | F1 experimental decision; no autonomous execution |
| fixture-only bto-* aliases and simulated days | Synthetic local records | 4 | Research namespace only; never import as official IDs |

## Source locations and security assumptions

- Trial and phenotyping public types: https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/hrleem/aum-contracts/src/lib.rs .
- Complete variable assembly: https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-phenotyping/src/standard_variables.rs .
- Observation correction/authentication: https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-phenotyping/src/routes.rs .
- Analysis-run authority and tenant permission logic: https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-genx/src/analysis.rs and migrations/002_create_analysis_runs.sql.
- Existing run permission strings are compute:analysis:run and compute:analysis:read, not an authorization grant for BTO datasets. Existing PostgreSQL run tables enforce tenant row-level security; experimental sample/field boundary security must be tested independently.

The proposed Scientific Analysis Ownership Architecture Decision Record (2026-11-20) remains **PROPOSED**, not accepted: https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/docs/ADR-SCIENTIFIC-ANALYSIS-OWNERSHIP.md . Do not create or transfer a run owner in BTO-002. F1 owns trial allocation and treatment execution, G1 vocabulary publication, H1 measurement/correction, and J1 proposed compute projection. A scientific-library JSON contract is not a deployed application representation or authorization boundary.
