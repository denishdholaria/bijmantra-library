# Cross-crop scientific comparability and responsible reuse

Cross-crop comparison requires matching **measurand, organ, sampling unit, time origin, scale meaning, method, stage, environmental context, edition and transformation evidence**. Similar names or compatible physical units do not prove equivalent phenotypes.

| Scientific concept | Potentially reusable principle | Crop-specific non-equivalence / prohibition | Reuse disposition |
|---|---|---|---|
| Plant height | Length with SI conversion | Rice tallest panicle tip excluding awns; maize tassel base; wheat culm/spike endpoint may differ | Share unit conversion only; distinct anatomical methods |
| Flowering | Event date, interval censoring | Cotton opening of fruit is not flowering; maize pollen anthesis and silking distinct; wheat GS55/GS61 different | Reuse event metadata structure, not event definition |
| Physiological maturity | Date and stage provenance | Wheat yellow-peduncle proxy not direct grain mass plateau; rice maturity classes differ | Conceptual only |
| Yield | Mass / known harvested area | Rice rough grain at 14% moisture; wheat dry cleaned mass; maize unadjusted kg/plot; cotton lint/seed-cotton | Unit conversions only when mass type, area and moisture specified |
| Harvest index | Defined economic/total biomass ratio | Economic product and dry-matter conventions differ; absent complete machines | Research lead, no imported universal variable |
| Grain or seed mass | Balance, sample count, moisture | 100 cotton delinted seed, 100 rice paddy grains, maize shelled grain not equivalent | Count and mass can be reused with species-specific prep |
| Disease incidence | Infected entities / eligible denominator | Leaf versus plant versus plot incidence; injury agent must match | Reuse general fraction math, never unlabelled disease rubric |
| Disease severity | Declared damaged tissue or ordinal grade | Rice blast ordinal nursery versus field %; wheat rust modified Cobb; host reaction separate | Do not pool scores or infer 0–9 = 0–100% |
| Canopy temperature | Infrared radiometry, Celsius | Different canopy geometry, stage, meteorology, stress exposures | Conditional method adaptation only |
| Leaf senescence | Decline in green tissue | Rice 1/3/5/7/9 category incomplete; maize dead leaf-area 0–10 under drought | Conceptually related only; no ordinal conversion |
| Drought response | Exposure, response, control separated | Rice leaf rolling/recovery; wheat infrared canopy; maize ASI/senescence | Shared exposure metadata, distinct measurements |
| Heat response | Temperature-dose/time, control context | Maize leaf firing and tassel blast differ from rice fertility under heat | Treatment metadata only; no universal tolerance class |
| Survival percentage | Positive/eligible count, follow-up window | Rice greenhouse control-normalized categorical scale versus raw field survival | Different estimands; avoid conversion |
| Stress recovery | Repeated observations and reference | Rice post-watering categorical recovery requires intensity and timing; absent other-crop equivalents | New source investigation |
| Boll opening / silking | An event threshold can be recorded | Cotton fruit opening versus maize silk emergence different biology | No trait-level equivalence |

**Permitted technical reuse**: integer/event arithmetic, units (e.g. mm/cm, °C, dry mass per area), fieldbook provenance and observational missingness. **Not permitted by technical reuse alone**: a common biological trait identity, equal observer rubric, fungicide challenge, stage equivalence or moisture-adjusted transformation.

**Review labels:** C1 conceptually related, C2 conditionally comparable if source evidence and the specified full context are both present, CX scientifically incompatible, CU insufficient evidence. None of these submissions establishes C3 independently validated cross-method transformations or C4 empirical cross-site comparability.