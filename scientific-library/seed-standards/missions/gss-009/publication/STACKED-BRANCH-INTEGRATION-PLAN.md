# Dependency-aware integration recommendation — no merge authorised

**Status:** Internal candidate research / review preparation only. No autonomous scientific approval, legal determination, rights grant, communication dispatch, merger or authoritative publication.

## Snapshot from GitHub open draft pull requests (10 December 2026)

| Mission | Draft PR | Base | Live head |
|---|---|---|---|
| GSS-001 | #10 | `main` | `7d1af7a7b6b5ded248eeb0cab25a595d86f86269` |
| GSS-002 | #11 | `GSS-001` | `7f640544cb31343b3b8483e62c5e3fe24f4e3202` |
| GSS-003 | #13 | `GSS-002` | `6c611ec555ef87ab8d67f117d27690f01d6a01c9` |
| GSS-004 | #14 | `GSS-003` | `202c195c8580c7ed939cde6602dd0ac62a6e4ed2` |
| GSS-005 | #17 | `GSS-004` | `88788bf617908311f80ed1883cc70e4b58d850ee` |
| GSS-006 | #21 | `GSS-005` | `5fde27b39fefcb824829f696f2a9abb69eb9c3c2` |
| GSS-007 | #24 | `GSS-006` | `a242272cab482725c596ebbdbe8f394a8b12ee02` |
| GSS-008 | #26 | `GSS-007` | `237304f785b11ff750dfe62be415ff3d59b7d39b` |
| GSS-009 | to be created | GSS-008 | this mission's eventual commit |

GSS-008 compared against GSS-007: 2 commits ahead, 0 behind and 21 new files in GSS-008 scope. The pull request head/base links show the intended stacked sequence. This is a dependency map, not an assertion that all eight heads are independently reviewed, safe to merge, conflict free or licensed for public storage.

## Six dispositions

1. **Technically mergeable research:** Structure appears additive and isolated at least for GSS-008; actual clean-merge status, tests and per-edge changes must be freshly verified immediately before each authorised integration. Technical mergeability alone is not a rights or scientific decision.
2. **Rights-remediation required:** Any source text, tables, licensed methods or translations without lawful public repository rights must be removed, rewritten as independently authored interpretation, or permission obtained before Gate A.
3. **Repository governance required:** Owner must review all eight draft pull requests, retained candidate flags, foundational research schema, provenance and the issue register.
4. **Authoritative publication blocked:** All 12 cited findings and all 4 trade scenarios remain blocked regardless of candidate merging.
5. **Dependency order:** GSS-001 → 002 → 003 → 004 → 005 → 006 → 007 → 008 → 009, *only* for steps whose Gate A checks pass. Consider merging at a reviewed subset rather than merging the whole chain automatically.
6. **Further changes:** Correct any source-licensing issue, stale legal date, cross-mission identity ambiguity or overlap before owner-authorised integration.

## Safe integration procedure proposal

Prior to any actual merge, freeze a review snapshot; check per-edge ancestry and changed-file scope against latest target; audit licensing and provenance; obtain repository-owner authorisation for the particular pull request; then separately merge using a safe repository workflow. After each merge, retarget the next draft only with owner permission and revalidate. Never rebase, force-push, close, delete or merge someone else's draft as part of research preparation.

No specific pull request is declared Gate A approved here. Parent branches remain unmerged by this mission.
