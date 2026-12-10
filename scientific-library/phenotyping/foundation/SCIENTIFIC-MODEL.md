# Normalized scientific record contract (v0.1, candidate)

See schemas/record.schema.json, source.schema.json and pack.schema.json. Machine format: JSON Schema Draft 2020-12.

## Common fields (all knowledge records)
id (stable UUID), version (positive integer), kind (enumerated scientific type), namespace, local_code, label (canonical English), definition, status (candidate/in_review/approved/published/deprecated), origin (external/bijmantra/researcher), attribution references (source record identifiers), provenance (agent/manual, inspected date, evidence locator, source snapshot), scope (taxon and optional anatomy/stage), aliases/translations, and immutable predecessor/supersession pointers. External origin also stores publisher-issued external identifier and authoritative release; researcher origin requires organization scope.

## Object-specific responsibility and identity
| Kind | Scientific responsibility | Mandatory detail fields | Lifecycle notes |
|---|---|---|---|
| taxon | crop botanical name and taxonomy | scientific_name | taxonomic changes recorded as revision |
| anatomy | biological organ/tissue/structure | entity_name | Plant Ontology mapping optional |
| stage | development-stage vocabulary | stage_name, stage_system | stage scale/version always explicit |
| trait | phenotype meaning, category and biological scope | trait_domain | classification many-to-many, cross-crop reuse reviewed |
| method | measurement/scoring procedure | procedure, sampling_unit | procedure change produces new version |
| scale | allowed values, units and type | scale_type, value_domain | change to coding/units creates revision |
| variable | explicit trait-method-scale tuple | trait_ref, method_ref, scale_ref | revision-pinned references; unique tuple per scope |
| protocol | sampling, timing, equipment, applicability, QC | variable_ref, sampling, procedure_steps | no implicit conversion of method |
| schedule | timing rule reusable within a study | timing_basis, interval_days | actual observation dates not stored |
| derivation | formula and input semantics | formula, input_refs, zero_policy | never silently recompute historic values |
| mapping | semantic relationship between exact revisions | source_ref, target_ref, relation, rationale | exact requires named reviewer |
| quality_rule | predeclared validation guidance | check_type, expression, severity | not a substitute for raw data quality events |

References are pairs of record id and version. They MUST resolve inside the pack or an explicitly pinned dependency. Absent references are validation failures. No cycles in predecessor/supersession chains.

## External source object
A distinct source record contains id, title, url, publisher, publication_date (optional), accessed_date, licence_status, licence_evidence, redistribution_permission, evidence_locator, source_type and retrieval information. Source ids must exist in the pack source collection. A public URL does NOT imply redistribution rights. Attributions are included even when source definitions are referenced only rather than copied.

## Identity rules
The immutable key is (id,version). A record's id is never reused for another kind or concept; new version numbers increase; older content cannot be modified in a published pack. External id/release values cannot be reassigned for a different underlying source meaning. UUIDs are local and have no claim of official ontology authority.

## State machine
candidate -> in_review -> approved -> published -> deprecated. in_review may return to candidate. Published revision content is frozen. Deprecation points to a replacement but does not delete history. External withdrawals must be flagged, preserved as evidence, and blocked from future imports pending review.

## Names and multilingual data
Preferred English label plus language-tagged alternate labels (BCP 47); synonyms marked exact/broad/narrow/related; translated definitions require bilingual review. Labels do not grant semantic equivalence.

## Measurement compatibility
Comparison requires compatible anatomy and stage, sampling unit, numerator/denominator, method, scale, environmental context and time basis. Method and scale conversions must be documented as explicit transformations with error assumptions, never silent name-based merging.

## Representing other agricultural disciplines
The record envelope is generic, but extension kind definitions for genotyping, soil, pathology, in-vitro and environmental sensors require separately versioned schema modules; do not redefine existing record kinds to squeeze distinct scientific entities into phenotype fields.