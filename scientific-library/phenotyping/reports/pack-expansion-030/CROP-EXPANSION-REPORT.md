# PACK-EXPAND-030 crop expansion report — remaining grapevine evaluation and rootstock descriptors

**Mission:** PACK-EXPAND-030 (add the remaining 8 unused 1997 IPGRI
evaluation/rootstock descriptors to the grapevine pack).
**Starting commit (main):** `b209a03acfde362e9fe58e5d939562fcaeda6c29`
(PACK-EXPAND-029).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| grape | 26 trait slugs / 104 records | 8 traits / 32 records | 34 trait slugs / 136 records |

Every pre-existing record is byte-unchanged (104 record files, including all
embedded earlier lock entries); the 32 new records form
trait–method–scale–variable chains appended at ID/file suffixes 105–136. No
new source file was added; all new records cite existing source 01 (the 1997
IPGRI *Descriptors for grapevine (Vitis spp.)*), which is byte-unchanged.
Programme totals on this commit: **45 packs, 3,746 records, 158 source files,
0 packs below 16 distinct trait slugs.**

The grape pack now covers all 21 printed 7.1.1–7.1.21 evaluation/rootstock
descriptors. Other manual descriptors remain (including unencoded
characterization 6.1/6.2 descriptors and section 8+ abiotic stress and later
sections); this mission was scoped only to the remaining 7.1 descriptors.

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for grapevine (Vitis spp.)* |
| Publisher | International Plant Genetic Resources Institute (IPGRI) |
| Release | 1997 |
| Pack source | `sources/01-source.json` (existing; byte-unchanged) |
| PDF SHA-256 | `9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-23 against the SHA-256 recorded in source 01; original CGSPACE DSpace bitstream retrieval metadata retained |
| Access | Descriptors on printed pp.39–43 (PDF pp.44–48) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (remaining 7.1 evaluation/rootstock descriptors, printed pp.39–43)

All eight scales are grouped ordinal classes; each scale carries
`allowed_values` and no continuous unit. Printed stages and scopes are
preserved exactly; 7.1.20 and 7.1.21 print no stage bracket, so no scope stage
is invented.

| Descriptor | Trait slug | Stage | Scale (states) | Domain | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.1.2 Time of bud burst [U-2] (varieties not for fruit production; ★) | `time-of-bud-burst-non-fruit-1997` | BBCH 5-9 (bud burst) | ordinal 1/3/5/7/9 | phenology | 39 |
| 7.1.3 Inflorescence: number of inflorescences per shoot [O-153] | `inflorescences-per-shoot-1997` | 61-68 | ordinal 1/2/3/4 | yield-components | 39 |
| 7.1.16 Bunch weight [kg/ha] [O-504] | `bunch-weight-per-hectare-1997` | 89 | ordinal 3/5/7 | yield-components | 42 |
| 7.1.17 Sugar content of must [%] [O-505] | `must-sugar-content-1997` | 89 | ordinal 3/5/7 | quality | 42 |
| 7.1.18 Total acid content of must [O-506] | `must-total-acid-content-1997` | 89 | ordinal 1/3/5/7/9 | quality | 42 |
| 7.1.19 Rootstock: yield of canes/ha [O-551] | `rootstock-cane-yield-1997` | 00 | ordinal 1/3/5/7/9 | yield-components | 42 |
| 7.1.20 Rootstock: formation of callus (upper end) [O-552] | `rootstock-callus-formation-1997` | none printed | ordinal 1/3/5/7/9 | morphology | 43 |
| 7.1.21 Rootstock: adventitious root formation [O-553] | `rootstock-adventitious-root-formation-1997` | none printed | ordinal 1/3/5/7/9 | morphology | 43 |

## Scientific caveats preserved

- **7.1.2 is restricted and parallel to 7.1.1.** It applies only to
  varieties not for fruit production, is starred (★) as a minimum/highly
  discriminating descriptor, prints stages [5-9] with no day thresholds or
  calendar anchor, and is a parallel descriptor to 7.1.1 (fruit-production
  varieties). Do not pool 7.1.1 and 7.1.2 observations without explicit
  labelling. The pre-existing 7.1.1 method record (suffix 54) remains
  byte-unchanged and its statement that 7.1.2 was not encoded is superseded
  prospectively; this is disclosed in `report.json` and `README.md`.
- **7.1.3 count classes.** Prints fractional boundaries (1 up to 1, 1.1 to 2,
  2.1 to 3, more than 3) with codes 1–4; do not convert codes to raw counts or
  interpolate within/between classes. The source prints no counting-window or
  averaging rule beyond the general 10-plant sample and middle-third shoot
  guidance; declare them.
- **7.1.16 bunch weight [kg/ha].** Only three states are printed (3 low, 5
  medium, 7 high), with no numeric kg/ha or hl/ha thresholds. A conversion
  factor of 1.3 from hl/ha to kg/ha is noted; declare yield area basis and
  measurement method. Distinct from single bunch weight (7.1.14) and must
  yield (7.1.9).
- **7.1.17 must sugar content.** Approximate labels (~15%, ~18%, ~21% sugar
  for 3/5/7) are printed; they are not exact cut-offs. Cluster yield and the
  method used must be specified in descriptor 7.2 Notes. Record measured
  sugar and method alongside classes.
- **7.1.18 total acid content of must.** Numeric columns are expressed in
  milliequivalents with printed tartaric acid [g/L] and sulphuric acid [g/L]
  values for classes 1/3/5/7/9; only the state 1 row prints ≤ for the acid
  columns (≤3 g/L tartaric, ≤2 g/L sulphuric), and the other numeric entries
  are printed class values, not automatically upper limits. The method
  averages healthy fully turgescent berries of all bunches of 10 shoots.
  Preserve the chosen acid basis and do not silently convert or interpolate.
- **7.1.19 rootstock cane yield.** Prints stage [00] and example rootstocks
  (Rupestris du Lot, 3309 Couderc, Kober 5BB) illustrating states 1/5/9, not
  numeric limits. Headings 7.1.19.1 Number of vines per hectare and 7.1.19.2
  Total length of rootstocks [m/ha] appear below it with no states or
  methods; they are not merged or invented.
- **7.1.20 callus formation.** Assessed on woody cuttings at 25-30°C at the
  upper end; method must be specified in descriptor 7.2 Notes. Examples 41B,
  Kober 5BB and *Vitis riparia* 'Gloire de Montpellier' illustrate states; no
  numeric callus thresholds or stage bracket are printed.
- **7.1.21 adventitious root formation.** Capability under normal propagation
  conditions, observed on woody cuttings; method must be specified in
  descriptor 7.2 Notes. Examples *Vitis berlandieri*, Kober 5BB and *Vitis
  riparia* 'Gloire de Montpellier' illustrate states; no numeric root-count or
  percentage thresholds or stage bracket are printed. Keep distinct from
  callus formation (7.1.20).
- **General sampling rule.** The manual states observations should be made on
  10 plants or parts of plants, with shoot observations in the middle third
  of the shoot and mature-leaf observations on leaves in the middle third
  just above the raceme. Declare actual sample, aggregation and any timing or
  propagation details per study.
- **Legacy metadata disclosed.** Records 01–16 (Wave 3 pending-packs) use
  short locators without a PDF SHA and `source_release: "2010"`; records
  17–64 (PACK-EXPAND-004) and 65–104 (PACK-EXPAND-020) use full PDF SHA-256
  locators and `source_release: "1997"`. All 104 are byte-unchanged. New 030
  records (105–136) use full SHA-256 locators, `source_release: "1997"` and
  accessed date `2026-12-23`.

## CO_356 cross-references

Workbook lookups were name/trait/method/scale searches against the tracked
local `scientific-library/resources/CO_356.xlsx` (sha256
`28eae3dc6dec259730fb818c41e634a3a60ef3271869d512204953bef8d9406f`; 165
variable rows / 156 trait IDs) only; no workbook text was copied and no
mapping or equivalence is accepted. Details are in the pack's
`ONTOLOGY-CROSSWALK.md`. All candidates require human review of scale class
(CO Nominal vs source ordered), state labels/ranges, units, growth stage and
method detail.

- **No 7.1.2 non-fruit candidate found.** `CO_356:1000226` `BUDB_OIV`
  (trait `CO_356:2000000` Budbreak; method `CO_356:3000093` OIV:301; scale
  `CO_356:4000028` S1_9_by2) cites 7.1.1/OIV:301/UPOV:1 and is
  fruit-production scope only; it must not be pooled or equated with the
  non-fruit 7.1.2 descriptor.
- **Candidate OIV-aligned variables (all candidate only):** 7.1.3
  `CO_356:1000092` (`FERT_OIV`; trait `CO_356:2000061`; OIV:153; scale
  `CO_356:4000024` S1_4; class Nominal; 1-2-3-4); 7.1.16 `CO_356:1000248`
  (`YIELD_OIV`; trait `CO_356:2000168`; OIV:504; scale `CO_356:4000028`
  S1_9_by2; synonym "Yield per m2"); 7.1.17 `CO_356:1000219` (`MUST_SUG_OIV`;
  trait `CO_356:2000146`; OIV:505; trait description "Necessary
  complement:Sampling date"); 7.1.18 `CO_356:1000234` (`MUST_TA_OIV`; trait
  `CO_356:2000158`; OIV:506); 7.1.19 `CO_356:1000197` (`CANES_Y_OIV`; trait
  `CO_356:2000130`; OIV:551); 7.1.20 `CO_356:1000196` (`MORPHO_OIV_552`;
  trait `CO_356:2000129`; OIV:552); 7.1.21 `CO_356:1000195`
  (`MORPHO_OIV_553`; trait `CO_356:2000128`; OIV:553). All seven use scale
  `CO_356:4000028` S1_9_by2 with class Nominal and blank growth stage, and
  all have state/class/unit/stage and method-detail conflicts against the
  source.
- **Explicitly not candidates:** `CO_356:1000153` `MUST_pH_OIV` measures pH,
  not total acid; `CO_356:1000027` `MUST_Y_OIV` is a different must-yield
  trait (Bioversity 7.1.9), not 7.1.16.

## What was not done

- No field trial, physical measurement, laboratory assay or independent
  re-measurement was performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was approved; candidates remain reviewer
  questions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
