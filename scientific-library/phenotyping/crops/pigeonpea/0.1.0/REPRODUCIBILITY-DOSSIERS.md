# Measurement reproducibility — source steps versus study choices
**Status as of 2026-12-10:** 9 desk-based D2 observation-variable candidates; 0 D3, 0 physical experiments, 0 operator-repeatability studies, 0 site-to-site calibration validations.

| Dossier | Exact source-supported procedure | Operational gaps preventing D3 |
|---|---|---|
| Growth habit | 1993 original printed p. 13, descriptor 4.1.1 (1981 descriptor 4.1); Visually classify plant architecture using the source's four mutually exclusive habit states; record observer and developmental stage because the item does not specify these operational details. | plant or accession; original descriptor does not prescribe sample count; missing study sampling/stage/quality control |
| Flowering pattern | 1993 original printed p. 17, descriptor 4.2.8 (1981 descriptor 4.3.4); Observe flowering pattern in an actively flowering plant and assign the original categorical state; repeat plants and stage window must be supplied by the study. | flowering plant; source does not specify number of plants; missing study sampling/stage/quality control |
| Days to 50 percent flowering | 1993 original printed p. 15, descriptor 4.2.1 (1981 descriptor 5.1); Record elapsed days from the source-allowed sowing or first irrigation/rainfall reference event until 50 percent of plants flower; document which reference event was used, eligible plant denominator and observation cadence. | plant population / row or plot; source does not define observation frequency; missing study sampling/stage/quality control |
| Days to 75 percent maturity | 1993 original printed p. 15, descriptor 4.2.4 (1981 descriptor 5.2); Identify the 75 percent maturity event and compute days from the explicitly recorded sowing or first irrigation/rainfall origin; record maturity criterion and observation cadence as study-specific parameters. | plant population / row or plot; underlying physiological threshold incompletely specified; missing study sampling/stage/quality control |
| Mean racemes per plant | 1993 original printed p. 17, descriptor 4.2.9 (1981 descriptor 4.3.5); Count racemes on three randomly selected plants in a row and report the mean. Source does not fix selection frame, counting stage or whether repeated observations are intended. | three randomly selected plants in a row; missing study sampling/stage/quality control |
| Mean seeds per pod | 1993 original printed p. 17, descriptor 4.2.10 (1981 descriptor 5.4); Evaluate ten randomly selected pods associated with three randomly selected plants in a row. Original grammar does not unambiguously state ten pods overall versus ten per plant; preserve sampling interpretation as unresolved rather than inventing a sample size. | pods drawn from three randomly selected plants in a row; ten-pod denominator ambiguous; missing study sampling/stage/quality control |
| Hundred-seed mass | 1993 original printed p. 19, descriptor 4.3.8 (1981 descriptor 5.5); Take a random sample from row yield to determine hundred-seed weight in grams. Original item does not specify moisture standard, seed conditioning, instrument precision or repeat mass. | 100 seeds from random row-yield sample; missing study sampling/stage/quality control |
| Historical Indian 2007 DUS 50 percent flowering class | 2007 guideline printed p. 4, characteristic 3; historical as amended 2026; Visually assess flowering of the test plant population according to the 2007 group-characteristic rule; assign historic ordinal category; current 2026 guideline may differ and is not represented here. | group of test plants, historic DUS; source row does not establish a complete monitoring cadence; missing study sampling/stage/quality control |
| Crop Ontology CO_341 plant vigour | Original live Crop Ontology pages CO_341:0000132, :0000133, :0000047, :0000241 accessed 2026-12-10; Visual scoring using check varieties as the middle level of the scale, as described for source term CO_341:0000133; identify the check varieties and study stage. | plant / scored unit not adequately defined in the publisher's term page; missing study sampling/stage/quality control |
| Historical sterility mosaic | ICRISAT 1981 leaf-stapling to mite-exposed seedlings with vector confirmation | Viable mite dose, randomized exposure, controls, clinical virology and assessment dates |
| Historical wilt | ICRISAT 1981 sick plot and susceptible-check design | Isolate identity, adequate disease pressure, mortality scoring and environment |
| Field yield | Harvest and measure seed mass with known area | Net plot/border rule, drying/moisture, number of plants and replication |

## Worked desk walkthrough: seeds per pod
1. Choose the **1993** definition 4.2.10, not chickpea's sampling method.
2. The source mentions **ten randomly selected pods** and **three randomly selected plants in a row**. It does **not** resolve whether ten pods are sampled overall or on every plant; record uncertainty.
3. Establish eligible pod maturity, within-plant location, damaged pod handling, stand and random-selection frame *before* trial.
4. Count actual seeds in each eligible pod and preserve nested plant/pod identifiers, then calculate the declared average and missingness with study-specific controls.
5. Without source/field approval of pod allocation and weather/stage conditions, **D2 not D3**; units and averages cannot guarantee between-study comparability.

## Worked desk walkthrough: 50-percent flowering
1. Select original 1993 4.2.1 definition and document *which* starting event (sowing or first irrigation/rainfall) was used.
2. Fix the eligible plant population (exclude dead, missing, border plants only if pre-registered); record longitudinal first-flower events.
3. Identify first assessment interval crossing half-plant threshold; if day-of-event is not observed exactly, keep its censoring interval.
4. Do not claim a universal observation cadence, one fixed threshold for missing/non-flowering plants or a complete D3 method.

## Worked desk walkthrough: Indian historic DUS
The 2007 guideline has categorical timing classes and a half-plant with >=1 open flower threshold; it is **superseded/amended** for relevant new applications effective 1 October 2026. Its test-design prose appears internally inconsistent on replicate number (three versus four); do not silently resolve by selecting one sentence. The complete amended 2026 pigeonpea table must be acquired before current legal use.

## Independent execution and comparisons
- All documentation levels are **desk classifications**; source page review does not demonstrate experimental repeatability.
- Conditional comparability requires matched source edition, growth stage, sowing/irrigation time origin, sampling frame, unit and environmental context.
- No source-authorized equivalence or correction was asserted for the entire 1981/1993 code universe, between historical and 2026 DUS, or between chickpea and pigeonpea.
