# Cassava harvest-index investigation (PACK-HARDEN-002, Batch G)

## Question
The Bioversity/CIAT key-descriptor booklet prints:

> Harvest index — Fresh storage root weight (5) / total plant weight (4 + 5)

Component (5) is glossed in the formula; component (4) is not defined in the booklet.
PACK-HARDEN-001 correctly blocked any derivation. This mission was required either to
recover explicit primary definitions of (4) and (5), or to keep the derivation blocked.

## Sources inspected (primary, retrieved 2026-12-12 unless stated)

1. **Key booklet (the cited source itself).** *Key access and utilization descriptors for
   cassava genetic resources*, Bioversity International / CIAT (2009; pack release "2010 key
   descriptors"), handle 10568/73327. Retrieved bitstream SHA-256
   `f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759` — identical to the
   pack locator SHA. Full text searched: "(4)" occurs only inside the HI formula;
   neighbouring evaluation descriptors are storage-root dry-matter %, total fresh storage
   root weight per plant ("Recorded on 10 plants"), and HCN classes 3/7. **(4) is undefined
   in this booklet.** The booklet states it is based on IBPGR (1983) *Genetic Resources for
   cassava and wild relatives*, Appendix VII.

2. **IBPGR (1983) original.** Gulick, Hershey & Esquinas-Alcazar, *Genetic Resources of
   Cassava and Wild Relatives* (AGPG:IBPGR/82/111). Searched: a 2016 Spanish partial
   translation is publicly hosted; the English original's Appendix VII evaluation list was
   **not retrieved** in this mission. No content is claimed from it.

3. **Fukuda, Guevara, Kawuki & Ferguson (2010).** *Selected morphological and agronomic
   descriptors for the characterization of cassava.* IITA, Ibadan. 19 pp.
   DOI 10.25502/pfbm-9233/p; handle 10568/88053. Retrieved PDF (CassavaBase copy)
   SHA-256 `314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1`.
   Adapted/translated from Fukuda & Guevara, EMBRAPA-CNPMF Documentos 78 (1998), and
   compared by its authors with the IPGRI descriptor list (IPGRI/CIAT 2003,
   *Descriptors for Cassava* — cited in the manual; the 2003 volume itself was not
   retrieved, and no content is claimed from it).
   - Descriptor 48 (printed p.10): "Harvest index — See Annex III for details.
     Measure on 4–6 plants/clone."
   - **Annex III (printed p.13), Background:** HI is "the proportion of the fresh root
     weight in biomass" (citing Kawano 1990).
   - **Annex III, Methodology:** (1) at harvest uproot 4–6 plants per clone;
     (2) separately weigh the roots and the aboveground biomass (**stems, branches, and
     leaves**); (3) compute HI = weight of roots / (weight of roots + weight of
     aboveground biomass); (4) repeat for all entries and record clone, plant number,
     root weight (kg), aboveground weight (kg), total weight, HI.
   - Reference given there: Kawano, K. (1990), *Harvest index and evolution of major food
     crops cultivars in the tropics*, Euphytica 46:195–202. **Kawano 1990 full text was
     not retrieved**; it is recorded as the manual's citation, not as independently
     inspected evidence.

4. Corroborating literature found by search but **not** relied upon as primary evidence
   (full texts not retrieved/verified in this mission): CIAT *The Cassava Handbook*
   (HI = commercial roots / total biomass footnote); Ekanayake (IITA) growth-analysis
   chapter (HI(root) = root yield / total biomass); ICAR-CTCRI cassava catalogue 2025
   (P-46 ratio definition). These agree semantically with Fukuda Annex III but were not
   needed for the decision and are not cited as inspected sources.

## Decision
Component semantics are now explicitly defined by an authoritative institutional manual:

- **(5) = fresh storage root weight** (glossed in the key booklet; "roots" weighed fresh at harvest in Fukuda Annex III).
- **(4) = fresh aboveground biomass (stems + branches + leaves)**, so that
  total plant weight (4 + 5) = roots + aboveground biomass, exactly Fukuda's denominator.

Inputs (both fresh weight, kg, per plant), denominator (their sum) and formula semantics
are unambiguous at the **individual-plant** observation unit. Fukuda's clone-level record
form does not distinguish "mean of per-plant HI" from "ratio of summed weights"; that
aggregation is therefore declared a **study-level parameter that must be recorded** and
the two aggregations must not be pooled unlabelled. (This does not make the plant-level
formula ambiguous.)

**Implemented (Batch M, candidate only):**
- v2 trait/method/scale/variable chain for cassava harvest index resolving (4)/(5),
  linked by `predecessor` to v1 (v1 records unchanged and resolvable);
- a new candidate aboveground-biomass variable set (trait/method/scale/variable)
  sourced to Fukuda Annex III;
- a `derivation` record: `hi = root_wt / (root_wt + above_wt)`, zero denominator and
  missing inputs → not-computable (never imputed), with deterministic positive and
  negative tests in the validation suite.

No dry-weight substitution is permitted: both inputs are fresh weights, per Fukuda's
definition ("proportion of the fresh root weight in biomass"). The key booklet's separate
"recorded on 10 plants" convention belongs to the fresh-root-weight descriptor, not to
Fukuda's HI sampling (4–6 plants/clone); the two must not be conflated (recorded in the
v2 method assumptions).

**Status:** candidate derivation ready for independent scientist review. Not approved.
