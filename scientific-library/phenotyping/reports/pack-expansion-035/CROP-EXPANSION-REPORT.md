# PACK-EXPAND-035 crop expansion report — bambara groundnut yield, seed and quality descriptors

**Mission:** PACK-EXPAND-035 (add ten unused 2000 evaluation descriptors from the
bambara groundnut manual to the bambara groundnut pack).
**Starting commit (main):** `10db5d748d67592c331e622d3d1766d451bc7aa2`
(PACK-EXPAND-034).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| bambara-groundnut | 26 trait slugs / 104 records | 10 traits / 40 records | 36 trait slugs / 144 records |

Every pre-existing record is byte-unchanged (104 record files, including all
embedded earlier lock entries); the 40 new records form ten
trait–method–scale–variable chains appended at ID/file suffixes 105–144. No
new source file was added; all new records cite existing source 01 (the 2000
*Descriptors for bambara groundnut (Vigna subterranea)*), which is
byte-unchanged. Programme totals on this commit: **45 packs, 3,914 records,
158 source files, 0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for bambara groundnut (Vigna subterranea)* |
| Citation | IPGRI/IITA/BAMNET, 2000 (revision of IBPGR/IITA/GTZ 1987) |
| Pack source | `sources/01-source.json` (existing; byte-unchanged; legacy metadata retained) |
| PDF SHA-256 | `711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-24 against the SHA-256 recorded in source 01 (CGSPACE item 10568/72704) |
| Access | Evaluation descriptors 8.1.14 and 8.2.1–8.2.4, 8.2.6, 8.2.8–8.2.10, 8.3.1 on printed pp.33–34 (local PDF pages 41–42) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and printed-page locators are recorded. No
PDF, table, figure or long quotation is committed.

## Additions (2000 evaluation descriptors, printed pp.33–34)

All ten scales are continuous with minimum 0 and no stored maximum because the
source prints no numeric bounds. Units are preserved literally as printed.

| Descriptor | Trait slug | Printed stage / scope | Unit | Domain(s) | Printed page |
| --- | --- | --- | --- | --- | --- |
| 8.1.14 Number of days from planting to maturity | `days-planting-to-maturity-2000` | no stage printed; whole plant (phenology) | d | phenology | 33 |
| 8.2.1 Pod length | `pod-length-2000` | within two months after harvest; pod | mm | morphology | 33 |
| 8.2.2 Pod width | `pod-width-2000` | within two months after harvest; pod | mm | morphology | 33 |
| 8.2.3 Shell thickness | `shell-thickness-2000` | within two months after harvest; pod shell | 1/100 mm | morphology | 33 |
| 8.2.4 Shelling percentage | `shelling-percentage-2000` | within two months after harvest; pod (mature seed weight at 12% moisture content) | % | yield-components | 33 |
| 8.2.6 Number of seeds per pod | `seeds-per-pod-2000` | within two months after harvest; pod | seeds per pod | yield-components | 33 |
| 8.2.8 Yield | `seed-yield-per-area-2000` | no stage printed; seed (dried, per unit area) | g/m2 | yield-components | 33 |
| 8.2.9 Seed length | `seed-length-2000` | within two months after harvest; seed | mm | morphology, seed | 34 |
| 8.2.10 Seed width | `seed-width-2000` | within two months after harvest; seed | mm | morphology, seed | 34 |
| 8.3.1 Protein content | `protein-content-2000` | no stage printed; seed | % DW | quality, seed | 34 |

Descriptor 8.2.5 (Number of pods per plant) was already encoded in the pack at
suffix 61 and was not duplicated.

## Scientific caveats preserved

- **8.1.14 number of days from planting to maturity.** Prints only the
  descriptor name and unit `[d]`; no maturity definition, plant proportion,
  planting/emergence baseline, sample size, assessment method or rounding is
  printed. Continuous minimum-0 duration; declare the maturity criterion and
  planting baseline. Distinct from days from sowing to first flowering (7.2.1)
  and to 50% flowering (7.2.2); do not merge phenological events or substitute
  another crop's maturity definition.
- **8.2.1/8.2.2 pod length and width.** Printed timing is within two months
  after harvest with the average of 10 pods. No pod axis or endpoints, whether
  the beak/shell is included, widest point, instrument, pod hydration or
  moisture condition, pod selection rule or rounding is printed; declare them.
  Keep pod length, pod width, shell thickness and pod shape distinct and do
  not infer volume without declared geometry.
- **8.2.3 shell thickness.** Literal printed unit `[1/100 mm]` is preserved
  and not converted to mm or micrometres (1/100 mm = 10 micrometres). Printed
  timing is within two months after harvest with the average thickness of 10
  pods; no shell position/wall, instrument, scale precision, hydration
  condition, selection rule or rounding is printed; declare them.
- **8.2.4 shelling percentage.** Printed timing is within two months after
  harvest, average percentage of 10 pods based on weight of mature seed at 12%
  moisture content. No formula, denominator (pod weight in shell), whether
  ratios or means are averaged, shelling/cleaning method, drying or
  moisture-adjustment protocol or rounding is printed; declare them. Shelling
  percentage is a proportion with definitional 0–100 semantics, but no source
  bounds or thresholds are printed, so the stored scale is minimum 0 with no
  maximum and the assumptions disclose the proportion semantics.
- **8.2.6 number of seeds per pod.** Printed as the average number of 10 pods
  recorded within two months after harvest; no pod selection, shelling method,
  seed definition (filled/aborted/immature) or rounding is printed; declare
  them. Represented as a count-derived continuous mean with minimum 0 that may
  be fractional; do not round to integers unless a rounding rule is declared.
- **8.2.8 yield.** Prints only `Yield [g/m2]` and `Weight of dried seed (at 12%
  moisture content)`. No stage, harvest area or plot size, sampling frame,
  plant density, border/edge handling, drying method, shelling status
  (in-shell or shelled), cleaning/impurity handling, replication or rounding
  is printed; declare them. Literal unit `g/m2` is preserved; do not silently
  convert to kg/ha or another area basis.
- **8.2.9/8.2.10 seed length and width.** Printed timing is within two months
  after harvest with the average of 10 seeds. No seed axis or endpoints, hilum
  orientation, instrument, seed hydration or moisture condition, selection
  rule or rounding is printed; declare them. Keep length, width, shape and
  100-seed weight distinct and do not infer volume without declared geometry.
- **8.3.1 protein content.** Prints only `Protein content [% DW]`; no
  analytical method, nitrogen conversion factor, sample preparation, sample
  size, replication, dry-weight determination or stage is printed; declare
  them. Literal unit `% DW` is preserved; do not substitute fresh-weight `%`,
  g/100 g or nitrogen percentage without a declared conversion.

## CO_366 candidate lookups (unapproved)

The tracked local workbook `scientific-library/resources/CO_366.xlsx` (sha256
`94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe`; 163 data
rows) was inspected on 2026-12-24 by variable/trait/method/scale names and
descriptions. No mapping or equivalence was accepted; details are appended to
`ONTOLOGY-CROSSWALK.md`.

- **8.1.14 — candidates only.** `CO_366:0000176` Mat_DT_day (Maturity time)
  computes days from sowing or emergence to maturity, not planting; no
  maturity definition or plant proportion. `CO_366:0000349` DMat_Ct_Day
  counts days from sowing to full maturity at Full maturity stage. Resolve
  baseline and criterion before any equivalence claim. `CO_366:0000168`
  Mat_Date_ymd is a calendar date, not a duration.
- **8.2.1 — candidate.** `CO_366:0000212` PLng_M_mm; method text matches
  timing and 10-pod average but says "Usually recorded" and gives no axis or
  endpoints.
- **8.2.2 — candidate.** `CO_366:0000215` PWid_M_mm; method text matches
  timing and 10-pod average but gives no width axis/position or instrument.
- **8.2.3 — candidate with conflicts.** `CO_366:0000247` ShellThk_M_um uses
  unit `um` versus the source's literal `1/100 mm` (conversion required) and
  its method text says "average width of 10 pods" rather than thickness.
- **8.2.4 — candidates with conflicts.** `CO_366:0000336` Shell_Cp_Pct has
  Harvest stage and a method typo ("moinsture") and omits the within-two-months
  timing. `CO_366:0000021` PShelling_Cp_pct is named Pod shelling and begins
  "Compute the pod shelling" though its method text matches timing, 10-pod
  average and 12% moisture basis.
- **8.2.6 — candidate.** `CO_366:0000239` PSdN_Cp_sd has a generic computation
  without the 10-pod sample or timing. `CO_366:0000343` SdN_Ct_perplant (seeds
  per plant) and `CO_366:0000468` TotSdN_Ct (total seed number per rep) are
  different entities.
- **8.2.8 — candidates with conflicts.** `CO_366:0000187` SdYAdjW_Cp_gm2 uses
  adjusted-weight basis at 12% moisture and scale g/m2 but Harvest stage, a
  trait description that says per unit area or plant, and a method that only
  says compute per area. `CO_366:0000193` SdYAdjW_Cp_kgha is the same trait on
  kg/ha (conversion required). Fresh-weight variables `CO_366:0000189`,
  `CO_366:0000191`, `CO_366:0000286` and dry-weight variables such as
  `CO_366:0000446`/`CO_366:0000447` are different bases/units, not matches.
- **8.2.9 — candidate with conflict.** `CO_366:0000218` SdLng_M_mm method text
  says "Measure seeds width" before stating average length of 10 seeds; the
  length/width wording is swapped relative to trait/method names.
- **8.2.10 — candidate with conflict.** `CO_366:0000221` SdWid_M_mm method
  text says "Measure seeds length" and "average length of 10 seeds" despite
  the Seed width trait/method names and width scale; wording is swapped.
- **8.3.1 — candidate with conflict.** `CO_366:0000027` SdProt_M_pct uses unit
  `%` rather than the source's literal `% DW`, and its method text only says
  "Standard chemical method for seed protein content method" without
  dry-weight basis, assay, conversion factor or sample protocol.

## Legacy metadata disclosed

Records 01–16 (initial pack) use legacy `-2000-` tokens, `source_release:
"2000"` and short locators without a PDF SHA; records 17–64 (PACK-EXPAND-001)
use `-2000-` tokens, `source_release: "2000 (revision of IBPGR/IITA/GTZ
1987)"` and truncated PDF SHA locators; records 65–104 (PACK-EXPAND-022) use
that same release, full PDF SHA-256 locators and accessed date `2026-12-22`.
All 104 remain byte-unchanged. PACK-EXPAND-035 records 105–144 use `-2000-`
tokens, `source_release: "2000 (revision of IBPGR/IITA/GTZ 1987)"`, accessed
date `2026-12-24` and full PDF SHA-256 locators. Source 01 remains
byte-unchanged with its legacy metadata retained.

Remaining manual descriptors not started here include 7.1.5 photoperiodic
reaction type, 7.2.3 banner length, 7.2.4 dark pigmentation on wings and
banner, 7.4.2.2/7.4.2.3 seed colour/pattern subgroups, 8.3.2 fat content,
8.3.3 carbohydrate content, 9.1/9.2 abiotic stress susceptibility and the
multi-state/marker sections. They remain available for future missions and
human adjudication.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
