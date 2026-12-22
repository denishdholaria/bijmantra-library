# PACK-EXPAND-020 crop expansion report — grape evaluation descriptors

**Mission:** PACK-EXPAND-020 (add a bounded batch of unused 1997 IPGRI
evaluation descriptors to the grapevine pack).
**Starting commit (main):** `12a93b4726128690e37a032a21b333df8f1a1a6f`.
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| grape | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Every pre-existing record is byte-unchanged (64 record files, including all
embedded earlier lock entries); the 40 new records form
trait–method–scale–variable chains appended at ID/file suffixes 65–104. No
new source file was added; all new records cite existing source 01 (the 1997
IPGRI *Descriptors for grapevine*). Programme totals on this commit: **45
packs, 3,318 records, 158 source files, 0 packs below 16 distinct trait
slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for grapevine (Vitis spp.)* |
| Publisher | International Plant Genetic Resources Institute (IPGRI) |
| Release | 1997 |
| Pack source | `sources/01-source.json` (existing; unchanged) |
| PDF SHA-256 | `9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a` |
| Retrieval | Re-downloaded 2026-12-22 via CGSPACE DSpace REST bitstream `23d2764b-dd2a-419e-b0b8-fd8ace0ed8c8` (item handle `10568/72784`); SHA-256 matched the source record exactly |
| Access | Local copy re-verified against the recorded SHA-256; descriptors on printed pp.39–41 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (evaluation descriptors 7.1.5–7.1.14, printed pp.39–41)

Section 7 (Evaluation) was read in the verified text. The manual's general
rule requires observations on 10 plants or parts of plants and specifies BBCH
stage [89] for all ten descriptors; these were preserved on each method. All
ten are grouped ordinal class scales, so each scale carries `allowed_values`
and no continuous unit.

| Descriptor | Trait slug | Scale (states) | Domain | Printed page |
| --- | --- | --- | --- | --- |
| 7.1.5 Bunch length (without peduncle) | `bunch-length-1997` | ordinal 1/3/5/7/9 | morphology | 39 |
| 7.1.6 Berry: thickness of skin (epidermis + hypodermis, Fig. 21) | `berry-skin-thickness-1997` | ordinal 3/5/7 | morphology | 40 |
| 7.1.7 Berry: pedicel length | `berry-pedicel-length-1997` | ordinal 3/5/7 | morphology | 40 |
| 7.1.8 Berry: visibility of hilum | `berry-hilum-visibility-1997` | ordinal 1/2/3 | morphology | 40 |
| 7.1.9 Berry: must yield (without pedicels, crushed and centrifuged at 3000 rpm) | `berry-must-yield-1997` | ordinal 1–5 | quality | 40 |
| 7.1.10 Physiological stage of full maturity of the berry (maximum sugar content) | `berry-full-maturity-stage-1997` | ordinal 1/3/5/7/9 | phenology | 41 |
| 7.1.11 Growth of axillary shoots (>2 cm, middle third near trunk) | `axillary-shoot-growth-1997` | ordinal 1/3/5/7/9 | morphology | 41 |
| 7.1.12 Shoot: length of internodes (mm class ranges) | `shoot-internode-length-1997` | ordinal 1/3/5/7/9 | morphology | 41 |
| 7.1.13 Percentage of berry set (berries per bunch relative to flowers per inflorescence) | `berry-set-percentage-1997` | ordinal 1/3/5/7/9 | yield-components | 41 |
| 7.1.14 Single bunch weight (mean of all bunches per shoot of 10 shoots) | `single-bunch-weight-1997` | ordinal 1/3/5/7/9 | yield-components | 41 |

No unit is invented: the approximate µm (7.1.6), ml juice/100 g (7.1.9),
mm (7.1.12), % (7.1.13) and g (7.1.14) ranges are carried inside the state
descriptions because the source publishes classes, not continuous
measurements.

## Remaining descriptors and rationale

- **Characterization section 6.1 (vegetative)** — remaining shoot hair/colour,
  tendril, young-leaf and mature-leaf descriptors (for example 6.1.3–6.1.4,
  6.1.6–6.1.20, 6.1.23–6.1.42) were not in this bounded evaluation batch.
