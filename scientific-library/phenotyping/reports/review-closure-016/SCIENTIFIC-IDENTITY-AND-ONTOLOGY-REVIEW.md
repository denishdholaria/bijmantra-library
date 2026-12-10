# Independent scientific identity and ontology review — evidence preparation
Foundation: `4461e24e43eaa96678999a488586fb99f3ba7460`. Decisions under review: W1-A `DEC-W1A-10`, W1-E `DEC-W1E-04`. Neither is ratified by this agent.

## Verifiable invariants
1. A local scientific record is keyed by a stable Universally Unique Identifier (UUID) and positive integer `version`. Different publisher concepts must not share a UUID merely because their label matches. The proposer must preserve immutable predecessor and source version history.
2. External-origin records require `external_origin.publisher`, `original_identifier` and `release`. These express publisher attribution; local UUIDs and `local_code` are **not** official identifiers issued by Crop Ontology, CottonGen, the International Rice Research Institute or the International Union for the Protection of New Varieties of Plants.
3. Variables bind exact trait, method and scale revision references, not a trait label. The candidate validator checks structural referential integrity; only a qualified curator can approve scientific equivalence and synonym/mapping semantics.
4. Scientific scope includes taxon/anatomy/stage/environment, while a protocol adds eligible population, sampling, denominator, procedure and conditions. Two records with identical terms can still refer to different biological estimands.
5. Repository-authored source interpretation must remain distinguishable from original publication and institutional transcription. Source `source_type` lacks a distinct `publisher-transcription` or `secondary-analysis` enum, although `evidence_class`, `evidence_locator` and `notes` provide an interim documentary channel. **This is an identified metadata limitation, not an authorized schema change.**

## Representative collision tests requiring curator sign-off
- Wheat growth stage 55 (heading) is not stage 59 nor stage 61 (first anthesis).
- Maize pollen-shed anthesis and silk emergence are distinct observed events; anthesis-silking interval is a derived difference with potentially different eligible plants.
- Cotton 50% plants reaching first boll opening is not 50% of all bolls open.
- Finger millet 2010 ear emergence on main tillers is not pearl millet stigma emergence nor a 2013 across-row plant threshold.
- Finger millet 2012 neck ordinal score, unresolved 2012 finger severity percent and 2013 percent of blasted florets are not interchangeable.
- Historical ear-shape numerical categories from a 1985 institutional transcription, 2010 descriptors and Indian distinctness, uniformity and stability guidance should never be silently recoded.

## Request
Curator should return a reviewed table containing: `(id,version)`, original publisher/identifier/release, exact source locator, alias relation (exact/broad/narrow/related/incompatible), reason, decision, identity and date. An unresolved mapping remains `candidate`; absence of an official ID is not grounds to invent one.
