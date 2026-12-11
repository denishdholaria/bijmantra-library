# Upstream drift summary (Wave 2 Batch E)

Method: `co-ingestion/upstream_drift.py` — upstream repo-root TD (csv/xlsx) at HEAD vs supplied workbook
ID sets (variable/trait/method/scale) + per-variable status on common IDs. Machine data: `drift/DRIFT-MATRIX.json`
+ per-ontology `drift/CO_*.json`. Re-run: `python3 upstream_drift.py` (uses `gh` CLI; cache in /tmp).

| Severity | Count | Codes |
|---|---|---|
| none (identical ID sets, no status changes) | 20 | CO_320, 323, 326, 330, 331, 336, 338, 339, 341, 345, 346, 347, 350, 358, 360, 365, 366, 367, 370, 371 |
| minor | 1 | CO_359 (0.57% churn) |
| moderate | 4 | CO_322 (4.6%), CO_324 (6.5%), CO_340 (9.8%), CO_343 (3.9%) |
| major | 6 | CO_321 (59.0%: upstream HEAD 825 vars vs workbook 519), CO_327 (38.5%), CO_334 (54.1%), CO_335 (13.9%), CO_337 (13.7%), CO_372 (219% — upstream far smaller/grown differently; inspect per-file JSON) |
| unassessed | 7 | CO_325 (TD nested in musabase/), CO_333/348/356/357/374 (no Planteome repo; portal OWL verified in Batch D), CO_369 (workbook empty; recovered snapshot is the upstream v1.2 TD itself) |

Interpretation: drift is **version evidence, not corrections**. Major-drift ontologies must not be silently
re-ingested over the 2025-04-10 snapshot; any refresh is a new versioned snapshot with reviewer ruling
(cf. CO358-003 fibre-scale conflict, where sources disagree and neither was auto-selected).
