# Source, edition, amendment and temporal policy

## Verification hierarchy
1. Official legislation/standards text at issuer's site, inspected at provision level.
2. Official issuer overview, standards catalogue or explanatory note, with stated limitations.
3. Official secondary implementing-agency guidance.
4. External third party or discovery lead, never sole proof of binding law.

For each entry preserve `document_id`, official `url`, `issuer`, `published_on`, `edition`, `effective_from`, `amended_on`, `superseded_on`, `verified_on`, `evidence_level`, `original_locator`, `access_limitations`, `reuse_permission`. Unverified values remain null or marked unresolved.

## Dated release cases confirmed 10 December 2026
- OECD Seed Schemes **2026** rules: 2026 edition replaces the 2025 edition; edition preface identifies 2025 annual-meeting changes. [Official rules](https://www.oecd.org/content/dam/oecd/en/topics/policy-sub-issues/seeds/rules-and-regulation-eng.pdf).
- ISTA Rules **2026**: preface explicitly states effective **1 January 2026**. [Official preface](https://www.seedtest.org/api/rm/Y6Q3EW9277A5897/ista-rules-2026-preface-final.pdf).
- ISTA Rules **2027**: publisher portal provides 2027 materials and the [2027 introduction](https://www.seedtest.org/api/rm/33ED4233M7RZ9MM/ista-rules-2027-00-introduction-web.pdf) states **effective 1 January 2027**: future-effective as of this review.
- IPPC ISPM 38 official adopted-standards listing displays **28 July 2025** publication; record exact adopted version and national usage separately. [Official list](https://www.ippc.int/en/core-activities/standards-setting/ispms/).
- FAO Quality Declared Seed: linked **2006** revision of a 1993 system; no blanket national legal force. [FAO publication](https://www.fao.org/4/a0503e/a0503e00.htm).
- Indian minimum seed certification manual supplied by project owner: published **2013**; subsequently applicable amendments, replacement notifications, and source equivalence **not established** in this mission.
- European Union plant reproductive material regulation: Council first-reading adoption on **7 December 2026**, Parliament formal adoption still outstanding as of **10 December 2026**; not in-force. [Council release](https://www.consilium.europa.eu/en/press/press-releases/2026/12/07/council-adopts-new-rules-to-modernise-eu-legislation-on-plant-reproductive-material/pdf/).

## Prohibitions
Do not backfill unknown effective dates from publication year, assign `binding-law` to unimplemented international guidance, overwrite historical records, or silently treat a revised text as applicable to historical certified lots. Corrections should create new source/provision versions and explicit supersession relationships.