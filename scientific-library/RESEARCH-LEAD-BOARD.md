# BijMantra Scientific Library — workstream lead board

**Snapshot:** 2026-12-11. **Repository:** `denishdholaria/bijmantra-library`. **Current reviewed head:** `e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81` (check live GitHub before acting). **Working policy:** one active integration-focused candidate mission at a time; research merges are never publication approvals.

## Executive decision

**Consolidate the existing scientific library before increasing crop count or initiating more independent streams.** The next bottleneck is not absence of terminology; it is evidence, release fidelity, and lack of independent scientific/licensing approval. One active work package is `PLANT-002`, which creates provenance-locked reference ontology artifacts **without importing their content**.

| Track | Evidence in merged repository | State | Decision / next action |
|---|---|---|---|
| Shared Planteome/Crop Ontology sources | PLANT-001 source inventory; four core reference ontologies; CO–TO mapping discovery | `PLANT-002` candidate active | Verify tagged release artifacts and create a reusable source-integrity boundary first. Then a narrowly scoped mapping audit. |
| Phenotyping knowledge operations | Missions 035–044: 18 packs, 619 records, 122 sources, 132 variable quality profiles | Engineering work integrated; **0 accepted scientific equivalences** | Reuse source/evidence index and existing scientific comparison engine; no competing catalogue. |
| Crop source reconciliation | Cotton CO358-001/002: 561 source variables, 19 local trait candidates, 9 complete variable candidates; **0 exact equivalences approved** | Candidate research integrated | Retain all differences in methods, denominators and stage definitions. Extend only through reviewed mappings. |
| Bayesian tissue-culture optimisation | BTO-001…006 contracts, benchmarks and scientific caveats | Research integrated; not a production inference capability | Hold application integration until biological-unit, correlated uncertainty and statistical review gates close. |
| Global Seed Standards | GSS research and regulatory evidence, including GSS-010 integration gates | Research integrated; authoritative publication blocked | Do not treat crop seed threshold candidates as current law. Rights and regulatory reviews are prerequisites. |
| AuMatiKaya and REEVU | Separate runtime and specialist application development repositories | **Out of scope** here | No application schema, server, API, or AI agent runtime edits through an ontology research mission. |

## Non-negotiable gates

1. **Source integrity:** a versioned upstream release with immutable commit/blob identities, SHA-256 and header checks (current PLANT-002 scope).
2. **Evidence and rights:** source-specific licensing, correct attribution, obsolete status, and review of any third-party ontology dependencies; unresolved sources remain research candidates.
3. **Scientific semantics:** exact crop method, unit, denominator, biological stage and experimental unit before any approved cross-crop equivalence. Broad-class or same-label associations are not exact identity.
4. **Scientific and regulatory reviewers:** independent signatures on concrete versions; a merged pull request or passing test is insufficient.
5. **Publication:** a separate protected, signed release pipeline; this repo's `main` remains candidate research, not an automatically approved reference set.

## Single-threaded next sequence

**Now:** complete PLANT-002 release metadata locking and a tested verification utility without importing source text.  
**Next, once reviewed:** examine a **small** sample of Crop Ontology to Plant Trait Ontology relationships under the existing comparability engine; use source mapping release provenance and preserve unknown/non-equivalent statuses.  
**Then:** run a scientist-facing, non-approval demonstration on selected trait/method/scale examples from one crop. Choose corrections only where evidence and rights are sufficiently established.  
**Not now:** more crop dictionaries by default, simultaneous seed-standard and Bayesian algorithm expansion, unattended production integrations, or blanket global vocabulary publication.

## How to use this board

This is a **coordination proposal**, not an allocation of permanent mission identifiers or approval to merge. Refresh branch, pull request, and mission reservations before each next action under `AGENTS.md`. Only one new branch should be owned by this workstream at a time. Keep the lead board short; do not turn it into another independent scientific database.
