# PACK-EXPAND-032 crop expansion report — quinoa remaining leaf and panicle descriptors

**Mission:** PACK-EXPAND-032 (add 10 remaining unused 2013 quinoa leaf and
panicle characterization descriptors to the quinoa pack).
**Starting commit (main):** `f682ed22df1e380d79f361d607adda7225c1efe5`
(PACK-EXPAND-031).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 36 trait slugs / 144 records | 10 traits / 40 records | 46 trait slugs / 184 records |

Every pre-existing record is byte-unchanged (144 record files, including all
embedded earlier lock entries); the 40 new records form
trait–method–scale–variable chains appended at ID/file suffixes 145–184. No
new source file was added; all new records cite existing source 01 (the 2013
*Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives*),
which is byte-unchanged. Programme totals on this commit: **45 packs, 3,826
records, 158 source files, 0 packs below 16 distinct trait slugs.**

The quinoa pack now includes 46 source-specific trait slugs across eight
domains; remaining manual descriptors (for example 7.5.6, 7.5.7/7.5.7.1,
7.6.3, 7.8.7, remaining 7.9 grain descriptors, 8.12 and 8.14/8.14.1) were not
started and remain available for future bounded missions.

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives* |
| Citation | Bioversity International/FAO/PROINPA/INIAF/IFAD, 2013 |
| Pack source | `sources/01-source.json` (existing; byte-unchanged; legacy release string retained) |
| PDF SHA-256 | `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-23 against the SHA-256 recorded in source 01 (CGSPACE item 10568/69165) |
| Access | Characterization descriptors on printed pp.31–33 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (2013 leaf and panicle characterization descriptors, printed pp.31–33)

Five scales are nominal and five are continuous (four leaf/petiole dimensions
plus panicle width). Printed stages and scopes are preserved. Descriptor 7.7.3
carries an explicit source leaf-position conflict; 7.8.2, 7.8.3 and 7.8.6 are
asterisked minimum descriptors.

| Descriptor | Trait slug | Stage / scope | Scale (states) | Domain | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.7.3 Number of teeth on leaf blade | `number-of-teeth-on-leaf-blade-2013` | full flowering; leaf blade, mean over at least 10 leaves / one leaf per plant; basal leaves in descriptor text vs mid third main-stem leaves in section 7.7 preamble | continuous teeth per leaf (minimum 0; no printed thresholds) | morphology | 31 |
| 7.7.4 Petiole length [cm] | `petiole-length-2013` | full flowering; mid third main-stem leaves, ≥10 plants, one leaf per plant; Fig. 5 | continuous cm (minimum 0; no printed thresholds) | morphology | 31 |
| 7.7.5 Maximum leaf length [cm] | `maximum-leaf-length-2013` | full flowering; mid third main-stem leaves, ≥10 plants, one leaf per plant; Fig. 5 | continuous cm (minimum 0; no printed thresholds) | morphology | 31 |
| 7.7.6 Maximum leaf width [cm] | `maximum-leaf-width-2013` | full flowering; mid third main-stem leaves, ≥10 plants, one leaf per plant; Fig. 5 | continuous cm (minimum 0; no printed thresholds) | morphology | 31 |
| 7.7.7 Petiole colour | `petiole-colour-2013` | full flowering; petioles of mid third main-stem leaves, ≥10 plants | nominal 1/2/3 | morphology | 31 |
| 7.7.8 Leaf lamina colour | `leaf-lamina-colour-2013` | full flowering; lamina of mid third main-stem leaves, ≥10 plants | nominal 1/2/3 | morphology | 31 |
| 7.7.9 Leaf granules colour | `leaf-granules-colour-2013` | full flowering; leaf granules | nominal 0/1/2/3/4 | morphology | 32 |
| 7.8.2 Panicle colour at flowering | `panicle-colour-at-flowering-2013` | flowering; panicle | nominal 1/2/3/4 (minimum descriptor) | morphology | 32 |
| 7.8.3 Panicle colour at physiological maturity | `panicle-colour-at-physiological-maturity-2013` | physiological maturity; panicle | nominal 1–14 + 99 (minimum descriptor) | morphology | 32 |
| 7.8.6 Panicle width [cm] | `panicle-width-2013` | physiological maturity; main panicle maximum width, average of ≥10 plants | continuous cm (minimum 0; no printed thresholds; minimum descriptor) | morphology | 33 |

## Scientific caveats preserved

- **7.7.3 leaf-position conflict and count semantics.** Section 7.7 preamble
  says "Description of the mid third leaves of main stem, selected from at
  least 10 plants. At full flowering." Descriptor 7.7.3 itself says total
  number of teeth per leaf, average of at least 10 basal leaves (one leaf per
  plant). The conflict is preserved in scope, method assumptions and report;
  declare whether sampled leaves were basal or mid third main-stem leaves and
  do not silently equate them. Source prints no tooth-counting rule (for
  example inclusion of small lobes/serrations), magnification or rounding.
  Average teeth per leaf is continuous because a mean can be fractional; it is
  not an ordinal margin score and is distinct from leaf margin (7.7.2).
- **7.7.4–7.7.6 leaf and petiole dimensions.** All three refer to printed
  Fig. 5 (not reproduced) for measurement endpoints and require averages of
  at least 10 plants, one leaf per plant. Source names no measuring device,
  exact endpoint or width plane, inclusion rule for lobes/teeth, or rounding;
  declare them. Values are recorded in centimetres with definitional minimum
  0; source prints no numeric minimum, maximum or class thresholds. Do not
  sum petiole and blade into leaf length, convert width to area, or merge
  dimensions with ordinal leaf-size scores without a declared protocol.
- **7.7.7 and 7.7.8 colour states.** Section 7.7 preamble supplies stage and
  at-least-10-plant mid-third-leaf scope; these descriptors print no separate
  stage, sample size, organ section, lighting or colour chart. Nominal states
  are 1 green, 2 green–red (ridged/variegated) and 3 red, printed as
  categories, not an ordered severity or pigment-intensity scale; retain state
  2 intact and do not average codes as linear values. Petiole colour, leaf
  lamina colour and main stem colour (7.5.3) are distinct organs.
- **7.7.9 leaf granules colour.** Observed at full flowering with state 0
  absent plus four colour states: 1 white, 2 white–red (ridged/variegated),
  3 purple and 4 red. Source gives no granule definition, magnification, leaf
  surface, number of leaves/granules or lighting/colour chart beyond the
  section 7.7 preamble; declare them. State 0 is distinct from the four colour
  states; nominal categories are not an ordered severity scale and must not be
  averaged as codes.
- **7.8.2 panicle colour at flowering.** Minimum descriptor; observed at
  flowering. Nominal states are 1 green, 2 purple, 3 red and 4 mixture
  (purple and red). State 4 is printed as purple-and-red mixture only; do not
  generalize it to arbitrary bicolour or collapse it into purple or red.
  Source gives no sample size, panicle part, lighting or colour chart.
- **7.8.3 panicle colour at physiological maturity.** Minimum descriptor;
  observed at physiological maturity. Nominal states are 1 white, 2 purple,
  3 red, 4 pink, 5 yellow, 6 orange, 7 brown, 8 grey, 9 black, 10 red and
  white, 11 red and pink, 12 red and yellow, 13 green, 14 red and green and
  99 other (elaborate in descriptor 7.10 Remarks). Keep compound states
  intact, do not split them or average codes as linear values, and elaborate
  99 in 7.10 Remarks. Source gives no sample size, panicle part, lighting or
  colour chart.
- **7.8.6 panicle width.** Minimum descriptor; maximum width of the main
  panicle in centimetres at physiological maturity, averaged over at least 10
  plants. Source prints no measuring device, exact width plane, inclusion of
  branches or leaf tips, or rounding; declare them. Minimum 0 is a
  definitional lower bound for width, not a printed threshold. Distinct from
  main panicle length (7.8.5), panicle density (7.8.7), panicle shape (7.8.4)
  and leaf width (7.7.6).

## CO_367 candidate lookups (unapproved)

The tracked local workbook `scientific-library/resources/CO_367.xlsx` (sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`; 41 data
rows) was inspected on 2026-12-23 by variable/trait/method/scale names,
descriptions, categories and growth stages. No mapping or equivalence was
accepted; details are appended to `ONTOLOGY-CROSSWALK.md`.

