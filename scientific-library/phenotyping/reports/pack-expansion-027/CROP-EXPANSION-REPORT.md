# PACK-EXPAND-027 crop expansion report — strawberry stolon, leaf, petiole, stipule and petal descriptors

**Mission:** PACK-EXPAND-027 (add 12 unused strawberry stolon, leaf,
petiole, stipule and flower descriptors from UPOV TG/22/11, reusing existing
pack source 01).
**Starting commit (main):** `5c1781a244ad2a60ce2f646ec1c7719500a869a4`
(PACK-EXPAND-026).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| strawberry | 16 trait slugs / 64 records | 12 traits / 48 records | 28 trait slugs / 112 records |

Every pre-existing record is byte-unchanged (64 record files, including every
earlier lock hash); the 48 new records form trait–method–scale–variable chains
appended at ID/file suffixes 65–112. No new source file was added and the
source metadata file is byte-unchanged; all new records cite existing source 01
(*Guidelines for the Conduct of Tests for Distinctness, Uniformity and
Stability: Strawberry TG/22/11*, UPOV, 2023-08-31). Strawberry now covers 28
of the 44 characteristics of the TG/22/11 Table of Characteristics.
Programme totals on this commit: **45 packs, 3,626 records, 158 source files,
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
| Access | Full original text read; Table of Characteristics printed pp.8–19 and Explanations 8.1–8.2 printed pp.20–28. The twelve 027 selections are on printed pp.9–13; keys (a)–(d) p.20; Ad. notes pp.20–23 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with characteristic and printed-page locators are recorded.
No PDF, table, figure or long quotation is committed.

## Additions

All twelve new traits use namespace `bm-strawberry-wave3`, ID prefix
`c3720001-0000-4000-8000-`, local-code token `-upov22-`, source id
`c3720000-0000-4000-8000-000000000001`, `source_release: "TG/22/11 (2023-08-31)"`
and accessed date `2026-12-22`.

| Char. | Printed characteristic (English) | Trait slug | Domains | Type / method / key / stage | Scale | Table page; explanation |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | Plant: number of stolons | `plant-stolon-number-upov22` | morphology | QN, VG, key (c), end of bearing (non-remontant varieties) | ordinal 1–9 | p.9; key (c) p.20, no Ad. 5 printed |
| 6 | Stolon: intensity of anthocyanin coloration | `stolon-anthocyanin-intensity-upov22` | morphology | QN, VG, key (c), end of bearing (non-remontant varieties) | ordinal 1–5 | p.9; key (c) p.20, Ad. 6 p.20 |
| 9 | Leaf: rugosity | `leaf-rugosity-upov22` | morphology | QN, VG, key (a), shortly before beginning of fruit ripening | ordinal 1–5 | p.10; key (a) p.20, Ad. 9 p.21 |
| 10 | Leaf: glossiness | `leaf-glossiness-upov22` | morphology | QN, VG, key (a), shortly before beginning of fruit ripening | ordinal 1–3 | p.10; key (a) p.20, Ad. 10 p.21 |
| 11 | Terminal leaflet: length in relation to width | `terminal-leaflet-length-width-ratio-upov22` | morphology | QN, MG/VG, key (a), shortly before beginning of fruit ripening | ordinal 1–4 | p.10; key (a) p.20, no Ad. 11 printed |
| 12 | Terminal leaflet: shape of base | `terminal-leaflet-base-shape-upov22` | morphology | PQ, VG, key (a), shortly before beginning of fruit ripening | nominal 1–3 | p.10; key (a) p.20, Ad. 12 p.22 |
| 13 | Terminal leaflet: margin | `terminal-leaflet-margin-upov22` | morphology | QN, VG, key (a), shortly before beginning of fruit ripening | ordinal 1–3 | p.11; key (a) p.20, Ad. 13 p.22 |
| 14 | Terminal leaflet: depth of incisions of margin | `terminal-leaflet-margin-incision-depth-upov22` | morphology | QN, VG, key (a), shortly before beginning of fruit ripening | ordinal 1–5 | p.11; key (a) p.20, Ad. 14 p.22 |
| 15 | Leaf: profile in cross-section | `leaf-cross-section-profile-upov22` | morphology | QN, VG, key (a), shortly before beginning of fruit ripening | ordinal 1–3 | p.11; key (a) p.20, Ad. 15 p.22 |
| 17 | Petiole: attitude of hairs | `petiole-hair-attitude-upov22` | morphology | QN, VG, key (a), shortly before beginning of fruit ripening | ordinal 1–4 | p.12; key (a) p.20, Ad. 17 p.23 |
| 18 | Stipule: intensity of anthocyanin coloration | `stipule-anthocyanin-intensity-upov22` | morphology | QN, VG, key (a), shortly before beginning of fruit ripening | ordinal 1–5 | p.12; key (a) p.20, no Ad. 18 printed |
| 20 | Flower: arrangement of petals | `flower-petal-arrangement-upov22` | morphology, reproductive | QN, VG, key (b), full flower | ordinal 1–3 | p.13; key (b) p.20, Ad. 20 p.23 |

