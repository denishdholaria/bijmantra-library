# PACK-EXPAND-028 crop expansion report — remaining strawberry flower and fruit descriptors

**Mission:** PACK-EXPAND-028 (add the final 16 unused strawberry flower and
fruit descriptors from UPOV TG/22/11, reusing existing pack source 01).
**Starting commit (main):** `b2e2aeb467035f951204e32076641c730a159b1d`
(PACK-EXPAND-027).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| strawberry | 28 trait slugs / 112 records | 16 traits / 64 records | 44 trait slugs / 176 records |

Every pre-existing record is byte-unchanged (112 record files, including every
earlier lock hash); the 64 new records form trait–method–scale–variable chains
appended at ID/file suffixes 113–176. No new source file was added and the
source metadata file is byte-unchanged; all new records cite existing source 01
(*Guidelines for the Conduct of Tests for Distinctness, Uniformity and
Stability: Strawberry TG/22/11*, UPOV, 2023-08-31). Strawberry now covers all
44 of the 44 characteristics of the TG/22/11 Table of Characteristics.
Programme totals on this commit: **45 packs, 3,690 records, 158 source files,
0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Strawberry TG/22/11* |
| Publisher | International Union for the Protection of New Varieties of Plants (UPOV) |
| Release | TG/22/11 (2023-08-31) |
| Pack source | `sources/01-source.json` (existing; byte-unchanged) |
| URL | `https://www.upov.int/documents/d/upov/tg-documents-en-tg022.pdf` |
| PDF SHA-256 | `f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f` |
| Retrieval | Local 40-page copy re-verified 2026-12-22 against source 01's recorded SHA-256; match confirmed |
| Access | Full original text read; Table of Characteristics printed pp.8–19 and Explanations 8.1–8.2 printed pp.20–28. The sixteen 028 selections are on printed pp.13–19; keys (b)/(d) p.20; Ad. notes pp.24–28 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with characteristic and printed-page locators are recorded.
No PDF, table, figure or long quotation is committed.

## Additions

All sixteen new traits use namespace `bm-strawberry-wave3`, ID prefix
`c3720001-0000-4000-8000-`, local-code token `-upov22-`, source id
`c3720000-0000-4000-8000-000000000001`, `source_release: "TG/22/11 (2023-08-31)"`
and accessed date `2026-12-22`.

| Char. | Printed characteristic (English) | Trait slug | Domains | Type / method / key / stage | Scale | Table page; explanation |
| --- | --- | --- | --- | --- | --- | --- |
| 21 | Flower: size of calyx in relation to corolla | `flower-calyx-size-relative-corolla-upov22` | morphology, reproductive | QN, VG, (+), key (b), full flower | ordinal 1–3 | p.13; key (b) p.20, Ad. 21 p.24 |
| 22 | Flower: stamen | `flower-stamen-presence-upov22` | morphology, reproductive | QL, VG, key (b), full flower | nominal `[1, 9]` | p.13; key (b) p.20, no Ad. 22 printed |
| 23 | Petal: shape | `petal-shape-upov22` | morphology, reproductive | PQ, VG, (+), key (b), full flower | nominal 1–4 | p.13; key (b) p.20, Ad. 23 p.24 |
| 24 | Petal: ratio length/width | `petal-length-width-ratio-upov22` | morphology, reproductive | QN, MG/VG, key (b), full flower | ordinal 1–3 | p.13; key (b) p.20, no Ad. 24 printed |
| 25 | Petal: color of upper side | `petal-upper-side-colour-upov22` | morphology, reproductive | PQ, VG, key (b), full flower | nominal 1–6 | p.14; key (b) p.20, no Ad. 25 printed |
| 29 | Fruit: position of maximum width | `fruit-maximum-width-position-upov22` | morphology, quality | QN, VG, (+), key (d), picking ripeness | ordinal 1–3 | p.15; key (d) p.20, Ad. 29 p.25 |
| 30 | Fruit: shape of apex | `fruit-apex-shape-upov22` | morphology, quality | PQ, VG, (+), key (d), picking ripeness | nominal 1–5 | p.15; key (d) p.20, Ad. 30 p.26 |
| 31 | Fruit: shape at calyx end | `fruit-calyx-end-shape-upov22` | morphology, quality | PQ, VG, (+), key (d), picking ripeness | nominal 1–4 | p.15; key (d) p.20, Ad. 31 p.26 |
| 33 | Fruit: width of band without achenes | `fruit-band-without-achenes-width-upov22` | morphology, quality | QN, VG, (+), key (d), picking ripeness | ordinal 1–9 | p.16; key (d) p.20, Ad. 33 p.26 |
| 34 | Fruit: position of achenes | `fruit-achene-position-upov22` | morphology, quality | QN, VG, (+), key (d), picking ripeness | ordinal 1–4 | p.16; key (d) p.20, Ad. 34 p.27 |
| 36 | Fruit: density of achenes | `fruit-achene-density-upov22` | morphology, quality | QN, MG/VG, (+), key (d), picking ripeness | ordinal 1–3 | p.17; key (d) p.20, Ad. 36 p.27 |
| 37 | Fruit: position of calyx attachment | `fruit-calyx-attachment-position-upov22` | morphology, quality | QN, VG, (+), key (d), picking ripeness | ordinal 1–3 | p.17; key (d) p.20, Ad. 37 p.27 |
| 38 | Fruit: attitude of sepals | `fruit-sepal-attitude-upov22` | morphology, quality | QN, VG, (+), key (d), picking ripeness | ordinal 1–3 | p.17; key (d) p.20, Ad. 38 p.27 |
| 39 | Fruit: diameter of calyx in relation to diameter of fruit | `fruit-calyx-fruit-diameter-ratio-upov22` | morphology, quality | QN, VG, (+), key (d), picking ripeness | ordinal 1–5 | p.17; key (d) p.20, Ad. 39 p.28 |
| 41 | Fruit: color of core | `fruit-core-colour-upov22` | quality | PQ, VG, (+), key (d), picking ripeness | nominal 1–4 | p.18; key (d) p.20, Ad. 41 p.28 (See Ad. 40) |
| 44 | Flowering runners | `flowering-runners-upov22` | morphology, reproductive | QL, VG, no key, timing not specified | nominal `[1, 9]` | p.19; no key printed, no Ad. 44 printed |

