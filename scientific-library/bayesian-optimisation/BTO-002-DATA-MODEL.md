# BTO-002 — Experimental data model (candidate v0.1.0)

**Status:** Candidate research contract only. The source foundation and BTO-001 are both draft, unmerged, unapproved. **No runtime schema or migration** is authorized.

## Scope and identity

The machine contract (schemas/bundle-v0.1.schema.json) models a single proposed optimization campaign snapshot; the scientific library stores only synthetic examples and definitions. Actual experiments are the authority of AuMatiKaya F1/trials and H1/phenotyping, not Git records. Contract keys prefixed bto- are **provisional local identifiers**, not global ontology identifiers or future database UUIDs. Operational tenant/study identifiers use UUID strings.

## Logical relationship diagram

Tenant (1) -> Study (1..n) -> Campaign (0..n) -> protocol revision and objective revision (one each at a given time).
Campaign (1) -> factor definitions (1..n) -> recipe revisions (1..n). Recipe revision (1) -> preparation batches (0..n). Each batch (1) -> reagent lots (1..n) and vessels (0..n). Biological source/donor (1) -> many explants. Vessel (1) -> explants (0..n). Trial design round (1) -> assignments (1..n); assignment binds ONE independently randomized vessel, treatment revision, replicate and block. Each vessel (1) -> repeated observations (0..n). Each immutable observation event is linked to variable revision (one) and can be superseded by another correction event. Snapshot (1) -> immutable observation-event revisions (1..n) -> prospective model run (0..n, future implementation only).

The experimental unit cannot be inferred from number of explants, shoots, vessels or timepoints. **A vessel is the only enabled independent randomization unit in the synthetic pilot**; preparation-batch and donor allocation are reserved design choices that need separate randomization and validator changes. Multiple explants sharing a vessel are subsamples, not independent replicates. Batch and donor may be independent higher-level clustering factors.

## Entity contracts and cardinalities

| Entity | Primary key and revision | Parents and invariant | Authority if implemented |
| --- | --- | --- | --- |
| Campaign | campaign.id + revision | tenant_id; existing study_id; species/genotype; frozen protocol, culture stage, independent-unit policy | F1 study/campaign extension, not library |
| Objective | objective.id + revision | campaign; variable.id + revision; direction, estimand, day, transformation, exclusions | F1 study analysis-plan metadata; computed inputs J1 |
| Factor | factor.id + revision | named substance/environment; numeric bounds or categorical values; source and unit; incompatibilities | F1 protocol definitions referencing G1 |
| Recipe | recipe.id + revision | basal-medium identifier; factor assignments and regulator nominal concentrations; source | F1 laboratory treatment/recipe |
| Preparation batch | batch.id | exact recipe revision, component lots, preparation time, actual setpoints, sterilization, measured pH | F1 lab execution |
| Biological source | biological_source.id | species, genotype, donor, tissue, passage, collection timestamp | F1 study materials; reuse germplasm identity when real |
| Vessel | unit.id (kind=vessel) | batch, block, donor/source, unique position; baseline eligible explant count | F1 experimental units, link H1 observation unit |
| Explant | unit.id (kind=explant) | exactly one parent vessel, same batch/block/donor lineage | F1 lab lineage; H1 subsample reference |
| Assignment | assignment.id | exactly one round, vessel, recipe revision, replicate ID, block, control flag and manifest digest | F1 randomization authority |
| Observation event | observation.id + revision | observation unit and variable revision; stage, timestamp, status, unit, numerator and denominator as relevant; append-only correction link | H1 measured data and correction audit |
| Vocabulary variable | variable.id + revision | trait + method + scale + population + procedure/time + source-rights evidence | G1 catalogue (candidate in library only) |
| Training snapshot | snapshot.id + revision | tenant and campaign, objective revision, source/variable revision pins, frozen cutoff, selected observation events and content digest | J1 candidate read-only projection; actual authority decisions pending |

**Correction semantics:** Every replacement measurement is a *new* immutable event ID with a strictly greater event revision, an explicit correction_of reference to an existing prior event and an explanatory reason. Never update a past event in place or silently overwrite a historical value. For a future production write model, the existing H1 correction path remains authoritative; this candidate append-only event structure is a mapping target rather than a claim about H1 storage format.

## Units and measurable estimands

- Concentration: numeric values with exact unit labels mg/L, g/L, µM, mM, or mL/L; concentration comparisons require identical declared units. Conversions need compound identity, molar mass, purity and an approved transform; none are silently applied. Nominal recipe setpoints and actual measured/prepared values stay distinct.
- pH is dimensionless (0..14 physical-domain check only), NOT a statement of validated medium feasibility. Temperature uses degrees Celsius and other environment exposure protocols require separate versioned definitions.
- A proportion uses unit 1 and explicit original eligible population, numerator, denominator (denominator > 0); no automatic conversion to percentage or count. If failed cultures are retained, numerator is zero only under a prespecified scientifically accepted failure rule.
- Shoot count uses count per independently assigned vessel; it is not a count of biological replicates and has no frequency denominator unless a specific derived ratio is defined.
- Ordinal morphology scores require an experimentally anchored scoring rubric, blinding and interobserver checks before scientific comparison. The synthetic 0/1/2 category names are **not** established severity standards.
- Time is ISO 8601 timestamp plus integer days-after-inoculation, separately from passage number, treatment exposure duration and culture stage.

## Randomization and repeated observations

A randomization manifest digest identifies the prespecified method and allocation seed; it does **not** demonstrate that a randomized sequence was actually generated or blinded. A uniquely assigned vessel in a round is counted once, even if it has two explants, multiple readings or multiple timepoints. Block labels are explicit; preparation and donor effects must be separately assessed for confounding. Include standard-medium controls within each independently defined batch/block strategy when feasible.

Repeated observations retain same unit lineage, variable revision, timepoint and an immutable measurement event. Contamination, mortality, missing and censored results stay in the observation universe with an explicit non-observed status and reason rather than being silently filtered or represented as zero. A binary alive/dead measurement and an unavailable measurement are not equivalent.

## Snapshot immutability and provenance

schemas/snapshot-v0.1.schema.json pins tenant, campaign, objective, vocabulary revision and selected observation IDs/revisions; freezes a cutoff; carries explicit exclusion-log entries; records a content digest. The **provisional**, single-runtime profile bto-python-json-v0.1 computes SHA-256 of the ordered materialized observation objects using Python json.dumps(...,sort_keys=True,separators=(',', ':'),ensure_ascii=False,allow_nan=False). UTF-8 encoded bytes are hashed. The profile is NOT asserted to be JSON Canonicalization Scheme or cross-language canonical; numeric serialization and independent tamper-evident source storage require future decision. The snapshot is immutable by contract; fixture verification is not proof of operational persistence. Source-event immutability, complete cross-tenant read authorization and source digest preservation must be implemented and tested before any actual training-data export.

## Protocol-only choices that cannot be inferred

Specific crop/genotype, donor independence, measured tissue eligibility, source authentication, culture stages, passage comparability, baseline medium revision, regulator safety/compatibility, actual independent randomization unit, number of biological replicates, control design, censoring rules, measurement precision, instrument calibration, release locks and objective estimand all require scientist/statistician signoff. Fixture dates, pH and regulator levels are illustrative tests, not laboratory instructions.
