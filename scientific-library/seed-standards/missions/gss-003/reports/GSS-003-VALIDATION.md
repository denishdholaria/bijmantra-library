# GSS-003 — repository validation and submission record

**Date:** 2026-12-10. **Status:** documentary and structural validation only; scientific approval and experimental verification are outstanding.

## Preflight and dependence
- Current `main` reviewed: `44fd80155266442cf373aa51d27fb414643bed44`; mandatory root `AGENTS.md` was inspected.
- GSS-001: draft pull request #10, head `7d1af7a7b6b5ded248eeb0cab25a595d86f86269` (open/unmerged).
- GSS-002: draft pull request #11, head `7f640544cb31343b3b8483e62c5e3fe24f4e3202` (open/unmerged).
- GSS-003 allocated uniquely after checking branch/PR/issue namespace and absent `gss-003` directory on GSS-002.
- Baseline exactly `7f640544cb31343b3b8483e62c5e3fe24f4e3202` on `research/gss-002-international-seed-certification`.
- Phenotyping workstreams (draft PRs #1–9 and #12) are separate. No modifications, merge, rebase or revision to their branches were made.

## Performed checks
- GitHub comparison of GSS-002 baseline with GSS-003 research commit `633825a57696b0b6e126f2b87197decf6b554caa`: **25 files added; 2 commits ahead, zero behind; every changed file in `scientific-library/seed-standards/missions/gss-003/`; none modified or deleted outside this subtree**.
- All 4 structured `*.json` evidence documents parsed successfully.
- Exactly **15** candidate method records, **4** edition-2027 sampling-table source snapshots, **8** qualitative comparison assertions and **3** historical Indian national-threshold links.
- All per-register record identifiers unique; all comparison and sampling method references resolve to method register identifiers.
- Source-table sampling rows explicitly marked 2027 effective and not effective on 10 December 2026.
- All method records below independently validated maturity; **zero** independently verified experiments claimed.
- All three Indian threshold links have `compatible_authorized_test_method_id: null` and forbid claimed numeric equivalence.
- GSS-002 reference path checked and adjusted to the actual dependency directory.

## Not validated by automated checks
- Publisher technical methods still restricted; complete original 2026 germination/purity/moisture/viability/vigour procedures unavailable.
- Independent second-reader verification of every 2026 current sampling row and 2027 candidate row.
- Laboratory result repeatability, interlaboratory proficiency or analytical equivalence.
- Current 2026 Indian regulatory applicability or full global legal recognition.
- Commercial permissions or copyright derivative uses.
- No tests were run in a physical seed-testing laboratory.

**Submission:** draft pull request only, targeting GSS-002 research branch; no merges and no claim that repository structural checks are scientific signoff.
