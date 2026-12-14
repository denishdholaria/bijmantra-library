# Crop Ontology CO_338 — independently verified individual terms

Publisher term pages accessed 2026-12-10:
- [Trait `CO_338:0000053` — Variety group](https://cropontology.org/term/CO_338:0000053): morphological, type including desi/kabuli/intermediate.
- [Method `CO_338:0000129` — Variety group - Method](https://cropontology.org/term/CO_338:0000129): estimation by visual assessment.
- [Scale `CO_338:0000130` — variety group scale](https://cropontology.org/term/CO_338:0000130): nominal category 1 desi, 2 kabuli, 3 intermediate.
- [Variable `CO_338:0000290` — `VGRP_Est_1to3`](https://cropontology.org/term/CO_338:0000290): publisher-listed combination; recommended, context characterization of a genotype, affiliated ICRISAT.

These are **original publisher term identifiers**; local stable UUIDs are not replacements. Live site pages do not establish a frozen immutable ontology release nor a project-wide redistribution licence. All other possible Crop Ontology matches, including flowering, disease and yield terms, are **not authenticated here**.

## Historic DUS incompatibility
The Indian 2007 guideline, characteristic 20, encodes desi=1 and kabuli=3. CO uses desi=1, kabuli=2, intermediate=3. **Same code 3 has a different biological meaning.** An explicit, reviewed value translation is needed even when desi/kabuli names appear similar. Do not reinterpret a historical score `3` as intermediate. The current Indian 2026 table remains unverified.

## Freeze gate
Before product integration obtain downloadable ontology release, term identity/version status, licensing text, method text, variable links and editor/publisher provenance; pin release and review any subsequent changes.

## PACK-EXPAND-007 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Stem/foliage pigmentation (chickpea, key descriptors)** — `CO_338:0000302` PLPIG_Est_1to3 (trait CO_338:0000015 Plant pigmentation) — candidate related; CO 1-3 category scale vs key states 1,3,5,7,9 must be compared before any verdict
- **Days to 50% flowering (chickpea, key descriptors)** — `CO_338:0000279` DFTFL_Count_day (trait CO_338:0000043 Days to 50% flowering) and CO_338:0000280 (Time to flowering) — candidates related; confirm origin (sowing vs first rain) and threshold in CO method text
- **Days to maturity (chickpea, key descriptors)** — `CO_338:0000281` TimMat_Count_day (trait CO_338:0000044 Time to maturity) — candidate related; confirm 90%-yellow criterion and origin in CO method text
- **Seeds per pod (chickpea, key descriptors)** — `CO_338:0000286` SDPD_Comp_sdpod (trait CO_338:0000005 Seeds per pod) — candidate exact pending review; confirm 10x5 sampling in CO method text
- **Flower colour (chickpea, key descriptors)** — `CO_338:0000269` FLCOL_Est_1to5 (trait CO_338:0000017 Flower color) — candidate related; CO 1to5 scale vs key 1-7 RHS classes must be compared state-by-state
- **Pods per plant (chickpea, key descriptors)** — `CO_338:0000285` PDPL_Comp_PodPlnt (trait CO_338:0000004 Pods per plant) — candidate; fertile-pods variant CO_338:0000301 and pod-number CO_338:0000358 are related variants — confirm basis (all vs fertile pods) before verdict
- **Seed shape (chickpea, key descriptors)** — `CO_338:0000296` SDSHP_Est_1to3 (trait CO_338:0000019 Seed shape) — candidate exact pending review
- **Seed testa texture (chickpea, key descriptors)** — no candidate found in local CO_338 workbook by testa search (2026-12-14; seed-colour variable CO_338:0000288 is a different trait) — none-found for texture
- **Seed colour (chickpea, key descriptors)** — `CO_338:0000288` SDCOL_Est_1to21 (trait CO_338:0000020 Seed color) — candidate exact pending review; confirm RHS code alignment state-by-state
- **Growth habit by branch angle (chickpea, key descriptors)** — `CO_338:0000287` GRH_Est_1to5 (trait CO_338:0000011 Growth habit) — candidate exact pending review; confirm angle-at-pod-filling basis in CO method text
- **Primary branches per plant (chickpea, key descriptors)** — `CO_338:0000329` APBR_Av_brnch (Apical primary branches number per plant) is a DIFFERENT branch position (apical vs basal) — related only, not asserted for basal count (2026-12-14)
- **Plant canopy height (chickpea, key descriptors)** — `CO_338:0000270` PLHGT_Av_cm (Plant height) and CO_338:0000309 CH_Comp_cm (Canopy height) — candidates related; confirm canopy endpoint/stage alignment before any verdict
