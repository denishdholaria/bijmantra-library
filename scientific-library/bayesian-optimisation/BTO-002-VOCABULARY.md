# BTO-002 — Tissue-culture scientific vocabulary candidates

**Status:** Research candidates only; no terms approved, no official ontology IDs minted, and no existing phenotyping crop candidate packs altered.

## Definition principle

Trait = the biological characteristic; method = observable procedure including eligible population and culture stage; scale = data domain and measurement unit; observed variable = exact, revision-pinned combination, potentially with protocol/timing. Do not infer comparability from label overlap. A new method, sampling frame or stage needs a newly reviewed revision. MIAPPE (Minimum Information About a Plant Phenotyping Experiment) version 1.2 and the proposed scientific-library foundation guide metadata shape; they do not authorize ontology publication.

Seven independently worded, provisional entries are stored in fixtures/valid-vocabulary.json, each with revision=1, review status=candidate, sources, and unverified source redistribution rights. The labels below do NOT assert an equivalent published Crop Ontology or Plant Ontology identifier.

| Provisional variable | Biological trait (WHAT) | Candidate method (HOW) | Scale / eligible population | Culture stage / timing |
| --- | --- | --- | --- | --- |
| bto-var-regeneration | Organogenic regeneration competence | At pinned day, identify eligible explants forming a *protocol-defined* shoot/organ | Numerator = qualifying regenerated explants; denominator = original eligible inoculated explants; proportion 0..1 | Multiplication; days after inoculation |
| bto-var-multiplication | Production of viable distinct shoots | Count distinct protocol-qualified shoots per vessel at a fixed follow-up | Nonnegative integer count, exposure = one independently assigned vessel; no frequency denominator | Multiplication; days after inoculation |
| bto-var-rooting | Root induction success | Assess initial eligible transfers against a minimum root criterion defined by protocol | Rooted / initially eligible transferred explants or shoots, proportion 0..1 | Rooting; days after transfer must be protocol-mapped to declared timing basis |
| bto-var-survival | Survival of the baseline culture cohort | Classify viability of original eligible explants at fixed time | Alive / originally eligible, proportion 0..1; record failure and contamination separately | Multiplication, or separately versioned relevant stage |
| bto-var-contamination | Contamination incidence of culture vessels | First documented contamination during standardized surveillance window | Affected vessels / all monitored baseline vessels, proportion 0..1; vessel-level | Multiplication; first event and follow-up window required |
| bto-var-hyperhydricity | Hyperhydricity symptoms | Apply independently reviewed symptom criteria to preselected tissue | Affected eligible tissues / assessed eligible tissues, proportion 0..1; optional per-vessel clustering | Multiplication; day and scoring procedure pinned |
| bto-var-morphology | Overall plantlet morphological quality | Assessor grades against explicit documented morphological anchors | Synthetic ordinal categories unreviewed-0/1/2; no meaningful universal interval or numerator | Multiplication; day, part, and blinding protocol needed |

**Interpretation safeguards:** Organogenesis, somatic embryogenesis and whole-plant regeneration are not interchangeable endpoints. A shoot multiplication rate is not necessarily regenerated explant frequency. Rooting must declare root-length/number threshold and transfer stage. Hyperhydricity phenotype is often described by translucent/swollen/brittle tissues but severity grading and affected-population logic are protocol-dependent. Contamination may prevent subsequent evaluation yet must remain represented. Morphological quality requires visual anchors, reader reproducibility and explicit plant-part specification. A score of 2 is not a globally approved phenotype or twice a score of 1.

## Terminology provenance and rights

| Source marker | Original source | Role | Rights / mapping |
| --- | --- | --- | --- |
| bto-source-sivb | Society for In Vitro Biology, terminology: https://sivb.org/education/terminology.html | Context for regeneration, explant and reculture terminology | Licence/redistribution **unverified**; conceptual paraphrase only; no verbatim authoritative definition |
| bto-source-miappe | MIAPPE project 1.2: https://github.com/MIAPPE/MIAPPE | Experiment, treatment, sample and observed-variable metadata structure | Individual licence and release mapping not confirmed; no schema transplant |
| bto-source-hyper | Review of hyperhydricity in plant tissue culture (2022): https://pmc.ncbi.nlm.nih.gov/articles/PMC9738826/ | Descriptive phenomenon and morphology | Article and figure reuse rights to be individually verified; no source grading scale copied |
| bto-source-lab | Explicitly synthetic project demonstration | Contrived local laboratory placeholder and synthetic factor limits | Not an independently verified tissue-culture protocol |

Additional research comparison: automated hyperhydricity detection (2023), https://doi.org/10.1007/s11240-023-02528-0, contains experimental species-specific scoring; it must not be copied as a universal standard. Search for relevant terms in the existing scientific-library/phenotyping candidate records and operational G1 definitions **before adopting** any exact mapping, and request curator signoff for exact/broad/narrow relationships.

## Approval and licensing gates

Scientific reviewer signs species/genotype, organ definition, stage, eligibility, numerator/denominator, timepoint, quality rubric and reproducibility. Statistician signs independent unit and estimand. Rights reviewer checks exact source publication, version, original identifiers, licence, attribution and actual redistribution permission. Vocabulary curator determines semantic equivalence to existing records; absent approval, the provisional bto-var-* identifiers remain isolated. No automated inference, record lock or schema pass means reviewed or published.
