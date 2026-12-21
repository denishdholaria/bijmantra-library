# Banana pack ↔ Crop Ontology CO_325 — candidate cross-references (unapproved)

Candidates only; no exact equivalence claimed.

## Pseudostem height
- `CO_325:0000426 PsdHght_E (trait CO_325:0000425 Pseudostem height, scale Ordinal)`
- `CO_325:0000159 PStmHt_M1_cm (trait CO_325:0000009 Plant height, scale Numerical)`
- `CO_325:0000308 PStmHt_M2_cm (trait CO_325:0000307 Plant height to neck of peduncle, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Fruit length
- `CO_325:0000484 FrtLngth_M_1to5 (trait CO_325:0000482 Fruit length, scale Ordinal)`
- `CO_325:0000483 FrtLngth_M_cm (trait CO_325:0000482 Fruit length, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Crop cycle/days
- `CO_325:0000186 PlntgDisTim_Comp_d (trait CO_325:0000084 Time from start of crop cycle to first external disease symptoms caused by Fusarium wilt, scale Duration)`
- `CO_325:0000382 AnCrpCyclPrp_Comp_CrpCclY (trait CO_325:0000381 Annual crop cycle proportion, scale Numerical)`
- `CO_325:0000158 CropCyc_Comp_d (trait CO_325:0000006 Plant crop cycle, scale Duration)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Bunch weight
- `CO_325:0000169 BnchWt_M_kg (trait CO_325:0000033 Bunch weight, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## PACK-EXPAND-004 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Peduncle hairiness (banana, key descriptors)** — no candidate found in local CO_325 workbook by peduncle-hairiness/hairiness search (2026-12-14; peduncle hits are height/weight variables) — none-found
- **Bunch position (banana, key descriptors)** — `CO_325:0000439` BnchPst_Estm_1to5 (trait CO_325:0000438 Bunch position) — candidate exact pending review; confirm CO state meanings match key 1-5
- **Bunch shape (banana, key descriptors)** — `CO_325:0000441` BnchShp_Estm_1to5 (trait CO_325:0000440 Bunch shape; 1to5 scale) — candidate related; CO 5-category scale vs key 6 states (two cylindrical ratio classes) must be compared state-by-state
- **Number of fruits on second hand, grouped (banana, key descriptors)** — no direct candidate: CO_325:0000481 is fruits on the MID hand (different hand) and CO_325:0000325 is average fingers per hand — related only, do not merge with the second-hand grouped class
- **General fruit shape (banana, key descriptors)** — CO_325:0000486/0000487 are fruit CURVE shape (trait CO_325:0000485) — related only, different attribute (curve vs general outline/ratio classes); no general-shape candidate asserted from those variables
- **Fruit apex (banana, key descriptors)** — `CO_325:0000489` FrtApxPt_Est_1to5 (trait CO_325:0000488 Fruit apex point) — candidate exact pending review; confirm state meanings match key 1-5
- **Remains of flower relicts at fruit apex (banana, key descriptors)** — `CO_325:0000491` FrtApxFlwRlt_Est_1to4 (trait CO_325:0000490 Remains of flower relicts at fruit apex) — candidate; 1to3 variant CO_325:0000492 is a coarser scale — prefer 1to4 alignment check
- **Predominant taste (banana, key descriptors)** — no candidate asserted: CO_325 pulp-taste variables (smashed/unsmashed acceptability scores, sweetness/sourness scales) measure acceptability/chemistry-style attributes, not the key predominant-taste classes — related only (2026-12-14)
- **Number of hands (banana, key descriptors)** — `CO_325:0000170` BnchHndNum_Ct_Hnd (trait CO_325:0000036 Number of hands in bunch; count) and CO_325:0000479 whole-bunch variant — candidates; confirm hand-counting rule (incl. incomplete hands) in CO method text

## PACK-EXPAND-012 candidate additions (2026-12-15)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Pseudostem colour (banana, IPGRI/INIBAP descriptors)** — no candidate verdict asserted in this wave: local CO_325 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Number of suckers (banana, IPGRI/INIBAP descriptors)** — no candidate verdict asserted in this wave: local CO_325 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Leaf blade length, grouped (banana, IPGRI/INIBAP descriptors)** — no candidate verdict asserted in this wave: local CO_325 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review

## PACK-EXPAND-018 candidate additions (2026-12-21)

Candidate variable-level references read from the CO_325 workbook (name/method/scale lookup only; workbook content not copied). Relationships are reviewer candidates only; no exact equivalence is claimed.

- **Planting to shooting (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000156` PlntShtTime_Comp_d (trait CO_325:0000000 Time from planting to shooting; Duration, day; computed from planting and shooting dates) — strong candidate: same interval as descriptor 7.3; verify date definitions and whether shooting is first bract emergence before any verdict.
- **Ratoon crop cycle 2 (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000299` RtnCrpCyc_Comp_d (trait CO_325:0000298 Ratoon crop cycle; Duration, day; harvest-to-harvest computation) — strong candidate: descriptor 7.5 is days between two successive harvests for ratoon cycle 2; confirm cycle indexing matches.
- **Pseudostem girth (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000160` PStmGrth_M_cm (trait CO_325:0000012 Plant circumference 100 cm from the collar; Numerical, cm) — candidate only with unresolved conflict: the CO method name states 75 cm while the trait name states 100 cm and the source requires 1 m from the base. The 75 cm variant `CO_325:0000664` (temp11) is not merged. Verify before any verdict.
- **Height of following ratoon (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000308` PStmHt_M2_cm (trait CO_325:0000307 Plant height to neck of peduncle; cm; shooting) and `CO_325:0000159` PStmHt_M1_cm (trait CO_325:0000009 Plant height; petiole of two youngest leaves; cm; shooting) — related only: both use different landmarks from descriptor 7.8 (base of pseudostem to last leaf axil on the following ratoon) and different growth stages; do not merge.
- **Number of fruits (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000171` BnchFrtNum_Ct_Frt (trait CO_325:0000039 Calculated number of fingers in bunch; Numerical, finger; method says count fingers in bunch) — candidate pending review: the CO trait label says calculated while the method says counting, and the source gives no counting rule. The computation variant `CO_325:0000326` is not merged.
- **Fruit diameter (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000347` FrtDiam_M_mm (trait CO_325:0000233 Finger lateral diameter; Numerical, mm; harvest) — candidate: same unit, but CO specifies the lateral axis while the 1996 source does not state measurement axis; confirm axis and position on the central external fruit of the middle hand. The cm variant `CO_325:0000232` is not merged.
- **Fruit weight (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000336` FrtWtAvg_M_g (trait CO_325:0000335 Average finger weight; Numerical, g; computation) — strong candidate: averaging computation matches descriptor 7.14 (collective hand weight divided by fruit number); confirm peduncle/rachis exclusions. The single-finger measurement `CO_325:0000174` is a different variable and is not merged.
- **Number of living (functional) leaves at flowering (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000569` FnctLeav_Ct_Leaf (trait CO_325:0000066 Number of functional leaves; Numerical, leaf; schedule monthly through shooting and harvest) — candidate related only: CO defines functional as leaves with at least 50% green healthy tissue, which the 1996 source does not state, and CO does not isolate flowering as a timing; confirm threshold and timing. `CO_325:0000901` numFuncLeaves_Count_unitless (Recommended, shooting) is an additional unitless variant, not merged.
- **Number of living (functional) leaves at harvest (banana, IPGRI/INIBAP descriptors)** — `CO_325:0000569` FnctLeav_Ct_Leaf — candidate related only: same threshold and schedule caveats as above; CO's schedule includes the date of harvest but is not a harvest-only protocol.
