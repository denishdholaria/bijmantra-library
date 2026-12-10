# Integration rehearsal — static preflight only, NOT an executable merge
**Method performed:** GitHub API changed-path inventory on 16 phenotyping pull requests; GitHub compare ancestry checks on foundation/main and Mission 011/013; ten exact candidate-pack manifests read; representative record from every crop read; branch-level workflow outcomes verified.
**Scope measured:** 905 distinct changed file paths across the sixteen pull requests. **10 overlapping paths** occur only between PR #23 and its intentionally nested corrective PR #29 (scientific narrative, manifest, lockfile, existing source descriptions). **0 unexpected cross-PR overlaps** were found. All crop manifests expose distinct pack IDs, version `0.1.0`, status `candidate`, declared record and source lists, and no explicit dependencies. Foundation diverged from main because main added `AGENTS.md`; file-scope overlap has not been observed, but Git merge still must be rehearsed.

## Tests NOT performed
- No disposable Git worktree could be created from the remote repository here; the local runtime could not resolve `github.com`.
- No actual Git three-way merge or verification of post-merge ancestry/conflict markers.
- No synthetic combined-tree reconstruction with all 487 candidate record JSON files and 112 source files.
- No execution of `validate.py`, the unittest suite, or record-lock and cross-pack id/version checks **on the combined state**.
- No end-to-end semantic/ontology/rights or external source re-verification.

## Reproduction plan at authorization gate
1. Fetch latest `main` and all 16 exact source heads and GSS/BTO dependencies in a connected disposable clone.
2. Merge foundation against current `main` in a disposable branch while retaining `AGENTS.md`; record any conflict.
3. Incrementally apply approved crop branches (excluding uncorrected finger millet); validate after each wave.
4. Apply Mission 013 → Mission 011 in the disposable checkout; check all 57 original v1 digests, 10 v2 predecessor references, 4 new records, and source count.
5. Add independently approved review branches by their original commits, retaining the documented crop-head pointers.
6. Run validator and unittests on the entire integrated tree. Compare global `(id,version)`, `namespace+local_code`, source refs, record status, manifests, collision and orphan rules. Record exact temporary hashes, pass/fail output and rollback command.
7. Delete only disposable local worktrees. No rehearsal branch may be pushed or merged without separate authorization.

**Conclusion:** The path-level preflight is promising, **but the combined-library validation acceptance criterion remains unverified**. Do not interpret this file as a successful full integration rehearsal.
**Evidence limit (10 December 2026):** GitHub branch, pull request, file lists, selected original repository documents and representative records were inspected. The full combined candidate tree was NOT checked out; a local Git merge, complete record-by-record cross-pack check, Python validation of the combined tree and independent scientific or rights review were NOT executed. All integration recommendations are conditional; no approval is implied.
