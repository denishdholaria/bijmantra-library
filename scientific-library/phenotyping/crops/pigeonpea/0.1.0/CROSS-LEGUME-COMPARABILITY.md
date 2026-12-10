# Chickpea versus pigeonpea — scientific comparability gate
**Input:** Mission 006 chickpea candidate study at frozen draft Pull Request #8 (head f0cc22b1b459c49f64e62cbc3bde6f1a64fb6390), read only; pigeonpea original 1981/1993 sources. No cross-branch record import.

| Concept | Safe shared abstraction | Source-specific incompatibility | Disposition |
|---|---|---|---|
| Flowering threshold | Event metadata, plant denominator, elapsed days | Chickpea historic 2007 DUS vs pigeonpea 1993 allow different origin, stage and assessment rules | Related, not directly interchangeable |
| Growth habit | Nominal architectural class | Pigeonpea 1993 four architectures plus flowering pattern; chickpea class meanings differ | Not code-compatible |
| Pod number | Count per identified plant/plot | Pigeonpea branch/raceme architecture and count stage | Conditional conceptual only |
| Seeds per pod | Actual seeds and pod counts | Pigeonpea 1993 10 pods/3 plants (ambiguous allocation); later chickpea prioritized descriptors 10 pods each from 5 plants | Related, not sample-method equivalent |
| Hundred seed mass | Count 100 seeds; weigh mass | Chickpea prioritized descriptors explicitly require 10% moisture, pigeonpea 1993 does not specify one | Related; no unverified moisture correction |
| Physiological maturity | Date/event provenance | Pigeonpea 75% maturity vs chickpea 90%-yellow pods in prioritized descriptors | Incompatible endpoints |
| Seed yield | Harvested mass with area/moisture metadata | Border rule, drying, stand and grain form may differ | Only with established same estimand |
| Fusarium wilt | Confirm pathogen, assess susceptible checks and mortality | Different Fusarium pathosystems; no sharing pathogen threshold | Scientifically incompatible assays |
| Drought | Stress exposure, timing, response and controls | Duration, rooting zone, photoperiod and growth stage | Conceptual; no shared tolerance grade |
| Root/nodule | Root length/biomass and nodule concepts | Root extraction, species-rhizobia and environment | Not method-equivalent |
| Nitrogen fixation | Direct activity as measured quantity | Counting nodules does not directly measure nitrogen fixed in either species | Count vs activity incompatible |

## Explicit prohibited shortcuts
Do not port chickpea ontology identifiers into pigeonpea. Do not average nominal 1993 growth habit codes as biological intensity. Do not transfer chickpea wilt scores to pigeonpea. Do not infer a valid 10%-moisture normalized seed mass from an unspecified pigeonpea sample without actual moisture values and approved procedure. No cross-site, cross-species equivalence or empirical transformations have been validated.
