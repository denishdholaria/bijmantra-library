# PACK-EXPAND-017 crop expansion report — sweetpotato boiled-root sensory completion

**Mission:** PACK-EXPAND-017 (add the 1991 manual's 6.2.9 boiled-root sensory
descriptors that PACK-EXPAND-016 deliberately left out).
**Starting commit (016 head):** `90c7a8316e4ff457f4c3d58678d4c63d0613ebd2`.
**Foundation:** `research/pack-expand-016-sweetpotato-quality`, draft PR #69,
unmerged at the time of writing.
**Scope:** candidate research records only. No scientific, licence, regulatory
or publication approval is claimed or implied.

## Foundation and stacking

This branch is stacked on **PACK-EXPAND-016**, which is itself stacked on
PACK-EXPAND-015. The scientific content of 017 is independent of 016 (it adds
different descriptors from the same 1991 source), but the records share the
sweetpotato pack, ID sequence, manifest, locks and report. The stack keeps
file/ID continuity and lets each mission be reviewed as a separate diff.

**Merge order:** #68 (015) → #69 (016) → this PR. If an earlier PR is rejected,
rebase this branch onto the accepted foundation and keep the 6.2.9 records;
they do not depend on the 6.2.1–6.2.8 records.

## Result

| Pack | Before | Added | After |
| --- | --- | --- | --- |
| sweetpotato | 24 trait slugs / 96 records | 4 traits / 16 records | 28 trait slugs / 112 records |

Together with 016, this covers all of the manual's **6.2 Quality
characteristics** section (6.2.1–6.2.8 chemistry/storage, 6.2.9 boiled-root
sensory). Every pre-existing record is byte-unchanged; the 16 new records form
trait–method–scale–variable chains appended after file/ID suffix 96. Programme
totals on this branch: 45 packs, 3,202 records, 0 packs below 16 distinct trait
slugs.

## Source

No new source file was added. The records cite the same 1991 source as 016:

| Field | Value |
| --- | --- |
| Title | *Descriptors for sweet potato* |
| Publisher | CIP; AVRDC; IBPGR |
| Editor / release | Z. Huamán (ed.), 1991 |
| URL | https://hdl.handle.net/10568/72951 |
| PDF SHA-256 | `c03a5edf03c0bec726b82ce591af00c1f8daa761685b6c9adf23d4f8de3bd28f` |
| Access | Full original read as page images (no usable text layer); 6.2.9 on printed pp.77–78 (PDF pp.41–42) |
| Licence | `unverified`; redistribution **not** allowed |

Only paraphrases with descriptor and page locators are recorded. No PDF,
table, figure or long quotation is committed.

## Additions (section 6.2.9, printed pp.77–78)

All four descriptors share the source's boiling protocol: commercial-size
roots of approximately the same dimensions, totally immersed in boiling water
for approximately the same time for all accessions compared, with the average
score of at least three people recorded.

| Descriptor | Trait | Scale / aggregation | Domains |
| --- | --- | --- | --- |
| 6.2.9.1 | Consistency of boiled storage root | ordinal 1–9 (watery → very hard and non-cooked) | quality |
| 6.2.9.2 | Undesirable colour of boiled storage root | nominal 0–9 (none → purple); modal class or full distribution, **not** a mean code | quality |
| 6.2.9.3 | Texture of boiled storage root flesh | ordinal 1/3/5/7/9 (dry → very moist) | quality |
| 6.2.9.4 | Sweetness of boiled storage root flesh | ordinal 1/3/5/7 (not at all sweet → sweet) | quality |

No unit is assigned to any of the four scales; they are sensory scores, not
chemical measurements.

## CO cross-references

Workbook lookups were name/method/scale searches only; no workbook text was
copied and no mapping is approved. Detail is in the pack's
`ONTOLOGY-CROSSWALK.md`.

- **Consistency** `CO_331:0000710` (Legacy) and **undesirable colour**
  `CO_331:0000711` (Legacy) carry the same 6.2.9.1/6.2.9.2 xrefs and matching
  9-/10-point scales. State labels are not in the workbook and remain
  unverified.
- **Texture** `CO_331:0000263` carries the same 6.2.9.3 xref and a 5-point
  scale. `CO_331:0000265` is a different 9-point scale and is not merged.
- **Sweetness** `CO_331:0000261` is a related 9-point variable with a
  Gruneberg 2019 xref, not the 1991 6.2.9.4 xref. It is a reviewer candidate
  only; the 9-point scale is not merged with the source's 1/3/5/7 scale.
  `CO_331:0000269` is overall taste, a different attribute.

## Caveats and unresolved items

- **The boiling protocol is under-specified.** The source gives no root count,
  dimension tolerance, boiling duration, water temperature/altitude, cooling
  time or panel training. Studies must declare all of them.
- **The nominal colour scale cannot be averaged.** The source's general
  instruction to average at least three assessors is not meaningful for
  nominal classes; record the modal class or the full distribution and
  declare the rule. This is a methodological caveat added by the record, not
  a correction of the source.
- **The ordinal scales are not linear.** Preserve the source codes; do not
  convert them to percentages, Brix, chemical sugar values or a 9-point scale
  from another source.
- **Panel agreement is not reported.** No scorer-agreement, panel-training or
  laboratory-proficiency evidence exists; `experimental_verification` remains
  `none`.
- **Sensory scores are context-dependent.** Boiling time, root size, water
  composition and assessor background can change scores; do not pool values
  across undeclared protocols.

## Rights and approval status

The source has `licence_status: unverified` and
`redistribution_allowed: false`. All new records are `status: candidate`,
`evidence_class: verified-primary` (direct reading of the named source), with
no reviewer field and no approval flag. Passing structural validation is not
scientific correctness, legal clearance or publication approval.
