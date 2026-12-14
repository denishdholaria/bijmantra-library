# GSS-011 — Approved Architectural Reconciliation and Limited Extraction

**Status: draft research candidate; no merge, scientific, regulatory, rights or publication approval.** Owner-approved scope 14 December 2026. Base: `main` @ `4bd063e081867fff8f0b7fc9496fc4c8762d0a02`. Branch: `research/gss-011-architectural-reconciliation`, draft PR to `main`. Preflight: GSS-011 identifier/path verified free (no branch, PR or directory) against live remote; open PRs #63/#64 touch only `phenotyping/`, no overlap.

## Scope (bounded)

- Complete inventory/reconciliation of existing India-related GSS records: **59 legacy entries** (GSS-001: 13, GSS-002 India: 23, GSS-003 links: 3, GSS-004 India: 3, GSS-005 India cotton: 17), each mapped to canonical IDs or explicitly inventoried as out-of-scope (rice).
- Canonical structured extraction for **cotton (conventional + hybrid chapters), conventional wheat, and hybrid maize only — 104 records**. All other crops (incl. rice, wheat hybrids, non-hybrid maize) remain inventoried in `seed-standards-India/`, not extracted.
- One common grammar (see `governance/SCHEMA.md`), reusing `foundation/SCIENTIFIC-REQUIREMENTS-MODEL.md` fields aligned to the GSS-002 register. No competing schema.
- Automated structural/provenance validation (`scripts/validate_gss011.py`); discrepancies preserved open (`evidence/DISCREPANCY-REGISTER.json`, D-GSS011-01…13), none guessed-corrected.
- Amendments (2017, 2022, revalidation) **inventoried only** — regulatory currentness is reserved to **GSS-012** (not reserved/created here). No current-law claim is made anywhere in this package.

## Containment

Indian 2013 transcription in `scientific-library/seed-standards-India/` is kept **immutable historical evidence**; GSS-011 modifies nothing there and adds no new source redistribution. Public-exposure/rights disposition is documented in `governance/CONTAINMENT-AND-RIGHTS.md` and flagged `D-GSS011-12`. No Git history was rewritten and no evidence deleted.

## Files

- `governance/CONTAINMENT-AND-RIGHTS.md`, `governance/SCHEMA.md`
- `evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json` (104), `evidence/SOURCE-REGISTRY.json`, `evidence/DISCREPANCY-REGISTER.json` (13)
- `inventory/INDIA-LEGACY-RECONCILIATION.json` (59) + `.md` summary
- `scripts/build_gss011.py` (reproducible extraction encoding), `scripts/validate_gss011.py`
- `reports/GSS-011-RESEARCH-REPORT.md`, `GSS-011-VALIDATION.md`, `GSS-011-GAP-REGISTER.md`

Passing validation is structural/provenance evidence only. It does not constitute scientific or regulatory approval, and no threshold here may be published as a currently binding requirement.
