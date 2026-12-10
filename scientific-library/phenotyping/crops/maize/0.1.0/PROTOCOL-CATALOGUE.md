# Source-specific protocol candidates and experimental decisions

**Status:** candidate research; independent scientific review required. Species *Zea mays* L. Grain maize primary; inbred, hybrid, open-pollinated, irrigated/rainfed and tropical/temperate contexts cannot be silently pooled.

**Principal primary sources:** Zaman-Allah et al. (2016), [drought stress manual](https://repository.cimmyt.org/bitstreams/bfef7983-dcaa-4857-bba4-36be906dcd05/download); Zaidi et al. (2016), [heat stress manual](https://repository.cimmyt.org/bitstreams/1e461a0d-82d5-4d08-a0b5-020a0070a60c/download). Direct source edition and printed page locators appear in the source inventory. Sources are linked, not reproduced.

**Core observation rule:** each data value needs a biological event or anatomical endpoints, a stated sampling population, time zero, calendar/thermal basis, raw numerator/denominator if applicable, observer and equipment, environmental exposure, and treatment/control context. A valid JSON candidate is not an approved or experimentally reproducible biological definition.

The following are **eleven candidate protocol extractions**, not approved or independently demonstrated standard operating procedures. Detailed source-supported instructions are inside each machine record under records/.

| Observation | Source procedure and sampling | Remaining required decisions |
|---|---|---|
| Days to 50 percent anthesis | Starting with first tassel emergence, examine each plot daily; count plants with at least one extruded anther, then record first date meeting the plot-level 50 percent criterion. | Border row eligibility, missing plants, aborted flowering, exact daily observation clock and threshold ties need study rules. |
| Days to 50 percent silking | Observe the whole eligible plot daily from first tassel emergence; tally plants with at least one visible silk and record first date meeting 50 percent. | Silk visibility under husk, barren/late plants, split plants or missing ears need advance study policy. |
| Anthesis-silking interval at 50 percent plot thresholds | Calculate silking days minus anthesis days from both observed 50 percent plot event dates using the same planting-day reference and cohort. | Never fill an unobserved date, mix different day zeros, or call a small interval itself heat or drought tolerance. |
| Plant height to tassel base | Measure soil surface to tassel base, excluding tassel length, on five representative non-alley plants per plot and report their arithmetic mean. | Calibrated ruler/tape, representative selection method, and slope/leaning treatment require study specification. |
| Height of uppermost ear-bearing node | Measure soil to the node bearing the uppermost ear on five representative non-alley plants per plot. | Define management of barren or multi-eared plants and measurement of sloped stems before execution. |
| Shelled maize grain mass per harvested plot | Harvest eligible plot ears, shell on a per-plot basis, weigh total grain with a digital scale of at least 10 gram sensitivity, and log moisture separately. | No tonnes-per-hectare yield or 15 percent yield without actual net area, shelling loss data and compatible moisture readings. |
| Grain moisture on meter wet-mass basis | Bulk kernels from several ears within each plot and measure moisture immediately after shelling with a grain-moisture meter. | Meter make, calibration, moisture convention (wet mass/dry mass), sample temperature and every-plot completeness remain trial-specific. |
| Mean counted kernels per sampled ear | Select five representative ears, shell and count kernels from each, then divide the total count by five. | Source does not demonstrate fertilized ovule or kernel abortion denominators; do not label this a 'kernel set percentage'. |
| Plot leaf senescence score 0 to 10 | Beginning two weeks after flowering, estimate whole-plot percentage of dead leaf area once per week; score 0 for no dead tissue and 1-10 for successive 10 percent increments. | Visual estimation between classes, scorer calibration and effects of leaf firing versus senescence must be standardized. |
| Incidence of heat-induced leaf firing | One to two weeks after anthesis, count plot plants with immature upper leaf burning and divide by total eligible plants times 100. | Diagnostic separation from normal senescence and other tissue injury; control environment and scorer consistency not independently demonstrated. |
| Incidence of heat-associated tassel blast | One to two weeks after tassel emergence, tally plants bearing dry tassels lacking pollen dehiscence and express incidence as a percent of all eligible plot plants. | Scorer definitions for partial tassel drying and confounding stress conditions require pilot adjudication. |

## Mandatory experimental context
Every observation should preserve the trial / environment and crop management: source material and hybrid/inbred class; replicate and block; plot and border geometry; sowing versus emergence date; plant stand; scorer; visit date/time; phenological stage; disease/insect co-pressure; irrigation and rainfall; heating and daily maximum/minimum or hourly temperature; location-specific instrumentation, checks and controls. These context fields are not provided by the current record schema and must be retained in future study execution metadata rather than fabricated now.

## Controls, environmental exposure and stage
For reproductive stress, control and stressed plots should be matched for germplasm, planting maturity group and management to the extent defined by an original design. The 2016 manuals provide site guidance, not a universal transplantable watering schedule or heat-dose threshold. For highly delayed or absent flowering, retain right-censored or missing observations; do not write a false event date or zero.

## Distinguish test purpose
Indian DUS (Distinctness, Uniformity and Stability) is registration characterization with specific stage, scoring and population rules. It is not interchangeable with CIMMYT agronomic research measurements. Current Indian 2026 maize DUS characteristic text is not verified in this candidate pack.
