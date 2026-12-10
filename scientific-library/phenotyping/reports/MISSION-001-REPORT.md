# Mission 001 — scientific knowledge foundation handoff

Date 2026-12-10. Status: **draft for principal architectural and scientific review**. Foundation is a proposal; not authorized for production ingestion.

## Deliverables
Architecture, scientific model and international standards crosswalk; 20-entry source inventory; governance and decision ledger; classification/coverage; crop-agent contract/prompt/prioritization; four strict record/pack/source/report schemas and workflow schema; synthetic cotton and rice test cases and validator.

## Repo authority
Primary read/write: bijmantra-library. Read-only precedent: bijmantra-project W1-A, W1-C, W1-E, Ambika G1/H1. No changes to AuMatiKaya, BrAPI-GenX or operational data.

## Scientific evidence highlights
Crop Ontology supports trait+method+scale variables and crop ontology versions; Planteome offers cross-crop trait/anatomy vocabulary; MIAPPE supports phenotyping metadata; BrAPI 2.1 supports variable data exchange; CottonGen maintains cotton trait resources. IRRI catalogues its fifth-edition rice evaluation system. See SOURCE-REGISTRY for original links, licence and gaps. This is not a comprehensive crop source audit.

## Precedent and decisions
Respect W1-C's study/observation ownership and version-pinned variable concept and W1-E's immutable term identities, reviewed mapping and no automated publication. G1 owns applied terminology; H1/F1 own measurements and studies. Source repo retains reviewable evidence and candidate packs. Proposed decisions LIB-001 to LIB-009 require principal review before acceptance.

## Validation and limits
The independent validator provides a reproducible command. Document precise check results after running it; do not claim checks passed before workflow execution. Numeric/semantic source accuracy cannot be established by schema checks. Neither synthetic cotton count procedure nor synthetic rice category rubric is a verified scientific standard.

## Unresolved blockers
Scientific reviewer and rights authority; cotton denominator/opening threshold; rice official scoring definition; external source redistribution; G1 global/tenant namespace and translation ownership; UPOV regulatory overlays.

## Next missions
Mission 002: Cotton focused on phenology, boll opening and fibre measurement; first confirm existing CottonGen ontology identifiers and documented ICAR protocols, sampling population, and rights. Mission 003: Rice focused on a narrow verified IRRI scoring protocol, source edition and exact page, with rights review. Both require acceptance of the v0.1 schema and human publication gate.
## Verified GitHub validation (2026-12-10)
- Draft Pull Request: https://github.com/denishdholaria/bijmantra-library/pull/1
- Branch: research/scientific-library-foundation-001
- Initial complete implementation commit: fa861c302ae9517d03f52b0b808e0c7ea52a4288
- Workflow: https://github.com/denishdholaria/bijmantra-library/actions/runs/48481436635
- The validation step succeeded with **20 immutable, locked scientific record fixtures**, two candidate crop packs, source and report metadata, cotton workflow, and **9 deliberately invalid mutations rejected**.
- Scientific, rights, ontology mapping and principal architecture review remain **OPEN**. This test result confirms contract mechanics only.
- Source registry review remains initial discovery, not a comprehensive licence clearance.
