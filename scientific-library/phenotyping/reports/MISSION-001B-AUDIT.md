# Mission 001B — Independent Scientific Library Audit

Date: 2026-12-10. Status: DRAFT — mandatory review gate; no merge or publication authority.

## Verified engineering evidence

- Existing Mission 001 validation covered 20 Git-blob SHA-1 locked synthetic records across two hard-coded example packs, not arbitrary crops.
- Mission 001B adds recursive discovery under scientific-library/phenotyping/crops, fail-closed orphan and unlisted JSON detection, schema checks, SHA-256 record locks, source attribution, external release checks, globally unique canonical identity and namespace/code version checks, semantic reference types, dependencies pinned to SHA-256 digests, safe arithmetic parsing, and workflow reference validation.
- Original synthetic fixtures remain unchanged. The new unit-test suite stress-tests copied cotton and rice packs and creates a THIRD completely independent maize candidate pack from new records, sources and identifiers. The suite rejects changed references and malformed independent packs.
- The final review still requires human scientific and legal evaluation. An automated pass does not mean any crop measurement is scientifically correct.

## Severity-ranked findings

| Finding | Severity | Evidence and impact | Correction, test and disposition |
| --- | --- | --- | --- |
| F01 — Fixed examples only | CRITICAL | Original validator read exactly cotton and rice examples; unknown future crop packs could bypass checks. | Generic discovery and independent maize construction now tested. FIXED for candidate packs. |
| F02 — Forged approval | CRITICAL | Self-written approval/review fields could impersonate an authorized publication decision. | Candidate packs now forbid approved, published and deprecated records, editable approval metadata and purported completed review. Agent-declared reviewed exact mappings rejected. FIXED for candidate boundary; trusted release remains separate. |
| F03 — Weak historical locking | MAJOR | Original SHA-1 fixture locks did not protect new crop packs. | Required SHA-256 file digests for new packs; lock regeneration helper refuses to overwrite. Tests catch mutation. Candidate-layer FIXED; signed historical release comparison still OPEN. |
| F04 — Cross-pack semantics | MAJOR | Previously no shared generic typed reference checking, pinned dependencies or global collision detection. | Added version-pinned dependency manifest digests, typed checks, release attribution, namespace and concept collision tests. FIXED locally; remote registry not built. |
| F05 — Accepted source identifier contract | MAJOR | W1-A DEC-W1A-10 requires a canonical source variable ID and ontology provenance for each variable, yet locally proposed/synthetic variables may lack it. | Decide exception for genuinely local candidate variables or introduce mandatory source-aware identity for canonical publication. OPEN; blocks publication. |
| F06 — External mapping boundary | MAJOR | W1-E DEC-W1E-04 keeps external ontology terms as mappings; the proposed external-origin local record model risks unlicensed content materialization. | Define link-only reference versus licensed copied metadata, review with ontology curator. OPEN; blocks publication. |
| F07 — Trust and release authority | MAJOR | Digests can be rewritten on a developer branch; reviewer names are strings without authenticated identities. | Protect release branches, require independent scientific/rights review and sign immutable release artifacts. OPEN; blocks publication. |
| F08 — Source rights | MODERATE | Public access and downloads do not establish permission to redistribute CottonGen descriptions, IRRI scoring rubrics or images. | Preserve licence uncertainty and source locators; enforce metadata requirements. OPEN rights decisions per original item. |
| F09 — Scientific comparability | MODERATE | Formula symbols, ranges, scales and refs can be checked, but denominator biology, method unit equivalence and scorer accuracy cannot be proven structurally. | Added safe arithmetic Abstract Syntax Tree parsing, bounded categorical/numeric checks; leave agronomic correctness for expert review. PARTIAL. |
| F10 — Pack completeness | MODERATE | Original cotton workflow existed outside its manifest. Malformed but unlisted JSON would be ignored. | Optional workflow_files added, all candidate JSON must be declared. Original example retained; transplanted test pack enumerates workflow. FIXED. |
| F11 — Locale and namespace | MODERATE | W1-E specifies canonical English (en-GB) and candidate namespaces; version 0.1.0 schema does not fully formalize these. | No arbitrary schema break; principal must decide enforcement conventions. OPEN. |
| F12 — Two-agent concurrency | ADVISORY | Shared foundation branches and duplicate copied terms could cause simultaneous agents to collide. | Dedicated crop/mission branches, globally unique pack IDs, dependency pins and draft PRs; never concurrently edit foundation contracts. GUIDANCE ADDED. |

