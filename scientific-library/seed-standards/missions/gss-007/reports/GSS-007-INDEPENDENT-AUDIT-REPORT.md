# GSS-007 — Independent scientific, regulatory and evidence-integrity audit

**Audit date:** 10 December 2026  
**Portfolio:** Global Seed Standards (GSS), draft submissions GSS-001 through GSS-006  
**Repository:** `denishdholaria/bijmantra-library`  
**Predecessor baseline:** `5fde27b39fefcb824829f696f2a9abb69eb9c3c2` (GSS-006 draft pull request #21)  
**Work branch:** `research/gss-007-independent-scientific-consolidation`  
**Scientific/governance status:** **INTERNAL RESEARCH AUDIT ONLY — NOT SCIENTIFICALLY OR REGULATORILY APPROVED; NOT RELEASE-AUTHORISED**

## Executive assessment

The six predecessor missions have meaningful **research breadth**, covering international certification, original national seed legislation, seed testing, crop-specific quality requirements, organism/seed relationships and international seed movement. However, the available source versions, test procedures, source rights and competent-authority decisions are **not sufficiently complete to justify publishing a global canonical standards dataset or a live compliance engine**.

**Portfolio accounting:** A source-preserving cross-mission ledger indexes **240 structured inherited entries across 24 source JSON (JavaScript Object Notation) registers**, specifically **108 numerical requirement entries**, **29 non-method comparison assertions**, **15 laboratory method candidates**, **8 method comparisons**, **3 threshold-to-method links**, **4 2027 sampling candidates**, **42 source-register entries**, **2 national method-recognition records**, **6 method research gaps**, **4 diagnostic-method references**, **6 pest–crop associations**, **6 seed transmission records**, **2 regulated pest references**, **1 historically source-located phytosanitary requirement** and **4 unverified trade routes**.

Those quantities are **metadata entries of heterogeneous types**, not additive validated laws, original publications or independently approved procedures. Forty unique source-record identifier strings appear across 42 source-register entries (two names recur in different mission files), but those 40 strings **must not** be reported as 40 distinct original legal instruments without qualified reconciliation. The documentary source indexes and narrative text are wider than the 24 structured registers.

**Verification and conflicts:** Fifteen selected historical source-linked entries received fresh original/issuer-hosted passage checks, with no claim that all 240 entries were independently second-read. Ninety-four extracted machine-readable references resolve to indexed IDs, with **zero broken links within these extracted fields**, and **two overlapping source identifiers** needing provenance-qualified mappings. Twelve scientific, regulatory, rights and identity issues are recorded: **8 P0 critical**, **4 P1 significant**. All specialist approvals, licence clearances and publication authorisations are **zero**.

## Major findings

### 1. Indian hybrid-cotton discrepancy (P0)

The original *Indian Minimum Seed Certification Standards* **2013** hybrid cotton table on printed p.142 records minimum **65% Foundation** and **75% Certified** germination; the Tamil Nadu Agricultural University webpage reports **65% Foundation / 65% Certified**. Historical 2013 hybrid field Certified off-types also differ (**0.50% original, 0.20% university**). The 2013 original conventional-varietal cotton Certified germination is **65%**, a biologically and legally different production system. Original page evidence was checked; the university's publication history, original authority, subsequent amendments and current 2026 effective rule remain unresolved. Neither source is silently replaced. See `../scientific-review/COTTON-DISCREPANCY-REVIEW.md` and findings C001–C002.

### 2. Cotton genetic versus laboratory purity (P1)

The 2013 original describes **90% hybrid grow-out genetic purity** in an emasculation-produced Certified crop with **400 plants minimum** (two 200-plant or four 100-plant replicates) and **44/400** rejection arithmetic subject to off-type distinctions. This is **not** the **98% physical pure seed** laboratory requirement, not 90% germination and not a verified molecular assay. A cotton specialist must review test structure before any operational contract. See C003.

### 3. Historical law is not verified current law (P0)

- **India:** original 1966 Act, 1968 Rules, 2013 certification manual and relevant government notifications need complete authority and amendment chain. The Indian quarantine order PDF filename says 2023, but its compilation lists amendments through March 2024; a copy is not itself a definitive live-law record.
- **Brazil:** original IN45/2013 Annex I `Gossypium hirsutum` historical figures include 70% `Básica` and 75% C1/C2/S1/S2 with exceptions; 2026 consolidated effect and original-language legal review unknown.
- **European Union:** 7 December 2026 European Council first-reading position on proposed Plant Reproductive Material Regulation must **not** be represented as enacted and applicable replacement law on 10 December 2026.
- **Canada, Germany, Australia and United States:** preserve dated legal consolidation, state/association/industry versus statutory distinctions and exact national methods; do not assert uniform global validity.

See `../regulatory-review/HISTORICAL-AND-CURRENT-LAW.md` and C004–C006.

### 4. Laboratory method reproducibility is not demonstrated (P0)

The International Seed Testing Association (ISTA) **2026** rules and **future-effective 2027** rules are different editions. Fifteen method candidates and selected 2027 sampling table entries do not supply a complete, independently checkable crop-specific germination, physical purity, moisture, vigour or seed-health procedure. Three national threshold links lack an authorised, verified matching method; the existence of the same numerical percentage provides no method equivalence. There were **no laboratory experiments, interlaboratory replications or accredited independent method validations**. See C007 and `../scientific-review/LABORATORY-METHOD-REVIEW.md`.

### 5. International comparison is conditional, not harmonised

The research contains 29 descriptive numerical/legal comparisons and 8 method comparison assertions. Similar seed class names and same 75%, 80%, 85% or 90% value may represent different biological populations, units, methods, regulatory authorities and dates. No global average, universal “strictest” standard or national legal equivalence is justified. See `../scientific-review/CROP-COMPARABILITY-AUDIT.md`.

### 6. Phytosanitary evidence cannot determine import admissibility (P0/P1)

The International Plant Protection Convention (IPPC) *International Standard for Phytosanitary Measures* (ISPM) 38 is adopted with historical **2017** text; the later systems-approach annex has not been shown adopted. Historical Indian Schedule V row 7 gives a **restricted institutional** cotton planting-seed pathway with pest names and import conditions, not 2026 general commercial import permission. Pest association, seed contamination, seed-to-plant transmission, official listed-pest status, laboratory detection and official certificate each need separate evidence. The four bilateral cases remain **UNVERIFIED**; no trade decision was made. See C004, C008, C011–C012.

### 7. Intellectual property and distribution rights are not cleared (P0)

Sources have heterogeneous status: publisher-licensed method publications, official government laws, European legal consolidations, protected tables, and IPPC non-commercial licence notices. Source access and bibliographic citation do not establish permission to reproduce complete texts, translate, generate commercially redistributable databases or operate under publishers' authority. See C009 and the per-family evidence matrix.

## Source integrity and identity

The ledger records each inherited object with its original mission, exact source file, original identifier and data fields. Two identifiers recur in different mission source registers: `IN-IMSC-2013` and `DE-SAATV`. They are navigation/identity conflicts requiring a reviewed same-instrument mapping, **not** grounds for deleting one record or declaring two regulatory requirements duplicates. Ninety-four machine-readable reference edges have indexed destinations, but **this is not a full audit of free-text links or every narrative claim**. No predecessor file is modified.

## Evidence maturity and release decision

| Gate | Result |
|---|---|
| Structured source-referenced research inventory | **Present, 240 entries**, heterogeneous types |
| Selected historical original-source passage checks | **15 selected entries** |
| Independent second-reader scientific interpretation for full corpus | **Not completed** |
| Current legal status and regulatory amendment chains | **Not completed** |
| Full method access/experimental reproducibility | **Not completed** |
| Rights and commercial reuse clearance | **Not completed** |
| Authorised expert signatures | **0** |
| Publication-eligible or published records | **0** |

**Principal audit decision:** retain all candidate records as historical, versioned research; **quarantine unresolved P0/P1 claims from any authoritative current-standard or automated regulatory output**. Provide selected claims and source materials to the appropriate specialists for independent review. Do not merge GSS-001–GSS-006 automatically, claim approved scientific standards or produce production ingestion.

## Recommended correction order

1. Independently reconcile the official original Indian hybrid-cotton table versus university claims, current 2026 rule, 90% grow-out method/acceptance arithmetic.
2. Establish live Indian and Brazilian legal amendment chains, EU transition and cotton importer-specific phytosanitary schedules.
3. Obtain legitimately accessible complete current laboratory methods and qualify crop/grade/assay interpretation.
4. Adjudicate phytosanitary pest transmission/taxonomy, route-specific permits and official competent-authority requirements.
5. Resolve publisher rights, derived dataset legality, and reviewer approval workflow.
6. Consider a **small, source-rights-cleared, expert-reviewed** preliminary reference release only in a separately authorised mission.

The proposed GSS-008 plan is `GSS-008-RESEARCH-BRIEF.md`; GSS-008 **is not allocated** by this research document.

## Reproducibility and limitations

The evidence ledger, original precursor mission paths, linked claim identities, source-recheck outcomes, conflict register, independent maturity report and validation file provide a reproducible **documentary** audit. The source manuals themselves are not reproduced in the repository and the portfolio has not experimentally tested seed lots, verified all 2026 laws, or secured rights to publish a commercial dataset.

**Source bibliography:** original [India 2013 certification manual](https://agriculture.hp.gov.in/wp-content/uploads/2022/03/INDIAN_MINIMUM_SEED_CERTIFICATION_STANDARDS.pdf); [Tamil Nadu Agricultural University hybrid-cotton summary](https://agritech.tnau.ac.in/seed_certification/seed_fibre_cotton%20hyb.html); [Brazil Ministry IN45/2013 original](https://www.gov.br/agricultura/pt-br/assuntos/insumos-agropecuarios/insumos-agricolas/sementes-e-mudas/publicacoes-sementes-e-mudas/copy_of_INN45de17desetembrode2013.pdf); [India compiled quarantine order](https://assets.ippc.int/static/media/files/reportingobligation/2024/07/11/PQ_Order_2023.pdf); [ISTA publisher rules](https://www.seedtest.org/en/publications/international-rules-seed-testing.html); [IPPC ISPM 38 portal](https://www.ippc.int/en/publications/84340/). Other source references are retained by original mission and ledger paths. The exact pages and rights decisions require independent qualified second readers.

**Final gate:** draft pull request only against verified GSS-006 branch; no scientific/legal approval, merge, public release, production use or autonomous trade decision.
