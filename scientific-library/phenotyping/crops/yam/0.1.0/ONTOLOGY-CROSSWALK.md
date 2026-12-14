# Yam pack ↔ Crop Ontology CO_343 — candidate cross-references (unapproved)

Candidates only; no exact equivalence claimed.

## Days to emergence
- `CO_343:0000199 First sprout emergence time estimation in yy/mm/dd (trait CO_343:0000198 First sprout emergence time, scale Date)`
- `CO_343:0000201 50% sprout emergence time estimation in yy/mm/dd (trait CO_343:0000200 50% sprout emergence time, scale Date)`
- `CO_343:0000202 First sprout emergence time computation in days (trait CO_343:0000198 First sprout emergence time, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Stem length
- No CO trait found by name search in supplied workbook — candidate: none (recorded, not invented).

## Internode number
- `CO_343:0000231 Internode length computation in cm (trait CO_343:0000230 Internode length, scale Numerical)`
- `CO_343:0000233 Number of internodes to first branching computation/plot (trait CO_343:0000232 Number of internodes to first branching, scale Nominal)`
- `CO_343:0000472 Internode length measurement in cm (trait CO_343:0000230 Internode length, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Plant type
- `CO_343:0000237 Plant type estimation 1-3 (trait CO_343:0000236 Plant type, scale Ordinal)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## PACK-EXPAND-002 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Vigour (yam, descriptors for yam 1997, mature stem)** — `CO_343:0000239` Plant vigor estimation 1-3 (trait CO_343:0000060 Plant Vigor; 1-3 general scale) — candidate related; CO 1-3 scale vs key states 3/5/7 and maturity stage must be compared; day-duration vigor variables CO_343:0100205/0100221 are different concepts
- **Twining habit (yam, descriptors for yam 1997, mature stem)** — `CO_343:0000241` Twining habit estimation 0-1 (trait CO_343:0000240 Twining habit) — candidate; workbook scale name for this variable reads '1-5 scale', inconsistent with its 0-1 name — verify CO scale text before any verdict
- **Twining direction (yam, descriptors for yam 1997, mature stem)** — `CO_343:0000243` Twining direction estimation 1-2 (trait CO_343:0000242 Twining direction; scale name 'rvt') — candidate related; CO scale naming is unclear in the workbook — compare state meanings before any verdict
- **Mature stem colour (yam, descriptors for yam 1997)** — `CO_343:0000457` Stem color estimation 1-5 (trait CO_343:0000456 Stem color) — candidate related; CO trait name does not specify mature stage — confirm stage basis and 99 handling
- **Stem diameter at 15 cm from base (yam, descriptors for yam 1997, mature stem)** — `CO_343:0000229` Stem diameter computation in mm (trait CO_343:0000228 Stem diameter) — related only / mismatch: CO is an mm computation with no stated 15-cm position in its name, the key source is cm at 15 cm from base — do not merge without reviewer unit/position mapping
- **Stem cross-section shape at base (yam, descriptors for yam 1997, mature stem)** — no candidate found in local CO_343 workbook for stem cross-section shape (2026-12-14); CO_343:0000436 'tuber flesh cross-section color uniformity' is a different organ/attribute — false positive, explicitly not a candidate (plan trap)
- **Wings presence on mature stem (yam, descriptors for yam 1997)** — no candidate found in local CO_343 workbook by wing search (2026-12-14; hits are growing/establishment false positives) — none-found (recorded, not invented)
- **Leaf shape (yam, descriptors for yam 1997, mature leaves)** — `CO_343:0000226` Leaf shape estimation 1-7 (trait CO_343:0000225 Leaf shape) — candidate; confirm mature-leaf basis and Fig. 3 state alignment incl. 99 handling
- **Petiole colour (yam, descriptors for yam 1997, young leaves)** — no petiole-colour candidate found in local CO_343 workbook (2026-12-14); CO_343:0000485 is petiole LENGTH in cm, a different attribute — none-found for colour
- **Tuber shape (yam, descriptors for yam 1997)** — `CO_343:0000406` Tuber shape estimation 1-4 (trait CO_343:0000024 Tuber shape; 1-4 score) — candidate related; CO 1-4 vs key 1-6+99 states and post-harvest timing must be compared
- **Number of tubers per hill class (yam, descriptors for yam 1997)** — no direct candidate: CO_343:0000362 'Total tubers per plant' (trait CO_343:0000361; count per plant) and per-plot size-class counts are different units/groupings — related only, do not merge with the per-hill grouped class
- **Tuber length class (yam, descriptors for yam 1997)** — `CO_343:0000405` Average tuber length measurement in cm (trait CO_343:0000404 Tuber length; continuous cm) — related only / grouping mismatch vs key grouped classes <=20 / 21-40 / >=41 cm; size-class length variables CO_343:0000399-0000403 are also continuous and different
