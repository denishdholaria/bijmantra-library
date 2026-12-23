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


## PACK-EXPAND-031 candidate additions (2026-12-23)

Candidate variable-level lookups for the ten 2013 characterization/stress descriptors added by PACK-EXPAND-031 (7.5.1, 7.5.2, 7.5.4, 7.5.5, 7.6.1, 7.7.1, 7.7.2, 7.8.1, 9.2, 9.4). Searches were made against the tracked local CO_367 workbook (`scientific-library/resources/CO_367.xlsx`, sha256 `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`) by variable/trait/method/scale names, descriptions, categories and growth stages only; no CO text was copied, no mapping or equivalence is approved and every entry is a candidate check requiring human review.

- **Main stem shape (7.5.1)** - no candidate found in local CO_367 workbook by stem-shape search (2026-12-23) - none-found (recorded, not invented).
- **Main stem diameter [mm] (7.5.2)** - `CO_367:0000044` (`StmDiaBse_M_mm`, trait `CO_367:0000045` Stem diameter near plant base, method `CO_367:0000046` Stem diameter near plant base measurement, scale `CO_367:0000047` mm Numerical, lower/upper limits blank, growth stage Maturity (~ BBCH 89)) is a candidate only. Verify exact measurement height (source specifies middle of the bottom third, not merely "near plant base"), the average of at least 10 plants, stage alignment and units before any verdict.
- **Presence of pigmented axils (7.5.4)** - `CO_367:0000083` (`AxlPig_E_0to1`, trait `CO_367:0000084` Axil pigmentation, method `CO_367:0000085` Axil pigmentation estimation, scale `CO_367:0000086` Axil pigmentation 0-1 Nominal, categories 0 Absence / 1 Presence, growth stage Flowering (~ BBCH 69)) is a candidate only. Conflicts needing review: CO has only 0/1 states and omits the source's state 2 Undetermined; stage and plant-part detail need confirmation.
- **Presence of striae (7.5.5)** - `CO_367:0000079` (`StmStr_E_0to1`, trait `CO_367:0000080` Stem striae, method `CO_367:0000081` Stem striae estimation, scale `CO_367:0000082` Stem striae 0-1 Nominal, categories 0 Absence / 1 Presence, growth stage Flowering (~ BBCH 69)) is a candidate only; verify stage alignment and that CO does not encode striae colour.
- **Presence of branching (7.6.1)** - no direct candidate found in local CO_367 workbook by branching search (2026-12-23); `CO_367:0000009` Brnch_E_1to7 (Plant branchiness, Ordinal 1-3-5-7, Maturity) measures overall branch amount rather than binary branching presence and is not a 7.6.1 candidate - none-found.
- **Leaf shape (7.7.1)** - `CO_367:0000087` (`StmLfShp_E_1to2`, trait `CO_367:0000088` Stem leaf shape, method `CO_367:0000089` Stem leaf shape estimation, scale `CO_367:0000090` Stem leaf shape 1-2 Nominal, categories 1 Rhomboidal / 2 Triangular, growth stage Flowering (~ BBCH 69)) is a candidate only. Verify stage alignment (source full flowering), mid third main-stem leaf position and at least 10-plant basis.
- **Leaf margin (7.7.2)** - `CO_367:0000091` (`LfMgn_E_1to5`, trait `CO_367:0000092` Leaf margin, method `CO_367:0000093` Leaf margin estimation, scale `CO_367:0000094` Leaf margin 1-3-5 Nominal, categories 1 Entire / 3 Dentate / 5 Serrate, growth stage Flowering (~ BBCH 69)) is a candidate only. Conflicts needing review: CO state codes 1/3/5 differ from source codes 1/2/3 and CO scale class is Nominal; verify stage and mid third/main-stem leaf scope.
- **Male sterility (7.8.1)** - no candidate found in local CO_367 workbook by male-sterility/anther search (2026-12-23) - none-found (recorded, not invented).
- **Reaction to high temperatures (9.2)** - no candidate found in local CO_367 workbook by heat/abiotic-stress search (2026-12-23) - none-found.
- **Reaction to high soil moisture (9.4)** - no candidate found in local CO_367 workbook by soil-moisture/waterlogging search (2026-12-23) - none-found.


