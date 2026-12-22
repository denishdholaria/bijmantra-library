# PACK-EXPAND-024 crop expansion report — apple characterization descriptors

**Mission:** PACK-EXPAND-024 (add a bounded batch of unused apple characterization
and evaluation descriptors from UPOV TG/14/10, reusing existing pack source 01).
**Starting commit (main):** `562d658a2f55250183583b0e225cd15fa4355268` (PACK-EXPAND-023).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| apple | 16 trait slugs / 64 records | 12 traits / 48 records | 28 trait slugs / 112 records |

Every pre-existing record is byte-unchanged (64 record files, including every
earlier lock hash); the 48 new records form trait–method–scale–variable chains
appended at ID/file suffixes 65–112. No new source file was added and the
source metadata file is byte-unchanged; all new records cite existing source 01
(*Guidelines for the Conduct of Tests for Distinctness, Uniformity and
Stability: Apple TG/14/10*, UPOV, 2023-10-24).
Programme totals on this commit: **45 packs, 3,486 records, 158 source files,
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
| Retrieval | Local 48-page copy re-verified 2026-12-22 against the recorded SHA-256; match confirmed |
| Access | Full original read; Table of Characteristics printed pp.8–25 and Explanations 8.1–8.2 printed pp.26–35 |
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
| 3 | Only varieties with Tree type: ramified: Tree: habit | `tree-habit-upov14` | morphology | PQ, VG, key (a), stage 00 | nominal 1–5 | p.8; key (a) p.26, Ad. 3 p.27 |
| 4 | One-year-old shoot: length of internode | `shoot-internode-length-upov14` | morphology | QN, MG/VG, key (b), stage 00 | ordinal 1–9 | p.9; key (b) p.26, Ad. 4 p.27 |
| 8 | Leaf blade: width | `leaf-blade-width-upov14` | morphology | QN, MG/VG, key (c), stages 71–77 | ordinal 1–9 | p.10; key (c) p.26, Ad. 8 p.28 (refers to Ad. 7) |
| 12 | Leaf blade: incisions of margin | `leaf-margin-incisions-upov14` | morphology | QN, VG, key (c), stages 71–77 | ordinal 1–3 | p.11; key (c) p.26, Ad. 12 p.28 |
| 13 | Leaf blade: shape in cross-section | `leaf-blade-cross-section-upov14` | morphology | PQ, VG, key (c), stages 71–77 | nominal 1–5 | p.12; key (c) p.26, Ad. 13 p.29 |
| 14 | Petiole: length | `petiole-length-upov14` | morphology | QN, MG/VG, key (c), stages 71–77 | ordinal 1–9 | p.12; key (c) p.26, Ad. 14 p.29 (refers to Ad. 7) |
| 18 | Flower: arrangement of petals | `flower-petal-arrangement-upov14` | morphology, reproductive | QN, VG, key (d), stages 60–65 | ordinal 1–3 | p.13; key (d) p.26, Ad. 18 p.29 |
| 25 | Fruit: ratio height/diameter | `fruit-height-diameter-ratio-upov14` | morphology | QN, MG/VG, key (e), stage 89 | ordinal 1–9 | p.16; key (e) p.26, no Ad. 25 printed |
| 30 | Fruit: hue of over color | `fruit-over-colour-hue-upov14` | quality | PQ, VG, keys (e)/(f), stage 89 | nominal 1–5 | p.17; keys (e)/(f) p.26, Ad. 30 p.32 |
| 33 | Fruit: pattern of over color | `fruit-over-colour-pattern-upov14` | quality | PQ, VG, keys (e)/(f), stage 89 | nominal 1–6 | p.19; keys (e)/(f) p.26, Ad. 33 p.32 |
| 44 | Fruit: firmness of flesh | `fruit-flesh-firmness-upov14` | quality | QN, MG/VG, key (e), stage 89 | ordinal 1–5 | p.21; key (e) p.26, Ad. 44 p.34 |
| 51 | Time of eating maturity | `time-of-eating-maturity-upov14` | phenology | QN, MG/VG, no key or stage printed | ordinal 1–13 | p.25; Ad. 51 p.35 |

These twelve are unused characteristics from the same verified UPOV TG/14/10
source. The 16 pre-existing apple traits cover characteristics 1, 22, 23 and 24
(Wave 3 pending-packs) and 2, 5, 6, 10, 17, 26, 29, 32, 39, 45, 49 and 50
(PACK-EXPAND-004); record 18's earlier note that char. 3 was deferred remains
byte-unchanged and is operationally superseded by the new char. 3 records at
suffixes 65–68.

## Scale and method semantics

- **UPOV grouped states only.** PQ characteristics (3, 13, 30, 33) are encoded
  `scale_type: nominal`; QN characteristics (4, 8, 12, 14, 18, 25, 44, 51) are
  encoded `scale_type: ordinal`. `allowed_values` are consecutive integers
  `1..N` exactly as printed, and each value-domain description lists the
  printed state names. No measurement unit, numeric threshold, minimum or
  maximum is invented for any grouped scale.
- **Char. 3 Tree habit** is restricted by the table to varieties with ramified
  tree type (characteristic 2); columnar varieties are out of scope. Key (a)
  requires assessment after at least one satisfactory crop at stage 00. The
  five PQ states are upright, upright to spreading, spreading, drooping and
  weeping.
- **Char. 4 shoot internode length** uses key (b): middle third of lateral
  dormant one-year-old shoots in winter after at least one satisfactory crop,
  stage 00. Ad. 4 notes measurement with a vernier caliper gauge; the source
  does not print mm cut-offs, so grouped states 1–9 are retained and measured
  values may be recorded alongside.
