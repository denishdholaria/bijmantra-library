# Mission 014 — integration-readiness decision report
**Status:** Audit submitted for owner review; NO merge authorization. **Date:** 2026-12-10.
**Repository:** `denishdholaria/bijmantra-library`. **Main:** `44fd80155266442cf373aa51d27fb414643bed44`. **Foundation:** `4461e24e43eaa96678999a488586fb99f3ba7460`. **Audit branch:** `research/phenotyping-integration-readiness-014`.

## Executive decisions
1. **Foundation: BLOCKED PENDING CRITICAL REVIEW** for merging to `main`, not blocked from continuing candidate research. All inspected GitHub PR reviews (including #1) have zero recorded submitted review decisions. Required principal-architect/science, curator and rights sign-off is missing; current GitHub validation is engineering evidence only.
2. **Candidate crops:** 9 provisional **admit with restrictions** after the foundation and admission gates; finger millet **correct before integration** through the Mission 013 nested correction chain and unresolved pathologist/scientific review. None is approved for merge now.
3. **Review reports:** #4, #7, #12 and #25 are standalone evidence documents. Preserve cited frozen crop-head references, and admit only after source citations and reviewers are confirmed.
4. **First library baseline:** propose a bounded, explicit research-candidate baseline 0.1.0, not a scientific standard, after approved crop-specific admissions and full combined-state validation. Version/tag is not authorized.
5. **Cross-stream:** GSS owns `scientific-library/seed-standards/`; BTO owns `scientific-library/bayesian-optimisation/`. BTO-001 directly descends from the foundation. Their work must not be rewritten or merged by this mission.

## Quantitative observation
Ten corrected candidate manifests enumerate **487 record files** and **112 source metadata entries**; baseline finger millet 57 records becomes 71 when its 10 v2 revisions and four new 2013 records are included. Manifest status was **candidate** in all ten packs inspected. Each of the 10 crop final heads and the foundation has a successful GitHub Actions push workflow for the scientific-library validator; these are separate branch successes.
The file-scope comparison across 16 phenotyping PRs enumerates 905 distinct changed paths and 10 expected overlapping paths only between PR #23 and nested PR #29. No other overlapping changed paths were detected by this static comparison. It does NOT prove a conflict-free Git merge or cross-pack semantic validity.

## Immediate owner decisions
Read `OWNER-DECISION-REGISTER.md`, `FOUNDATION-INTEGRATION-ASSESSMENT.md`, `MERGE-SEQUENCE.md`, and `INTEGRATION-REHEARSAL.md` together. Resolve reviewers and source-rights concerns; commission a disposable, executable combined-tree rehearsal before any crop admission. Never confuse repository presence with approved scientific meaning.

**Evidence limit (10 December 2026):** GitHub branch, pull request, file lists, selected original repository documents and representative records were inspected. The full combined candidate tree was NOT checked out; a local Git merge, complete record-by-record cross-pack check, Python validation of the combined tree and independent scientific or rights review were NOT executed. All integration recommendations are conditional; no approval is implied.
