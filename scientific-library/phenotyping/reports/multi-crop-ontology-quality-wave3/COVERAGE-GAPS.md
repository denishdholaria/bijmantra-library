# Coverage gaps — packs/ontologies without supplied workbooks (dev follow-up)

Checked against the Crop Ontology CropCodes registry (cropontology.org/page/CropCodes, accessed 2026-12-12):

| BijMantra pack | CO code per registry | Workbook supplied? | Intake possible? |
|---|---|---|---|
| finger-millet | CO_328 Finger Millet | No | **No** — portal OWL for CO_328 is an empty shell (ontology header only, 0 terms); no Planteome GitHub repo found. Code reserved, content unavailable. Do not fabricate. |
| foxtail-millet | — (not in CropCodes list) | No | No CO ontology code exists for this crop |
| little-millet | — | No | No CO code |
| kodo-millet | — | No | No CO code |
| proso-millet | — | No | No CO code |
| barnyard-millet | — | No | No CO code |
| sesame | — | No | No CO code in registry list |

Other registered codes with no supplied workbook (informational, no pack either): CO_332 Andean roots/tubers,
CO_342 Forages, CO_349 Protein crops, CO_361 Coffee, CO_362 Flax, CO_363 Walnut, CO_364 Melon,
CO_368 Silphium, CO_373 Taro, CO_375 Lucerne. If workbooks for these are ever supplied to
`scientific-library/resources/`, the generic framework ingests them unchanged
(`co-ingestion/ingest_co.py` + `build_consolidated.py --matrix` regeneration).
