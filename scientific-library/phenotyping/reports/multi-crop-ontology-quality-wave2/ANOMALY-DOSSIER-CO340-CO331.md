# Identifier anomaly dossier — CO_340 & CO_331 (Wave 2 Batch C)

## CO_340 (cowpea): 95 eight-digit variable IDs — **authoritative, not malformed**
- Workbook: 224 variables; suffix lengths {7: 129, 8: 95} (`CO_340:00001000`…). Anomalous rows are full
  terms (trait/method/scale linked, mostly `Recommended`, 27 `Obsolete`, 1 `Standard IITA`, 1 blank).
- Upstream `cowpea_TD.csv` (Planteome/CO_340-cowpea-traits HEAD `376db9bd…`, TD SHA-256 `31dc374d…`):
  all **95/95** eight-digit IDs present verbatim. Workbook ⊃ upstream (224 vs 204 IDs, overlap 204, 0 upstream-only).
- Normalisation risk: stripping one zero creates **0 collisions** — but no normalisation is applied anyway.
- **Outcome:** publisher numbering block beyond the 7-digit convention. Framework now uses configured
  pattern `^CO_340:[0-9]{7,8}$`; canonical-7 nonconformance (95) still reported for transparency.
  Confidence: high (verbatim upstream presence). Original IDs preserved.

## CO_331 (sweetpotato): `CO_331:20000` — **authoritative legacy ID**
- One variable `MLfTexAc_obs_1-5` (trait `CO_331:0002064`, method `CO_331:0002071`, scale `CO_331:0002148`, Recommended).
- Upstream `CO_331_sweetpotato_TD.csv` (HEAD `69dbbeb4…`, SHA-256 `0fdf090a…`): identical 334-ID set,
  `CO_331:20000` present verbatim (334/334 overlap both ways).
- Padding to `CO_331:0020000` would not collide (absent), but padding is **not** applied.
- **Outcome:** legacy short-form ID, authoritative. Configured pattern `^CO_331:([0-9]{7}|20000)$`.

## Regression
`co-ingestion/test_ingest_co.py::test_id_pattern_overrides` asserts configured-pattern anomaly count 0
with canonical-7 nonconformance preserved (95 / 1). CO_340/CO_331 packages regenerated; indexes unchanged
(IDs verbatim), manifests updated. Mission 048 registry counts remain the historical canonical-7 record.
