# PACK-EXPAND-016 crop expansion report — sweetpotato quality completion

**Mission:** PACK-EXPAND-016 (add the 1991 sweetpotato quality-characteristic
descriptors that the 2010 key booklet does not carry).
**Starting commit:** `a6b1fac8704ad619ba211b6d6c3da6b376df7766`.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sweetpotato | 16 trait slugs / 64 records | 8 | 24 trait slugs / 96 records |

The pack intentionally exceeds the 16-slug minimum. The additions are the
complete **6.2 Quality characteristics** section of the full manual, which
addresses the programme's nutrient, quality and postharvest coverage gaps
rather than restating morphology.

Every pre-existing record is byte-unchanged; the 32 new records form
trait–method–scale–variable chains appended after file/ID suffix 64, and the
record locks cover the new files. Programme totals on this branch: 45 packs,
3,158 records; no pack is below 16 distinct trait slugs.

## Source

| Field | Value |
| --- | --- |
| Title | *Descriptors for sweet potato* |
| Publisher | CIP; AVRDC; IBPGR |
| Editor / release | Z. Huamán (ed.), 1991 |
| URL | https://hdl.handle.net/10568/72951 |
| PDF SHA-256 | `c03a5edf03c0bec726b82ce591af00c1f8daa761685b6c9adf23d4f8de3bd28f` |
| Access | Full original read as page images (no text layer); descriptors on printed pp.75-76 (PDF pp.39-40) |

The source was added as a new source record (`sources/02-source.json`) because
it is a different publication from the pack's 2010 key-descriptor booklet.
Licence remains unverified and redistribution is not allowed; no PDF, table or
figure is committed.

## Additions (all from section 6.2, printed pp.75-76)

| Descriptor | Trait | Scale / unit | Domains |
| --- | --- | --- | --- |
| 6.2.1 | Storage root dry matter content | continuous, % (0-100) | quality |
| 6.2.2 | Storage root nitrogen content | continuous, % N (0-100), Kjeldahl | quality, nutrient |
| 6.2.3 | Storage root crude fibre | continuous, % fresh weight (0-100) | quality, nutrient |
| 6.2.4 | Storage root starch content | continuous, % dry weight (0-100) | quality, nutrient |
| 6.2.5 | Storage root total alcohol-soluble sugar | continuous, % (0-100), phenol-sulfuric | quality, nutrient |
| 6.2.6 | Storage root carotene content | continuous, mg/100 g fresh weight | quality, nutrient |
| 6.2.7 | Keeping quality of stored storage roots | ordinal: 3 poor / 5 medium / 7 good | quality, postharvest |
| 6.2.8 | Sprouting ability of stored storage roots | continuous, sprouts per root after 30 days | postharvest |

Exact locators (descriptor + printed page + PDF page + SHA-256) are stored on
every record. Only paraphrases are recorded.

## CO cross-references

Workbook lookups were name/method/scale searches only; no workbook text was
copied and no mapping is approved. Detail is in the pack's
`ONTOLOGY-CROSSWALK.md`.

- **Crude fibre** and **keeping quality** are the strongest candidates: the CO
  variables carry `Huaman1991:Def_6.2.3` and `Huaman1991:Def_6.2.7`
  respectively, and keeping quality uses the same 3/5/7 states.
- **Dry matter**, **starch**, **total sugar**, **carotene** and **sprouting
  ability** each have a related CO variable, but the CO method (computation,
  NIRS, HPLC) or scale (ordinal 1-9) differs from the 1991 source. They are
  reviewer candidates, not equivalences.
- **Nitrogen** has no elemental-nitrogen candidate in the local CO_331
  workbook; CO protein variables are a different measurand. No nitrogen-to-
  protein conversion is encoded.

## Caveats and unresolved items

- **Method references are not inspections.** Crude fibre, starch and carotene
  cite suggested methodology only by bibliographic reference; those references
  were not retrieved or read. The records require studies to declare and cite
  the exact assay.
- **Dry matter has no prescribed method.** The source names the characteristic
  but gives no formula or drying protocol; studies must declare both and the
  weight basis.
- **Nitrogen is elemental nitrogen, not protein.** The source gives no
  fresh/dry basis for nitrogen, sugar or dry matter. Declare the basis and do
  not pool values from different methods.
- **Keeping quality and sprouting storage conditions are undefined.** The
  source gives no temperature, humidity or light regime (sprouting fixes only
  30 days). Declare the storage environment and sample size.
- **Carotene is not specified as beta-carotene.** The record deliberately says
  "carotene"; analysts must declare the analyte and calculation.
- **No field replication, laboratory proficiency or scorer-agreement
  evidence.** All `experimental_verification` values remain `none`.

## Rights and approval status

The source has `licence_status: unverified` and
`redistribution_allowed: false`. All new records are `status: candidate`,
`evidence_class: verified-primary` (direct reading of the named source), with
no reviewer field and no approval flag. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
