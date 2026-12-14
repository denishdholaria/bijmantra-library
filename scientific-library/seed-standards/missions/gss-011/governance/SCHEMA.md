# GSS-011 — Canonical schema (one common grammar)

Reuse, not invention: field names follow `foundation/SCIENTIFIC-REQUIREMENTS-MODEL.md` ("Core fields for a candidate") aligned to the richest existing register (GSS-002 `INDIA-REQUIREMENT-REGISTER.json`). Legacy GSS-001/004/005 field variants (`value`/`numeric_value`, `parameter`/`measured_characteristic`, `seed_class_or_grade`, …) are mapped, never rewritten in place.

## Layers (owner-approved architecture)

1. **Source/provenance** — `evidence/SOURCE-REGISTRY.json`: edition, issuer, PDF SHA-256, restricted-evidence location, verification vs rights status kept separate.
2. **Jurisdiction/edition/applicability** — `jurisdiction: IN`, `document_edition: 2013`, `effective_from/to: null` (unknown ≠ zero), `current_legal_effect: unverified` (GSS-012).
3. **Structured requirements** — `evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json` (`gss-011/india-2013-canonical/v1`).
4. **Conditional comparability** — not added in GSS-011; existing conditional assertions (GSS-002/005) are referenced via reconciliation, none upgraded to equivalence.
5. **Review/publication** — every record `status: candidate`, `review_status` naming outstanding scientific/regulatory/rights review; `publication_approved` is never true.

## Record fields

`requirement_id` (`GSS011-IN-<CROP>-<nnn>`), `semantic_key`, `crop`, `crop_scientific_name` (as printed), `production_system`, `seed_class`, `phase`, `measurand`, `method_reference` (explicitly `null` + `method_status: not-established…` where the 2013 chapter does not establish the method edition — threshold and method are never merged), `operator` (`>= | <= | == | conditional`), `numeric_value` (null only for printed "None" rows and the conditional border-row table), `unit`, `denominator_or_basis` (always explicit, incl. "not established" for lab percentages), `sample_unit`, `qualifiers[]`, `exceptions[]`, `discrepancy_ids[]`, and `source_traceability{india_transcription_file, printed_text_file, printed_pdf_page, chapter_section, table, row_label, column_label}`.

Rules enforced by `scripts/validate_gss011.py`: percentages never appear without a denominator/basis; conditional provisions (hybrid-maize border rows) are preserved as conditional records, never simplified to a single distance; Foundation/Certified columns are split into separate records (correcting GSS-002/GSS-004 merged-class records, flagged D-GSS011-05).

## Scope boundary

Wheat = conventional wheat chapter (India pp.35–36) only. Hybrid maize = hybrids/sweet-corn chapter (pp.48–52) only; inbred/foundation-single-cross/OPV maize chapters inventoried, not extracted. Cotton = conventional (pp.137–138) **and** hybrid (pp.139–142) chapters, matching GSS-005's cotton scope. General Standards (pp.12–21) are not extracted per crop in GSS-011 (gap D-GSS011-11).
