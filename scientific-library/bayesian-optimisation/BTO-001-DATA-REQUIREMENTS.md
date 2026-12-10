# BTO-001 — Experimental data requirements and proposed logical contract

**Status:** A candidate scientific data specification for review. No database migration or production schema is authorized.

## Unit of observation and biological independence

The scientist must first define the true randomized experimental unit. A *culture vessel* sharing a prepared medium is the default candidate, but not always the correct unit; independent donors or culture batches can be higher-level clusters. The explant is a nested biological subsample when multiple explants share one vessel and treatment. Measurement timepoints are repeated observations, not independent biological replicates.

Minimum identity graph:

- Organization/tenant → authorized research program → trial/study → optimisation campaign → iteration/experimental round.
- Genotype/accession/source donor, explant tissue type, physiological status, collection lot, sterilisation protocol, passage/subculture count and explant source lineage.
- Treatment recipe revision → independently prepared medium batch (with actual versus nominal quantities) → vessel and vessel position/rack/incubator block → explants.
- Observation variable+method+scale revision → each measured response, timepoint, value/status, assay operator, instrument, observation revision and correction provenance.
- Frozen snapshot and content digest → computational run → candidate proposals → signed scientific decision → next round treatment orders.

Store parent IDs and cardinalities. Never derive independent replicate count from the number of measurements or explants. A vessel-level count, an explant-level probability and an individual shoot-length measurement are distinct estimands.

## Mandatory fields

| Logical entity | Minimum fields / conditions |
| --- | --- |
| Campaign | tenant, campaign ID, study, protocol/version, species/genotype strata, culture stage, start, owner, outcome specification version, total budget, scientific review status |
| Factor definition | canonical factor ID, chemical or condition name, type continuous/integer/categorical/conditional, unit, allowed values/range, display precision, control/reference, compatibility and source justification |
| Recipe/treatment | stable treatment ID, ordered component quantities with units and rounding, medium baseline version, nominal setpoints, feasibility constraints, effective revision; no implicit concentration unit conversions |
| Preparation batch | batch ID, maker, preparation timestamp, reagent lots, actual quantities, sterilisation and pH measurements, deviations, quality flags |
| Biological assignment | donor and genotype, explant batch, vessel ID, number eligible at baseline, position/block, independent unit level, treatment, randomization manifest hash, assigned versus actual treatment |
| Observation | observation unit, variable/method/scale revision, count/numerator/denominator if relevant, time since inoculation, value/unit, missingness/censoring/contamination reason, uncertainty/reader, correction link |
| Objective | fixed outcome/transform/direction, aggregation level, timepoint, missingness policy, contamination strategy, constraints, uncertainty/calibration metrics and predeclared analysis plan |
| Snapshot | authorized tenant/study/campaign scopes, ordered rows/column schema version, source record/revision IDs, filters and exclusion logs, cutoff time, hash algorithm/canonicalization, dataset digest |
| Model run | snapshot digest, algorithm/acquisition/library versions, seed(s), search-space revision, model settings, fit diagnostics, runtime/worker image digest, status/events, input/output hash and error classification |
| Proposal/decision | proposal ID, ranked feasible treatments, predicted mean/uncertainty and feasibility, expected costs, pending points, scientist decision, reviewer role, reason, timestamp, optimistic revision and link to created round |

## Typed outcome and design considerations

- Shoot number: nonnegative integer with denominator and risk set; consider count/zero inflation and offsets instead of blindly fitting a Gaussian raw count.
- Regeneration/survival/contamination: numerator and denominator must match eligibility definition; store a binary outcome per independent vessel or appropriately modeled nested explant events. Do not convert an unobserved contaminated vessel to a successful regeneration probability.
- Quality/hyperhydricity grade: exact versioned ordinal rubric and scorer agreement; avoid assuming equidistant values.
- Rooting and acclimatization: stage-specific endpoint and follow-up; not combined casually with shoot multiplication.
- Time-to-event: record event status, elapsed time and censoring; never equate missing date with zero time.
- Cost: currency, price date, regional context, recipe consumption and labor assumptions; distinguish quoted cost from observed laboratory resource usage.
- Units: explicit physical dimension and conversion provenance, with special caution for mass concentration, molarity, hormones, stock solution dilution and volume/weight percentages.

## Validation specification

**Ingestion checks** reject missing tenant/scope, orphaned IDs, unauthorized study/protocol versions, impossible or negative counts, numerator above denominator, invalid categorical values, nonfinite floating-point numbers, unit dimension mismatch, duplicate active assignment and observation identity, invalid elapsed time and untraceable correction history. Missing response and true zero remain distinct. Treat out-of-range values as a failed check or review flag, not silent clipping.

**Design checks** confirm treatments satisfy mixture and operating constraints; controls present per block/wave; randomization was applied to independent units; assignment slots unique; factorial ranges and dose-resolutions frozen; independent batches sufficiently distributed across treatment arms. Flag confounding when one treatment maps uniquely to one batch or rack.

**Scientific-model checks** use leave-batch-out or leave-round-out evaluation as appropriate, never leaking nested explants of the same vessel between training and validation. Track input normalization, prior choices, Gaussian-process convergence warnings, missing response model, interval calibration, constraint violations and suspicious large predicted gains at boundary recipes.

**Governance checks** require content-addressed immutable snapshots, source rights metadata for vocabulary imports, versioned objective and protocol, signed reviewer decisions, permission rechecks and tenant-isolated reproducibility. Corrections cause a new snapshot, not a mutation of a past result.

## Example shape (illustrative field dictionary, not an API)

An observation row can be represented by the key fields:

- campaign: campaign-uuid; round: integer; vessel: vessel-uuid; explant: optional explant-uuid; media-batch: batch-uuid; randomized-block: block-code.
- treatment-revision: recipe-version; biological-source: donor-id; genotype: accession-id; observation-variable: immutable revision key; visit-time-days: numeric; outcome-status: measured / structurally absent / contaminated / censored / missing.
- measured-value: typed value; units: canonical symbol; denominator: if applicable; reviewer: actor identity; correction-event: optional immutable event link.

These names deliberately do not assert a current schema. BTO-002 must map them against existing F1/H1 and versioned G1 data contracts and identify source of truth before implementing.

## Minimal pilot data acceptance

A pilot may proceed to *model prototype* only when treatment assignment, actual recipe, independent replicate hierarchy, baseline control, response denominators and objective/censoring policies are present. Minimum replicate count and number of initial treatment configurations are **study-specific** and need statistician-approved variance and resource assessment; no universal fixed N is specified.

A pilot may proceed to *scientific recommendation* only when independently reviewed data-quality thresholds, predictive diagnostics and laboratory safety limits are passed. A pilot may proceed to *prospective efficacy claim* only after real laboratory experiments independently execute a pre-registered comparison against a current control and an equal-budget baseline.

## Research/contract references

- [Current tenant-owned observation contracts](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-phenotyping/src/lib.rs) and [routes](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-phenotyping/src/routes.rs).
- [Current scientific run entity, digest and events](https://github.com/denishdholaria/aumatikaya/blob/a3ec9531ea09a7348aab8b133640bc7205211ba3/aum-backend/capabilities/aum-genx/src/analysis.rs).
- [Scientific-library definition/observation boundary](https://github.com/denishdholaria/bijmantra-library/blob/4461e24e43eaa96678999a488586fb99f3ba7460/scientific-library/phenotyping/foundation/ARCHITECTURE.md).
- Independent replication discussion: https://doi.org/10.1093/jxb/erab268 .