- **7.8.2 and 7.8.3 candidate only:** `CO_367:0000071` (`PcleCol_E_4to16`,
  trait `CO_367:0000072` Panicle color, method `CO_367:0000073` Panicle color
  estimation, scale `CO_367:0000074` Panicle color 13-16-4-7-15 Nominal, stage
  Maturity (~ BBCH 89)). Conflicts needing human review: CO stage differs from
  source flowering for 7.8.2; CO categories/codes (13 green, 16 green with
  purple, 4 pink/purple/red, 5 orange/yellow, 7 dark colored, 15 beige/white)
  differ from source states for both descriptors, and 7.8.3 has 14 states plus
  99 other including compound red-and-white/red-and-pink/red-and-yellow/
  red-and-green classes; confirm mapping of CO maturity (~ BBCH 89) to
  physiological maturity and compare category definitions, panicle part and
  sampling.
- **No direct candidate found for** 7.7.3, 7.7.4, 7.7.5, 7.7.6, 7.7.7, 7.7.8,
  7.7.9 or 7.8.6. `CO_367:0000091` Leaf margin is categorical margin, not a
  tooth count; `CO_367:0000075` Stem color is a different organ;
  `CO_367:0000041` is Panicle length, not panicle width. These are recorded
  as none-found in the crosswalk, not invented mappings.

## Legacy metadata disclosed

Records 01–16 (initial pack) use legacy `-2010-` local-code tokens and
`source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use legacy `-2010-`
tokens and `source_release: "IPGRI quinoa descriptors book (descriptor
numbering as printed)"`; records 65–104 (PACK-EXPAND-021) and 105–144
(PACK-EXPAND-031) use `-2013-` tokens and `source_release: "2013"`. All 144
remain byte-unchanged. PACK-EXPAND-032 records 145–184 use `-2013-` tokens,
`source_release: "2013"`, accessed date `2026-12-23` and full PDF SHA-256
locators. Source 01 remains byte-unchanged with its legacy release metadata
retained.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
