# Multi-crop CO ingestion — consolidated report (direct-to-main mission)

**Status: candidate evidence engineering. No scientific/terminology/rights approval; no pack records changed.**

## Outcome
All **38/38** workbooks in `scientific-library/resources/` are accounted for by one generic, stdlib-only
framework generalised from CO358-001 (`external-sources/co-ingestion/ingest_co.py`), regression-proven to
reproduce the committed CO358/CO_321/CO_322 indexes byte-for-byte. **37** have full packages
(manifest + deterministic ID index); **CO_369 is an empty-worksheet anomaly package**.
0 definition conflicts in any non-empty workbook; ID anomalies recorded for CO_331 (×1) and CO_340 (×95).

| Phase | Result |
|---|---|
| A inventory | 41 files (38 workbooks + 2 guideline PDFs + TD-template xlsm, macros not executed), `SOURCE-INVENTORY.json` |
| B framework | generic importer + consolidated builder + tests; CO358 byte-regression green |
| C ingestion | batches 1–4: 35 new packages (`<crop>-coNNN/manifest.json` + `variables.tsv.gz`) |
| D reconciliation | 48 name-token candidates (8 pack crops; all `label_similarity_only`); 27 non-pack crops `no_supported_counterpart`; hand reconciliations 321/322/358 preserved |
| E consolidation | this report, `COVERAGE-MATRIX.json`, `EXECUTION-LEDGER.json`, review backlog, CI workflow |

## Coverage
- With BijMantra pack (11 ontologies): CO_320 rice, CO_321 wheat, CO_322 maize, CO_324 sorghum,
  CO_327 pearl-millet, CO_336 soybean, CO_337 groundnut, CO_338 chickpea, CO_341 pigeonpea,
  CO_348 brassica→indian-mustard (taxon mismatch flagged), CO_358 cotton — 8 newly token-reconciled
  in Phase D plus 3 pre-existing hand reconciliations (321/322/358).
- Without pack (27): barley, banana, coconut, potato, sweetpotato, sugar-beet, cassava, common-bean,
  lentil, cowpea, yam, brachiaria, mungbean, castor, oat, vitis, woody-plant, sunflower, sugar-kelp,
  faba-bean, bambara, quinoa, sainfoin(empty), apple, blueberry, strawberry, red-clover.
- Source provenance for all: single openpyxl export 2025-04-10 (Mission 048); upstream repo found 33/38;
  per-snapshot rights still steward-unverified despite portal CC BY 4.0 claim.

## Validation
Framework tests, package integrity tests (CI: `co-ingestion.yml`), index digest cross-checks vs the
Mission 048 registry, and the full phenotyping validator — results in `VALIDATION-REPORT.md`.
