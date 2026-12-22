# PACK-EXPAND-026 crop expansion report — final apple fruit descriptors

**Mission:** PACK-EXPAND-026 (add the final eleven unused apple fruit
descriptors from UPOV TG/14/10, reusing existing pack source 01).
**Starting commit (main):** `e3879908f92a128f20cff0bc98b6b697f2e0318c`
(PACK-EXPAND-025).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| apple | 40 trait slugs / 160 records | 11 traits / 44 records | 51 trait slugs / 204 records |

Every pre-existing record is byte-unchanged (160 record files, including every
earlier lock hash); the 44 new records form trait–method–scale–variable chains
appended at ID/file suffixes 161–204. No new source file was added and the
source metadata file is byte-unchanged; all new records cite existing source 01
(*Guidelines for the Conduct of Tests for Distinctness, Uniformity and
Stability: Apple TG/14/10*, UPOV, 2023-10-24). Apple now covers all 51
characteristics of the TG/14/10 Table of Characteristics.
Programme totals on this commit: **45 packs, 3,578 records, 158 source files,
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
| Access | Full original text read; Table of Characteristics printed pp.8–26 and Explanations 8.1–8.2 printed pp.26–35. The eleven 026 selections are on printed pp.19–23; key (e) p.26; Ad. notes pp.32–35 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with characteristic and printed-page locators are recorded.
No PDF, table, figure or long quotation is committed.

## Additions

All eleven new traits use namespace `bm-apple-wave3`, ID prefix
`c3700001-0000-4000-8000-`, local-code token `-upov14-`, source id
`c3700000-0000-4000-8000-000000000001`, `source_release: "TG/14/10 (2023-10-24)"`
and accessed date `2026-12-22`.

| Char. | Printed characteristic (English) | Trait slug | Domains | Type / method / key / stage | Scale | Table page; explanation |
| --- | --- | --- | --- | --- | --- | --- |
| 35 | Fruit: area of russet around stalk attachment | `fruit-russet-stalk-attachment-upov14` | morphology | QN, VG, key (e), stage 89 | ordinal 1–3 | p.19; key (e) p.26, Ad. 35 p.32 (refers to Ad. 40) |
| 36 | Fruit: area of russet on cheeks | `fruit-russet-cheeks-upov14` | morphology | QN, VG, key (e), stage 89 | ordinal 1–3 | p.19; key (e) p.26, Ad. 36 p.32 (refers to Ad. 35 and Ad. 40) |
| 37 | Fruit: area of russet around eye basin | `fruit-russet-eye-basin-upov14` | morphology | QN, VG, key (e), stage 89 | ordinal 1–3 | p.20; key (e) p.26, Ad. 37 p.32 (refers to Ad. 35 and Ad. 40) |
| 38 | Fruit: number of lenticels | `fruit-lenticel-number-upov14` | morphology | QN, MG/VG, key (e), stage 89 | ordinal 1–5 | p.20; key (e) p.26, Ad. 38 p.33 |
| 40 | Fruit: depth of stalk cavity | `fruit-stalk-cavity-depth-upov14` | morphology | QN, MG/VG, key (e), stage 89 | ordinal 1–5 | p.20; key (e) p.26, Ad. 40 p.34 |
| 41 | Fruit: calyx eye | `fruit-calyx-eye-upov14` | morphology | QN, VG, key (e), stage 89 | ordinal 1–3 | p.21; key (e) p.26, no Ad. 41 printed |
| 42 | Fruit: depth of eye basin | `fruit-eye-basin-depth-upov14` | morphology | QN, MG/VG, key (e), stage 89 | ordinal 1–5 | p.21; key (e) p.26, Ad. 42 p.34 (refers to Ad. 40) |
| 43 | Fruit: width of eye basin | `fruit-eye-basin-width-upov14` | morphology | QN, MG/VG, key (e), stage 89 | ordinal 1–5 | p.21; key (e) p.26, Ad. 43 p.34 (refers to Ad. 40) |
| 46 | Fruit: secondary color of flesh | `fruit-flesh-secondary-colour-upov14` | quality | PQ, VG, key (e), stage 89 | nominal 1–8 | p.22; key (e) p.26, Ad. 46 p.35 (refers to Ad. 45) |
| 47 | Fruit: extent of secondary color of flesh | `fruit-flesh-secondary-colour-extent-upov14` | quality | QN, VG, key (e), stage 89 | ordinal 1–5 | p.22; key (e) p.26, Ad. 47 p.35 (refers to Ad. 45) |
| 48 | Flesh color: distribution of pinkish or reddish coloration | `fruit-flesh-reddish-distribution-upov14` | quality | PQ, VG, key (e), stage 89 | nominal 1–5 | p.23; key (e) p.26, Ad. 48 p.35 |