The 16 pre-existing strawberry traits cover characteristics 1, 3, 26 and 27
(Wave 3 pending-packs) and 2, 4, 7, 8, 16, 19, 28, 32, 35, 40, 42 and 43
(PACK-EXPAND-004). Sixteen TG/22/11 characteristics remain unused for later
bounded missions: chars. 21, 22, 23, 24, 25, 29, 30, 31, 33, 34, 36, 37, 38,
39, 41 and 44.

## Scale and method semantics

- **UPOV grouped states only.** Eleven new QN characteristics (chars. 5, 6, 9,
  10, 11, 13, 14, 15, 17, 18, 20) are encoded `scale_type: ordinal` with
  consecutive integers `1..N` exactly as printed and the printed state names
  listed in the value-domain description. One new PQ characteristic (char. 12)
  is encoded `scale_type: nominal` with consecutive integers `1..3` as printed.
  No measurement unit, numeric threshold, minimum, maximum, colour-chart code,
  pigment concentration or extra state is invented.
- **Key (c): end of bearing of non-remontant varieties (chars. 5 and 6).**
  Key (c) printed in Explanations 8.1 p.20 directs observations at the end of
  bearing of non-remontant varieties. The source prints no key timing for
  remontant varieties; declare how those are handled rather than inventing a
  timing. Char. 5 has nine grouped states from absent or very few to very many;
  do not convert states to stolon counts without a declared measurement. Char.
  6 has five grouped states from absent or very weak to very strong; Ad. 6
  printed p.20 directs observations on the middle third of the stolons. Do not
  convert states to pigment concentrations, colour-chart codes or absorbance
  values.
- **Key (a): shortly before beginning of fruit ripening (chars. 9–15, 17 and
  18).** Key (a) printed in Explanations 8.1 p.20 directs observations shortly
  before the beginning of fruit ripening, with leaf observations on fully
  developed leaves. Declare leaf position, sample number, lighting and scoring
  basis.
- **Asterisked characteristics.** Chars. 9, 10, 11, 17 and 20 are asterisked
  (*) in the Table of Characteristics; their method assumptions preserve this
  status. Chars. 5, 6, 12, 13, 14, 15 and 18 are not asterisked.
- **Leaf rugosity and glossiness (chars. 9 and 10).** Char. 9 has five grouped
  states from absent or very weak to very strong; Ad. 9 p.21 diagrams the five
  states. Char. 10 has three grouped states (absent or weak, medium, strong);
  Ad. 10 p.21 directs observations on the upper side of the leaf. Declare
  lighting, viewing angle, leaf position and scoring basis. Do not convert
  states to surface-height or gloss/reflectance measurements. Keep both
  distinct from leaf colour (char. 8) and leaf cross-section profile (char. 15).
- **Terminal leaflet traits (chars. 11–14).** Char. 11 has four grouped states
  (shorter than broad, as short as broad, slightly longer than broad, much
  longer than broad); no Ad. 11 is printed and no numeric ratio cut-offs are
  printed. Char. 12 is a PQ three-state nominal scale (acute, obtuse, rounded)
  with Ad. 12 p.22 diagrams. Char. 13 has three grouped states (serrate,
  serrate to crenate, crenate) with Ad. 13 p.22 diagrams. Char. 14 has five
  grouped states from very shallow to very deep; Ad. 14 p.22 diagrams the
  depth of margin incisions with arrows but prints no numeric cut-offs or unit.
  Do not invent angles, tooth counts, millimetres or extra states; retain
  measured leaflet dimensions or incision depths alongside states where taken.
- **Leaf profile in cross-section (char. 15).** Three grouped states (concave,
  straight, convex) with Ad. 15 p.22 diagrams. Do not convert to curvature
  measurements or angles. Declare sample number, leaf position, where the
  cross-section is taken and viewing conditions.
