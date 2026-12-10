# Source-specific measurement catalogue

| Measurement / record group | Definition and method evidence | Scale meaning | Readiness |
|---|---|---|---|
| `co-variety-group-*` | Crop Ontology CO_338:0000053 / 0000129 / 0000130 / 0000290; visual genotype classification | nominal 1 desi, 2 kabuli, 3 intermediate | D2. Sampling and handling incomplete |
| `dus07-seed-type-*` | 2007 DUS characteristic 20; visual group 30 days after harvest | nominal 1 desi, 3 kabuli | D2 historical; current 2026 inapplicable pending amended text |
| `dus07-flowering-*` | 2007 DUS characteristic 3; half plants at ≥1 open flower | 1 <40 days; 3 40–60; 5 61–80; 7 >80 | D2 historical; day zero and surveillance absent |
| `dus07-hundred-seed-*` | 2007 DUS characteristic 16; hundred-seed mass at 10% moisture, 30 days postharvest | 1 <20g, 3 20–25g, 5 26–35g, 7 36–45g, 9 >45g | D2 historical; sample/conditioning instructions absent |
| Fusarium wilt | Wilted/total plants concept + field sick plot with checks, Sharma et al. 2019 | continuous incidence proportion; diseased-plant definition/census needed | D1–D2 literature lead; no candidate variable |
| Ascochyta blight | Aydoğan 2024, Table 1 cites Reddy & Singh 1984 and Pande 2011 | disease grades carry specific symptom meanings; alternate scales differ | D1–D2 lead; original rubric not independently sourced |
| Helicoverpa pod damage | Jaba et al. 2017 | damaged pods vs total pods; larval performance differs | D1 lead |
| Heat-related pod set | Functional Plant Biology 2020 | reproductive function vs actual temperature exposure | D1 lead |
| Root nodulation | species- and inoculum-dependent nodules/plant or nodule mass | count/mass cannot be relabelled fixation rate | D0 lead |

**Recording rules:** Store raw event dates and raw counts whenever collected. Do not interpret historical ordinal categories as continuous yield, flower number or quantitative stress tolerance. Each instrument, sample, genotype class, environment and source edition must remain attached to its measurement.

## Later harmonized international characterization methods (source-level research evidence)
The [Bioversity priority descriptor list](https://genebanks.cgiar.org/resources/publications/key-access-and-utilization-descriptors-for-chickpea-genetic-resources/) provides the following distinct procedures, not yet elevated to machine-readable variables:
- **`4.2.1`** days to 50% flowering: elapsed time after sowing, or under rainfed conditions first rainfall sufficient for germination, until half the plants have initiated flowering. The rain event criterion must be identified locally; this is a specific source's time origin.
- **`4.2.2`** days to maturity: same specified time origins until 90% of pods mature and become yellow. This is not an arbitrary harvest date.
- **`4.2.3`** seeds per pod: mean from 10 pods per each of five representative plants at maturity (the published wording requires verification of nested sampling implementation).
- **`4.2.8`** pods per plant: mean pods from five representative plants at maturity.
- **`4.3.5`** 100-seed weight at 10% air-dry moisture content; replicate and conditioning instructions remain incomplete.
- **`6.1.5`** canopy height: mean of five representative plants at maturity. Growth habit `6.1.1` uses branch angle at pod-filling; not interchangeable with the Indian 2007 DUS growth-habit stage.
This list supports stronger desk studies, **not unconditional comparability** with trial results measured using other editions or time origins.
