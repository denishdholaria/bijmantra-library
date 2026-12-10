# Pass B — source-backed wheat measurement definitions
Six distinct candidate trait-method-scale tuples are encoded. The BijMantra local codes below **are not official Crop Ontology identifiers**.

| Candidate local code | Exact biological or physical measurand | Sampling and scale | Original evidence locator |
|---|---|---|---|
| heading-gs55 | Date first observed when >=50% eligible culms have spikes **half emerged** | Culms per plot, elapsed days after recorded emergence | CIMMYT 2012 ch.14, printed p.74; UPOV GS55 |
| anthesis-gs61 | Date first observed when >=50% eligible spikes have >=1 **extruded anther** | Spikes per plot, elapsed days after emergence | CIMMYT 2012 ch.14, printed p.74 |
| maturity-gs87 | Date first observed when >=50% eligible peduncles are yellow, **field proxy** for physiological maturity | Peduncles per plot, elapsed days after emergence | CIMMYT 2012 ch.14, printed p.75 |
| dry-grain-yield | Dry cleaned wheat grain mass / actual net harvested plot area | Whole plot, grams per square metre dry-matter basis | CIMMYT 2012 ch.18, printed pp.95–101, Method A |
| infrared-canopy-temp | Infrared radiometric temperature of **sunlit plot canopy** | Two plot sweeps, degrees Celsius; environment logged | CIMMYT 2012 ch.1 printed pp.10–12 |
| rust-cobb-severity | Visual percent coverage by named wheat rust on named host tissue | Modified Cobb common percent estimates 0/5/10/20/40/60/100; not host reaction | Crop Ontology method CO_321:0000324; IIWBR 2020 pp.15–16 |

## Critical non-equivalences
- GS55 half-spike heading != GS59 fully emerged heading; plot thresholds and culm population must be recorded.
- GS61 onset of anthesis (one or more anther on half the spikes) != GS65 mid-anthesis (half the anthers on half the spikes). Neither is heading.
- Calendar days after sowing != days after emergence != thermal growing-degree-day totals.
- GS87 yellow-peduncle indicator != demonstrated maximum grain dry mass and != harvest ripeness GS92.
- Dry grain grams per square metre != grain yield reported at 12% or 14% grain moisture. Keep original masses and moisture basis.
- Canopy temperature != ambient-air minus canopy temperature (the latter is canopy temperature depression), chlorophyll concentration or drought tolerance.
- Rust severity percent != rust incidence fraction != ordinal host-response categories such as R/MR/MS/S. A low rust rating alone is not a verified resistant-genotype label.

Every comparison needs the original measurement standard, date zero, denominator, taxon, stage, treatment, observer, equipment and calibration metadata.
