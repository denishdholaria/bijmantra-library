# PACK-EXPAND-019 crop expansion report — maize deferred 1991 descriptors

**Mission:** PACK-EXPAND-019 (add a bounded batch of deferred 1991 IBPGR/CIMMYT
maize descriptors already carried as pack source 08).
**Starting commit (main):** `82368a47a09f2538b886ea028d4a940790f3210f`.
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| maize | 17 trait slugs / 96 records | 10 traits / 40 records | 27 trait slugs / 136 records |

Every pre-existing record is byte-unchanged (96 record files, including all
embedded earlier lock entries); the 40 new records form
trait–method–scale–variable chains appended at ID/file suffixes 81–120. No
new source file was added; all new records cite existing source 08 (the 1991
IBPGR/CIMMYT full manual). Programme totals on this commit: **45 packs,
3,278 records, 158 source files, 0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for maize / Descriptores para maíz / Descripteurs pour le maïs* |
| Publisher | IBPGR / CIMMYT |
| Release | 1991 |
| Pack source | `sources/08-source.json` (existing; unchanged) |
| PDF SHA-256 | `bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e` |
| Access | Local copy re-verified against the recorded SHA-256; descriptors on printed pp.38–44 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (descriptors 4.1.6–4.3.3 and 6.1.1–6.1.3, printed pp.38–44)

Section 4 (vegetative/ear/kernel data) and section 6 (vegetative plant data)
were read in the verified English text. The section 4.1/4.2/6.1 sample-size
instructions were preserved on each method, including the difference between
"at least 20 representative plants" (4.1.6, 4.1.7, 6.1 section intro) and
"more than 20 representative plants" (4.1.8), and the unstated sample size for
4.1.12, 4.1.13 and 4.2.3.

| Descriptor | Trait slug | Scale | Unit / states | Domains | Printed page |
| --- | --- | --- | --- | --- | --- |
| 4.1.6 Foliage | `foliage-1991` | ordinal | states 3/5/7 | morphology | 38 |
| 4.1.7 Number of leaves above uppermost ear including ear leaf | `leaves-above-ear-1991` | integer | leaves per plant | morphology | 38 |
| 4.1.8 Tillering index | `tillering-index-1991` | continuous | tillers per plant | morphology | 38 |
| 4.1.12 Sheath pubescence | `sheath-pubescence-1991` | ordinal | states 3/5/7 | morphology | 39 |
| 4.1.13 Tassel type | `tassel-type-1991` | nominal | states 1/2/3 (Fig. 1) | morphology | 39 |
| 4.2.3 Kernel row arrangement | `kernel-row-arrangement-1991` | nominal | states 1/2/3/4 (Fig. 2) | morphology | 40 |
| 4.3.3 1000 kernel weight | `thousand-kernel-weight-1991` | continuous | g, adjusted to 10% moisture | yield-components | 42 |
| 6.1.1 Total number of leaves per plant | `total-leaves-per-plant-1991` | integer | leaves per plant | morphology | 44 |
| 6.1.2 Leaf length | `leaf-length-1991` | continuous | cm, ligule to apex | morphology | 44 |
| 6.1.3 Leaf width | `leaf-width-1991` | continuous | cm, mid-way, same leaf as 6.1.2 | morphology | 44 |

No unit is invented beyond the source's bracketed units; leaf and tiller
counts carry count units derived from the descriptor names. Ordinal and
nominal descriptors use the source's printed states and carry
`allowed_values` with no continuous unit.

## Deferred descriptors and rationale

- **4.1.3 Days to ear-leaf senescence** — a distinct phenology timing concept
  (days from sowing to 50% dry ear leaf) versus the pack's existing visual
  plot leaf-senescence score; deferred from this batch.
- **4.1.9 Stem colour, 4.3.1 Kernel type and 4.3.2 Kernel colour** — the
  source asks for up to three states in order of frequency; encoding a bounded
  ordered multi-value nominal response needs a shared convention before
  adding records. Deferred rather than flattened into a single state.