These eleven complete the TG/14/10 Table of Characteristics. The 40
pre-existing apple traits cover characteristics 1, 22, 23 and 24 (Wave 3
pending-packs); 2, 5, 6, 10, 17, 26, 29, 32, 39, 45, 49 and 50
(PACK-EXPAND-004); 3, 4, 8, 12, 13, 14, 18, 25, 30, 33, 44 and 51
(PACK-EXPAND-024); and 7, 9, 11, 15, 16, 19, 20, 21, 27, 28, 31 and 34
(PACK-EXPAND-025).

## Scale and method semantics

- **UPOV grouped states only.** Nine new QN characteristics (chars. 35–38,
  40–43, 47) are encoded `scale_type: ordinal` with consecutive integers
  `1..N` exactly as printed and the printed state names listed in the
  value-domain description. Two new PQ characteristics (chars. 46, 48) are
  encoded `scale_type: nominal` with consecutive integers `1..N` as printed.
  No measurement unit, numeric threshold, minimum, maximum, colour-chart code,
  pigment concentration or extra state is invented.
- **Ripe-for-eating fruits at stage 89 (key (e)).** All eleven traits use key
  (e) printed on p.26: observations on ripe-for-eating fruits at stage 89.
- **Russet areas (chars. 35, 36, 37).** All three use the same three grouped
  states: absent or small, medium and large. Ad. 35 (p.32) defines russet as a
  dull brown rough finish on the skin and refers to Ad. 40 for the fruit
  section/orientation diagram. Ad. 36 (p.32) refers to Ad. 35 and Ad. 40 and
  directs observations on the outer part of the fruit skin between the stalk
  cavity and eye basin, corresponding to the fruit outline between lines e–f
  and a–b in Ad. 40. Ad. 37 (p.32) refers to Ad. 35 and Ad. 40. No percentage
  cut-offs are printed; declare lighting, fruit orientation, whether fruit was
  sectioned, sample number and scoring basis. Keep the three anatomical areas
  distinct from each other and from over colour (chars. 30–34).
- **Fruit lenticel number (char. 38).** Ad. 38 (p.33) directs observation in
  the central part of the fruit, either by counting lenticels in a defined
  area (example 1 cm²) or by visually assessing density on the skin. Five
  grouped states run from very few to very many. Do not convert states to
  counts or densities per cm² without a declared measurement; keep distinct
  from one-year-old shoot lenticel number (char. 5) and from post-harvest
  lenticel-rot disorder counts.
- **Stalk cavity depth (char. 40), eye-basin depth (char. 42) and eye-basin
  width (char. 43).** Ad. 40 (p.34) requires fruits to be cut through the
  central axis as accurately as possible with a knife or scalpel; lines a–b
  and e–f are at right angles to the fruit axis; e–f is marked at stalk
  insertion with e–g/f–h indicating stalk-cavity depth; a–b is marked at the
  base of the sepals, with a–c/b–d indicating eye-basin depth and a–b
  indicating eye-basin width. If sections are asymmetric or irregular, observe
  the larger side. Ad. 42 and Ad. 43 (both p.34) refer to Ad. 40. The diagrams
  print no numeric depth or width unit or cut-offs; retain measured depths and
  widths alongside grouped states where taken. Char. 40 has five states from
  very shallow to very deep; char. 42 uses the same five-state scale; char. 43
  has five states from very narrow to very broad.
- **Calyx eye (char. 41).** Three grouped states: closed, partially open and
  fully open. No individual explanation Ad. 41 is printed; declare viewing
  angle, lighting, sample number and how calyx-eye opening is assessed. Do not
  invent opening angles or dimensions, and keep distinct from crowning at the
  calyx end (char. 28) and eye-basin depth and width (chars. 42–43).
