# GSS-007 — Mission ancestry and source-to-claim map

**Audit date:** 2026-12-10. **Repository:** `denishdholaria/bijmantra-library`. **Reference main:** `44fd80155266442cf373aa51d27fb414643bed44` (root `AGENTS.md` coordination rule).

| Stage | Draft pull request | Source branch | Head verified at preflight |
|---|---|---|---|
| GSS-001 international framework | #10 | `research/gss-001-global-seed-standards-foundation` | `7d1af7a7b6b5ded248eeb0cab25a595d86f86269` |
| GSS-002 field certification | #11 | `research/gss-002-international-seed-certification` | `7f640544cb31343b3b8483e62c5e3fe24f4e3202` |
| GSS-003 laboratory methods | #13 | `research/gss-003-international-seed-testing` | `6c611ec555ef87ab8d67f117d27690f01d6a01c9` |
| GSS-004 national law and numeric requirements | #14 | `research/gss-004-national-seed-standards` | `202c195c8580c7ed939cde6602dd0ac62a6e4ed2` |
| GSS-005 cotton/crop-specific standards | #17 | `research/gss-005-crop-seed-standards-consolidation` | `88788bf617908311f80ed1883cc70e4b58d850ee` |
| GSS-006 phytosanitary movement | #21 | `research/gss-006-phytosanitary-seed-movement` | `5fde27b39fefcb824829f696f2a9abb69eb9c3c2` |

Each draft targets its immediately preceding stage (GSS-001 targets main); the successor GSS-007 review must target the GSS-006 draft branch. No predecessor is interpreted as approved or merged.

## Source-to-claim traceability

The canonical audit navigation object is `evidence/PORTFOLIO-CLAIM-LEDGER.json`. It stores original **mission + repository path + source record identifier** per entry. An auditor can locate each original claim without overwriting predecessor material.

- Original India 2013 certification manual: GSS-001 Indian examples; GSS-002 `INDIA-REQUIREMENT-REGISTER.json`; GSS-004 national register; GSS-005 cotton entries, especially `GSS005-IN-HY-GC` and `GSS005-IN-HY-GEN`.
- Organisation for Economic Co-operation and Development (OECD) 2026 Seed Schemes: GSS-002 `OECD-REQUIREMENT-REGISTER.json` and crosswalk comparisons, source-specific classes and inspections.
- International Seed Testing Association (ISTA) 2026/2027: GSS-003 method, sampling, comparative method and threshold-link registers, with no complete independently validated crop assay.
- Canada, European Union, Germany and other national legal sources: GSS-004 `REGULATORY-SOURCE-REGISTER.json` plus `NATIONAL-REQUIREMENT-REGISTER.json`; GSS-005 country-specific crop amendments are not automatically current.
- Brazil cotton original 2013 official annex: GSS-005 `SOURCE-VERSION-REGISTER.json` and crop requirements.
- International Plant Protection Convention (IPPC), seed-health science and India historical cotton import: GSS-006 `REGULATED-PEST-REGISTER.json`, `PHYTOSANITARY-REQUIREMENTS.json`, `PEST-CROP-ASSOCIATIONS.json`, `SEED-TRANSMISSION-EVIDENCE.json` and trade cases.

## Audit boundaries

Original documents include copyrighted, licensed or government-origin publications. The ledger preserves only candidate metadata, source pointers and short factual abstracts; it is **not** an authorised republication of books, full tables or protocols. The 24 structured source registers do not exhaust all documentary statements in predecessor Markdown dossiers. No phenotyping or Bayesian tissue-culture folders are touched.
