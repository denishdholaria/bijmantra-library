# PACK-EXPAND-021 crop expansion report — quinoa evaluation/stress descriptors

**Mission:** PACK-EXPAND-021 (add a bounded batch of unused 2013 evaluation and
abiotic-stress descriptors to the quinoa pack).
**Starting commit (main):** `b9a1f27489d4cb437afc8edf35524ffa080e5e02`.
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| quinoa | 16 trait slugs / 64 records | 10 traits / 40 records | 26 trait slugs / 104 records |

Every pre-existing record is byte-unchanged (64 record files, including all
embedded earlier lock entries); the 40 new records form
trait–method–scale–variable chains appended at ID/file suffixes 65–104. No
new source file was added; all new records cite existing source 01 (the 2013
*Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives*).
Programme totals on this commit: **45 packs, 3,358 records, 158 source files,
0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives* |
| Publisher | Bioversity International, FAO, PROINPA, INIAF and IFAD |
| Release | 2013 |
| Pack source | `sources/01-source.json` (existing; unchanged) |
| PDF SHA-256 | `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| Retrieval | Local copy re-verified 2026-12-22 against the recorded SHA-256 (CGSPACE item `10568/69165`); match confirmed |
| Access | Full original read; descriptors on printed pp.37–39 (section 9 scale on p.38) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions

| Descriptor | Printed name | Trait slug | Scale | Domain | Printed page |
| --- | --- | --- | --- | --- | --- |
| 8.2 | Emergence vigour | `emergence-vigour-2013` | ordinal 1/2/3 (low/regular/high) | phenology, seedling | 37 |
| 8.6 | Number of days to end of flowering [d] | `days-to-end-of-flowering-2013` | integer days (min 0) | phenology | 37 |
| 8.7 | Number of days to milk stage [d] | `days-to-milk-stage-2013` | integer days (min 0) | phenology | 37 |
| 8.8 | Number of days to soft dough stage [d] | `days-to-soft-dough-stage-2013` | integer days (min 0) | phenology | 37 |
| 8.9 | Number of days to 50% physiological maturity [d] (minimum) | `days-to-50pct-physiological-maturity-2013` | integer days (min 0) | phenology | 37 |
| 8.11 | Effusion of saponin (printed "Eflusion of saponin") | `saponin-effusion-2013` | ordinal 0/3/5/7 | quality, seed | 38 |
| 8.13 | Seed protein content [% DW] (minimum) | `seed-protein-content-2013` | continuous % DW, 0–100 bounds | quality, seed | 38 |
| 9.1 | Reaction to frost (minimum) | `reaction-to-frost-2013` | ordinal 1/3/5/7/9 | abiotic-stress | 39 (scale p.38) |
| 9.3 | Reaction to drought (minimum) | `reaction-to-drought-2013` | ordinal 1/3/5/7/9 | abiotic-stress | 39 (scale p.38) |
| 9.5 | Reaction to hail | `reaction-to-hail-2013` | ordinal 1/3/5/7/9 | abiotic-stress | 39 (scale p.38) |

Descriptions were read from the verified text layer. The manual's evaluation
preamble says the asterisk marks minimum descriptors; 8.9, 8.13, 9.1 and 9.3
are marked in the source (8.12 is also minimum but was not in this batch).

## Remaining descriptors and rationale

- **Characterization section 7** — many descriptors remain: 7.1 sowing
  density; 7.2 growth type; 7.4 plant height and 7.5.3 already present;
  remaining 7.5.x stem shape/diameter/axils/striae/lodging; 7.6.1/7.6.3
  branching; 7.7 leaf descriptors; 7.8 inflorescence descriptors (male
  sterility, panicle colour at flowering/maturity, width, density); 7.9 grain
  perigonium/episperm/pericarp aspect/colour, grain thickness, hectolitre
  weight, and so on.
- **Evaluation section 8** — 8.1 sowing date is an operational date, 8.12
  harvest index is printed with an ambiguous formula "HI =
  (GW/BW+GW * 100)" where GW = grain weight and BW = brushwood weight; it was
  not added because the formula's parentheses are ambiguous and need human
  interpretation. 8.14 seed protein composition (mg/g protein) has an amino
  acid sub-list (8.14.1) and was deferred for a dedicated design decision.
- **Abiotic section 9** — 9.2 reaction to high temperatures and 9.4 reaction
  to high soil moisture remain; they share the same 1–9 susceptibility scale.
- **Biotic section 10** — pest/disease susceptibility descriptors remain
  (10.1.x, 10.2.x, 10.3 bird damage) along with sections 11–14 (markers,
  cytology, genes).

## Scientific and rights caveats

- **Ordinal classes are not linear quantities.** 8.2 (1/2/3), 8.11
  (0/3/5/7) and 9.1/9.3/9.5 (1/3/5/7/9) are ordered classes; do not average
  codes as measurements.
- **Days-from-sowing counts.** 8.6–8.9 are integer day counts from sowing
  with 100% or 50% thresholds; observation interval and rounding convention
  are unstated. 8.9 prints no physiological-maturity criterion at all — the
  user must declare one (for example seed moisture, hardness or colour).
- **8.2 emergence vigour** gives no sample size, plot basis, scoring date or
  distinction between germination and emergence.
- **8.11 saponin effusion** is printed "Eflusion of saponin". Source specifies
  0.5 g sample stirred in 5 ml distilled water and foam states 0 none, 3 few,
  5 intermediate, 7 many, but no stirring time/speed, water temperature,
  tube dimensions, reading/settling time, particle size or replication. It is
  distinct from binary saponin presence (8.10).
- **8.13 seed protein content** is % dry weight (source phrase "Percentage of
  100 g of dry seed weight"); assay method, nitrogen-to-protein conversion
  factor, grinding, subsampling and replication are unstated. Do not pool with
  fresh-weight percentages or g/kg forage crude protein.
- **Abiotic stress section 9** is scored under natural conditions only, and
  conditions must be clearly specified. Frost allows cold or warm season;
  drought must be scored during the diurnal period for at least four weeks;
  hail has no extra method text. Lower scores mean less susceptibility
  (1 = very low or no visible sign; 9 = very high) — direction must not be
  inverted accidentally. No symptoms, plant part, sample size or timing are
  printed.
- **Legacy metadata inconsistency disclosed.** Pre-existing records 01–16
  carry `source_release: "2010"` and records 17–64 carry
  `source_release: "IPGRI quinoa descriptors book (descriptor numbering as printed)"`;
  all 64 use the legacy `-2010-` local_code year token, although the manual is
  dated 2013. They were left byte-unchanged in this append-only mission.
  New PACK-EXPAND-021 records use `-2013-` local codes and
  `source_release: "2013"`.
- **Rights remain unverified.** `redistribution_allowed: false`; no PDF or
  table is committed.

## CO cross-references

Workbook lookups were name/trait/method/scale searches against the tracked
local `scientific-library/resources/CO_367.xlsx` (sha256
`a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c`) only; no
workbook text was copied and no mapping is approved. Detail is in the pack's
`ONTOLOGY-CROSSWALK.md`. All ten descriptors had **no candidate** in the
41-row CO_367 workbook by the recorded searches (emergence/vigour,
flowering, milk stage, soft dough, physiological maturity, saponin/foam,
protein, frost, drought, hail). CO_367 has `CO_367:0000095` Growth stage
(BBCH) and maturity-stage traits (for example seed shattering), which are
related stage scores but not days-from-sowing measures; they were not
asserted as candidates.

## What was not done

- No field trial, physical measurement, laboratory assay or independent
  re-measurement was performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was approved; candidates remain reviewer
  questions (here, none were found).
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
