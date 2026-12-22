# PACK-EXPAND-025 crop expansion report — apple leaf, flower and fruit descriptors

**Mission:** PACK-EXPAND-025 (add a bounded batch of unused apple leaf, flower
and fruit quantitative descriptors from UPOV TG/14/10, reusing existing pack
source 01).
**Starting commit (main):** `868dcb81a470f221a54e10ec87ed7cbbecb768af`
(PACK-EXPAND-024).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| apple | 28 trait slugs / 112 records | 12 traits / 48 records | 40 trait slugs / 160 records |

Every pre-existing record is byte-unchanged (112 record files, including every
earlier lock hash); the 48 new records form trait–method–scale–variable chains
appended at ID/file suffixes 113–160. No new source file was added and the
source metadata file is byte-unchanged; all new records cite existing source 01
(*Guidelines for the Conduct of Tests for Distinctness, Uniformity and
Stability: Apple TG/14/10*, UPOV, 2023-10-24).
Programme totals on this commit: **45 packs, 3,534 records, 158 source files,
0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Apple TG/14/10* |
| Publisher | International Union for the Protection of New Varieties of Plants (UPOV) |
| Release | TG/14/10 (2023-10-24) |
| Pack source | `sources/01-source.json` (existing; byte-unchanged) |
| URL | `https://www.upov.int/documents/d/upov/tg-documents-en-tg014.pdf` |
| PDF SHA-256 | `905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16` |
| Retrieval | Local 48-page copy re-verified 2026-12-22 against source 01's recorded SHA-256; match confirmed |
| Access | Full original text read; Table of Characteristics printed pp.8–26 and Explanations 8.1–8.2 printed pp.26–35. The twelve 025 selections are on printed pp.10–19; keys p.26; Ad. notes pp.28–30. Printed p.28 was also visually checked for the Ad. 7 diagram |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with characteristic and printed-page locators are recorded.
No PDF, table, figure or long quotation is committed.

## Additions

All twelve new traits use namespace `bm-apple-wave3`, ID prefix
`c3700001-0000-4000-8000-`, local-code token `-upov14-`, source id
`c3700000-0000-4000-8000-000000000001`, `source_release: "TG/14/10 (2023-10-24)"`
and accessed date `2026-12-22`.

| Char. | Printed characteristic (English) | Trait slug | Domains | Type / method / key / stage | Scale | Table page; explanation |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | Leaf blade: length | `leaf-blade-length-upov14` | morphology | QN, MG/VG, key (c), stages 71–77 | ordinal 1–9 | p.10; key (c) p.26, Ad. 7 p.28 |
| 9 | Leaf blade: ratio length/width | `leaf-blade-length-width-ratio-upov14` | morphology | QN, MG/VG, key (c), stages 71–77 | ordinal 1–9 | p.11; key (c) p.26, Ad. 9 p.28 (refers to Ad. 7) |
| 11 | Leaf blade: glossiness | `leaf-blade-glossiness-upov14` | morphology | QN, VG, key (c), stages 71–77 | ordinal 1–3 | p.11; key (c) p.26, no Ad. 11 printed |
| 15 | Leaf: ratio length of leaf blade / length of petiole | `leaf-petiole-length-ratio-upov14` | morphology | QN, MG/VG, key (c), stages 71–77 | ordinal 1–5 | p.12; key (c) p.26, Ad. 15 p.29 (refers to Ad. 7) |
| 16 | Petiole: extent of anthocyanin coloration from base | `petiole-anthocyanin-extent-upov14` | morphology | QN, VG, key (c), stages 71–77 | ordinal 1–5 | p.13; key (c) p.26, no Ad. 16 printed |
| 19 | Flower: position of stigmas relative to anthers | `flower-stigma-position-upov14` | morphology, reproductive | QN, VG, key (d), stages 60–65 | ordinal 1–3 | p.13; key (d) p.26, Ad. 19 p.30 |
| 20 | Flower: anthocyanin coloration at base of filament | `flower-filament-anthocyanin-upov14` | morphology, reproductive | QN, VG, key (d), stages 65–69 | ordinal 1–5 | p.14; key (d) p.26, Ad. 20 p.30 |
| 21 | Young fruit: relative area of over color | `young-fruit-over-colour-area-upov14` | morphology, quality | QN, VG, no key printed, stages 73–74 | ordinal 1–9 | p.14; no key, no Ad. 21 printed |
| 27 | Fruit: ribbing | `fruit-ribbing-upov14` | morphology | QN, VG, key (e), stage 89 | ordinal 1–3 | p.16; key (e) p.26, no Ad. 27 printed |
| 28 | Fruit: crowning at calyx end | `fruit-calyx-crowning-upov14` | morphology | QN, VG, key (e), stage 89 | ordinal 1–3 | p.17; key (e) p.26, no Ad. 28 printed |
| 31 | Fruit: intensity of over color | `fruit-over-colour-intensity-upov14` | quality | QN, VG, keys (e)/(f), stage 89 | ordinal 1–9 | p.18; keys (e)/(f) p.26, no Ad. 31 printed |
| 34 | Fruit: conspicuousness of stripes | `fruit-stripe-conspicuousness-upov14` | quality | QN, VG, key (e), stage 89 | ordinal 1–3 | p.19; key (e) p.26, no Ad. 34 printed |