The 28 pre-existing strawberry traits cover characteristics 1, 2, 3, 4, 5, 6,
7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 26, 27, 28, 32, 35, 40,
42 and 43. Strawberry now covers all 44 characteristics of the TG/22/11 Table
of Characteristics; none remain unused.

## Scale and method semantics

- **Encoding counts.** Nine new QN characteristics (chars. 21, 24, 29, 33, 34,
  36, 37, 38, 39) are encoded `scale_type: ordinal` with consecutive integers
  `1..N` exactly as printed and the printed state names in the value-domain
  description. Five new PQ characteristics (chars. 23, 25, 30, 31, 41) are
  encoded `scale_type: nominal` with consecutive integers `1..N`. Two new QL
  characteristics (chars. 22, 44) are encoded `scale_type: nominal` with
  `allowed_values: [1, 9]` exactly as printed (1 absent, 9 present); do not
  recode to 0/1 or collapse them in pooling. No measurement unit, numeric
  threshold, minimum, maximum, colour-chart code, pigment concentration or
  extra state is invented.
- **Key (b): full flower (chars. 21–25).** Key (b) printed in Explanations 8.1
  p.20 directs observations in full flower, excluding the terminal flower, and
  on the first flush of flowers for remontant varieties. Char. 21 compares
  calyx size with the corolla in three grouped states (smaller, same size,
  larger); Ad. 21 p.24 diagrams the three relations. Char. 22 records stamen
  presence as QL states 1 absent / 9 present; no Ad. 22 is printed. Char. 23
  has four nominal petal shapes (elliptic, circular, transverse elliptic,
  ovate); Ad. 23 p.24 diagrams them. Char. 24 has three grouped ordinal
  length/width states (low, medium, high); no Ad. 24 is printed and no numeric
  ratio cut-offs are printed. Char. 25 has six nominal upper-side petal colours
  (greenish white, white, light pink, medium pink, dark pink, red); no Ad. 25
  is printed.
