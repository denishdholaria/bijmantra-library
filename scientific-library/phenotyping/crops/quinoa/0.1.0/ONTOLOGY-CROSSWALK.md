# Quinoa pack ↔ Crop Ontology CO_367 — candidate cross-references (unapproved)

Candidates only; no exact equivalence claimed.

## Plant height
- `CO_367:0000037 PtHt_M_cm (trait CO_367:0000038 Plant height, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Grain width
- No CO trait found by name search in supplied workbook — candidate: none (recorded, not invented).

## 1000-grain weight
- `CO_367:0000122 TGW_M_g (trait CO_367:0000123 Thousand Grain Weight, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Seed yield per plant
- `CO_367:0000113 SdWpPlot_M_g (trait CO_367:0000114 Seed yield per plot, scale Numerical)`
- `CO_367:0000116 SdWRepPt_M_g (trait CO_367:0000117 Seed yield for representative plants, scale Numerical)`
- `CO_367:0000119 SdWpPt_C_g (trait CO_367:0000120 Seed yield per plant, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## PACK-EXPAND-003 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Growth habit (quinoa, IPGRI descriptors)** — `CO_367:0000013` GH_E_1to7 (trait CO_367:0000014 Plant growth habit; scale listed 1-3-5-7) — candidate related; CO coding (1to7 name / 1-3-5-7 notes) vs key states 1-4 must be compared before any verdict
- **Main stem colour (quinoa, IPGRI descriptors)** — `CO_367:0000075` StmCol_E_4to15 (trait CO_367:0000076 Stem color) — candidate related; CO variable/scale naming (4to15 / 13-4-15) does not align transparently with key states 1-10+99 — compare state lists before any verdict
- **Number of primary branches (quinoa, IPGRI descriptors)** — `CO_367:0000009` Brnch_E_1to7 (trait CO_367:0000010 Plant branchiness; 1-3-5-7 notes) — related only: CO is an ordinal branchiness score, this source descriptor is a raw branch count — do not merge; no count candidate asserted from that variable
- **Panicle shape (quinoa, IPGRI descriptors)** — `CO_367:0000059` PcleShp_E_1to3 (trait CO_367:0000060 Panicle shape; scale notes listed 1-3-5) — candidate related; verify code alignment (key notes 1,2,3 vs CO scale listing 1-3-5) before any verdict
- **Panicle length (quinoa, IPGRI descriptors)** — `CO_367:0000041` PcleLng_M_cm (trait CO_367:0000042 Panicle length; cm) — candidate exact pending review; confirm base-to-tip endpoints, maturity timing and >=10-plant basis in CO method text
- **Dehiscence degree (quinoa, IPGRI descriptors)** — `CO_367:0000055` SdSht_E_1to7 (trait CO_367:0000056 Seed shattering; 1-3-5-7 notes) — candidate related under synonym shattering≈dehiscence; scale (1-7 notes vs key 1-3) and direction (persistence vs shattering severity) must be verified — possible inversion, do not merge blindly
- **Pericarp colour (quinoa, IPGRI descriptors)** — no candidate found in local CO_367 workbook by pericarp/seed-coat search (2026-12-14) — none-found (recorded, not invented)
- **Grain shape (quinoa, IPGRI descriptors)** — no candidate found in local CO_367 workbook by grain-shape search (2026-12-14; 'shape' hits are panicle/stem-leaf only) — none-found
- **Days to floral bud formation (quinoa, IPGRI descriptors)** — no candidate found in local CO_367 workbook by floral-bud/days-to-flowering search (2026-12-14) — none-found; generic maturity-stage hits in CO_367 are different events
- **Days to start of flowering (quinoa, IPGRI descriptors)** — no candidate found in local CO_367 workbook by start-of-flowering search (2026-12-14) — none-found
- **Days to 50% flowering (quinoa, IPGRI descriptors)** — no candidate found in local CO_367 workbook by 50%-flowering search (2026-12-14) — none-found
- **Saponin presence (quinoa, IPGRI descriptors)** — no candidate found in local CO_367 workbook by saponin/foam search (2026-12-14) — none-found


## PACK-EXPAND-021 candidate additions (2026-12-22)

Candidate variable-level lookups for the ten 2013 evaluation/stress descriptors added by PACK-EXPAND-021 (8.2, 8.6-8.9, 8.11, 8.13, 9.1, 9.3, 9.5). Searches were made against the tracked local CO_367 workbook (`scientific-library/resources/CO_367.xlsx`, sha256 `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`) by variable/trait/method/scale names, descriptions and scale classes only; no CO text was copied and no mapping or equivalence is approved. Every entry is a candidate check requiring human review.

- **Emergence vigour (8.2)** - no candidate found in local CO_367 workbook by emergence/vigour search (2026-12-22; only Plot coverage and Plot population homogeneity are stand-establishment-related but measure different traits) - none-found (recorded, not invented).
- **Number of days to end of flowering (8.6)** - no candidate found in local CO_367 workbook by flowering/end-of-flowering search (2026-12-22) - none-found.
- **Number of days to milk stage (8.7)** - no candidate found in local CO_367 workbook by milk-stage search (2026-12-22; CO_367:0000095 Growth stage BBCH is a stage score, not a days-from-sowing measure) - none-found.
- **Number of days to soft dough stage (8.8)** - no candidate found in local CO_367 workbook by soft-dough search (2026-12-22; CO_367:0000095 Growth stage BBCH is a stage score, not a days-from-sowing measure) - none-found.
- **Number of days to 50% physiological maturity (8.9)** - no direct candidate found in local CO_367 workbook by physiological-maturity/days-to-maturity search (2026-12-22); `CO_367:0000055` SdSht_E_1to7 (Seed shattering) and `CO_367:0000095` GrStg_E_BBCH (Growth stage, BBCH) are related maturity-stage measurements only, not days from sowing to 50% physiological maturity - none-found.
- **Effusion of saponin (8.11)** - no candidate found in local CO_367 workbook by saponin/foam search (2026-12-22) - none-found.
- **Seed protein content (8.13)** - no candidate found in local CO_367 workbook by protein search (2026-12-22) - none-found.
- **Reaction to frost (9.1)** - no candidate found in local CO_367 workbook by frost/abiotic-stress search (2026-12-22) - none-found.
- **Reaction to drought (9.3)** - no candidate found in local CO_367 workbook by drought/abiotic-stress search (2026-12-22) - none-found.
- **Reaction to hail (9.5)** - no candidate found in local CO_367 workbook by hail/abiotic-stress search (2026-12-22) - none-found.