## PACK-EXPAND-032 candidate additions (2026-12-23)

Candidate variable-level lookups for the ten 2013 leaf/panicle characterization descriptors added by PACK-EXPAND-032 (7.7.3, 7.7.4, 7.7.5, 7.7.6, 7.7.7, 7.7.8, 7.7.9, 7.8.2, 7.8.3, 7.8.6). Searches were made against the tracked local CO_367 workbook (`scientific-library/resources/CO_367.xlsx`, sha256 `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`) by variable/trait/method/scale names, descriptions, categories and growth stages only; no CO text was copied, no mapping or equivalence is approved and every entry is a candidate check requiring human review.

- **Number of teeth on leaf blade (7.7.3)** - no candidate found in local CO_367 workbook by leaf-teeth/leaf-blade count search (2026-12-23); `CO_367:0000091` Leaf margin is a categorical margin state, not a tooth count - none-found (recorded, not invented).
- **Petiole length [cm] (7.7.4)** - no candidate found in local CO_367 workbook by petiole/length search (2026-12-23; no leaf or petiole dimension variable present) - none-found.
- **Maximum leaf length [cm] (7.7.5)** - no candidate found in local CO_367 workbook by leaf-length search (2026-12-23; `CO_367:0000041` is Panicle length, not leaf length) - none-found.
- **Maximum leaf width [cm] (7.7.6)** - no candidate found in local CO_367 workbook by leaf-width search (2026-12-23; no leaf width variable present) - none-found.
- **Petiole colour (7.7.7)** - no candidate found in local CO_367 workbook by petiole-colour search (2026-12-23); `CO_367:0000075` Stem color is a different organ at maturity and `CO_367:0000071` Panicle color is a different organ - none-found.
- **Leaf lamina colour (7.7.8)** - no candidate found in local CO_367 workbook by leaf/lamina-colour search (2026-12-23; no leaf colour variable present) - none-found.
- **Leaf granules colour (7.7.9)** - no candidate found in local CO_367 workbook by leaf-granule/search (2026-12-23; no granule, gland or trichome colour variable present) - none-found.
- **Panicle colour at flowering (7.8.2)** - `CO_367:0000071` (`PcleCol_E_4to16`, trait `CO_367:0000072` Panicle color, method `CO_367:0000073` Panicle color estimation, scale `CO_367:0000074` Panicle color 13-16-4-7-15 Nominal, stage Maturity (~ BBCH 89)) is a candidate only. Conflicts needing review: CO stage is maturity (~ BBCH 89) while source observes at flowering; CO categories/codes (13 green, 16 green with purple, 4 pink/purple/red, 5 orange/yellow, 7 dark colored, 15 beige/white) differ from source states 1 green, 2 purple, 3 red and 4 mixture (purple and red); panicle part and sample are unstated.
- **Panicle colour at physiological maturity (7.8.3)** - `CO_367:0000071` (`PcleCol_E_4to16`, trait `CO_367:0000072` Panicle color, method `CO_367:0000073` Panicle color estimation, scale `CO_367:0000074` Panicle color 13-16-4-7-15 Nominal, stage Maturity (~ BBCH 89)) is a candidate only. Conflicts needing review: source has 14 states plus 99 other (including compound red-and-white, red-and-pink, red-and-yellow and red-and-green states), while CO has six categories with different codes; confirm the mapping of CO Maturity (~ BBCH 89) to physiological maturity and compare category definitions and sampling.
- **Panicle width [cm] (7.8.6)** - no direct candidate found in local CO_367 workbook by panicle-width search (2026-12-23; `CO_367:0000041` PcleLng_M_cm is Panicle length, not width) - none-found.
