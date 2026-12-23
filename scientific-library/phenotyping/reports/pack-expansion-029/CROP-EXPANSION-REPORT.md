# PACK-EXPAND-029 crop expansion report — remaining oat primary-grain descriptors

**Mission:** PACK-EXPAND-029 (add the final 6 unused oat primary-grain
descriptors from UPOV TG/20/11, reusing existing pack source 01).
**Starting commit (main):** `034f27573698be5513b0e853e016ef0891d545c2`
(PACK-EXPAND-028).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| oat | 16 trait slugs / 64 records | 6 traits / 24 records | 22 trait slugs / 88 records |

Every pre-existing record is byte-unchanged (64 record files, including every
earlier lock hash); the 24 new records form trait–method–scale–variable chains
appended at ID/file suffixes 65–88. No new source file was added and the
source metadata file is byte-unchanged; all new records cite existing source 01
(*Guidelines for the Conduct of Tests for Distinctness, Uniformity and
Stability: Oats TG/20/11*, UPOV, 2018-10-30). Oat now covers all 22 of the 22
characteristics of the TG/20/11 Table of Characteristics.
Programme totals on this commit: **45 packs, 3,714 records, 158 source files,
0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Oats TG/20/11* |
| Publisher | International Union for the Protection of New Varieties of Plants (UPOV) |
| Release | TG/20/11, 2018-10-30 |
| Pack source | `sources/01-source.json` (existing; byte-unchanged) |
| URL | `https://www.upov.int/documents/d/upov/tg-documents-en-tg020.pdf` |
| PDF SHA-256 | `6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4` |
| Retrieval | Local 30-page copy re-verified 2026-12-23 against source 01's recorded SHA-256; match confirmed |
| Access | Full original text read; Table of Characteristics printed pp.13–14 and Explanations 8.1/8.2 printed pp.15–18. The six 029 selections are on printed pp.13–14; key (a) p.15; Ad. 16–19 and Ad. 21 p.18; no Ad. 20 printed |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with characteristic and printed-page locators are recorded.
No PDF, table, figure or long quotation is committed.

## Additions

All six new traits use namespace `bm-oat-wave3`, ID prefix
`c3500001-0000-4000-8000-`, local-code token `-upov20-`, source id
`c3500000-0000-4000-8000-000000000001`, `source_release: "TG/20/11, 2018-10-30"`
and accessed date `2026-12-23`.

| Char. | Printed characteristic (English) | Trait slug | Domains | Type / method / key / stage | Scale | Table page; explanation |
| --- | --- | --- | --- | --- | --- | --- |
| 16 | Primary grain: hairiness of back of lemma (only for varieties with Seed: color of lemma: brown or black) | `primary-grain-lemma-back-hairiness-upov20` | morphology | QL, VG\|A, (+), key (a), stages 80-92 | nominal `[1, 9]` | p.13; key (a) p.15, Ad. 16 p.18 |
| 17 | Primary grain: hairiness of base | `primary-grain-base-hairiness-upov20` | morphology | QN, VG\|A, (+), key (a), stages 80-92 | ordinal `[1, 3, 5]` | p.13; key (a) p.15, Ad. 17 p.18 |
| 18 | Primary grain: length of basal hairs | `primary-grain-basal-hair-length-upov20` | morphology | QN, VG\|A, (+), key (a), stages 80-92 | ordinal `[1, 3, 5]` | p.13; key (a) p.15, Ad. 18 p.18 |
| 19 | Primary grain: frequency of awns | `primary-grain-awn-frequency-upov20` | morphology | QN, VG\|B, (+), key (a), stages 80-92 | ordinal `[1, 3, 5]` | p.13; key (a) p.15, Ad. 19 p.18 |
| 20 | Primary grain: length of lemma | `primary-grain-lemma-length-upov20` | morphology | QN, MG\|A/MS\|A, no (+), key (a), stage 92 | ordinal `[1, 3, 5, 7, 9]` | p.14; key (a) p.15, no Ad. 20 printed |
| 21 | Primary grain: length of rachilla | `primary-grain-rachilla-length-upov20` | morphology | QN, VG\|A, (+), key (a), stage 92 | ordinal `[1, 3, 5]` | p.14; key (a) p.15, Ad. 21 p.18 |

