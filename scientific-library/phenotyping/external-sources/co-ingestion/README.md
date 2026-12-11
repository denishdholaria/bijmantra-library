# Crop Ontology ingestion framework (generalised from CO358-001)

One crop-independent, stdlib-only importer for every `scientific-library/resources/CO_*.xlsx`, plus
consolidated inventory/matrix/ledger builders. Per-crop packages live in sibling dirs
(`<crop>-coNNN/` with `manifest.json` + `variables.tsv.gz`); hand-written reconciliations for
CO_358/CO_321/CO_322 are preserved and never overwritten by the generic reconciler.

```bash
# ingest one workbook into a package dir (upstream observations from Mission 048 registry)
python3 ingest_co.py ../../resources/CO_320.xlsx --out-dir ../rice-co320 \
    --registry ../crop-ontology-workbooks/WORKBOOK-REGISTRY.json --pheno ../..
# verify a committed index regenerates byte-for-byte
python3 ingest_co.py ../../resources/CO_358.xlsx --verify-dir ../cotton-co358
# consolidated artifacts
python3 build_consolidated.py --inventory --matrix
python3 build_consolidated.py --reconcile --codes CO_320,CO_324   # name-token candidates only
python3 -m unittest -v test_ingest_co
```

Rules baked in: original IDs preserved; obsolete/unspecified kept verbatim-bucketed; duplicate IDs fail;
reused-ID definition conflicts counted (never silently merged); workbook binaries stay in `resources/`
(index holds IDs/status/classes only, no source full text); all approvals `false` — candidate evidence only.
Regression benchmark: framework output must reproduce the committed CO358/CO321/CO322 indexes byte-for-byte
(asserted in `test_ingest_co.py`, also run via `validation/test_co_ingestion_packages.py` in CI).