- **Leaf and petiole chars. 8, 12, 13 and 14** use key (c): fully developed
  leaves from the middle third of vigorous vegetative current-season shoots at
  stages 71–77. Chars. 8 and 14 refer to Ad. 7 without printing a separate
  measurement protocol. Char. 12 (QN, 3 states) uses the predominant incision
  type on the distal half of the blade margin (Ad. 12): crenate, crenate to
  serrate, serrate. Char. 13 distinguishes state 3 “flat with reflexed
  margins” from state 4 “flat” per Ad. 13.
- **Char. 18 petal arrangement** uses key (d): second or subsequent flowers at
  the start of anther dehiscence, stages 60–65. State 2 “intermediate” is a
  printed category; no overlap percentages are invented.
- **Fruit chars. 25, 30, 33 and 44** use key (e), ripe-for-eating fruits at
  stage 89. Char. 25 prints no individual explanation Ad. 25, so measurement
  orientation and sample number must be declared. Chars. 30 and 33 use key (f)
  (over colour is the second colour flush over ground colour); Ad. 30 requires
  removing bloom, and the source prints no “absent” state for over-colour hue or
  pattern. The Ad. 33 diagram labels state 3 “only stripes (no flush)” while
  the table label is “only stripes”; the table label is retained and the
  distinction is documented. Char. 44 may use a penetrometer (Ad. 44), but the
  source prints no probe, speed, sampling location, replication or force unit;
  states 1–5 are retained without equating them to kg/cm² readings.
- **Char. 51 time of eating maturity** is a 13-state grouped ordinal timing
  scale from extremely early to extremely late, with no printed key or BBCH
  stage code. Ad. 51 states eating maturity can be reached on trees or in cold
  chambers and can be determined by assessing starch degradation; timing basis,
  storage conditions and criterion must be declared. It is kept distinct from
  time for harvest (char. 50) and time of beginning of flowering (char. 49).

## Remaining descriptors and rationale

The UPOV TG/14/10 Table of Characteristics lists 51 characteristics. With
28 covered after this mission, 23 remain unused: 7 leaf blade length; 9 leaf
blade length/width ratio; 11 leaf blade glossiness; 15 leaf length of blade /
length of petiole ratio; 16 petiole extent of anthocyanin coloration from
base; 19 flower position of stigmas relative to anthers; 20 flower anthocyanin
coloration at base of filament; 21 young fruit relative area of over colour;
27 fruit ribbing; 28 fruit crowning at calyx end; 31 fruit intensity of over
colour; 34 fruit conspicuousness of stripes; 35 fruit area of russet around
stalk attachment; 36 fruit area of russet on cheeks; 37 fruit area of russet
around eye basin; 38 fruit number of lenticels; 40 fruit depth of stalk
cavity; 41 fruit calyx eye; 42 fruit depth of eye basin; 43 fruit width of eye
basin; 46 fruit secondary colour of flesh; 47 fruit extent of secondary colour
of flesh; 48 flesh colour distribution of pinkish or reddish coloration.
These were left for later bounded missions; nothing was removed or rejected.

Earlier Wave 3 records 01–16 use short locators without a PDF SHA and
`source_release: "2010"`; PACK-EXPAND-004 records 17–64 use full PDF SHA-256
locators and `source_release: "TG/14/10 (2023-10-24)"`. All 64 remain
byte-unchanged, including that legacy metadata. New 024 records use full
SHA-256 locators, `source_release: "TG/14/10 (2023-10-24)"`, accessed date
`2026-12-22` and `-upov14-` local-code tokens.

## CO_370 cross-references

The tracked local apple workbook `scientific-library/resources/CO_370.xlsx`
contains 53 variables. All variables were inspected on 2026-12-22 for the
twelve new characteristics. No exact or compatible candidate was found and no
mapping was accepted:

- **Tree habit (3), shoot internode length (4), leaf blade width (8), margin
  incisions (12), cross-section (13), petiole length (14):** no corresponding
  tree-architecture, shoot, leaf-dimension/margin/cross-section or petiole
  variables exist in CO_370.
- **Flower petal arrangement (18):** CO_370 has flowering-date variables
  (`CO_370:0000924`, `CO_370:0000928`, `CO_370:0000931`) only, which are
  phenology dates, not flower morphology.
- **Fruit height/diameter ratio (25):** nearest terms are fruit size-class
  count variables `CO_370:0000899–0000918` (numbers of fruit in size classes
  65− to 90+), which are distribution counts and incompatible with grouped
  ratio states.
- **Hue of over colour (30) and pattern of over colour (33):** nearest terms
  are sorter red-colour class variables `CO_370:0000868–0000896` (ten percent
  classes from 0–10% to 90–100% red-colour component, measured as counts by
  sorting machine) plus fruit russeting percentage `CO_370:0000921`; these
  measure colour-area distribution and russeting, not the five nominal hue
  states or six nominal pattern states.
- **Fruit flesh firmness (44):** nearest terms are quantitative variables
  `CO_370:0000984` (`FirmnessAv_Measu_kg/cm2`, firmness average) and
  `CO_370:0001005` (`Firmness_Obser_count`, pimprenelle firmness in kg/cm²);
  different scale and method from grouped UPOV states 1–5, so incompatible and
  not a candidate.
- **Time of eating maturity (51):** nearest terms are harvest date
  `CO_370:0000992`, GDD maturity index `CO_370:0000934`, fruit starch variables
  `CO_370:0000980` and `CO_370:0001002`, and eating-quality sensory score
  `CO_370:0000998` (1–8); each differs in scale and/or concept from the
  13-state UPOV grouped timing scale.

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