These twelve are unused characteristics from the same verified UPOV TG/14/10
source. The 28 pre-existing apple traits cover characteristics 1, 22, 23 and
24 (Wave 3 pending-packs); 2, 5, 6, 10, 17, 26, 29, 32, 39, 45, 49 and 50
(PACK-EXPAND-004); and 3, 4, 8, 12, 13, 14, 18, 25, 30, 33, 44 and 51
(PACK-EXPAND-024).

## Scale and method semantics

- **UPOV grouped states only.** All twelve 025 characteristics are QN and are
  encoded `scale_type: ordinal`. `allowed_values` are consecutive integers
  `1..N` exactly as printed, and each value-domain description lists the
  printed state names. No measurement unit, numeric threshold, minimum or
  maximum is invented for any grouped scale.
- **Leaf and petiole chars. 7, 9, 11, 15 and 16** use key (c): fully developed
  leaves from the middle third of vigorous vegetative current-season shoots at
  stages 71–77. Ad. 7 (p.28) is a diagram marking width of leaf blade, length
  of leaf blade and length of petiole; no numeric cut-offs or measurement
  unit are printed. Chars. 9 and 15 refer to Ad. 7 without a separate
  measurement protocol. Retain measured blade length, width, petiole length
  and derived ratios alongside grouped states where taken; do not convert
  grouped states to millimetres or to a numeric ratio without a declared
  measurement.
- **Leaf glossiness (char. 11)** prints no individual explanation Ad. 11. The
  three states are absent or weak, medium and strong; declare lighting,
  viewing angle, leaf position, number of leaves assessed and any reference
  used. No gloss units or reflectance scores are invented.
- **Petiole anthocyanin extent (char. 16)** prints no individual explanation
  Ad. 16. The five states run from absent or very small to very large; declare
  lighting, leaf position, sample number and how the extent from the petiole
  base is scored. No percentage cut-offs or pigment measurements are invented.
- **Flower chars. 19 and 20** use key (d): second or subsequent flowers at the
  start of anther dehiscence. Char. 19 (stages 60–65) has three ordered states
  below, same level and above relative to anthers (Ad. 19 diagram p.30).
  Char. 20 (stages 65–69) has five states from absent or very weak to very
  strong. Ad. 20 also directs observations just after petal drop (p.30);
  key (d) and Ad. 20 timing differ and both are disclosed in the method
  assumptions rather than silently reconciled. Declare the timing used,
  flower position and number of flowers assessed.
- **Young fruit over-colour area (char. 21)** prints no key and is observed on
  young fruit at stages 73–74. It has nine grouped states from absent or very
  small to very large; no individual explanation Ad. 21 is printed. Keep it
  distinct from mature-fruit relative area of over colour (char. 32) and do
  not algebraically map the two scales.
