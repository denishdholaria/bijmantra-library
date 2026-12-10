# GSS-007 — Independent review and approval gates

The scientific research portfolio **does not constitute an approved international standard**. Documentary and machine-readable checks can assess whether a proposed claim is traceable; they cannot decide biological truth, applicable law, publisher rights or publication authorisation.

## Six independent review axes

| Axis | Minimum evidence | Qualified authorised reviewer | Current status |
|---|---|---|---|
| Source authenticity | Exact issuer, edition, original decisive clause/image, exceptions and reproducible locator | Document/authority source examiner | Only selected historical source passages reinspected |
| Scientific meaning | Correct biological unit, crop, class, population, off-type, measure, method and limitations | Seed certification scientist, cotton breeder, pathologist and seed testing specialist as appropriate | **Pending** |
| Regulatory applicability | Applicable jurisdiction, authority, amendment chain, effective period, legal class, enforcement and publication authority | Country-specific regulatory counsel and phytosanitary competent authority | **Pending** |
| Laboratory reproducibility | Complete licensed procedure, sampling, endpoint, controls, reporting, analytical validation and recognition | Qualified seed-testing laboratory specialist | **Pending** |
| Source rights | Exact rights to cite, extract facts, reproduce text, build derivatives, redistribute and commercialise | Copyright/licensing specialist or rights-holder | **Pending** |
| Controlled publication | Reviewed immutable version, release manifest, correction/withdrawal controls, authorised publication decision | Responsible scientific-library publishing authority | **Not authorised** |

## Strict review state machine

`research_candidate` → `original_source_checked` → `awaiting_specialist_review` → `specialist_review_recorded` → `publication_gate_eligible` → `published_immutable_version`.

This is a **proposal**, not an implemented workflow. More than one scientific, legal, laboratory and rights gate may need to be completed in parallel. A source can be historically confirmed and **not** regulatorily current; the state should therefore preserve separate dimensions, rather than one binary `verified`.

No autonomous agent can self-sign as an independent reviewer. A reviewer record must include identity, authenticated authority to review, discipline, exact immutable record version, decision, date, cited evidence, method, exceptions and dissenting concerns.

## Mandatory negative controls

- Unknown scientific or legal context cannot become `true`, `approved` or zero by default.
- Unsupported threshold, conflicting seeds/grow-out interpretation, inaccessible protected method and legal-rights conflicts remain quarantined.
- A completed internal evidence audit must not emit certification, phytosanitary authorisation, country-pair trade decisions, regulatory compliance decisions or production ingestion.
- The predecessor draft branches are not merged, rebased, edited or treated as approved.
- No source document is mass-republished under presumed permission.

**Responsible next reviewers:** seed certification scientist, cotton breeder, seed laboratory analyst, plant pathologist/taxonomist, seed regulator, national plant protection practitioner, original-language legal reviewer, copyright/licensing counsel and principal scientific knowledge architect.