- **Key (d): picking ripeness (chars. 29–41).** Key (d) printed in
  Explanations 8.1 p.20 directs observations at picking ripeness, excluding the
  terminal fruits of infructescences. Chars. 29–31 cover maximum-width
  position, apex shape and calyx-end shape; Ad. 29 p.25, Ad. 30 p.26 and
  Ad. 31 p.26 diagram the states, and Ad. 31's observations exclude the neck.
  Char. 33 has nine grouped states from absent or very narrow to very broad;
  Ad. 33 p.26 diagrams only states 1, 3, 5, 7 and 9. Char. 34 has four grouped
  achene-position states below/at/above the surface; Ad. 34 p.27 directs
  observations on the central part of the fruit surface. Char. 36 has three
  grouped achene-density states (sparse, medium, dense); Ad. 36 p.27 directs
  observations on the central part of the fruit by counting in a defined area
  [e.g. a 1 cm square] or visual assessment, with no density cut-offs. Char.
  37 has three calyx-attachment positions (inserted, level with fruit, raised);
  Ad. 37 p.27 diagrams them. Char. 38 has three sepal attitudes (upwards,
  outwards, downwards); Ad. 38 p.27 diagrams them. Char. 39 compares calyx
  diameter with fruit diameter in five grouped states; Ad. 39 p.28 directs
  observations with the sepals held flat. Char. 41 has four nominal core
  colours (white, light red, medium red, dark red); Ad. 41 p.28 prints "See
  Ad. 40" and Ad. 40 p.28 states observations should be made excluding the
  core.
- **No key printed for char. 44.** Char. 44 (Flowering runners) is QL with
  states 1 absent / 9 present and prints no key in the Table of
  Characteristics; no observation timing is assumed and the method requires
  declaring observation timing, plant age, sample number and scoring basis. No
  Ad. 44 is printed.
- **Asterisked characteristics.** Chars. 21, 22, 25, 34, 37, 38, 39 and 44 are
  asterisked (*) in the Table of Characteristics; their method assumptions
  preserve this status. Chars. 23, 24, 29, 30, 31, 33, 36 and 41 are not
  asterisked.
- **Grouped states only.** Do not convert states to numeric calyx/corolla or
  calyx/fruit ratios, petal length/width cut-offs, petal colour codes or
  pigment concentrations, band-width millimetres, achene protrusion depths,
  achene density counts per area, calyx attachment depths, sepal attitude
  angles, core colour values or flowering-runner thresholds without a declared
  measurement; retain measured values alongside states where taken.

## CO_372 cross-references

The tracked local strawberry workbook `scientific-library/resources/CO_372.xlsx`
contains 132 variables. All variables were inspected on 2026-12-22 for the
sixteen new characteristics. No exact or compatible candidate was accepted and
no mapping was accepted:

- **Flower calyx size relative to corolla (char. 21):** nearest term
  `CO_372:0000005` Calyx size (CALYXSZ 1–3; observe average calyx size relative
  to fruit size on 3–5 fruit per genotype; 1 smaller than fruit diameter, 2
  equal, 3 larger) compares calyx size with fruit diameter, not corolla —
  incompatible comparator organ and method.
- **Flower stamen (char. 22):** candidate-related `CO_372:0000095` Stamen
  presence (STAMENPRES 0–1; observe anthers) and `CO_372:0000132` Stamen
  presence (STAMENPRES 1–9; 1 plant has no stamens, 9 plant has stamens; observe
  anthers), both in flower/plant-development context without key (b).
  `CO_372:0000400` Stamen height (STAMENHGHT 1–9; height of stamens relative to
  receptacle at flower opening) is a different trait — incompatible; rejected.
- **Petal shape (char. 23), petal ratio length/width (char. 24) and petal
  colour of upper side (char. 25):** no candidate found in the local workbook
  — none-found.
- **Fruit position of maximum width (char. 29), fruit shape of apex (char. 30)
  and fruit shape at calyx end (char. 31):** no candidate for these shape
  aspects; overall fruit shape `CO_372:0000009` (FRSHAPE RB 1–9) and
  `CO_372:0000163` (FRSHAPE UPOV 1–9, citing UPOV TG/22/11) describe general
  fruit shape, not maximum-width position, apex shape or calyx-end shape;
  calyx position variables `CO_372:0000013`/`CO_372:0000187` measure
  attachment position, not calyx-end shape excluding the neck — incompatible /
  none-found.
- **Fruit width of band without achenes (char. 33):** no candidate found —
  none-found.
