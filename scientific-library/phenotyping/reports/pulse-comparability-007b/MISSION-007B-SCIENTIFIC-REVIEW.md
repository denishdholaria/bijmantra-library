# Mission 007B — Chickpea–pigeonpea comparative scientific review

**Status:** Independent, desk-based scientific review; unapproved. **As of:** 2026-12-10. **Review gate:** principal phenotyping scientist and crop specialists. **No field or laboratory experiment was executed.**

## Scope and coordination

Review the 4 candidate observation variables from Mission 006 (chickpea, *Cicer arietinum*) and 9 from Mission 007 (pigeonpea, *Cajanus cajan*); keep their branches untouched. This dossier was prepared against scientific foundation commit 4461e24e43eaa96678999a488586fb99f3ba7460 (draft Pull Request #1). Original crop submissions: f0cc22b1b459c49f64e62cbc3bde6f1a64fb6390 (draft Pull Request #8) and fb7c17c8bd274f8b4f2b208a7774a3b7af3e2d8c (draft Pull Request #9). Parallel Global Seed Standards (GSS) work is out of scope.

## Decision summary

1. **Conceptual reuse: provisionally supported.** Whole-plant height, flowering onset, pod count, seeds per pod, seed mass, yield, injury incidence, root morphology and nodule count have defensible abstract biological counterparts in both crops. This does not create a common published observation variable.
2. **Original-source methods differ materially.** The 1993 chickpea publication specifies 10 pods from each of five representative plants for seeds per pod (printed p.14, 4.2.3). The 1993 pigeonpea publication specifies ten randomly selected pods from three randomly selected plants (printed p.17, 4.2.10); allocation of ten pods among plants is not explicit. Do not pool these sample designs.
3. **Maturity endpoints differ.** Chickpea 1993 specifies more than 90% of pods mature and yellow (printed p.14, 4.2.2); pigeonpea 1993 uses 75% maturity without a comparably explicit tissue-level definition in the descriptor sentence (printed p.15, 4.2.4). No maturity equivalence or mapping exists.
4. **Seed moisture differs in documentary completeness.** Chickpea 1993 states 10% air-dry moisture for hundred-seed mass (printed p.17, 4.3.5); pigeonpea 1993 says 100-seed weight from random row yield (printed p.19, 4.3.8) and gives no moisture basis. A common unit, grams, is insufficient.
5. **Categorical codes are edition-specific.** Pigeonpea growth habit changed 1/5/7/9 (1981 p.5, 4.1) to 1/2/3/4 (1993 p.13, 4.1.1). Chickpea Crop Ontology (CO) variety group codes 1/2/3 differ from the 2007 historical Indian Distinctness, Uniformity and Stability (DUS) seed-type codes 1/3.
6. **Disease/pest measurement is context-dependent.** Chickpea Fusarium wilt caused by *Fusarium oxysporum* f. sp. *ciceri* cannot be scored as equivalent to pigeonpea wilt associated with *Fusarium udum*. Pigeonpea sterility mosaic disease has its own virus/vector context. Both crops encounter *Helicoverpa armigera*, but a shared pest is not a shared damage assay.
7. **No cross-species conversion is approved.** The evidence supports a shared method-design checklist and selective conditional comparability only when collection metadata and protocols match. No calibration or external experimental validation was performed.

## Scientific review outcome

- **Conceptually reusable:** general plant size, developmental milestone, pod production, seed count/mass, affected-unit fraction, root dimensions, nodule abundance.
- **Methodologically reusable as principles, not automatically interchangeable protocols:** counts, physical mass/length measurement, binary affected-unit tallies, replicated environmental measurements.
- **Conditionally comparable:** days to half-flowering only when time zero, biological event, plant denominator, cadence, censoring and environment are documented; mass only with verified moisture/sample handling; plot yield only with compatible net area, moisture and stand.
- **Not equivalent:** maturity 90%-yellow-pods versus 75%-maturity; 1981 versus 1993 pigeonpea growth-habit numeric codes; chickpea versus pigeonpea seed category keys; raw pathogen-specific disease ratings.
- **Unresolved:** ten-pod allocation for pigeonpea; current amended 2026 Indian DUS characteristic tables; full source release/rights terms; exact original symptom rubric and stress/root assays.

## Evidence provenance (directly inspected unless indicated otherwise)

| Key | Institution / publication and locator | Access depth | Rights |
|---|---|---|---|
| C93 | International Board for Plant Genetic Resources (IBPGR), International Crops Research Institute for the Semi-Arid Tropics (ICRISAT), International Center for Agricultural Research in the Dry Areas (ICARDA), *Descriptors for Chickpea* (1993), printed pp.14–17, sections 4.2.1–4.2.3, 4.2.8, 4.3.5; https://repo.mel.cgiar.org/items/1699ff5a-eed6-4ea7-a1dc-3531ddacf448 | Direct inspection of original 1993 scanned pages from the repository's View/Open copy | No verified permission for bulk redistribution |
| C10 | Bioversity International and collaborators, *Key access and utilization descriptors for chickpea genetic resources* (2009/2010 circulation), printed pp.1–4; https://oar.icrisat.org/4188/1/Web_Art_2009_Key_acces_and_utilization.pdf | Direct inspection of institutional harmonized successor, NOT a replacement for C93 | Rights unverified |
| C85 | IBPGR/ICARDA/ICRISAT *Chickpea Descriptors* (1985); https://repo.mel.cgiar.org/items/6e9b00e7-9732-4969-994d-a38eaa42bda6 | Bibliographic successor/predecessor relationship; **original 1985 pages not reviewed** | Rights unverified |
| P81 | ICRISAT and IBPGR *Descriptors of Pigeonpea* (1981), printed p.5, growth habit 4.1; https://oar.icrisat.org/8138/1/RP%201147.pdf | Direct inspection of original scanned page | Rights unverified |
| P93 | IBPGR and ICRISAT, *Descriptors for pigeonpea* (1993), printed pp.13–19, especially 4.1.1, 4.2.1, 4.2.4, 4.2.9–10, 4.3.8; https://oar.icrisat.org/993/1/RA_00222.pdf | Direct inspection of original publication | Rights unverified |
| CO-C | Crop Ontology chickpea CO_338:0000290 and linked term pages; https://cropontology.org/term/CO_338:0000290 | Publisher live term pages and Mission 006 evidence; release not frozen | Redistribution terms unverified |
| CO-P | Crop Ontology pigeonpea CO_341:0000241 and linked term pages; https://cropontology.org/term/CO_341:0000241 | Publisher live term pages and Mission 007 evidence; release not frozen | Redistribution terms unverified |
| IND | Protection of Plant Varieties and Farmers' Rights Authority, historical 2007 chickpea guideline SG/06/2007 and pigeonpea SG/07/2007; 2026 Public Notice 05; https://plantauthority.gov.in/crop-dus-guidelines ; https://plantauthority.gov.in/news/public-notice-05-2026-ppvfr-authority-42nd-meeting-held-28072026-approved-amended-dus-test | Historical tables represented by candidate crop missions; current 2026 amended full tables NOT independently checked here | Regulatory text: link, do not reproduce |
| DIS | ICRISAT 1981 pigeonpea screening bulletin, historical disease methods; https://oar.icrisat.org/1929/ ; Sharma et al. 2019 chickpea wilt field research https://www.frontiersin.org/journals/sustainable-food-systems/articles/10.3389/fsufs.2019.00078/full | Direct official bibliographic/method summary and source leads; **no new experimental replication** | Rights unverified |
| PEST | Jaba et al. 2017 chickpea pod-borer screening https://oar.icrisat.org/10199/ ; pigeonpea *Helicoverpa* research https://pmc.ncbi.nlm.nih.gov/articles/PMC9026160/ | Original-publication research leads / peer-reviewed study; no unified scoring method identified | Article-specific licenses to verify |

Dates: source access/review 2026-12-10; historical dates are publication dates, not dates of scientific validation in BijMantra. Original identifiers belong to issuers; local candidate variable identifiers are not automatically external standards.

## Readiness / experimental boundary

Documentation uses D0 (lead), D1 (trait and original lead), D2 (trait, method and interpretable scale), D3 (fully specified source-backed execution and study parameters). At most D2 for the 13 candidates; **zero experimentally executed or independently repeatability-verified**. Scientific comparability is separately evaluated per proposed relationship.

## Immediate review decisions requested

1. Approve scientific *concept sharing* only; do not approve a common pulse observation-variable table.
2. Commission source-specific sampling reconciliation and an experimental design review for flowering and seeds/pod.
3. Treat original-category recoding, time origins and mass-moisture as mandatory metadata.
4. Keep all 13 candidate variables at their originating crop scope and record the correction queue, not automatically overwrite them.
5. Prioritize groundnut as proposed Mission 008 because its geocarpic pod formation tests the boundaries of legume reuse; subject to identifier collision preflight.

**No original records, schema, validators, production systems, or GSS work were changed in this mission.**
