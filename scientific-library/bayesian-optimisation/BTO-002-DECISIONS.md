# BTO-002 — Explicit decision and review gates

**Status:** All decisions below remain provisional unless otherwise noted. The library scientific foundation and BTO-001 are unmerged draft proposals; the scientific-analysis ownership ADR is proposed.

| Gate | Issue / competing options | Candidate position | Mandatory reviewer / release state |
| --- | --- | --- | --- |
| BTO2-D01 | Independent unit: vessel vs independently prepared batch vs donor | Synthetic profile constrains to vessel; no universal biological independence claim | Lab principal investigator + statistician; OPEN |
| BTO2-D02 | Pilot species, genotype, donor source and explant tissue | Deliberately synthetic unselected exemplar | Tissue-culture scientist; OPEN |
| BTO2-D03 | Media and regulator identity, purity, feasible ranges and compatibility | Metadata fields and deliberately artificial incompatibility rule; no real-dose recommendation | Tissue-culture scientist + lab safety/quality authority; OPEN |
| BTO2-D04 | Regeneration endpoint organogenesis vs shoot count | Separate variables, denominator and classification method | Tissue-culture scientist; OPEN |
| BTO2-D05 | Count/proportion, timing anchor, baseline risk set, contamination/mortality strategy | Preserve disaggregated measurement, status and formula policy | Scientist + statistician; OPEN |
| BTO2-D06 | Rooting and morphology stage time semantics | Candidate days-after-inoculation anchor; actual transfer time and stage dependent | Scientist; OPEN |
| BTO2-D07 | Hyperhydricity and morphology quality rubric | No adopted external score; provisional ordinal anchors only | Independent phenotype expert; OPEN |
| BTO2-D08 | Vocabulary mapping to G1 and existing crop candidates | No global ID, no assumed semantic equivalence | Terminology curator; OPEN |
| BTO2-D09 | Source version, licensed definition text, reuse/redistribution | Unverified licence, no external record republished | Rights owner; OPEN |
| BTO2-D10 | F1/H1/G1/J1 schema authority and scientific analysis run extraction | Map to present code; no new database owner or crate | Principal architect; OPEN |
| BTO2-D11 | Content-hash canonicalization across Python, Rust and frontend | Python-only research profile (noncanonical across runtimes) | Security/reproducibility owner; OPEN |
| BTO2-D12 | Who may curate snapshots, read study data and approve treatment suggestions | Authenticated tenant/study scope only; no REEVU autonomous approval | Security + experiment owner; OPEN |
| BTO2-D13 | Control/replication count, blocking, batch allocation and sample size | No universal counts; require variance/power justification | Scientist + statistician; OPEN |
| BTO2-D14 | BTO-003 baseline benchmark model and objective transform | Defer until frozen validated pilot contract | Statistician + algorithm reviewer; OPEN |

## Positive design constraints

- Use reference links to existing study, trait, method, scale and observation authorities, not competing runtime records.
- Do not edit existing phenotyping candidate packs, seed-standard research, AGENTS.md or AuMatiKaya.
- Keep all candidate schema identifiers within BTO. Field-by-field bridge is a proposal.
- Do not silently make unknown data complete, convert units, erase contamination, estimate replicate count from subsamples, or label synthetic data as observed lab science.
- Any substantial change to a candidate trait, measurement method, denominator or statistical estimand requires a new revision, human provenance and a new dependent snapshot.

## BTO-003 readiness

**Conditionally ready for isolated algorithm-interface exploration with synthetic data only**, provided the reviewer accepts this research-only vocabulary/data model as a test harness. **Blocked for scientifically valid pilot model comparison, real laboratory data ingestion or actual recommended doses** until D01–D07, D09, D11 and D13 are resolved and a frozen, review-signed pilot dataset contract exists. The proposed scientific-analysis ownership ADR blocks runtime integration, not a fully disconnected Python mathematical prototype. Do not initiate BTO-003 as part of BTO-002.
