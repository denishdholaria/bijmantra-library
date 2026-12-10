# Verified ancestry and scientific dependencies
## Git graph (simplified)
```mermaid
flowchart TD
 M["main 44fd8015 / AGENTS.md"] 
 F["Foundation PR 1 / 4461e24e"]
 C["10 independent crop branches PR 2,3,5,6,8,9,15,16,20,23"]
 R["Independent comparison and audit PR 4,7,12,25"]
 FM["Finger millet PR 23 / 9249f820"]
 FX["Correction PR 29 / fe086c9e"]
 B["BTO-001 PR 18 -> BTO-002 -> BTO-003 -> BTO-005"]
 G["GSS-001 PR 10 -> ... -> GSS-009"]
 F --> C
 F --> R
 C --> FM
 FM --> FX
 F --> B
 M --> G
```
**Diagram qualification:** `main` and foundation share an older merge-base and **diverged** after `AGENTS.md` landed on main; the diagram's simplified shape does not mean main is an ancestor of the latest foundation head. The crop group includes PR #23 exactly once; the drawn `C --> FM` is an explanatory grouping, not an extra Git parent edge. Actual correction ancestry `9249f820...` → `fe086c9e...` is verified (ahead 7, behind 0).

## Logical, non-Git evidence dependencies
- PR #4 assesses PRs #2 and #3 at frozen heads but has no crop-pack Git ancestry.
- PR #7 assesses PRs #2, #3, #5 and #6 at frozen heads without importing those pack branches.
- PR #12 evaluates PRs #8 and #9, but both candidates remain independently based on the foundation.
- PR #25 assesses PR #23; PR #29 implements corrections derived partly from PR #25, yet directly descends from PR #23. Never merge PR #25 into PR #29 to infer source correctness.
- BTO currently assumes an unmerged foundation commit. No BTO ancestry changes are permitted here.
- GSS is based on `main` and is independently managed; no scientific phenotyping policy should be silently imposed via its merge.
- Proposed targets after authorizations: foundation → `main`; crop branches → updated `main` after conflict/semantic checks; correction PR #29 → PR #23 branch first, then corrected PR #23 → `main`; independent review PRs → `main` once references checked.
**Evidence limit (10 December 2026):** GitHub branch, pull request, file lists, selected original repository documents and representative records were inspected. The full combined candidate tree was NOT checked out; a local Git merge, complete record-by-record cross-pack check, Python validation of the combined tree and independent scientific or rights review were NOT executed. All integration recommendations are conditional; no approval is implied.
