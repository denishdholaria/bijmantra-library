# Bambara groundnut pack ↔ Crop Ontology CO_366 — candidate cross-references (unapproved)

Candidates only; no exact equivalence claimed.

## Growth habit
- `CO_366:0000039 GH_E_1to3 (trait CO_366:0000036 Growth habit, scale Nominal)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Days to 50% flowering
- `CO_366:0000164 Flw_DateFirst_ymd (trait CO_366:0000004 Flowering time, scale Date)`
- `CO_366:0000166 Flw_DateHalf_ymd (trait CO_366:0000004 Flowering time, scale Date)`
- `CO_366:0000172 Flw_DTFirst_day (trait CO_366:0000004 Flowering time, scale Duration)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Plant height
- `CO_366:0000157 PlntH_M_cm (trait CO_366:0000155 Plant height, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## 100-seed weight
- `CO_366:0000330 SingSW_Cp_g (trait CO_366:0000328 Single seed weight, scale Numerical)`
- `CO_366:0000339 SdWt_Cp_g (trait CO_366:0000337 Seed weight, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## PACK-EXPAND-001 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Terminal leaflet shape (bambara groundnut, descriptors 2000)** — `CO_366:0000055` TLfltSh_E_1to5 (trait CO_366:0000052 Terminal leaflet shape; nominal) — candidate; CO includes a 5th state vs key 1-4+99 — compare
- **Colour of fully expanded terminal leaflet (bambara groundnut, 2000)** — `CO_366:0000047` TLfltCol_E_1to4 (trait CO_366:0000044 Terminal leaflet colour; nominal) — candidate; verify 99 handling
- **Stem hairiness (bambara groundnut, descriptors 2000)** — `CO_366:0000031` StmHair_E_0to9 (trait CO_366:0000028 Stem hairiness; ordinal density) — candidate related; CO 0-9 density grades vs key 0/3/7 states must be mapped by reviewer, not assumed
- **Days from sowing to first flowering (bambara groundnut, 2000)** — no days-to-first-flowering candidate asserted from CO_366 date/duration flowering-time variables (different events: first/50% dates) — verify in index before any claim
- **Pod shape (bambara groundnut, descriptors 2000)** — `CO_366:0000059` PSh_E_1to5 (trait CO_366:0000056 Pod shape; nominal) — candidate; confirm one-seeded-pod basis and 99 handling
- **Pod colour (bambara groundnut, descriptors 2000)** — `CO_366:0000063` PCol_E_1to6 (trait CO_366:0000060 Pod colour; nominal) — candidate; compare state lists
- **Pod texture (bambara groundnut, descriptors 2000)** — `CO_366:0000051` Ptext_E_1to4 (trait CO_366:0000048 Pod texture; nominal) — candidate exact pending review
- **Seed shape (bambara groundnut, descriptors 2000)** — `CO_366:0000043` SdSh_E_1to3 (trait CO_366:0000040 Seed shape; nominal) — candidate; CO 3-state vs key round/oval+99 — compare
- **Seed testa pure colour, no eye pattern (bambara groundnut, 2000)** — `CO_366:0000308` SdCol_E_1to9 (trait CO_366:0000305 Seed colour; nominal) — candidate related only; CO single colour variable cannot represent the three source subgroups (pure / pure+eye / mixed) without a reviewed mapping
- **Plant spread (bambara groundnut, descriptors 2000)** — `CO_366:0000160` PlntSpread_M_cm (trait CO_366:0000158 Plant spread; cm numerical) — candidate exact pending review
- **Nodulation capacity (bambara groundnut, descriptors 2000)** — `CO_366:0000035` NoduCap_E_0to9 (trait CO_366:0000032 Nodulation capacity; ordinal) — candidate related; CO 0-9 grades vs key 0/3/7 states need reviewer grade mapping
- **Pods per plant (bambara groundnut, descriptors 2000)** — no candidate found in local CO_366 index by name/entity search (2026-12-14)


## PACK-EXPAND-022 candidate additions (2026-12-22)

Candidate variable-level lookups for the ten 2000 vegetative evaluation descriptors added by PACK-EXPAND-022 (8.1.1-8.1.6, 8.1.10-8.1.13). Searches were made against the tracked local CO_366 workbook (`scientific-library/resources/CO_366.xlsx`, sha256 `94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe`) by variable/trait/method/scale names and descriptions only; no CO text was copied and no mapping or equivalence is accepted. Every entry is a candidate check requiring human review.

- **Peduncle length [mm] (8.1.1)** - `CO_366:0000206` PedLng_M_mm (trait CO_366:0000204 Peduncle length; method CO_366:0000205 Peduncle length - Measurement; scale mm numerical) - candidate related; stage open flower and sample of two peduncles of five healthy plants match, but the workbook method description says "Measure the banner length" despite the peduncle trait/method names, so resolve the text discrepancy before any equivalence claim.
- **Number of flowers per peduncle (8.1.2)** - `CO_366:0000180` PedFlwN_Ct_flw (trait CO_366:0000177 Flower number per peduncle; method CO_366:0000178 Flower number - Counting; scale flower numerical) - candidate related; workbook method is a generic flower count without the descriptor's 10 peduncles from 8.1.1 or open-flower stage; confirm sampling design.
- **Number of leaves (8.1.3)** - `CO_366:0000197` PlntLfN_Ct_lf (trait CO_366:0000194 Leaf number per plant; method CO_366:0000195 Leaf number - Counting; scale leaf numerical) - candidate; workbook method text matches two weeks after first flowering and average of 10 plants, while the leaf-counting unit remains undefined in both sources.
- **Terminal leaflet length [mm] (8.1.4)** - `CO_366:0000224` TLfltLng_M_mm (trait CO_366:0000222 Terminal leaflet length; method CO_366:0000223 Terminal leaflet length - Measurement; scale mm numerical) - candidate; method text matches 10 weeks after planting, three leaves at fourth node of five healthy plants; the sample-design and measurement-endpoint ambiguities remain.
- **Terminal leaflet width [mm] (8.1.5)** - `CO_366:0000227` TLfltWid_M_mm (trait CO_366:0000225 Terminal leaflet width; method CO_366:0000226 Terminal leaflet width - Measurement; scale mm numerical) - candidate; method text matches, but width axis/endpoints are not defined in either source.
- **Petiole length [mm] (8.1.6)** - `CO_366:0000209` PetioLng_M_mm (trait CO_366:0000207 Petiole length; method CO_366:0000208 Petiole length - Measurement; scale mm numerical) - candidate; method text matches 10 weeks after planting, three leaves at fourth node of five healthy plants; petiole endpoints and sample design need declaration.
- **Internode length [mm] (8.1.10)** - `CO_366:0000203` IntNodeLng_M_mm (trait CO_366:0000201 Internode length; method CO_366:0000202 Internode length - Measurement; scale mm numerical) - candidate related; workbook method text matches 10 weeks after planting and fourth internode of three longest stems of five healthy plants, but the workbook Growth stage field reads "Harvest", conflicting with the 10-weeks timing; resolve before any equivalence claim.
- **Number of nodes per stem (8.1.11)** - `CO_366:0000231` StmNodeN_Ct_node (trait CO_366:0000228 Node number per stem; method CO_366:0000229 Node number - Counting; scale node numerical) - candidate; workbook method text matches harvest and average of three stems of five healthy plants, while stem sampling design remains undefined.
- **Number of branches per stem (8.1.12)** - `CO_366:0000154` StmBrnchN_Ct_brnch (trait CO_366:0000151 Branch number per stem; method CO_366:0000152 Branch number - Counting; scale branch numerical) - candidate; workbook method text matches harvest and average of three stems of five healthy plants, while branch definition remains undefined.
- **Number of stems per plant (8.1.13)** - `CO_366:0000243` PlntStmN_Ct_stm (trait CO_366:0000240 Stem number per plant; method CO_366:0000241 Stem number - Counting; scale stem numerical) - candidate; workbook method text matches harvest and average of five healthy plants, while stem definition and partition from branches per stem remain undefined.
