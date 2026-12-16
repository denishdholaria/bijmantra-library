# PACK-EXPAND-015 crop expansion report — three legume completions

**Mission:** PACK-EXPAND-015 (complete the last three packs below 16 distinct
trait slugs, as identified by the PACK-EXPAND-014 coverage audit).
**Starting commit:** `a6b1fac8704ad619ba211b6d6c3da6b376df7766`.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| cowpea | 14 trait slugs / 56 records | 2 | 16 / 64 |
| common-bean | 12 trait slugs / 48 records | 4 | 16 / 64 |
| faba-bean | 15 trait slugs / 60 records | 1 | 16 / 64 |

Programme totals after the mission: **45 packs, 3,154 records, 45/45 packs at
≥16 distinct trait slugs**. Every pre-existing record is byte-unchanged; the
new records form trait–method–scale–variable chains appended after each pack's
previous highest file number and record-ID suffix, and the record locks cover
the new files.

## Sources

The three original IBPGR manuals were retrieved and read directly. Each is a
different source from the pack's existing key-descriptor booklet and was added
as a new source record; licences remain unverified and redistribution is not
allowed.

| Pack | Source | Release | URL | PDF SHA-256 |
| --- | --- | --- | --- | --- |
| cowpea | *Descriptors for cowpea* (IBPGR) | 1983, AGPG: IBPGR/82/80 | https://hdl.handle.net/10568/72871 | `652f8e7154b3b67af895c560cc8281aabba63e0bebb0bf64a18a221ff589f5a8` |
| common-bean | *Phaseolus vulgaris descriptors* (IBPGR) | 1982 | https://hdl.handle.net/10568/72698 | `3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781` |
| faba-bean | *Faba bean descriptors* (IBPGR) | 1985 | https://hdl.handle.net/10568/72876 | `93f706c410eee3b99689be87bf6c522b30c5b0848059ed2ffdeb9494146fc958` |

Cowpea was read from a text-layer PDF. Common bean and faba bean are
image-only PDFs and were read page-by-page from rendered images. Paraphrases
only; no descriptor tables or figures are reproduced in the repository.

## Additions

### cowpea (+2: 14 → 16)

- **Seed shape** — `seed-shape-1983` · IBPGR 1983 descriptor 4.3.1 and Figure 1,
  printed p.17 · nominal 1 kidney / 2 ovoid / 3 crowder / 4 globose /
  5 rhomboid · domains: morphology, seed.
- **Pod width** — `pod-width-1983` · IBPGR 1983 descriptor 6.2.10, printed
  p.22 · mean width in cm of the ten pods measured for length under 4.2.7 ·
  domains: morphology, yield-components.

### common-bean (+4: 12 → 16)

- **Terminal leaflet length** — `terminal-leaflet-length-1982` · IBPGR 1982
  descriptor 4.1.1, printed p.9 · terminal leaflet of the third trifoliate
  leaf, pulvinus to tip, field-grown plants · domains: morphology.
- **Node number on main stem to first inflorescence** —
  `nodes-to-first-inflorescence-1982` · IBPGR 1982 descriptor 4.2.1, printed
  p.9 · mean of 5 plants; first axillary inflorescence for indeterminate
  types, terminal inflorescence for determinate types · domains: morphology.
- **Flower buds per inflorescence** —
  `flower-buds-per-inflorescence-1982` · IBPGR 1982 descriptor 4.2.3 and
  footnote 1, printed p.10 · mean of one inflorescence from each of 10 plants;
  terminal inflorescence for determinate types, lateral inflorescence third
  from the apex for indeterminate types · domains: morphology,
  yield-components.
- **Pod cross-section** — `pod-cross-section-1982` · IBPGR 1982 descriptor
  4.2.8 and Figure 1, printed pp.11-12 · nominal 1 very flat / 2 pear shaped /
  3 round elliptic / 4 figure of eight / 5 other · domains: morphology.

### faba-bean (+1: 15 → 16)

- **Leaflet size** — `leaflet-size-1985` · IBPGR 1985 descriptor 4.1.3,
  printed p.8 · fully expanded leaves at the intermediate flowering nodes ·
  ordinal 3 small / 5 medium / 7 large · domains: morphology.

## Deferred / not encoded

Only the descriptors needed to reach the 16-slug cap were added; the rest of
each manual was not exhaustively assessed for novelty against the existing key
booklet or other pack sources. In particular, faba bean 4.1.2 stem
pigmentation at flowering, 4.1.4/4.1.5 branching and 4.1.7 stem colour were
left for a future reviewer-scoped mission, as were common bean 4.1.2 plant
type and 4.2.9 pod curvature and the remaining cowpea 1983 descriptors. No
deferral is a scientific judgement that those descriptors are unsuitable.

## Caveats and unresolved items

- **common-bean leaflet length has no printed unit.** IBPGR 1982 descriptor
  4.1.1 states the measurement (pulvinus to tip) but prints no unit. The scale
  therefore carries no `unit`; studies must declare the unit used and must not
  pool unit systems.
- **common-bean node count origin is undefined.** The source does not say
  whether the cotyledonary node is counted; studies must declare the starting
  node. The endpoint depends on the declared growth habit.
- **common-bean flower-bud stage is undefined.** The source does not define
  bud size or developmental stage; studies must declare the counting rule.
- **Sample sizes are absent for some descriptors.** Cowpea seed shape and
  common-bean leaflet length/pod cross-section state no sample size or
  replication. Cowpea pod width inherits 4.2.7's ten-pod sample.
- **Cowpea descriptor cross-reference typo.** 6.2.10 refers to "4.2.10"; the
  1983 list has no 4.2.10. It is read as 4.2.7 (pod length) and flagged in the
  pack report rather than silently corrected.
- **No field replication or scorer-agreement evidence** exists for any of the
  new method definitions.

## CO cross-references

Workbook lookups were name/state searches only; no workbook text was copied
and no mapping is approved. Detail is in each pack's `ONTOLOGY-CROSSWALK.md`.

- Cowpea seed shape: `CO_340:00001014` SdShp_EstMat_0to5 is a strong candidate
  (method reference IBPGR 1983; matching categories), but the CO scale name
  "0-5 score" must be reconciled with the printed 1-5 categories.
- Cowpea pod width: `CO_340:00001038` PodWdt_Av_cm matches the ten-pod method;
  the CO method reference string is truncated and the edition must be
  confirmed.
- Common-bean pod cross-section: `CO_335:0000515` PCS is a candidate only; its
  four-state CIAT scale differs from the five-state 1982 source.
- Common-bean leaflet length, node number and flower buds, and faba-bean
  leaflet size: no candidate found in the local CO workbook by name search.

## Rights and approval status

All three sources have `licence_status: unverified` and
`redistribution_allowed: false`. No PDF is committed. All new records are
`status: candidate`, `evidence_class: verified-primary` (direct reading of the
named source), with no reviewer field, no approval flag and no change to any
existing record's scientific content. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
