# PACK-EXPAND-016 crop expansion report — sweetpotato quality chemistry and storage completion

**Mission:** PACK-EXPAND-016 (add the 1991 sweetpotato quality-characteristic
descriptors that the 2010 key booklet does not carry).
**Starting commit (main fork):** `a6b1fac8704ad619ba211b6d6c3da6b376df7766`;
**foundation commit:** `e1006ee13232a230736f4e84dc3583e1f6ec6fe3`.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Foundation and stacking

This branch is stacked on **PACK-EXPAND-015** (commit
`e1006ee13232a230736f4e84dc3583e1f6ec6fe3`, draft PR #68, unmerged at the time
of writing). The stacking is a validation-contract dependency, not a scientific
one: 015's programme snapshot test asserts exact record/trait counts for every
pack, so 016 must extend that test when it adds sweetpotato records. The 016
commit also carries the one-line union of the `test_pack_expand_014.py` growth
allowance, which both missions touch.

If PR #68 is rejected or substantially rewritten, rebase 016 onto `main`,
drop the 015 commits, and keep only the 016 pack/report/test changes plus the
same append-only growth allowances. No 015 record is modified by 016.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sweetpotato | 16 trait slugs / 64 records | 8 | 24 trait slugs / 96 records |

The pack intentionally exceeds the 16-slug minimum. The additions are the
eight **6.2.1–6.2.8** descriptors from the manual's **6.2 Quality
characteristics** section, which address the programme's nutrient, quality and
postharvest coverage gaps rather than restating morphology.

**Deliberately out of scope:** the manual continues with **6.2.9 Boiled
storage root** (consistency, undesirable colour, texture, sweetness). Those
four sensory descriptors require a standardised cooking and panel protocol
and are left for a separately scoped follow-up; this mission does not claim to
have completed all of section 6.2.

Every pre-existing record is byte-unchanged; the 32 new records form
trait–method–scale–variable chains appended after file/ID suffix 64, and the
record locks cover the new files. Programme totals on this branch: 45 packs,
3,186 records; no pack is below 16 distinct trait slugs (the three legume
packs are completed by the unmerged PACK-EXPAND-015 foundation described
above).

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
  respectively. Both CO variables are marked Legacy. The keeping-quality
  workbook row names a 3-point ordinal scale but does not list its state
  labels, so the 3/5/7 match is not yet verified.
- **Dry matter**, **starch**, **total sugar**, **carotene** and **sprouting
  ability** each have a related CO variable, but the CO method (computation,
  NIRS, HPLC) or scale (ordinal 1-9) differs from the 1991 source. The CO
  carotene metadata is internally inconsistent about fresh- versus dry-weight
  basis. They are reviewer candidates, not equivalences.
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