- **Characterization section 6.2 (inflorescence and fruit)** — remaining
  descriptors include flower sex (6.2.1), berry seed presence (6.2.7), flesh
  anthocyanin (6.2.9), juiciness/firmness (6.2.10–6.2.11), detachment
  (6.2.13), seed length (6.2.14), 100-seed weight (6.2.15) and seed ridges
  (6.2.16).
- **Remaining 7.1.x evaluations** — 7.1.1–7.1.4 (bud burst, inflorescence
  number, veraison), 7.1.15–7.1.19+ (single berry weight, yield, must sugar
  and acidity, rootstock canes) were not added; 7.1.20+ and later evaluation
  sections (for example pathology/resistance) also remain.
- **Sections 8+** — further evaluation/pathology descriptors remain for later
  missions.

## Scientific and rights caveats

- **Grouped ordinal classes only.** 7.1.5–7.1.14 are ordered class scales;
  they are not continuous measurements. Do not average class codes as linear
  quantities or interpolate across gaps.
- **Thresholds and gaps.** 7.1.5 and 7.1.7 print no cm/mm thresholds at all
  for their classes. 7.1.9, 7.1.12, 7.1.13 and 7.1.14 print class ranges with
  gaps (for example 65–66 ml, 100–150 g, 10–20%); record measured values
  alongside classes and do not fill gaps.
- **7.1.6 skin thickness** is epidermis plus hypodermis and depends on
  Fig. 21 (not reproduced); sectioning, measuring device, berry number and
  sampling position are unstated.
- **7.1.9 must yield** requires removing pedicels, crushing and centrifuging
  at 3000 rpm; it must not be pooled with uncentrifuged/pressed juice yields.
  Replicate extraction and temperature are unstated.
- **7.1.10 full maturity** is a relative phenology class defined by maximum
  sugar content; measurement method and sampling interval are unstated. It is
  not a sugar concentration and is distinct from must sugar (7.1.17) and
  berry ripening time (7.1.4).
- **7.1.11 axillary shoots** counts only shoots longer than 2 cm and averages
  within the middle third of shoots close to the trunk; no weighting formula
  is printed.
- **7.1.13 berry set** uses flowers per inflorescence as denominator; flower
  counting rules and treatment of aborted/damaged berries are unstated.
- **7.1.14 single bunch weight** is the mean of all bunches per shoot of 10
  shoots; it is distinct from single berry weight (7.1.15) and bunch weight
  per hectare (7.1.16).
- **General sample rule.** The manual requires observations on 10 plants or
  parts of plants; declarations of the actual sample and aggregation are
  required per study.
- **Pre-existing metadata note.** Records 01–16 carry `source_release: "2010"`
  although the source release is 1997; they were left byte-unchanged in this
  append-only mission. New PACK-EXPAND-020 records use `source_release:
  "1997"`. Disclosed in `report.json`.

## CO cross-references

Workbook lookups were name/trait/method/scale searches against the tracked
local `scientific-library/resources/CO_356.xlsx` (sha256
`28eae3dc6dec259730fb818c41e634a3a60ef3271869d512204953bef8d9406f`) only; no
workbook text was copied and no mapping is approved. Detail is in the pack's
`ONTOLOGY-CROSSWALK.md`. Summary:

- **No candidate found:** 7.1.8 berry visibility of hilum.
- **OIV-aligned candidates:** 7.1.5 (`CO_356:1000038`), 7.1.10
  (`CO_356:1000230`), 7.1.11 (`CO_356:1000087`), 7.1.12
  (`CO_356:1000101`), 7.1.13 (`CO_356:1000173`); scale class is recorded as
  Nominal in CO against the source's ordered classes and growth stage is
  blank, so both need review.
- **Related with terminology/scale conflicts:** 7.1.6 (`CO_356:1000032`,
  trait name "Berry skin" omits thickness); 7.1.7 (`CO_356:1000025`, trait
  name "Berry pedicel", CO scale 1–9 vs source 3/5/7); 7.1.9
  (`CO_356:1000027`, CO 3-point 3/5/7 weight-ratio wording vs source 1–5
  ml/100 g); 7.1.14 (`CO_356:1000044`, "Single cluster weight" terminology).

## What was not done

- No field trial, physical measurement, laboratory assay or independent
  re-measurement was performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was approved; candidates remain reviewer
  questions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
