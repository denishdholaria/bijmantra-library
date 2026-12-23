# BijMantra Scientific Library — workstream lead board

**Snapshot:** 2026-12-23. **Repository:** `denishdholaria/bijmantra-library`. **Current main:** `c76e17557da4ed9a386b05f1e81054a279a57ffa` (`PACK-EXPAND-032`). **Coordination check:** no open pull requests; four non-main remote branches remain, so recheck their scopes before starting work. Research merges are never publication approvals.

## Executive decision

**Consolidate and verify the existing scientific library before increasing crop coverage or starting another independent stream.** Candidate volume has grown substantially, but source rights, scientific review, and publication gates remain the limiting factors.

| Track | Current evidence | State | Decision / next action |
|---|---|---|---|
| Shared Planteome/Crop Ontology sources | 45 independent phenotyping crop packs, 3,826 `records/*.json` files, 158 `sources/*.json` files, and 45 record-lock files. PLANT-002 locks four upstream Planteome releases; PLANT-003 audits three groundnut CO–TO mapping edges. | Candidate research; rights and scientific approvals remain pending. | Continue narrowly with the PLANT-003 evidence path. Verify the mapping artifact bytes and provenance before extending the sample; reuse the existing comparison and evidence tools. |
| Phenotyping knowledge operations | Missions 035–044 provide indexing, evidence, quality, semantics, and catalogue tooling. The crop-pack validator and its regression suite pass on the current tree. | Structural validation is healthy; this is not scientific approval. | Reuse existing knowledge operations. Do not create a competing catalogue or turn lexical similarity into equivalence. |
| Crop source reconciliation | Cotton CO358 source intake, reconciliation, release-drift, and P0 evidence-gate work are present under `phenotyping/external-sources/cotton-co358/`. | Candidate reconciliation; exact scientific equivalence and publication still require human review. | Preserve differences in methods, denominators, and stages; extend only with source-backed evidence and review. |
| Bayesian tissue-culture optimisation | BTO-001…006 contracts, prototypes, benchmarks, and validation are present. | Research only; not a production inference capability. | Hold application integration until biological-unit, correlated-uncertainty, statistical, and independent-review gates close. |
| Global Seed Standards | GSS missions through GSS-013 are represented in the research stream. | Regulatory and rights reviews remain prerequisites; candidate research is not current law. | Keep requirements jurisdiction- and version-specific; do not publish thresholds as authoritative without revalidation and independent review. |
| AuMatiKaya and REEVU | Separate runtime and specialist application repositories. | **Out of scope** for this library workstream. | No application schema, server, API, or agent-runtime changes through a scientific-library mission. |

## Source integrity and review status

- PLANT-002 is implemented: `release-locks.json` pins PO, TO, PECO, and PSO by release, commit, file size, Git blob SHA-1, and SHA-256. Its verifier and 14 offline regression tests pass.
- On 2026-12-23, the four commit-pinned upstream artifacts were independently fetched and verified against their recorded sizes, Git blob hashes, SHA-256 digests, OBO identifiers, and release data versions. The verified source files were kept outside Git; no ontology text was imported.
- Byte integrity does **not** establish redistribution rights, scientific correctness, or publication approval. Item-level rights review remains open, including imported third-party ontology content.
- PLANT-003 is a three-edge groundnut mapping sample pinned to a source commit and Git blob. Its own report says it has not performed byte-level SHA-256 verification; relationships remain hierarchical source evidence, not approved scientific equivalences.
- Current local inventory: 45 crop-pack manifests and locks; 3,826 crop record JSON files; 158 crop source JSON files; 12 GSS mission directories; latest integrated crop expansion is PACK-EXPAND-032.

## Non-negotiable gates

1. **Source integrity:** verify immutable upstream identity and exact artifact bytes before relying on a source; preserve source version and provenance.
2. **Evidence and rights:** assess source-specific licensing, attribution, obsolete status, and third-party ontology dependencies. Unresolved sources remain research candidates.
3. **Scientific semantics:** establish crop, method, unit, denominator, biological stage, and experimental unit before claiming exact cross-crop equivalence. Shared labels or broad ontology classes are not exact identity.
4. **Independent reviewers:** require scientific, regulatory (where applicable), and rights review on concrete versions. A merged PR or passing test is insufficient.
5. **Publication:** keep candidate research separate from any protected, signed publication process. `main` is not an approved reference release.

## Proposed next sequence

**Next, not yet allocated:** complete byte-level verification and provenance review for the PLANT-003 CO–TO mapping artifact, then extend the audit by only a small, explicitly selected sample. Preserve source relationship types and unknown/non-equivalent scientific status; use the existing knowledge-operations evidence and comparability paths. Do not assign a mission identifier or begin until the branch/PR preflight confirms a collision-free scope.

**After that review:** consider a scientist-facing, non-approval demonstration using selected trait/method/scale examples from one crop. Correct candidate records only where source evidence, rights, and scientific review support the change.

**Not now:** bulk crop-dictionary expansion by default, parallel seed-standard and Bayesian algorithm expansion, unattended production integration, or blanket global-vocabulary publication.

## How to use this board

This is a coordination proposal, not a mission allocation or approval to merge. Before any new mission, follow [`AGENTS.md`](../AGENTS.md): refresh the default branch, pull requests, remote branches, mission reservations, ancestry, and changed-file scopes; choose a unique mission identity; and isolate work on its dedicated branch. A direct change to `main` requires an explicit repository-owner instruction scoped to that change and does not authorize unrelated edits.
