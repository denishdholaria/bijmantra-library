# Oat pack ↔ Crop Ontology CO_350 — candidate cross-references (unapproved)

Workbook index: `external-sources/oat-co_350/`. Candidates only; no exact equivalence claimed.

## Time of panicle emergence / heading
- `CO_350:0000242` HdDays_C_days (trait CO_350:0000012 Heading time; scale Numerical)
- `CO_350:0000270` Hdate_M_Jday (trait CO_350:0000012 Heading time; scale Date)
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Plant length/height
- `CO_350:0000232` PH_M_cm (trait CO_350:0000021 Plant height; scale Numerical)
- `CO_350:0000234` PlntHtLig_M_cm (trait CO_350:0000021 Plant height; scale Numerical)
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Panicle length
- `CO_350:0005056` PL_M_cm (trait CO_350:0005417 Panicle length; scale Numerical)
- Assessment: candidate only — confirm method/scale/stage from CO method text before any verdict.

## Grain husk/covering
- No CO trait found by name search in supplied workbook — candidate: none (recorded, not invented).

## PACK-EXPAND-003 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Seed colour of lemma (oat, UPOV TG/20/11 char. 1)** — `CO_350:0005053` HC_E_HCS (trait CO_350:0005414 Hull color) and `CO_350:0000183` GrCol_E_1-10 (trait CO_350:0000069 Grain color) — related only: CO_350 is an agronomic/breeding ontology without UPOV lemma-colour states; 1-10 colour scales vs UPOV 1-4 must not be merged without a reviewed mapping
- **Plant growth habit (oat, UPOV TG/20/11 char. 2)** — `CO_350:0005052` GH_E_0to9 (trait CO_350:0005413 Growth habit; 0-9 rating scale) — candidate related; CO 0-9 rating vs UPOV notes 1/3/5/7/9 and tillering stage must be compared before any verdict
- **Lowest leaves sheath hairiness (oat, UPOV TG/20/11 char. 3)** — no candidate found in local CO_350 workbook by sheath/hairiness search (2026-12-14) — none-found (CO_350 trait list contains no sheath-hairiness trait)
- **Leaf blade margin hairiness (oat, UPOV TG/20/11 char. 4)** — no candidate found in local CO_350 workbook by hairiness/margin search (2026-12-14) — none-found
- **Frequency of recurved flag leaves (oat, UPOV TG/20/11 char. 5)** — no candidate found in local CO_350 workbook by recurved/flag-leaf search (2026-12-14; flag hits are height/date/rust variables) — none-found
- **Stem uppermost node hairiness (oat, UPOV TG/20/11 char. 7)** — no candidate found in local CO_350 workbook by hairiness/node search (2026-12-14) — none-found
- **Flag leaf sheath glaucosity (oat, UPOV TG/20/11 char. 8)** — no candidate found in local CO_350 workbook by glaucosity/wax search (2026-12-14) — none-found
- **Glume glaucosity (oat, UPOV TG/20/11 char. 9)** — no candidate found in local CO_350 workbook by glaucosity/glume search (2026-12-14) — none-found
- **Panicle branch attitude (oat, UPOV TG/20/11 char. 10)** — no candidate found in local CO_350 workbook by panicle-branch/attitude search (2026-12-14) — none-found
- **Glume length (oat, UPOV TG/20/11 char. 11)** — no candidate found in local CO_350 workbook by glume-length search (2026-12-14) — none-found
- **Primary grain lemma glaucosity (oat, UPOV TG/20/11 char. 12, A. sativa only)** — no candidate found in local CO_350 workbook by glaucosity/lemma search (2026-12-14) — none-found
- **Seasonal type (oat, UPOV TG/20/11 char. 22)** — no seasonal-type candidate in local CO_350 workbook (2026-12-14); winter-survival/stress traits (e.g. CO_350:0000030 Winter survival) measure hardiness/damage, explicitly a different concept per Ad. 22 — none-found for seasonal type

## PACK-EXPAND-029 candidate additions (2026-12-23)

Full local oat workbook `CO_350.xlsx` (328 variables / 211 traits) inspected on 2026-12-23. No mapping accepted. Searches for hair, awn, lemma, rachilla, glume, basal, pubescence, trichome and beard returned no matching variable, trait name or description. Candidate references below are recorded as none-found/incompatible only; no exact equivalence is claimed.

- **Primary grain hairiness of back of lemma (oat, UPOV TG/20/11 char. 16, brown/black lemma only, A. sativa only)** — no hairiness/lemma/back candidate found; nearest terms `CO_350:0000183` GrCol_E_1-10_colscale (trait `CO_350:0000069` Grain color, 1-10 ordinal colour) and `CO_350:0005053` HC_E_HCS (trait `CO_350:0005414` Hull color, 1-10 ordinal colour) measure colour only, not hairiness of the lemma back, and do not share key (a), QL 1/9 states or stage 80-92 — incompatible / none-found
- **Primary grain hairiness of base (oat, UPOV TG/20/11 char. 17, A. sativa only)** — no hair/base candidate found; nearest groat/kernel dimensions and colour terms measure other organs or properties rather than base hairiness grouped as absent or weak/medium/strong (1/3/5) at stages 80-92 under key (a) — none-found
- **Primary grain length of basal hairs (oat, UPOV TG/20/11 char. 18, A. sativa only)** — no basal-hair candidate found; nearest dimension variables `CO_350:0000468`/`CO_350:0000470`/`CO_350:0000472` (trait `CO_350:0000129` Groat length) and `CO_350:0000411`/`CO_350:0000413`/`CO_350:0000415` (trait `CO_350:0000138` Kernel length) measure groat/kernel dimensions, not basal-hair length states short/medium/long (1/3/5) at stages 80-92 — incompatible / none-found
- **Primary grain frequency of awns (oat, UPOV TG/20/11 char. 19, A. sativa only)** — no awn candidate found; nearest panicle count variables `CO_350:0005054` (trait `CO_350:0005415` Kernels per spikelet) and `CO_350:0005057` (trait `CO_350:0005418` Spikelets per panicle) count other structures rather than frequency of awns on the primary grain or the Ad. 19 panicle mean of awned grains — incompatible / none-found
- **Primary grain length of lemma (oat, UPOV TG/20/11 char. 20, A. sativa only)** — no lemma candidate found; nearest dimension variables `CO_350:0000468`/`CO_350:0000470`/`CO_350:0000472` (trait `CO_350:0000129` Groat length) and `CO_350:0000411`/`CO_350:0000413`/`CO_350:0000415` (trait `CO_350:0000138` Kernel length), plus Groat width trait `CO_350:0000133` and Groat/kernel ratio trait `CO_350:0000134`, describe dehulled groat/kernel dimensions or ratios rather than lemma length grouped 1/3/5/7/9 at stage 92 under key (a), where char. 20 has no (+) and no Ad. 20 is printed — incompatible / none-found
- **Primary grain length of rachilla (oat, UPOV TG/20/11 char. 21, A. sativa only)** — no rachilla candidate found; nearest groat/kernel length variables `CO_350:0000468`/`CO_350:0000470`/`CO_350:0000472` (trait `CO_350:0000129` Groat length) and `CO_350:0000411`/`CO_350:0000413`/`CO_350:0000415` (trait `CO_350:0000138` Kernel length) measure different organs, not rachilla length states short/medium/long (1/3/5) at stage 92 under key (a) — incompatible / none-found
