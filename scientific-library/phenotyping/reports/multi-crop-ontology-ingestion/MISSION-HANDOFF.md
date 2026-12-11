# Multi-crop ontology ingestion — final handoff (direct-to-main)

**Success condition met:** every workbook in `scientific-library/resources/` is accounted for (38/38),
usable workbooks have reproducible crop-specific evidence packages (37 + CO_369 anomaly package),
conflicts are documented, and the reusable framework passes automated validation incl. CI.

## Commits on `main` (in order)
`a47fffe` Phase A inventory · `cee4a9a` Phase B framework · `f5340ed` C-batch-1 · `67141ae` C-batch-2 ·
`20a4b69` C-batch-3 · `dd839fd` C-batch-4 · `8fadd4a` Phase D reconciliation · this Phase E commit.
Base at start `b3f75cf`; remote re-checked in sync before every commit; no force-push/reset; no other
agent's files touched (open PRs: none at start; Mission 047/048 work merged earlier reused, not modified,
except the CO_369 manifest sha fix from the framework empty-sheet path).

## Validation (final runs, 2026-12-11)
- `validate.py` PASS (18 packs) · phenotyping suite **55 OK** · knowledge-operations **28 OK**
- Framework/registry/CO358/wheat/maize package tests: **3 + 5 + 14 + 5 + 5 OK**
- Framework reproduces committed CO358/CO_321/CO_322 indexes byte-for-byte (regression benchmark)
- New CI: `co-ingestion.yml` + package integrity test inside `foundation-validation.yml`

## Deliverables map (§10)
Inventory `co-ingestion/SOURCE-INVENTORY.json` · framework `co-ingestion/ingest_co.py`+builder ·
38 packages `<crop>-coNNN/` · reconciliation candidates per package (48 token candidates, 0 exact) ·
discrepancy/backlog `SCIENTIFIC-REVIEW-BACKLOG.md` · coverage `COVERAGE-MATRIX.json` (37 packaged +
1 empty-defective) · ledger `EXECUTION-LEDGER.json` · reports in this directory.

## Unresolved (unchanged gates)
Per-snapshot rights steward review; CO_369 non-empty re-export; CO_340/CO_331 ID anomalies; 5 ontologies
without upstream repo; token-candidate scientific review (48 items); Mission 047 Q-W/Q-M conflicts.
No scientific approval is claimed anywhere; all manifests carry approvals=false.
