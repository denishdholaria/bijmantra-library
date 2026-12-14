# GSS-011 — Research report

**Mission:** GSS-011, Global Seed Standards stream. **Owner-approved:** 14 December 2026. **Base:** `main` @ `4bd063e081867fff8f0b7fc9496fc4c8762d0a02`. **Status:** candidate research in a draft PR; **no** scientific, regulatory, rights or publication approval. GSS-001…010 are merged on `main`; GSS-011 depends only on merged `seed-standards/foundation/` (requirement model v. GSS-001) — no unmerged foundation is substituted.

## What was done

1. **Preflight (AGENTS.md):** fetched remote; verified GSS-011 free (no branch/PR/directory); open PRs #63 (PLANT-003) and #64 (CO358-004) touch only `phenotyping/` — no file overlap. Work isolated to `missions/gss-011/` on `research/gss-011-architectural-reconciliation`.
2. **Containment/rights:** documented disposition (`governance/CONTAINMENT-AND-RIGHTS.md`); source PDF preserved with SHA-256 `fdaa3db6…668c33`; no file under `seed-standards-India/` modified, nothing deleted, no history rewritten, no new source redistribution added. Residual public exposure from commit `b5583f5` is explicitly flagged (D-GSS011-12) for separate owner authorisation.
3. **Inventory/reconciliation:** all 59 India-scoped legacy entries (GSS-001/002/003/004/005) mapped to canonical IDs or inventoried-not-extracted (rice, per scope). GSS-007 ledger India subset and narrative pilots cross-checked as non-independent duplicates/references.
4. **Canonical extraction (104 records):** conventional wheat 33 (India pp.35–36), hybrid maize 20 (pp.48–52, incl. 1 conditional border-row record preserved unsimplified), conventional cotton 23 (pp.137–138), hybrid cotton 28 (pp.139–142). Every record carries measurand, method status (explicitly not-established where the chapter is silent), operator, value, unit, denominator/basis, seed class, phase, qualifiers/exceptions, 2013 edition, candidate review/rights status, and page/table/row/column traceability to both the transcription and printed-text layers.
5. **Discrepancies:** 13 preserved open (D-GSS011-01…13), including reader-strikethrough vs printed hybrid-cotton moisture (printed-text verified: value stands, marking intent unresolved), inherited TNAU conflicts (GSS007-C001/C002/C003), wheat taxon narrowing, merged-row legacy structures, legacy omission gaps now completed from tables, and unapproved source-identity mapping.
6. **Amendments:** 2017 amendment, 2022 Appendix-VII change and revalidation circulars inventoried in `SOURCE-REGISTRY.json` only — not opened, not incorporated, no current-applicability claim. Reserved to GSS-012.

## Acceptance check (owner criteria)

Three crops in one consistent machine-readable schema ✔ (104 records, one schema version); every value traceable to evidence ✔ (validator checks file existence, page-in-range, page marker, row label, value presence); duplicates reconciled or explicitly flagged ✔ (59/59 legacy entries, 13 discrepancies); validation passes ✔ (see VALIDATION report). Passing validation is **not** approval; no threshold is published as currently binding.

## Not done / boundaries

No other crops extracted; General Standards (pp.12–21) not extracted per crop (D-GSS011-11); no comparability equivalence created or upgraded; no phenotyping/BrAPI/runtime files touched; no merge performed (draft PR stops at the review gate).