- **Fruit position of achenes (char. 34):** candidate-related older-version
  variables `CO_372:0000052` (ACHENEPOS 1–3; 1 sunken, 2 even, 3 protruding;
  observe average achene position on 3–5 fruit) and `CO_372:0000191`
  (ACHENEPOS 1–4 UPOV scale; UPOV TG/22/10 Rev. Strawberry 2012-03-26; 1
  strongly below surface, 2 slightly below, 3 level, 4 above; observe 3–5
  fruit) have matching state names at 1–4 but are an older UPOV release with
  different method/stage context than TG/22/11 key (d) — rejected.
- **Fruit density of achenes (char. 36):** no achene-density variable found;
  achene variables cover colour (`CO_372:0000056`, `CO_372:0000192`) and
  position (`CO_372:0000052`, `CO_372:0000191`) only — none-found.
- **Fruit position of calyx attachment (char. 37):** candidate-related
  older-version variables `CO_372:0000013` (CALYXPOS 1–5; 1 raised above
  shoulder/necked, 3 even with fruit, 5 sunken below shoulder; observe 3–5
  fruit) and `CO_372:0000187` (CALYXPOS 1–3 UPOV scale; UPOV TG/22/10 Rev.
  Strawberry 2012-03-26; 1 inserted, 2 level with fruit, 3 raised; observe 3–5
  fruit) differ in UPOV release, scale structure and method/stage context from
  TG/22/11 key (d) — rejected.
- **Fruit attitude of sepals (char. 38):** candidate-related older-version
  variables `CO_372:0000186` (CALYXREFLX 1–3 UPOV scale; UPOV TG/22/10 Rev.
  Strawberry 2012-03-26; 1 upwards, 2 outwards, 3 downwards; observe plant and
  record reflexion of calyx relative to fruit shoulders) and `CO_372:0000185`
  (CALYXREFLX 1–9; 1 not reflexed, 9 fully reflexed; same plant-level method)
  use an older UPOV release, plant-level observation and different method/stage
  context — rejected.
- **Fruit diameter of calyx in relation to diameter of fruit (char. 39):**
  nearest term `CO_372:0000005` Calyx size is a coarser three-state scale
  comparing calyx size with fruit diameter using 3–5 fruit per genotype, not
  the printed five-state calyx-diameter relation under key (d) — incompatible.
- **Fruit colour of core (char. 41):** nearest term `CO_372:0000037` Fruit
  flesh colour (FRFLCOL 1–9; 1 white to 9 blackish red; observe average fruit
  flesh colour on 3–5 fruit) measures general flesh colour, not core colour —
  incompatible.
- **Flowering runners (char. 44):** no candidate for presence of flowering
  runners. Bearing/flowering-duration variables `CO_372:0000083` (BEARINGRBM
  count; record number of weeks of flowering after week 11 from first bloom),
  `CO_372:0000189` (BEARINGTYPE 1–4 PERPFL UPOV scale; UPOV TG/22/10 Rev.
  Strawberry 2012-03-26; 1 not remontant, 2 partially remontant, 3 fully
  remontant, 4 day neutral) and `CO_372:0000345` (EVERBERIN 0–1 EVER scale;
  observe presence of flowers during each week in July, August and September)
  cover flowering duration/everbearing, and trait `CO_372:0000104` Runner
  number with runner variables `CO_372:0000103` (1–9), `CO_372:0000131` (1–7)
  and `CO_372:0000382` (count) cover runner number/count; none measures
  presence of flowering runners — incompatible / none-found.

Full notes are appended in
`scientific-library/phenotyping/crops/strawberry/0.1.0/ONTOLOGY-CROSSWALK.md`.
No mapping was fabricated and no equivalence is claimed.

## Legacy and prior-mission metadata

Records 01–16 (Wave 3 pending-packs) use short locators without a PDF SHA and
`source_release: "2010"`; records 17–64 (PACK-EXPAND-004) use full PDF SHA-256
locators and `source_release: "TG/22/11 (2023-08-31)"`; records 65–112
(PACK-EXPAND-027) use full PDF SHA-256 locators, accessed date `2026-12-22` and
`-upov22-` tokens. All 112 remain byte-unchanged, including those legacy
locators. New 028 records use full SHA-256 locators,
`source_release: "TG/22/11 (2023-08-31)"`, accessed date `2026-12-22` and
`-upov22-` local-code tokens.

## What was not done

- No field trial, physical measurement or independent re-measurement was
  performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was accepted; CO_372 was inspected locally and
  found incompatible/none-found for all sixteen additions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
