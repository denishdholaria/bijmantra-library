# CO_322 Maize Crop Ontology crosswalk — original identifiers only
[Official Crop Ontology portal](https://cropontology.org/ontology/CO_322/Maize) and [2024 evaluation article](https://pmc.ncbi.nlm.nih.gov/articles/PMC11201045/), Methods Table 3. **A matching label is not an exact validated trait-method-scale equivalence.**

| Identifier | Original kind | Original label / construct | Verification | Locator |
|---|---|---|---|---|
| CO_322:0000030 | Trait | Anthesis time | Official original page inspected | [term](https://cropontology.org/term/CO_322:0000030) |
| CO_322:0000031 | Trait | Silking time | Official original page inspected | [term](https://cropontology.org/term/CO_322:0000031) |
| CO_322:0000017 | Trait | Ear height | Official original page inspected | [term](https://cropontology.org/term/CO_322:0000017) |
| CO_322:0000012 | Trait | Senescence | Official original page inspected | [term](https://cropontology.org/term/CO_322:0000012) |
| CO_322:0000794 | Variable | Ant_Cmp_Cday (thermal time) | Original variable page inspected; not days-after-planting variable | [term](https://cropontology.org/term/CO_322:0000794) |
| CO_322:0000001 | Trait (reported) | Anthesis-silking interval | 2024 article Table 3 references it; original portal page unavailable; NOT verified at primary source | [term](https://cropontology.org/term/CO_322:0000001) |
| CO_322:0000994 | Trait (reported) | Plant height | 2024 article Table 3 references it; original portal page unavailable; NOT verified at primary source | [term](https://cropontology.org/term/CO_322:0000994) |

The original portal separately exposes traits, methods, scales, and variables; verified original variable CO_322:0000794 explicitly uses accumulated heat units (degree-day computation), **not** calendar days after planting. Do not map it to machine candidate `anthesis-50-variable` as an exact observation variable. Source-issued trait identifiers are not duplicated into arbitrary BijMantra `external_origin` fields because the eleven local records are locally extracted measurement candidates, not unmodified publisher-issued records.

The official term pages were accessed on 10 December 2026, but original frozen release/checksum/licence was not verified; this is a *snapshot of live pages* only. 2024 Table 3 additionally suggests CO_322:0000001 for ASI and CO_322:0000994 for plant height, but these **remain secondary-only proposed mappings** until their original term pages and releases can be checked. Do not invent method/scale IDs from neighbouring numbers.

Mapping relation for the verified four trait terms is at best **related** pending original publisher-issued method-scale combination and scope verification. No machine-readable exact crosswalk claim and no external origin record is promoted.

## PACK-EXPAND-008 candidate additions (2026-12-15)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Root lodging % (maize, IBPGR/CIMMYT descriptors)** — no candidate verdict asserted in this wave: local CO_322 index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Stalk lodging % (maize, IBPGR/CIMMYT descriptors)** — no candidate verdict asserted in this wave: local CO_322 index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Husk cover (maize, IBPGR/CIMMYT descriptors)** — no candidate verdict asserted in this wave: local CO_322 index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Number of kernel rows (maize, IBPGR/CIMMYT descriptors)** — no candidate verdict asserted in this wave: local CO_322 index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Ear length (maize, IBPGR/CIMMYT descriptors)** — no candidate verdict asserted in this wave: local CO_322 index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
- **Root volume class (maize, IBPGR/CIMMYT descriptors)** — no candidate verdict asserted in this wave: local CO_322 index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review
