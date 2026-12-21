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


## PACK-EXPAND-019 candidate additions (2026-12-21)

Candidate variable-level references for expansion traits from the 1991 IBPGR/CIMMYT manual (descriptors 4.1.6, 4.1.7, 4.1.8, 4.1.12, 4.1.13, 4.2.3, 4.3.3, 6.1.1, 6.1.2, 6.1.3). Lookups were made against the local CO_322 workbook index (names, method descriptions, scale classes/states, growth stage only); no CO text was copied and **no mapping or equivalence is approved**. Every entry is a candidate requiring human review.

- **Foliage rating (4.1.6)** — no candidate found in the local CO_322 index (no matching foliage/total-leaf-surface term); candidate check required at review.
- **Number of leaves above the uppermost ear including ear leaf (4.1.7)** — no candidate found in the local CO_322 index (no leaf-count term); candidate check required at review.
- **Tillering index (4.1.8)** — `CO_322:0000921` (`Tillering_Ct_tllrplnt`, trait `CO_322:0000059`, method `CO_322:0000306`, scale `CO_322:0000514` tiller/plant) is a candidate; the local method description matches counting tillers per plant averaged over more than 20 representative plants. Growth-stage metadata is blank, so timing must be checked against the source's flowering stage.
- **Sheath pubescence (4.1.12)** — `CO_322:0000924` (`ShtPub_E_1to3`, trait `CO_322:0000163`, method `CO_322:0000292`, scale `CO_322:0000448`) is a candidate; the CO term uses a 1-3 density scale (sparse/intermediate/dense) at anthesis whereas the source uses states 3/5/7 at flowering. Scale recoding and stage wording are unresolved.
- **Tassel type (4.1.13)** — `CO_322:0000952` (`TslTyp_E_1to3`, trait `CO_322:0000164`, method `CO_322:0000351`, scale `CO_322:0000456`) at milk stage is related only: the CO state list has 1 primary, 2 secondary, 3 primary-secondary-tertiary, differing from the source's 1 primary, 2 primary-secondary, 3 primary-secondary-tertiary. Do not treat as equivalent until the state mismatch is resolved.
- **Kernel row arrangement (4.2.3)** — `CO_322:0000693` (`GRArr_E_1to4`, trait `CO_322:0000166`, method `CO_322:0000183`, scale `CO_322:0000194`) is a strong candidate: the CO scale states regular/irregular/straight/spiral match the source states 1-4, but the CO growth stage is physiological maturity (R6) whereas the source says after harvest on the uppermost ear. Verify stage and ear selection.
- **1000 kernel weight (4.3.3)** — `CO_322:0000723` (`GW_DW_g1000grn`, dry-weight measurement), `CO_322:0001013` (`GW_FW_g1000grn`, fresh-weight measurement) and `CO_322:0001009` (`GW_Adj_g1000grn`, adjusted to 12.5% moisture) are related only. The source specifies adjustment to 10% moisture content; the moisture basis differs from all three CO variables. Do not pool or map as equivalent without moisture-basis reconciliation.
- **Total number of leaves per plant (6.1.1)** — no candidate found in the local CO_322 index (no leaf-count term); candidate check required at review.
- **Leaf length (6.1.2)** — `CO_322:0000780` (`LLng_M_cm`, trait `CO_322:0000025`, method `CO_322:0000291`, scale `CO_322:0000348` cm) is a strong candidate: the local method describes measuring the leaf subtending the uppermost ear from ligule to apex after anthesis. `CO_322:0000702` (`ELLng_M_cm`, trait `CO_322:0000019`, method `CO_322:0000254`) is also related but has no printed stage and a standard ear-leaf method; verify which covers the source's post-flowering leaf subtending the uppermost ear.
- **Leaf width (6.1.3)** — `CO_322:0000782` (`LWid_M_cm`, trait `CO_322:0000026`, method `CO_322:0000268`, scale `CO_322:0000348` cm) is a strong candidate: the local method describes taking the same leaf measured for leaf length and measuring mid-way along its length, matching the source's same-leaf rule; verify pairing with the length descriptor in study data.