- **4.2.2 Ear damage** — states 0/3/7 mix none with little/severe;
  could be added later with the same ordinal convention.
- **6.1.4 Venation index and 6.2.1 Prolificacy index** — derived ratios whose
  constituent measurements need explicit derivation links; deferred.
- **6.1.5–6.1.17** — tassel orientation/branching/length/size, leaf ligule,
  and Growing Degree Units descriptors were not in this bounded batch,
  notably 6.1.15–16 GDU lack a printed base-temperature/accumulation
  definition in the manual.
- **6.2.x and 6.3.x** — further ear, cob, rachis, kernel-dimension, shape and
  colour descriptors remain for later missions; 6.3.1–6.3.3 require a
  calliper-based kernel measurement rule.
- **Sections 7–8** — abiotic and biotic stress scores (1–9 scale; biotic
  requires origin of infestation/infection) were not added.

## Scientific and rights caveats

- **Sampling and landmarks are under-specified.** Foliage has no printed
  benchmark for small/intermediate/large; leaf counts (4.1.7, 6.1.1) do not
  define which leaves count; tassel type and kernel-row arrangement reference
  Figs. 1–2, which are not reproduced; 4.1.12, 4.1.13 and 4.2.3 do not state a
  sample size; 6.1.2 does not state a measuring device or the uppermost-ear
  identification rule.
- **Leaf width 6.1.3 must be measured on the same leaf measured for 6.1.2**,
  mid-way along its length; do not pair different leaves across plants.
- **1000 kernel weight 4.3.3 is adjusted to 10% moisture content.** Sample
  selection, replication, drying/measurement method and adjustment formula are
  unstated. Do not pool with unadjusted grain mass, per-plot grain mass, or
  12.5% moisture-adjusted ontology candidates; preserve the moisture basis.
- **Ordinal/nominal states are ranks or categories** (3/5/7 or 1/2/3/4); do
  not treat them as linear quantities or average nominal codes without a
  stated scale use.
- **Leaf counts and tillering index are distinct** (4.1.7 leaves above the
  ear, 6.1.1 total leaves, 4.1.8 tillers per plant).
- **Report hygiene fix disclosed.** `report.json` `sources_checked` was
  corrected from 7 to 8 to match the manifest's eight source files (source 08
  was added by PACK-EXPAND-008); no source file changed. The maize `README.md`
  was refreshed from its stale 56-record summary to the current 136-record
  totals with 008/019 expansion history.

## CO cross-references

Workbook lookups were name/method/scale searches against the local CO_322
index only; no workbook text was copied and no mapping is approved. Detail is
in the pack's `ONTOLOGY-CROSSWALK.md`. Summary:

- **Strong candidates:** 4.1.8 tillering index (`CO_322:0000921`), 4.2.3
  kernel row arrangement (`CO_322:0000693`, stage wording differs: CO R6 vs
  source after harvest), 6.1.2 leaf length (`CO_322:0000780`, method matches
  source landmarks; related `CO_322:0000702`), 6.1.3 leaf width
  (`CO_322:0000782`, method matches same-leaf mid-width rule).
- **Scale/stage conflicts:** 4.1.12 sheath pubescence (`CO_322:0000924` uses
  1-3 density at anthesis vs source 3/5/7 at flowering); 4.1.13 tassel type
  (`CO_322:0000952` state 2 is secondary vs source primary-secondary).
- **Moisture-basis mismatch:** 4.3.3 1000 kernel weight — CO_322 variables
  cover dry weight (`CO_322:0000723`), fresh weight (`CO_322:0001013`) and
  12.5% moisture-adjusted (`CO_322:0001009`), none matching the source's 10%
  adjustment.
- **No candidate found locally:** 4.1.6 foliage, 4.1.7 leaves above ear, 6.1.1
  total leaves. Candidate checks remain open at review.

## What was not done

- No field trial, physical measurement, laboratory assay or independent
  re-measurement was performed; `experimental_verification` remains `none`.
- No CO mapping or equivalence was approved; candidates remain reviewer
  questions.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted. Structural validation is not
  scientific or legal approval.
