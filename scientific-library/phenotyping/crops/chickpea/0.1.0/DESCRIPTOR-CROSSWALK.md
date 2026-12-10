# Chickpea descriptor evidence and edition crosswalk

## Evidence-backed edition sequence
- **1979** ICRISAT prepublication, documented through successor metadata, not individually retrieved.
- **1985** jointly developed *Chickpea Descriptors* (IBPGR / ICARDA / ICRISAT). Metadata verified: https://repo.mel.cgiar.org/items/6e9b00e7-9732-4969-994d-a38eaa42bda6.
- **1993** *Descriptors for Chickpea*, revision of 1985. The publisher states that previous descriptor numbers are shown parenthetically in the revised list: https://oar.icrisat.org/1970/.
- **2007 Indian DUS** section VII has numbered **regulatory characteristics**. They are **not presumed to be 1993 germplasm descriptor numbers**.
- **2026** amended Indian DUS guideline takes effect for the designated cases on 1 October; revised table not independently fetched.

## Independently page-checked historical 2007 characteristic identities
| 2007 code | Concept | Stage / assessor | Important condition |
|---|---|---|---|
| 3 | Time to 50% flowering (half plants each with ≥1 open flower) | first flowering / visual group | days categories, clock origin not verified in table |
| 4 | Growth habit | 50% flowering / visual group | erect, semi-erect, spreading; angular definitions historically specific |
| 9 | Flower colour | 50% flowering / visual group | white, pink, blue; not a universal floral colour vocabulary |
| 12 | Plant height | fully developed green pod / individual measurement | different endpoint from arbitrary peak height |
| 14 | Pod seed number | harvest maturity / individual measurement | grouped one vs more than one, not mean seeds/pod |
| 15 | Seed colour | 30 days after harvest / visual group | ordinal numbers are category keys, not intensity |
| 16 | Seed size | 30 days after harvest / group measurement | 100-seed mass at 10% moisture |
| 17 | Seed shape | 30 days after harvest / visual group | pea-shaped, owl's head, angular |
| 18 | Seed testa texture | 30 days after harvest / visual group | rough, smooth, tuberculated |
| 20 | Seed type | 30 days after harvest / visual group | desi=1; kabuli=3 |

**Do not copy values of an earlier descriptor into another edition's code.** Original 1993 item numbers, category texts, stage, sampling and the 1985-to-1993 cross-reference **remain unverified**; this table intentionally does not invent them.

## Critical crosswalk decision
The independent Crop Ontology variety group `CO_338:0000130` is **desi=1, kabuli=2, intermediate=3**. Historical DUS characteristic 20 is **desi=1, kabuli=3**, with no intermediate. Although some biological categories correspond, numeric codes conflict; an exact scale mapping must never be inferred.

## Publisher-issued *later harmonized* cross-reference to 1993 (NOT a direct inspection of 1993 original pages)
The [Bioversity key access/utilization list](https://genebanks.cgiar.org/resources/publications/key-access-and-utilization-descriptors-for-chickpea-genetic-resources/), pp.1–4, explicitly describes numbers in parentheses as the earlier 1993 descriptor numbers. Accordingly, **the later list attributes**: `4.1.1` pigmentation, `4.2.1` days to 50% flowering, `4.2.2` days to maturity, `4.2.3` number of seeds per pod, `4.2.8` pods per plant, `4.3.1` seed shape, `4.3.2` testa texture, `4.3.3` seed colour, `4.3.5` hundred-seed mass, `6.1.1` growth habit, `6.1.4.1` primary branches and `6.1.5` canopy height. This is **publisher-stated retrospective provenance**, not independently page-verifiable original 1993 descriptor semantics. The later list is harmonized and may modify recording stages and states. No historic-to-2026 mapping is asserted.
