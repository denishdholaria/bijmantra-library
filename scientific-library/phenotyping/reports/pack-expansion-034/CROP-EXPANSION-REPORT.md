# PACK-EXPAND-034 crop expansion report — quinoa remaining characterization descriptors

**Mission:** PACK-EXPAND-034 (add the two remaining cleanly encodable
characterization descriptors from the 2013 quinoa manual to the quinoa pack).
**Starting commit (main):** `b8efa914e51bf20440075e7e78e611599eac7f1a`
(concurrent research-jobs commit; preflight began at
`5fa4d7d2249159eb8429680b6f3f64da539531fb`, see below).
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 56 trait slugs / 224 records | 2 traits / 8 records | 58 trait slugs / 232 records |

Every pre-existing record is byte-unchanged (224 record files, including all
embedded earlier lock entries); the 8 new records form
trait–method–scale–variable chains appended at ID/file suffixes 225–232. No
new source file was added; all new records cite existing source 01 (the 2013
*Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives*),
which is byte-unchanged. Programme totals on this commit: **45 packs, 3,874
records, 158 source files, 0 packs below 16 distinct trait slugs.**

The quinoa pack now holds 58 source-specific trait slugs across eight domains.
The tracked 2013 manual's remaining characterization/evaluation descriptors
are documented gaps or policy exclusions rather than cleanly encodable trait
records: 7.1 Sowing density and 8.1 Sowing date are trial-management
descriptors; 8.12 Harvest index prints an ambiguous formula layout without a
printed unit; 8.14/8.14.1 Seed protein composition/essential amino acids is
an analyte list with a mg/g protein heading and no per-sample scale. They were
not encoded and remain available for a future, human-adjudicated mission if
the source text/format is clarified.

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives* |
| Citation | Bioversity International/FAO/PROINPA/INIAF/IFAD, 2013 |
| Pack source | `sources/01-source.json` (existing; byte-unchanged; legacy release string retained) |
| PDF SHA-256 | `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| Retrieval | Local full-manual PDF re-verified on 2026-12-23 against the SHA-256 recorded in source 01 (CGSPACE item 10568/69165) |
| Access | Characterization descriptors on printed pp.28 and 35 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (2013 characterization descriptors, printed pp.28 and 35)

Both scales are nominal. The source prints no observation stage for either
descriptor, so no stage is invented. Descriptor 7.9.12 is the only asterisked
minimum descriptor in this set, and its 99-other state is elaborated in
descriptor 7.10 Remarks as printed.

| Descriptor | Trait slug | Stage / scope | Scale (states) | Domain | Printed page |
| --- | --- | --- | --- | --- | --- |
| 7.2 Type of growth | `type-of-growth-2013` | no stage printed; whole plant (type of growth) | nominal 1 herbaceous, 2 shrubby | morphology | 28 |
| 7.9.12 Episperm colour | `episperm-colour-2013` | no stage printed; grain episperm (minimum descriptor) | nominal 1 transparent, 2 white, 3 cream, 4 light coffee, 5 coffee, 6 dark coffee, 7 reddish coffee, 8 black, 99 other (elaborate in descriptor 7.10 Remarks) | quality, seed | 35 |

## Scientific caveats preserved

- **7.2 type of growth.** Prints only states 1 herbaceous and 2 shrubby. No
  observation stage, sample size, plant basis, height/woodiness threshold or
  measurement method is printed; declare them. Section 7's preamble sampling
  instructions are printed for quantitative descriptors, while 7.2 is nominal;
  do not assume they apply silently. States are nominal categories, not an
  ordered severity scale; do not average codes as linear values or convert
  them to measurements. Distinct from growth habit (7.3, simple / branched to
  bottom third / branched to second third / main panicle undefined); do not
  merge type of growth with branching architecture. Sowing density (7.1) is a
  trial-management descriptor and is not modeled here.
- **7.9.12 episperm colour.** Asterisked minimum descriptor in the source
  list. Prints states 1 transparent, 2 white, 3 cream, 4 light coffee, 5
  coffee, 6 dark coffee, 7 reddish coffee, 8 black and 99 other (elaborate in
  descriptor 7.10 Remarks). No observation stage, sample size, lighting,
  magnification, grain preparation or colour chart is printed; declare them.
  Do not import physiological maturity from adjacent grain descriptors.
  Nominal colour categories include the coffee shade series (light, coffee,
  dark, reddish); do not treat them as an ordered scale or average codes as
  linear values. Keep 99 separate and elaborate it in descriptor 7.10 Remarks.
  Keep grain layers/aspects distinct: episperm colour (7.9.12) versus pericarp
  colour (7.9.10), perigonium colour (7.9.3), episperm appearance (7.9.11)
  and pericarp aspect (7.9.9); do not merge layer colours or substitute
  appearance for colour. Grain preparation/removal is not prescribed for this
  descriptor; declare it per study.

## CO_367 candidate lookups (unapproved)

The tracked local workbook `scientific-library/resources/CO_367.xlsx` (sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`; 41 data
rows) was inspected on 2026-12-23 by variable/trait/method/scale names,
descriptions, categories and growth stages. No mapping or equivalence was
accepted; details are appended to `ONTOLOGY-CROSSWALK.md`.

- **7.2 type of growth — no candidate found.** `CO_367:0000013` (`GH_E_1to7`,
  trait `CO_367:0000014` Plant growth habit, method `CO_367:0000015`, scale
  `CO_367:0000016` Plant growth habit 1-3-5-7 Ordinal, growth stage Maturity
  (~ BBCH 89)) is growth-habit descriptor 7.3 (simple/branched architecture),
  not 7.2 type of growth (1 herbaceous / 2 shrubby). Recorded as none-found,
  not invented.
- **7.9.12 episperm colour — no candidate found.** `CO_367:0000071` Panicle
  color is a different organ; the CO seed average RGB variables
  `CO_367:0000138` (Seed average red color), `CO_367:0000142` (Seed average
  green color) and `CO_367:0000145` (Seed average blue color) are numerical
  image colour metrics, not categorical episperm colour states. No pericarp
  or episperm colour variable is present; recorded as none-found, not
  invented.

## Legacy metadata disclosed

Records 01–16 (initial pack) use legacy `-2010-` local-code tokens and
`source_release: "2010"`; records 17–64 (PACK-EXPAND-003) use legacy `-2010-`
tokens and `source_release: "IPGRI quinoa descriptors book (descriptor
numbering as printed)"`; records 65–104 (PACK-EXPAND-021), 105–144
(PACK-EXPAND-031), 145–184 (PACK-EXPAND-032), 185–224 (PACK-EXPAND-033) use
`-2013-` tokens and `source_release: "2013"`. All 224 remain byte-unchanged.
PACK-EXPAND-034 records 225–232 use `-2013-` tokens, `source_release: "2013"`,
accessed date `2026-12-23` and full PDF SHA-256 locators. Source 01 remains
byte-unchanged with its legacy release metadata retained.

## Rights and status

All new records are candidate-only (`status: candidate`,
`evidence_class: verified-primary`, `experimental_verification: none`) with no
reviewer field or approval flag. Source licence status remains `unverified`
and redistribution is not allowed. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