## Compatibility assessment against actual parent-repository decisions

Sources inspected READ-ONLY in denishdholaria/bijmantra-project: bijmantraOrg/docs/Research-reports/W1-A/DECISIONS.md, W1-C/DECISIONS.md, W1-E/DECISIONS.md, and Ambika ideal-module-catalog G1/H1 PACK.md.

| Authority | Accepted decision | Assessment |
| --- | --- | --- |
| W1-A DEC-W1A-01 | Canonical internal model with adapters; no single external standard as master schema. | COMPATIBLE: this library is curated candidate source, not runtime persistence. |
| W1-A DEC-W1A-03/04/05 | MIAPPE experiment metadata, BrAPI interchange, Crop Ontology trait semantics. | COMPATIBLE as standards crosswalk; record-level source verification still mandatory. |
| W1-A DEC-W1A-09 | Preserve typed external IDs separately from local UUIDs. | COMPATIBLE; validator enforces external publisher and exact release attribution. |
| W1-A DEC-W1A-10 | Exactly one canonical source variable identifier and ontology provenance. | UNRESOLVED CONTRADICTION for native/synthetic variable candidates. |
| W1-C DEC-W1C-01/03/04 | Distinct experiment design, immutable planted study design and complete observation quality history. | COMPATIBLE by exclusion: F1/H1 remain operational owners. |
| W1-C DEC-W1C-02/07/08 | Version-pinned variables, Crop Ontology semantics, UPOV compliance overlay. | COMPATIBLE, with expert-controlled semantic and regulatory mapping. |
| W1-E DEC-W1E-01/02/03 | Human canonical review, immutable versions and retained deprecated identifiers. | COMPATIBLE in intent; independent signed publication remains OPEN. |
| W1-E DEC-W1E-04/05/06/07/08 | External mappings, English (en-GB), candidate namespaces, reviewed exact mappings, increasing integer versions. | MIXED: revision and review restrictions hardened; external mapping boundary, locale and naming unresolved. |
| Ambika G1 | Owns trait/method/scale/variables, vocabulary sync, provenance and applied mappings. | COMPATIBLE: library cannot become parallel live terminology service. |
| Ambika H1 | Owns measured observations, units, quality, audit and time series. | COMPATIBLE: do not store observation values here. |

## Independent agent simulation and limitations

Agent A (cotton) prepares a candidate repeated boll-count and derived ratio research package; Agent B (rice) prepares a synthetic ordinal leaf-scoring example. Both candidate packs load and validate independently. Tests also assemble maize records entirely from scratch to prove the validator is not hard-coded to the original examples. This is an engineering simulation, not the collection or endorsement of actual cotton or rice ontologies.

Software cannot demonstrate an original published scoring method's biological correctness, license grant, sensor calibration, or mathematical comparability from a passing JSON schema. These remain REVIEW REQUIRED.

## Selected official source verification (2026-12-10)

Crop Ontology states Creative Commons Attribution 4.0 for crop ontologies (https://cropontology.org/about). Planteome Plant Trait Ontology repository states Creative Commons Attribution 4.0 (https://github.com/Planteome/plant-trait-ontology). MIAPPE identifies v1.2 October 2024 and its repository states Attribution-ShareAlike 4.0 (https://www.miappe.org/releases/ and https://github.com/MIAPPE/MIAPPE). IRRI library identifies Standard Evaluation System for Rice fifth edition, 2014 (https://library.irri.org/bib/80812), **not** permission to reproduce its scales. CottonGen's public ontology page (https://www.cottongen.org/data/trait_ontology) does not itself establish general republishing rights. The rest of the registry remains NOT independently reverified in this audit.

## Overall audit disposition

Engineering is suitable for candidate research after independent review of this branch and green continuous integration. Scientific publication and operational vocabulary ingestion are BLOCKED until the accepted source-ID/mapping questions, licensed evidence, real scientific reviewer authorization and signed release controls are resolved.
