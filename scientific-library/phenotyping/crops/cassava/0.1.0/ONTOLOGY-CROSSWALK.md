# Cassava pack ↔ Crop Ontology CO_334 — candidate cross-references (unapproved)

Candidates only; no exact equivalence claimed.

## Dry matter %
- `CO_334:0000092 DMCt_Comp_r (trait CO_334:0000447 Root Dry Matter Content, scale Numerical)`
- `CO_334:0000160 DMCt_Est_kg (trait CO_334:0000447 Root Dry Matter Content, scale Numerical)`
- `CO_334:0000163 spgrv (trait CO_334:0000447 Root Dry Matter Content, scale Numerical)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Fresh storage root weight
- `CO_334:0000012 RtWt_Wgh_kg (trait CO_334:0000493 Storage root weight, scale Numerical)`
- `CO_334:0000019 RtLng_VisScg_1to7 (trait CO_334:0000492 Storage Root Size, scale Ordinal)`
- `CO_334:0000020 RtShp_VisClsn_1to6 (trait CO_334:0000491 Storage Root Shape, scale Nominal)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Harvest index
- No CO trait found by name search in supplied workbook — candidate: none (recorded, not invented).

## HCN content
- `CO_334:0000076 RtCyanCt_Enz_1to3 (trait CO_334:0000502 Tuberous root cyanide content, scale Ordinal)`
- `CO_334:0000091 RtCyanCt_Picrate_1to9 (trait CO_334:0000502 Tuberous root cyanide content, scale Ordinal)`
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## PACK-EXPAND-002 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict. CO_334 workbook (supplied snapshot) searched by name/entity; snapshot-master-3678b89 variables.tsv.gz contains IDs/classes without names locally, so snapshot-only variables could not be name-searched — recorded as a limitation.

- **Leaf retention (cassava, Fukuda et al. 2010 desc. 3 + Annex I)** — `CO_334:0000048` LfRet_VisSc_1to7 (trait CO_334:0000396 Leaf retention; 7 pt. scale) — related only, NOT exact: CO 1to7 grading vs Fukuda 1-5 (plan trap); CO_334:0000224 (1to9) and percentage variants CO_334:0000251-0000255 are also different scales
- **Plant height at harvest (cassava, Fukuda et al. 2010 desc. 28)** — `CO_334:0000018` PlntH_Meas_cm (trait CO_334:0000432 Plant Height; cm) — candidate; confirm harvest timing and plant basis in CO method text. Stem-height variants CO_334:0000123 (with leaf) / CO_334:0000125 (without leaf) are different variables
- **Height to first branching (cassava, Fukuda et al. 2010 desc. 29)** — `CO_334:0000106` BrnchHt_Meas_cm (trait CO_334:0000293 Branch height; cm) — candidate related; confirm first-branching definition and 0=none handling in CO method text (CO_334:0000139 is a 0to3 visual variant, different)
- **Storage root specific gravity (cassava, Fukuda et al. 2010 Annex II)** — `CO_334:0000163` spgrv (trait CO_334:0000447 Root Dry Matter Content; scale listed as 'g') — related only / mismatch: CO files specific gravity under the dry-matter trait with an unclear unit — compare before any verdict; air/water weight variables CO_334:0000157/0000158 are derivation inputs, different variables
- **Storage root starch content percentage (cassava, Fukuda et al. 2010 Annex II)** — `CO_334:0000071` StrchCt_Est_pct (trait CO_334:0000474 Starch Content; pct) — candidate related; confirm whether the CO method is SG-derived (as here) or assay-based before any verdict; gari starch CO_334:0000238 is a different product
- **Storage root dry matter percentage v2 (SG-derived)** — `CO_334:0000160` DMCt_Est_kg (trait CO_334:0000447 Root Dry Matter Content; 'dry matter content by specific gravity method') — candidate for the v2 SG-derived variable; scale listed as kg in workbook — compare units/formula before any verdict; CO_334:0000092 (ratio computation) is a different variant

## PACK-EXPAND-013 candidate additions (2026-12-15)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Petiole colour (cassava, Fukuda descriptors)** — no candidate verdict asserted in this wave: local CO_334 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Shape of central leaflet (cassava, Fukuda descriptors)** — no candidate verdict asserted in this wave: local CO_334 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Growth habit of stem (cassava, Fukuda descriptors)** — no candidate verdict asserted in this wave: local CO_334 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Number of storage roots per plant, grouped (cassava, Fukuda descriptors)** — no candidate verdict asserted in this wave: local CO_334 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Root shape (cassava, Fukuda descriptors)** — no candidate verdict asserted in this wave: local CO_334 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Postharvest deterioration score (cassava, Fukuda annex protocol)** — no candidate verdict asserted in this wave: local CO_334 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
