# Scientific library: architecture decision proposal

Status: **PROPOSED — principal architect approval required**. Date: 2026-12-10.

## System boundary
The repository is a read-only publishing source for curated scientific knowledge artifacts. Research agents author candidate records in crop-specific pack directories. A future import/publishing process may materialize approved revisions in the BijMantra G1 Terminology Service and Variable Catalogue. F1/H1 own experiments and observations, not this repository. A workspace researcher may create scoped definitions without being able to publish to the global catalogue.

Flow: original institution + source snapshot -> research candidate -> schema checks -> scientific and licence review -> approved, version-pinned knowledge pack -> G1 import/adapters -> study protocol template -> H1 observation. Workflows are applications of definitions, not definitions themselves. Operational data never flows back into canonical library records without explicit separate research and rights review.

## Invariants
1. A trait answers WHAT, method HOW, scale WHICH VALUE DOMAIN, variable a revision-pinned combination of these. Protocol defines sampling, environmental context, equipment, timing, and quality controls; schedule specifies recurrence separately.
2. Two identical labels can indicate incompatible science; only reviewer-backed equivalence means comparable observations. Method changes require new revision and new variable revision.
3. Original source identifier, ontology namespace, release, attribution, licence and retrieval provenance survive import unchanged. Never mint an official external identifier.
4. Stable immutable internal UUID plus version (integer) is authoritative. Human-readable bijmantra://ontology/{namespace}/{version}/{code} is an alias as proposed by W1-E; it does not supersede external identifiers.
5. Publication requires an independent named subject expert reviewer and data-rights confirmation. Automated agents cannot approve.
6. JSON Schema verifies record structure; pack validator additionally verifies referential and lifecycle consistency. Semantic correctness still requires domain review.
7. Both re-use and extension are scoped: external curated references, BijMantra global concepts, and organization-scoped researcher definitions. Cross-crop names do not imply semantic equivalence.
8. A derived value is a formula over explicitly named recorded values and a well-defined denominator; missing / zero denominators are distinct from zero measurements.

## Separation of records
- Knowledge record: taxon, anatomical context, developmental stage, trait, method, scale, variable, protocol, schedule, derived measure, mapping, quality rule.
- Source record: bibliographic source and licensing evidence.
- Crop pack: manifest, pinned record versions and dependency closure; reports and candidate flags.
- Research workflow template: resolved variable/protocol/schedule plus optional researcher overrides, no observations.
- Operational study: program, trial, study, unit, observation, measurement values, permissions. **Outside scope**.

## Architecture integration crosswalk
| Existing authority | Existing artifact | Library artifact | Rule |
|---|---|---|---|
| G1 target capability | Trait/Method/Scale/Variable Catalogue | candidate scientific definitions, provenance | G1 remains operational vocabulary owner |
| G1 | Mapping registry and multilingual labels | reviewed mapping proposals | no competing ontology service |
| G1 | External vocabulary sync | source registry and pinned import snapshot metadata | importing runtime not implemented here |
| H1 | Observation capture, repeated measurements, audit | reusable protocol and schedule templates | H1 retains measurement records and event provenance |
| F1 | Design, treatment, study | protocol requirements only | no study structure replication |
| W1-C report | Program → Trial → Study → Unit → Observation | source semantics and template refs | preserve version binding |
| W1-E report | UUID, candidate→review→approved→published, bijmantra aliases | immutable revision contract and reviews | candidate cannot be published automatically |
| BrAPI 2.1 | Trait/Method/Scale/Variable JSON | adapter mapping guide | official standard unchanged |
| MIAPPE 1.2 | observed variable and experiment metadata | metadata completeness hints | not the master schema |
| BrAPI-GenX | independent experimental contract | reference only | no edits or claims of official authority |

## Deferred implementation
No relational schema changes, ingestion service, runtime permissions, external sync jobs, application features or complete crop dictionary. Future approval gate decides if existing G1 model accepts record identity/version mapping directly and whether the namespace is global or tenant-scoped.

## Design stress tests
See examples/cotton and examples/rice. Both use identical schema and pack manifest. Cotton counts are synthetic, and the denominator population is explicitly unresolved. Rice ordinal scoring is deliberately synthetic and NOT copied from the official Standard Evaluation System.