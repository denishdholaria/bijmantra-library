# Descriptor identity, versions and categorical crosswalks

**Rule:** Preserve issuer, publication edition, section number, stage, category label and original numeric token. The following are proposals for knowledge navigation, not database remaps or approvals. Original pages directly inspected for C93, P81, P93 and C10; source links are in the mission scientific review.

## Pigeonpea growth habit — confirmed recoding

| Biological meaning, within pigeonpea | 1981 original section 4.1, p.5 | 1993 original section 4.1.1, p.13 | Relationship |
|---|---|---|---|
| Erect and compact | 1 | 1 | Same category label across editions; edition-tagged |
| Semi-spreading | 5 | 2 | Semantic category correspondence, **numeric mismatch** |
| Spreading | 7 | 3 | Semantic category correspondence, **numeric mismatch** |
| Trailing | 9 | 4 | Semantic category correspondence, **numeric mismatch** |

The parentheses following 1993 descriptor 4.1.1 explicitly point to the older descriptor 4.1. Values 5, 7 or 9 in a 1981 record must never be decoded using the 1993 scale. Values 1–4 from 1993 are not a continuous measure of angle. Original references: https://oar.icrisat.org/8138/1/RP%201147.pdf and https://oar.icrisat.org/993/1/RA_00222.pdf.

## Chickpea 1993 original, parenthetic 1985 predecessor and later harmonized source

| 1993 original identity | Biological/method claim checked in original | Parenthetic earlier identifier in 1993 | C10 (later harmonization) |
|---|---|---|---|
| 4.2.1 days to half flowering, p.14 | 50% of plants beginning flower; sowing or germination-sufficient first rain | (4.2.1) | 4.2.1 |
| 4.2.2 days to maturity, p.14 | Over 90% pods matured and yellow | (4.2.4) | 4.2.2 |
| 4.2.3 seeds per pod, p.14 | Mean from 10 pods each of 5 representative plants at maturity | (4.2.8) | 4.2.3 |
| 4.2.8 pods per plant, p.15 | Mean of 5 representative plants | (4.2.7) | 4.2.8 |
| 4.3.1 seed shape, p.15 | Chickpea-specific shape states | (4.3.3) | 4.3.1 |
| 4.3.5 hundred-seed weight, p.17 | 100 seeds weighed at 10% air-dry moisture | (4.3.5) | 4.3.5 |

The parenthetic numbers are **as printed in the 1993 source**. They are evidence of retrospective reference, NOT proof that all 1985 definitions were identical; the 1985 pages were not directly inspected here. C10 states its own modifications/harmonization, so do not overwrite C93 identities with C10 values.

## Growth architecture and seed group — cross-species restrictions

- C10 6.1.1 uses five chickpea branch-angle classes at pod filling, including prostrate/spreading/semi-spreading/semi-erect/erect. P93 4.1.1 describes four pigeonpea architectural classes. The words overlap but the assessment procedure and boundaries are not identical.
- Chickpea Crop Ontology (CO) source scale CO_338:0000130: desi=1, kabuli=2, intermediate=3; linked published variable CO_338:0000290. Historical Indian 2007 Distinctness, Uniformity and Stability (DUS) characteristic 20: desi=1, kabuli=3; no corresponding intermediate category. Identical 3 means **different biological class**. Only labels can motivate reviewer-controlled crosswalk; there is no automatic integer translation.
- Pigeonpea CO_341 plant-vigour publisher variable CO_341:0000241 is linked to scale CO_341:0000047 with lower numbers indicating stronger vigour (1 very good through 5 poor). P93 4.2.3 vigour at half-flowering uses 3 low, 5 intermediate, 7 high. **Never numerically merge or invert these independently sourced scales without original definitions and reviewer authorization.**
- P93 flowering pattern 4.2.8: determinate / semi-determinate / indeterminate. This is a reproductive-pattern category and is **not the same trait** as P93 growth habit 4.1.1.
- Seed shape/colour categories are crop-specific, even if the sources reuse English adjectives or Royal Horticultural Society colour terminology.

## Indian regulatory chronology and crosswalk limits

Historical 2007 chickpea SG/06/2007 and pigeonpea SG/07/2007 are distinct DUS sources; source-specific maturity or flowering class bins are **not** continuous measurements. The Protection of Plant Varieties and Farmers' Rights Authority announced amended guidelines for both crops under Public Notice 05/2026, effective 2026-10-01 for specified cases; the full amended characteristic tables were not retrieved or verified here. Historical codes should never be labeled current requirements.

## Original issuer / local identifier model

Keep (issuer, original document, edition/release, original descriptor ID, method ID, scale ID, value token, category meaning, biological scope). Local Mission 006 and 007 candidate identifiers remain local candidate IDs unless an external original identifier is explicitly documented, like CO_338:0000290. Record uncertainties and non-mappings as first-class scientific outcomes. Numeric coincidences are not evidence of equivalence.

**Originals:** 1993 chickpea https://repo.mel.cgiar.org/items/1699ff5a-eed6-4ea7-a1dc-3531ddacf448 ; 1981 pigeonpea https://oar.icrisat.org/8138/1/RP%201147.pdf ; 1993 pigeonpea https://oar.icrisat.org/993/1/RA_00222.pdf ; harmonized C10 https://oar.icrisat.org/4188/1/Web_Art_2009_Key_acces_and_utilization.pdf.
