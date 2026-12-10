# Candidate scientific and regulatory requirement model

Research schema proposal **only**; no database, validator or contract changes.

## Distinct entities
1. `authority`: canonical issuer, official URL, delegated roles, jurisdiction.
2. `source_document`: document type, title, edition/revision, publisher, original language, official URL, rights metadata.
3. `provision_version`: clause/table/page, amendment, valid-from, valid-to, status; source verification.
4. `applicability`: crop taxon, variety if relevant, parental/hybrid/open pollinated, geographic market, seed class, generation, inspection/test/packaging context.
5. `measurand`: exactly what is measured (genetic identity, physical purity, normal-seedling germination, seed moisture, off-type plants).
6. `method_reference`: test method, source edition, sample preparation, denominator, reproducible procedure. It may be **unknown**.
7. `sampling_plan`: field plants, lot, submitted sample, working sample, inspected ears, batch/consignment; unit count and selection logic.
8. `requirement`: operator (min/max/zero/qualitative), value or expression, dimension, numerator/denominator, exceptions, test stage and acceptable evidence.
9. `comparison_assertion`: source-to-source relationship with rationale, reviewer and uncertainty; never inferred by equal label.
10. `evidence`: original source URL or user-supplied item, page/clause locator, checked date, excerpt rights, reviewer gates.

## Core fields for a candidate
`requirement_id`, `source_id`, `clause_locator`, `document_edition`, `evidence_level`, `authority_id`, `normative_status`, `jurisdiction`, `crop_scientific_name`, `seed_class`, `production_system`, `stage`, `measurand`, `test_method_ref` (nullable), `sample_unit`, `operator`, `numeric_value` (nullable), `unit`, `denominator`, `packaging_context`, `exceptions`, `effective_from` (nullable), `effective_to` (nullable), `licence_status`, `review_status=candidate`.

Use distinct `unknown`, `not applicable`, `not checked`, and `not authorized` markers; none may be collapsed to zero.

## One worked separation
The Indian 2013 paddy Certified seed germination minimum **80%** (p.30) is a threshold in a crop/seed-class rule. ISTA defines standardised laboratory methods and reporting internationally, but the precise applicable ISTA species procedure/edition has **not** been extracted in GSS-001. These are linked as a conceptual methodological relationship, **not** evidence of a harmonised shared threshold.

For maize hybrid field isolation, conditions for kernel colour/texture and male border rows must travel with any distance. A single 'maize isolation distance' is scientifically misleading.

No live seed-lot data, tenant information or field observations belong in this repository. See `pilots/` for the exact located examples.