- **Petiole hair attitude (char. 17) and stipule anthocyanin coloration
  (char. 18).** Char. 17 has four grouped states (adpressed, upwards, outwards,
  downwards); Ad. 17 p.23 diagrams the four hair attitudes without measured
  angles. Keep distinct from leaf pubescence density (trichomes on the leaf
  surface) and petiole length (char. 16). Char. 18 has five grouped states from
  absent or very weak to very strong; no Ad. 18 is printed. Keep distinct from
  stolon anthocyanin coloration (char. 6) and leaf colour (char. 8).
- **Flower petal arrangement (char. 20).** Key (b) printed in Explanations 8.1
  p.20 directs observations in full flower, excluding the terminal flower, and
  on the first flush of flowers for remontant varieties. Char. 20 has three
  grouped states (free, touching, overlapping); Ad. 20 p.23 diagrams the three
  arrangements. Do not convert to overlap areas, angles or dimensions. Keep
  distinct from flower diameter (char. 19), calyx size relative to corolla
  (char. 21) and petal shape (char. 23).

## CO_372 cross-references

The tracked local strawberry workbook `scientific-library/resources/CO_372.xlsx`
contains 132 variables. All variables were inspected on 2026-12-22 for the
twelve new characteristics. No exact or compatible candidate was accepted and
no mapping was accepted:

- **Plant number of stolons (char. 5):** only trait with candidate-related
  variables, all under `CO_372:0000104 Runner number` (context germplasm
  characterization, growth stage plant development): `CO_372:0000103` (1–9
  RUNNERNUM scale; method observe and rate number of runners per plant;
  1=no runners, 9=hundreds), `CO_372:0000131` (1–7 RUNNERNUM scale; same
  method; 1=absent or very weak, 3=few, 5=medium, 7=many) and
  `CO_372:0000382` (count; method harvest and count runners from a single crown
  on a single day). None accepted: all differ in scale structure and
  growth-stage basis/method from UPOV char. 5 (key (c), end of bearing of
  non-remontant varieties, grouped plant states 1–9).
- **Stolon anthocyanin (char. 6) and stipule anthocyanin (char. 18):** no
  candidate found. Nearest anthocyanin variable `CO_372:0000079` measures fruit
  total anthocyanin content (mg/L, post-harvest, biochemical measurement), not
  stolon or stipule coloration — incompatible.
- **Leaf rugosity (char. 9), terminal leaflet length/width ratio (char. 11),
  base shape (char. 12), margin type (char. 13) and margin incision depth
  (char. 14):** no candidate found in the local workbook.
- **Leaf glossiness (char. 10):** nearest term is `CO_372:0000033` Skin gloss
  (SKINGLOSS 1–9 GLOSS scale, quality, harvest, average fruit skin gloss on
  3–5 fruit per genotype), a fruit skin attribute rather than leaf glossiness —
  incompatible in organ and method.
- **Leaf profile in cross-section (char. 15):** nearest terms are
  `CO_372:0000138` (PLANTHABIT 1–9 PLHAB scale) and `CO_372:0000139`
  (PLANTHABIT 1–3 PLHAB scale), plant habit (degree of erectness/spreading of
  leaves), not leaf blade cross-section profile — incompatible.
- **Petiole attitude of hairs (char. 17):** nearest term is `CO_372:0000413`
  Leaf pubescence (LFPUBESC 1–3 scale; density of trichomes on the leaf
  surface; stereo zoom microscope image capture), not attitude of hairs on the
  petiole — incompatible in organ, attribute, method and scale.
- **Flower petal arrangement (char. 20):** nearest term is `CO_372:0000173`
  Flower petal number (FLPETALNUM average; numerical; count petals on 10
  flowers and average), not spatial arrangement of petals — incompatible
  concept and scale.

Full notes are appended in
`scientific-library/phenotyping/crops/strawberry/0.1.0/ONTOLOGY-CROSSWALK.md`.
No mapping was fabricated and no equivalence is claimed.

## Legacy and prior-mission metadata

Records 01–16 (Wave 3 pending-packs) use short locators without a PDF SHA and
`source_release: "2010"`; records 17–64 (PACK-EXPAND-004) use full PDF SHA-256
locators and `source_release: "TG/22/11 (2023-08-31)"`. All 64 remain
byte-unchanged, including those legacy locators. New 027 records use full
SHA-256 locators, `source_release: "TG/22/11 (2023-08-31)"`, accessed date
`2026-12-22` and `-upov22-` local-code tokens.

## What was not done

- No field trial, physical measurement or independent re-measurement was
  performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was accepted; CO_372 was inspected locally and
  found incompatible/none-found for all twelve additions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
