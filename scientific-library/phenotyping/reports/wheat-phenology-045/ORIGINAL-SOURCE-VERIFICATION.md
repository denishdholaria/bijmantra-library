# Mission 045 — Original-source verification (wheat phenology)

- **Status:** candidate research. No scientific, rights or production approval is claimed.
- **Base:** `main` @ `e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81` (Missions 035–044 merged via PR #53; refreshed 2026-12-11).
- **Access date (this mission):** 2026-12-11. Short paraphrases only; no source text, figures or tables reproduced.
  Source access is not redistribution permission. Both primary sources remain `licence_status=unverified`,
  `redistribution_allowed=false` in the pack (unchanged, test-enforced).

## Sources directly inspected

| ID in pack | Source (edition) | Locator inspected | File SHA-256 (retrieved copy) | Classification |
|---|---|---|---|---|
| S01 `6e500000…0001` | CIMMYT, *Physiological Breeding II: A Field Guide to Wheat Phenotyping*, 2012 original guide (repository dataset v2.1, 2017), Ch.14 “Determining key developmental stages” (Pask), printed pp.72–77 | p.72 sampling/interval advice; p.73 plot-assignment + DAS/DAE; p.74 heading & anthesis; p.75 maturity (context); p.76 Table 14.1 Zadoks codes; p.77 troubleshooting. PDF pp.78–83 = printed pp.72–77 | `c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9` | `verified_original` |
| S02 `6e500000…0002` | UPOV, *Guidelines for the Conduct of Tests for DUS: Wheat*, TG/3/12 Rev., 2017-04-05 revised 2022-10-25 | §8.3 growth-stage key, printed p.22 (PDF p.22); characteristic 7 (time of ear emergence) Table, printed p.10. Literature list p.23 | `e6c1e9ef3555a210f6112fca8bc96952f08c4c755a86b6d9de680c7da52699cf` | `verified_original` for the §8.3 descriptors only |

## What each source explicitly states (paraphrased)

### CIMMYT Ch.14 (operational field-guide rules)

- **Assessment rhythm (p.72):** assess/record plot development every 2–3 days leading up to the desired stage;
  sampling advice is one observation and/or assessment of 10 plants, or 50 or 100 culms per plot.
- **Plot-assignment rule (p.73):** a developmental stage is assigned to a plot when 50% of main culms are at the
  stage up to/including GS31, and 50% of **all culms** thereafter. Presentation: DAS (1 DAS = sowing day) for
  emergence, **DAE (1 DAE = emergence day)** for following stages.
- **Heading (p.74):** GS55 = half the spike emerged (middle of spike at flag-leaf ligule) **on 50% of all stems**;
  often recorded instead as GS59, base of spike emerged from flag-leaf sheath on 50% of spikes (“full heading”).
  Measurement by whole-plot visual assessment by the same observer for all treatments, or 50/100 culms per plot.
  Table 14.1 (p.76): GS55 “½ of head emerged”, GS59 “emergence of head complete”.
- **Anthesis (p.74):** a spike takes ~3–5 days from first anther to completion. GS61 start is **defined as the
  date 50% of spikes have extruded at least one anther** (anthers first from mid-spike florets). GS65 mid-anthesis
  is the date **50% of spikes have extruded 50% of their anthers**. Table 14.1 (p.76): GS61 “start of flowering”,
  GS65 “flowering half complete”, GS69 complete.
- **Exceptions (pp.72, 77):** under extreme drought anthesis may precede spike emergence (open flag sheath /
  retrospective dating); under heat the spike emerges but anthers may not extrude.
- **Maturity context (p.75):** physiological maturity (max. grain dry weight) is field-determined when 50% of
  peduncles are ripe/yellow; same-observer whole-plot or 50/100-culm assessment. (Supports retaining v1 011–015.)

### UPOV TG/3/12 Rev. §8.3 p.22 (individual-stage descriptors)

- GS55 “1/2 of inflorescence emerged”; GS59 “emergence of inflorescence completed”.
- **GS60 “Beginning on anthesis” [sic]; GS65 “Anthesis half-way”; GS69 “Anthesis completed”.**
- §8.3 states **no population percentage, sampling rule, time origin or visit interval**. It is a descriptor key
  for DUS characteristics, not a phenotyping sampling protocol. Its GS60 numbering **differs** from CIMMYT
  Table 14.1’s GS61 for beginning of anthesis — a real cross-source code conflict (see Reviewer packet Q1).

## Sources NOT verified in this mission

| Claimed source | Outcome | Classification |
|---|---|---|
| Zadoks, Chang & Konzak (1974), *Weed Research* 14:415–421 (pack S07) | Publisher page paywalled/bot-walled on 2026-12-11; full text not inspected. Wording corroborated only via CIMMYT Table 14.1 and UPOV §8.3 reproductions. | `verified_secondary` (via reproductions); original `unresolved` |
| Crop Ontology wheat heading/anthesis terms (cf. pack S04 `CO_321:0000324`, cobb method) | Ontology portal requires login/API access not available; no frozen release downloaded. No CO heading/anthesis IDs are asserted by Mission 045 (pack crosswalk already forbids invented IDs). | `unresolved` |
| Indian revised bread-wheat guideline (pack S03), IIWBR manual (S05) | Not needed for the GS55/GS61 questions and not re-inspected this mission; left untouched. | unchanged from Mission 004 |

## Direct answers to Mission 045 §4 questions

- **A. Stage vs threshold:** Yes — two levels. UPOV/Zadoks-table codes describe **one shoot/inflorescence**
  (fraction emerged / flowering state). CIMMYT pp.73–74 adds a **separate plot-assignment rule** (50% of
  culms/spikes). v1 records conflated the two levels in `scope.stage`; v2 separates them.
- **B. Heading vs anthesis / the GS61 50% rule:** CIMMYT **does** source-support a 50%-of-spikes rule for the
  GS61 *plot date* (p.74). The defect in v1 was not inventing that rule, but failing to state that it is a
  plot-level operationalisation distinct from individual GS61 and from GS65, and not flagging UPOV’s GS60.
- **C. Time origin:** CIMMYT uses DAS only for emergence and DAE thereafter (1 DAE = emergence day, p.73).
  v1 scale already said DAE but never stated the offset convention or the calendar-date retention duty.
- **D. Sampling/denominator:** CIMMYT gives whole-plot same-observer **or** 50/100-culm alternatives and
  2–3-day visits (pp.72–74). It does **not** specify sterile/spikeless eligibility, missed-visit handling, or
  scorer-agreement procedures — those remain per-study decisions (kept `unresolved`, not invented).