- **Secondary flesh colour (char. 46) and extent (char. 47).** Ad. 46 and
  Ad. 47 (both p.35) refer to Ad. 45 for main and secondary flesh colour
  determination. Char. 46 is a PQ colour scale with eight nominal states (none,
  white, greenish, yellowish white, yellowish, orangish, pinkish, reddish);
  char. 47 is a QN five-state extent scale from very small to very large.
  Ad. 45 defines main colour as the largest surface area, secondary colour as
  the second largest, and treats the darker colour as main where the two areas
  are too similar to decide reliably. Char. 47 prints no explicit exclusion for
  fruits lacking secondary flesh colour; declare how such fruits are handled
  without inventing an extra state. Do not convert states to percentage area,
  colour-chart codes or pigment concentrations.
- **Pinkish or reddish flesh-colour distribution (char. 48).** PQ five-state
  nominal scale: none, under skin only, around core only, under skin and around
  core, throughout. Ad. 48 (p.35) states observations should be made in cross
  section; declare lighting, section orientation, sample number and how the
  coloration is distinguished. No colour-chart codes or pigment concentrations
  are printed.

## Remaining descriptors

None. Apple now covers all 51 characteristics of the UPOV TG/14/10 Table of
Characteristics. Nothing was removed or rejected.

Earlier Wave 3 records 01–16 use short locators without a PDF SHA and
`source_release: "2010"`; PACK-EXPAND-004 records 17–64, PACK-EXPAND-024
records 65–112 and PACK-EXPAND-025 records 113–160 use full PDF SHA-256
locators and `source_release: "TG/14/10 (2023-10-24)"`. All 160 remain
byte-unchanged, including that legacy metadata. New 026 records use full
SHA-256 locators, `source_release: "TG/14/10 (2023-10-24)"`, accessed date
`2026-12-22` and `-upov14-` local-code tokens.

## CO_370 cross-references

The tracked local apple workbook `scientific-library/resources/CO_370.xlsx`
contains 53 variables. All variables were inspected on 2026-12-22 for the
eleven new characteristics. No exact or compatible candidate was found and no
mapping was accepted:

- **Russet areas around stalk attachment (35), cheeks (36) and eye basin
  (37):** nearest term is `CO_370:0000921` (`Russeting_Obser_score`; trait
  `Fruit russeting`, method estimating percentage from total, scale `%`,
  numerical), a single overall russet percentage for the sample. It does not
  separate the three anatomical areas and its percentage scale/method is
  incompatible with grouped UPOV states 1–3.
- **Fruit lenticel number (38):** nearest term is `CO_370:0000956`
  (`Lenticel_Obser_count`; count of apples showing signs of lenticel rot,
  a post-harvest disorder), which counts affected apples rather than lenticels
  on the fruit skin and is incompatible with grouped density states 1–5.
- **Stalk cavity depth (40), calyx eye (41), eye-basin depth (42) and
  eye-basin width (43):** CO_370 has no fruit-section shape, cavity, calyx or
  eye-basin variable. Nearest terms are russeting percentage
  `CO_370:0000921` and size-class distribution counts
  `CO_370:0000899–0000918`; both are incompatible in concept and scale.
- **Secondary flesh colour (46), extent of secondary colour (47) and
  pinkish/reddish flesh-colour distribution (48):** CO_370 has no flesh-colour
  variable. Nearest quality variables (firmness `CO_370:0000984` and
  `CO_370:0001005`, starch `CO_370:0000980` and `CO_370:0001002`, acidity
  `CO_370:0000988` and `CO_370:0001008`, sugar `CO_370:0001011`, juiciness
  `CO_370:0001015`, eating quality `CO_370:0000998`, and flesh-browning count
  `CO_370:0000971`) measure other attributes or post-harvest disorders, not
  flesh colour. External sorter red-colour class counts
  (`CO_370:0000868–0000896`) measure skin colour only and are incompatible.

Full notes are appended in `scientific-library/phenotyping/crops/apple/0.1.0/ONTOLOGY-CROSSWALK.md`.
No mapping was fabricated and no equivalence is claimed.

## What was not done

- No field trial, physical measurement or independent re-measurement was
  performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was accepted; CO_370 was inspected locally and
  found incompatible/none-found for all eleven additions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
