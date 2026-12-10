# Reproductive phenology — stages, clocks and sampling

## Direct original-descriptor comparison

| Measurand | Chickpea original 1993 | Pigeonpea original 1993 | Decision |
|---|---|---|---|
| Time to half flowering | Section 4.2.1, printed p.14: half of plants beginning flowering; day zero is sowing or first rainfall sufficient for germination in rainfed conditions | Section 4.2.1, printed p.15: half of plants flowering; day zero is sowing or first irrigation/rainfall | **Conditionally comparable** if origin, population, stage and observation cadence align |
| Days to maturity | Section 4.2.2, p.14: over 90% of pods mature and yellow | Section 4.2.4, p.15: 75% maturity; source sentence leaves biological denominator less explicit | **Not interchangeable endpoints** |
| Seeds per pod at maturity | Section 4.2.3, p.14, 10 pods each from five plants | Section 4.2.10, p.17, 10 random pods associated with three random plants | Different nested sampling |
| Flowering duration | Biological concept recognized; not a demonstrated identical method in this review | Section 4.2.2, p.15, from half-flowering to end of flowering | Concept only; 'end of flowering' requires operational definition |
| Flowering pattern | Source-specific reproductive habit, no authenticated equivalent to P93 three codes | Section 4.2.8, p.17, three named determinate-state categories | Pigeonpea-specific ordinal/nominal interpretation |

**Original sources:** chickpea https://repo.mel.cgiar.org/items/1699ff5a-eed6-4ea7-a1dc-3531ddacf448 ; pigeonpea https://oar.icrisat.org/993/1/RA_00222.pdf. Later chickpea prioritized descriptor C10 repeats the germination-rain and yellow-pod endpoint; it is not the authority for the 1993 printed wording.

## Flowering measurement comparability contract (proposed study metadata, not an issuer standard)

1. **Clock origin:** timestamp and label (sowing, first irrigation, rainfall sufficiently causing germination), with emergence date retained separately. A 'days after planting' column with unrecorded origin cannot be normalized by subtraction of guessed rainfall.
2. **Event:** first visibly open flower per plant versus first bud; an observed plant with at least one open flower is not an accumulated flower count.
3. **Denominator:** total eligible living plants at each census, exclusions (border plants, destroyed plants) and whether eligibility is time-varying.
4. **Threshold:** plant proportion crossing 0.5; keep observation interval and any odd-denominator decision rule. With repeated visits the exact crossing date is interval-censored, not necessarily observed.
5. **Calendar versus thermal time:** do not replace elapsed calendar days by growing-degree days without daily temperatures, base/ceiling temperatures and an independently justified model for each crop.
6. **Follow-up:** first flower, 50%, last flower, first pod, seed fill, maturity and harvest are distinct milestones; a one-time observation cannot recover duration.
7. **Non-flowering plants:** retain as right-censored or study-defined competing events; do not silently assign an artificial final day.
8. **Genotype and environment:** photoperiod, temperature, crop season, irrigation and plant architecture can change exposure and phenology; comparisons must describe the inference target.

## Maturity endpoint incompatibility

The 1993 chickpea source uses **pod colour and proportion of pods**, and the printed threshold is 'over 90%'. The 1993 pigeonpea source states '75% maturity'; an institutional characterization compilation may further refer to pods, but that is not sufficient to declare the original 1993 phrase identical to a 90%-yellow-pod criterion. Even two percentages of mature pods would be distinct event times; without longitudinal pod-stage trajectories, neither can be inferred from the other.

## Regulatory DUS is different from continuous day counts

Mission 006's historical Indian 2007 chickpea DUS characteristic 3 stores ordinal classes for 50% flowering, not exact days. Mission 007's historical 2007 pigeonpea characteristic 3 has different class boundaries, with a possible 60-day gap requiring source confirmation. These historical categories cannot support numerical day conversion or automatic cross-species statistical pooling. Both crops have potentially amended guidelines effective 2026-10-01; retrieve those originals before any current variety-test use.

## Study-design disposition

The two original publications establish enough source-backed meaning for D2 desk interpretation of their flowering variables. They do not specify a complete D3 study procedure, because plot size, visit cadence, observer training, handling of missing plants, aggregation/replication and calibration conditions remain unverified. **No prospective trial, reproducibility exercise or biological transformation is claimed.**