- **Fruit chars. 27, 28, 31 and 34** use key (e): ripe-for-eating fruits at
  stage 89. Chars. 27 (ribbing), 28 (crowning at calyx end) and 34
  (conspicuousness of stripes) each have three states: absent or weak, medium,
  strong. Char. 31 (intensity of over colour) additionally uses key (f): over
  colour is the second colour flush developing over ground colour; it has nine
  states from very light to very dark and prints no absent/not-visible state.
  The source does not state bloom removal for char. 31. Declare lighting,
  viewing conditions, sample number, handling of fruits lacking over colour or
  stripes, and how each attribute is assessed; do not invent stripe counts,
  angles, dimensions, contrast scores or extra states.
- **No individual explanations printed.** The source prints no Ad. 11, 16, 21,
  27, 28, 31 or 34. The method records require declaration of sampling,
  lighting, viewing or assessment conditions rather than inventing protocols.

## Remaining descriptors and rationale

The UPOV TG/14/10 Table of Characteristics lists 51 characteristics. With
40 covered after this mission, 11 remain unused: 35 fruit area of russet
around stalk attachment; 36 fruit area of russet on cheeks; 37 fruit area of
russet around eye basin; 38 fruit number of lenticels; 40 fruit depth of
stalk cavity; 41 fruit calyx eye; 42 fruit depth of eye basin; 43 fruit width
of eye basin; 46 fruit secondary colour of flesh; 47 fruit extent of
secondary colour of flesh; 48 flesh colour distribution of pinkish or reddish
coloration. These were left for a later bounded mission; nothing was removed
or rejected.

Earlier Wave 3 records 01–16 use short locators without a PDF SHA and
`source_release: "2010"`; PACK-EXPAND-004 records 17–64 and PACK-EXPAND-024
records 65–112 use full PDF SHA-256 locators and
`source_release: "TG/14/10 (2023-10-24)"`. All 112 remain byte-unchanged,
including that legacy metadata. New 025 records use full SHA-256 locators,
`source_release: "TG/14/10 (2023-10-24)"`, accessed date `2026-12-22` and
`-upov14-` local-code tokens.

## CO_370 cross-references

The tracked local apple workbook `scientific-library/resources/CO_370.xlsx`
contains 53 variables. All variables were inspected on 2026-12-22 for the
twelve new characteristics. No exact or compatible candidate was found and no
mapping was accepted:

- **Leaf blade length (7), leaf blade ratio (9), leaf glossiness (11), leaf
  blade/petiole ratio (15), petiole anthocyanin extent (16):** CO_370 has no
  leaf-dimension, leaf-ratio, glossiness, leaf/petiole ratio, petiole or
  anthocyanin-extent variables.
- **Flower stigma position (19) and filament anthocyanin coloration (20):**
  CO_370 has flowering-date variables only (`CO_370:0000924`,
  `CO_370:0000928`, `CO_370:0000931`), which are phenology dates, not flower
  morphology or colour.
- **Young fruit relative area of over colour (21):** nearest terms are
  mature-fruit sorter red-colour class distribution counts
  `CO_370:0000868–0000896` (ten percentage classes from 0–10% to 90–100%
  red-colour component, measured as counts by sorting machine) and fruit
  size-class counts `CO_370:0000899–0000918`; neither measures relative
  over-colour area on young fruit at stages 73–74, so incompatible.
- **Fruit ribbing (27), crowning at calyx end (28) and stripe conspicuousness
  (34):** no ribbing, crowning, calyx-end, stripe or fruit-shape variable
  exists in CO_370. The nearest red-colour class counts
  (`CO_370:0000868–0000896`) are percentage-bin distribution counts, not
  ordinal ribbing, crowning or stripe-conspicuousness scores.
- **Fruit intensity of over colour (31):** the same sorter red-colour class
  counts (`CO_370:0000868–0000896`) are percentage-bin distribution counts, not
  an intensity score; fruit russeting score `CO_370:0000921` is a different
  skin disorder and concept. Both are incompatible.

Full notes are appended in `scientific-library/phenotyping/crops/apple/0.1.0/ONTOLOGY-CROSSWALK.md`.
No mapping was fabricated and no equivalence is claimed.

## What was not done

- No field trial, physical measurement or independent re-measurement was
  performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was accepted; CO_370 was inspected locally and
  found incompatible/none-found for all twelve additions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