The 16 pre-existing oat traits cover characteristics 1, 2, 3, 4, 5, 6, 7, 8,
9, 10, 11, 12, 13, 14, 15 and 22. Oat now covers all 22 characteristics of the
TG/20/11 Table of Characteristics; none remain unused.

## Scale and method semantics

- **Encoding counts.** Five new QN characteristics (chars. 17, 18, 19, 20 and
  21) are encoded `scale_type: ordinal` with the printed grouped values
  exactly as printed: 1, 3, 5 for chars. 17, 18, 19 and 21, and 1, 3, 5, 7, 9
  for char. 20. One new QL characteristic (char. 16) is encoded
  `scale_type: nominal` with `allowed_values: [1, 9]` exactly as printed
  (1 absent, 9 present); do not recode to 0/1 or collapse it in pooling. No
  measurement unit, numeric threshold, hair-count or density cut-off,
  hair-length millimetre, awn-count/percentage cut-off, lemma/rachilla length
  threshold, minimum, maximum or extra state is invented.
- **Key (a): *Avena sativa* L. only (chars. 16–21).** Key (a) printed in
  Explanations 8.1 p.15 restricts observations to *Avena sativa* L. only. The
  pack taxon also names *Avena nuda* L.; species must be declared and these
  variables must not be applied to *A. nuda* without a separate sourced method.
- **Conditional char. 16.** Char. 16 is printed only for varieties with
  Seed: color of lemma brown or black (characteristic 1); Ad. 16 p.18 repeats
  the condition and diagrams states 1 absent and 9 present. Record the
  underlying lemma colour and do not apply char. 16 to varieties with white or
  yellow lemma.
- **Stages, Ad. notes and asterisks.** Chars. 16–19 are recorded at stages
  80-92; chars. 20–21 at stage 92. Ad. 16 p.18 diagrams states 1/9; Ad. 17
  p.18 diagrams states 1/3/5 (absent or weak, medium, strong); Ad. 18 p.18
  diagrams states 1/3/5 (short, medium, long); Ad. 19 p.18 directs observing
  the mean number of awned grains in the panicle (states 1/3/5 absent or low,
  medium, high); Ad. 21 p.18 diagrams states 1/3/5 (short, medium, long). Char.
  20 prints no (+) and no individual Ad. 20 is printed; it is assessed at stage
  92 with states 1/3/5/7/9 (very short, short, medium, long, very long). None
  of chars. 16–21 is asterisked (*) in the Table of Characteristics.
- **Distinct descriptors.** Keep hairiness of the back of the lemma (char. 16),
  hairiness of the base (char. 17) and length of basal hairs (char. 18)
  distinct from each other, from seed lemma colour (char. 1) and from
  primary-grain lemma glaucosity (char. 12). Keep awn frequency (char. 19),
  lemma length (char. 20) and rachilla length (char. 21) distinct from each
  other and from glume length (char. 11), plant length (char. 13), panicle
  length (char. 14) and glume glaucosity (char. 9).
- **Grouped states only.** Do not convert states to numeric hair counts,
  hair densities or millimetres, awn counts or percentages, lemma/rachilla
  length cut-offs or units, or growth-stage durations without a declared
  measurement and sample basis; retain measured values alongside states where
  taken. Declare species, sample number, grain/panicle sampling, grain
  position, viewing conditions, magnification if used, measurement method if
  measured and scoring basis.

## CO_350 cross-references

The tracked local oat workbook `scientific-library/resources/CO_350.xlsx`
contains 328 variables / 211 unique traits. All rows were inspected on
2026-12-23 for the six new characteristics. Searches for `hair`, `awn`,
`lemma`, `rachilla`, `glume`, `basal`, `pubesc`, `trichome` and `beard`
returned no matching variable, trait name or description. No exact or
compatible candidate was accepted and no mapping was accepted:

