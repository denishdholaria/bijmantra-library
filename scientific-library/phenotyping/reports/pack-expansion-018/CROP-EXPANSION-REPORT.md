# PACK-EXPAND-018 crop expansion report — banana evaluation descriptors

**Mission:** PACK-EXPAND-018 (add the 1996 manual's section 7 evaluation
descriptors that PACK-EXPAND-012 deferred).
**Starting commit (main):** `f97d12688461819c9051f461f39c767f0b17b45e`.
**Workflow:** direct-to-main commit authorized by the repository owner on
2026-12-21; no branch or pull request was created for this mission.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| banana | 16 trait slugs / 64 records | 9 traits / 36 records | 25 trait slugs / 100 records |

Every pre-existing record is byte-unchanged; the 36 new records form
trait–method–scale–variable chains appended at ID/file suffixes 65–100. No
new source file was added; all new records cite existing source 02 (the 1996
IPGRI/INIBAP/CIRAD full manual). Programme totals on this commit: **45 packs,
3,238 records, 158 source files, 0 packs below 16 distinct trait slugs.**

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for banana (Musa spp.)* |
| Publisher | IPGRI / INIBAP / CIRAD |
| Release | 1996 |
| Pack source | `sources/02-source.json` (existing; unchanged) |
| PDF SHA-256 | `ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c` |
| Access | Local copy re-verified against the recorded SHA-256; section 7 on printed pp.49–50 |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (section 7, printed pp.49–50)

Section 7 ("Plant descriptors" evaluation chapter) opens with the instruction
to observe at harvest, when the first ripe fruit develops on the bunch, and
to record mean and standard deviation. Descriptors 7.1 (cycle under
evaluation) and 7.2 (number of plants evaluated) are study context and were
not encoded as traits. Descriptors 7.4, 7.6, 7.9, 7.10 and 7.12 duplicate
concepts already in the 2010 key packet and were not duplicated.

| Descriptor | Trait slug | Scale | Unit | Domains |
| --- | --- | --- | --- | --- |
| 7.3 Planting to shooting | `planting-to-shooting-1996` | integer | days | phenology |
| 7.5 Ratoon crop cycle 2 | `ratoon-crop-cycle-1996` | integer | days | phenology |
| 7.7 Pseudostem girth | `pseudostem-girth-1996` | continuous | cm | morphology |
| 7.8 Height of following ratoon | `following-ratoon-height-1996` | continuous | cm | morphology |
| 7.11 Number of fruits | `number-of-fruits-1996` | integer | fruits per bunch | yield-components |
| 7.13 Fruit diameter | `fruit-diameter-1996` | continuous | mm | morphology |
| 7.14 Fruit weight | `fruit-weight-1996` | continuous | g | yield-components |
| 7.15 Living (functional) leaves at flowering | `living-leaves-at-flowering-1996` | integer | leaves | morphology |
| 7.16 Living (functional) leaves at harvest | `living-leaves-at-harvest-1996` | integer | leaves | morphology |

No unit is invented beyond the source's bracketed units; 7.11, 7.15 and 7.16
are counts and carry count units derived from the descriptor names.

## CO cross-references

Workbook lookups were name/method/scale searches only; no workbook text was
copied and no mapping is approved. Detail is in the pack's
`ONTOLOGY-CROSSWALK.md`.

- **Planting to shooting** — `CO_325:0000156` (time from planting to
  shooting, computed days) is a strong candidate; date definitions need
  review.
- **Ratoon crop cycle 2** — `CO_325:0000299` (ratoon crop cycle, computed
  harvest-to-harvest days) is a strong candidate; confirm cycle indexing.
- **Pseudostem girth** — `CO_325:0000160` is a candidate with an unresolved
  internal conflict: trait name says 100 cm from collar, method name says
  75 cm, source says 1 m from base. The 75 cm variant `CO_325:0000664` is not
  merged.
- **Height of following ratoon** — `CO_325:0000308` and `CO_325:0000159` are
  related only: different landmarks (neck of peduncle; petiole of two youngest
  leaves) from the source's last leaf axil, and different stage.
- **Number of fruits** — `CO_325:0000171` is a candidate pending review of its
  trait label ("calculated") versus method ("counting") and the source's
  missing counting rule. The computation variant `CO_325:0000326` is not
  merged.
- **Fruit diameter** — `CO_325:0000347` is a candidate: same mm unit, but CO
  specifies lateral axis while the source states none. The cm variant
  `CO_325:0000232` is not merged.
- **Fruit weight** — `CO_325:0000336` (average finger weight, g, computation)
  is a strong candidate; the single-finger measurement `CO_325:0000174` is a
  different variable and is not merged.
- **Living leaves at flowering / harvest** — `CO_325:0000569` (number of
  functional leaves) is related only: CO defines a ≥50% green-tissue
  threshold not stated by the source and has a monthly schedule rather than
  flowering-only or harvest-only timing. `CO_325:0000901` is an additional
  unitless variant, not merged.

## Report hygiene correction

The pack's `report.json` previously recorded `sources_checked: 1` even though
the manifest carried two source files and PACK-EXPAND-012 records cited source
02. This mission sets `sources_checked` to `2` (the actual manifest count) and
discloses the correction. No source file or pre-existing record was changed.

## Caveats and unresolved items

- **Section 7 context must be declared.** Studies must record cycle under
  evaluation (7.1), number of plants evaluated (7.2), mean and standard
  deviation, and any timing deviation for 7.15 (flowering).
- **Several measurement definitions are unstated by the source:** the
  "functional" leaf threshold (7.15–7.16), the measurement axis and position
  for fruit diameter (7.13), circumference versus diameter and device for
  pseudostem girth (7.7), landmark identification for following-ratoon height
  (7.8), and the counting unit/incomplete-hand rule for number of fruits
  (7.11).
- **Fruit weight is a derived average**, not an individual fruit measurement;
  the source's formula (collective hand weight divided by fruit number) is
  preserved and must not be pooled with single-fruit weights.
- **Ratoon cycle 2 is distinct** from the plant crop cycle already in the
  pack and from other ratoon cycles.
- **Sensory, biochemical and stress sections were not added** (section 8
  abiotic stress, section 9 biotic stress, section 10 biochemical markers);
  those remain deferred for separately scoped missions.
- **Domain-level `quality` coverage is retained from earlier records**; 018
  adds phenology, morphology and yield-components traits only.

## Rights and approval status

The source has `licence_status: unverified` and
`redistribution_allowed: false`. All new records are `status: candidate`,
`evidence_class: verified-primary` (direct reading of the named source), with
no reviewer field and no approval flag. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
