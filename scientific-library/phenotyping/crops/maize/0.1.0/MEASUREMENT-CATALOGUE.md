# Maize measurement catalogue — 11 candidate observation variables

**Status:** candidate research; independent scientific review required. Species *Zea mays* L. Grain maize primary; inbred, hybrid, open-pollinated, irrigated/rainfed and tropical/temperate contexts cannot be silently pooled.

**Principal primary sources:** Zaman-Allah et al. (2016), [drought stress manual](https://repository.cimmyt.org/bitstreams/bfef7983-dcaa-4857-bba4-36be906dcd05/download); Zaidi et al. (2016), [heat stress manual](https://repository.cimmyt.org/bitstreams/1e461a0d-82d5-4d08-a0b5-020a0070a60c/download). Direct source edition and printed page locators appear in the source inventory. Sources are linked, not reproduced.

**Core observation rule:** each data value needs a biological event or anatomical endpoints, a stated sampling population, time zero, calendar/thermal basis, raw numerator/denominator if applicable, observer and equipment, environmental exposure, and treatment/control context. A valid JSON candidate is not an approved or experimentally reproducible biological definition.

| # | Biological measurand | Unit / scale | When | Exact original evidence | Maturity |
|---|---|---|---|---|---|
| 1 | Days to 50 percent anthesis | days after planting | Flowering from first tassel | Drought manual p.18; heat manual p.13; Frontiers 2012 flowering parameters | Level 2 candidate |
| 2 | Days to 50 percent silking | days after planting | Female flowering | Drought manual p.18; heat manual p.13; Frontiers 2012 flowering parameters | Level 2 candidate |
| 3 | Anthesis-silking interval at 50 percent plot thresholds | days | Flowering synchrony | Drought manual pp.18-19; heat manual pp.13-14; Frontiers 2012 ASI limitations | Level 2 candidate |
| 4 | Plant height to tassel base | cm | After anthesis and before harvest | Drought manual p.20; heat manual p.19; Biology 2024 Table 3 alternative 10-plant protocol | Level 2 candidate |
| 5 | Height of uppermost ear-bearing node | cm | After anthesis and before harvest | Drought manual p.20; heat manual p.19; Maize Ontology CO_322:0000017 | Level 2 candidate |
| 6 | Shelled maize grain mass per harvested plot | kg/plot | After plot harvest and shelling | Drought manual pp.26-28; heat manual pp.23-25 | Level 2 candidate |
| 7 | Grain moisture on meter wet-mass basis | percent | Immediately after harvest or shelling | Drought manual pp.27-29; heat manual pp.24-25 | Level 2 candidate |
| 8 | Mean counted kernels per sampled ear | kernels/ear | After harvest | Drought manual printed p.30, number of kernels per ear | Level 2 candidate |
| 9 | Plot leaf senescence score 0 to 10 | score 0-10 | Two weeks after flowering, weekly thereafter | Drought manual printed p.23, leaf senescence scoring | Level 2 candidate |
| 10 | Incidence of heat-induced leaf firing | percent of plot plants | One to two weeks after anthesis | Heat manual printed p.15 (leaf firing) | Level 2 candidate |
| 11 | Incidence of heat-associated tassel blast | percent of plot plants | One to two weeks after tassel emergence | Heat manual printed pp.16-17, tassel blast | Level 2 candidate |

## Denominator and unit specifications
- **Days to 50% anthesis/silking:** two independent binary events on eligible *plants*, not an average of several sample plants. Record same planting zero and daily cohort tallies. Source manuals use the first extruded anther and first visible silk.
- **ASI:** a signed difference from the two underlying dates; never compute a zero for absence of silking. A growing-degree-day interval requires separately verified heat-unit computations and cannot be substituted for calendar days.
- **Architecture:** centimetres to tassel base and to the uppermost ear-bearing node, with five plant values each. Avoid mixing with above-flag-leaf regulatory lengths or ten-plant landrace studies.
- **Harvest:** shelled *mass per plot* in kg at observed moisture; moisture % measured from composite grain of more than one ear. No unrecorded conversion to yield per hectare or 15% reference basis.
- **Kernel count:** five representative ears shelled and counted, plot mean. Fraction of potential ovules fertilized is a distinct variable with an unverified denominator.
- **Drought leaf senescence:** 0=0% dead leaf area; scores 1...10 correspond approximately to 10%...100% dead area in the 2016 manual. Not an arbitrary 1-9 nominal code and not stay-green.
- **Heat leaf firing/tassel blast:** percentages use symptomatic plants / eligible plot plants x 100, with distinct tissue criteria.

Machine-readable records preserve source linkage and a candidate procedural description. An apparently complete structural schema does **not** establish validated observer performance or comparable experimental designs.