- **Primary grain hairiness of back of lemma (char. 16):** no hairiness/lemma
  candidate found. Nearest terms `CO_350:0000183` GrCol_E_1-10_colscale (trait
  `CO_350:0000069` Grain color; ordinal 1–10 grain color scale with printed
  categories such as 1 white, 2 cream, 3 light tan, 6 yellow, 10 black) and
  `CO_350:0005053` HC_E_HCS (trait `CO_350:0005414` Hull color; same ordinal
  colour scale) describe grain/hull colour, not hairiness of the lemma back,
  and do not share key (a), QL 1/9 states or stage 80-92 — incompatible.
- **Primary grain hairiness of base (char. 17):** no hair/base candidate
  found; groat/kernel dimension and colour terms measure other organs or
  properties rather than base hairiness grouped absent or weak/medium/strong
  (1/3/5) at stages 80-92 under key (a) — none-found.
- **Primary grain length of basal hairs (char. 18):** no basal-hair candidate
  found; nearest dimension variables `CO_350:0000468` (PGrtLn_M_mm2),
  `CO_350:0000470` (SGrtLn_M_mm2) and `CO_350:0000472` (TGrtLn_M_mm2), trait
  `CO_350:0000129` Groat length (scale mm2), and `CO_350:0000411` (PKLn_M_mm),
  `CO_350:0000413` (SKLn_M_mm) and `CO_350:0000415` (TKLn_M_mm), trait
  `CO_350:0000138` Kernel length (scale mm), measure groat/kernel dimensions,
  not basal-hair length states short/medium/long (1/3/5) at stages 80-92 —
  incompatible.
- **Primary grain frequency of awns (char. 19):** no awn candidate found;
  nearest panicle count variables `CO_350:0005054` KPS_M_ks (trait
  `CO_350:0005415` Kernels per spikelet; scale kernels/spikelet) and
  `CO_350:0005057` SPP_M_sp (trait `CO_350:0005418` Spikelets per panicle;
  scale spikelets/panicle) count other structures rather than frequency of
  awns on the primary grain or the Ad. 19 panicle mean of awned grains —
  incompatible.
- **Primary grain length of lemma (char. 20):** no lemma candidate found;
  nearest terms are the same groat/kernel dimension variables (traits
  `CO_350:0000129` Groat length and `CO_350:0000138` Kernel length), plus
  Groat width trait `CO_350:0000133` (e.g. variables `CO_350:0000405`
  PGrtWd_M_mm and `CO_350:0000407` SGrtWd_M_mm) and Groat/kernel ratio trait
  `CO_350:0000134` (e.g. variables `CO_350:0000444` PGrtKR_C_mm_per_mm and
  `CO_350:0000446` SGrtKR_C_mm_per_mm), which describe dehulled groat/kernel
  dimensions or ratios rather than lemma length grouped 1/3/5/7/9 at stage 92
  under key (a), where char. 20 has no (+) and no Ad. 20 is printed —
  incompatible.
- **Primary grain length of rachilla (char. 21):** no rachilla candidate
  found; nearest groat/kernel length variables measure different organs, not
  rachilla length states short/medium/long (1/3/5) at stage 92 under key (a) —
  incompatible.

Full notes are appended in
`scientific-library/phenotyping/crops/oat/0.1.0/ONTOLOGY-CROSSWALK.md`.
No mapping was fabricated and no equivalence is claimed.

## Legacy and prior-mission metadata

Records 01–16 (Wave 3 pending-packs) use short locators without a PDF SHA and
`source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use full PDF SHA-256
locators, `source_release: "TG/20/11, 2018-10-30"` and accessed date
`2026-12-14`. All 64 remain byte-unchanged, including those legacy locators
and earlier lock values. New 029 records use full SHA-256 locators,
`source_release: "TG/20/11, 2018-10-30"`, accessed date `2026-12-23` and
`-upov20-` local-code tokens.

## What was not done

- No field trial, physical measurement or independent re-measurement was
  performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was accepted; CO_350 was inspected locally and
  found incompatible/none-found for all six additions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
