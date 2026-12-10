# Proposed controlled merge sequence — no merges authorized
**All source heads are frozen audit references, not approved tips.** Before each future step refresh branch head, file changes, reviewer sign-offs and SHA-256 digests. GitHub source branches target the unmerged foundation, so proposed post-foundation `main` retargets require separately approved change-control. Rehearse Git results; preserve ancestry, never flatten histories.

| Stage | Source PR and exact head | Proposed target | Required predecessor and gate |
|---|---|---|---|
| A | #1 `4461e24e43eaa96678999a488586fb99f3ba7460` | `main` | Principal/scientist/rights/curator reviews; resolve divergence with main/AGENTS; validate foundation+main |
| B1 | #5 `9ef6f57a86cbcdfa7a64c708ce273a962bda13cf` | `main` | A + wheat scientist/rights approval; combined validation |
| B1 | #6 `e39254005b549c44554d0c54cd4946bb27cd5af6` | `main` | A + maize scientist/rights approval; combined validation |
| B2 | #8 `f0cc22b1b459c49f64e62cbc3bde6f1a64fb6390` | `main` | A + chickpea reviewer and category restriction; combined validation |
| B2 | #9 `fb7c17c8bd274f8b4f2b208a7774a3b7af3e2d8c` | `main` | A + pigeonpea reviewer and category restriction; combined validation |
| B3 | #2 `1cda8e1cbb2f885485fdc8e07205de13e204903e` | `main` | A + clarify opened-boll denominators; source/rights review |
| B3 | #3 `676190868cedad647c8d188f0f27150815428603` | `main` | A + exact disease rubric/scope qualification; source/rights review |
| B4 | #15 `c2c4759e0762eb396e9ad99a573399146eba349e` | `main` | A + peg/pod source method restriction and rights |
| B4 | #16 `2efef4c488f57967f1d70ebf06c9cca6d377d9e2` | `main` | A + stay-green non-equivalence and rights |
| B4 | #20 `0dd3eaca6665beb2076efcb4c0e5fdbd2148a181` | `main` | A + reproductive/assay method qualifiers and rights |
| D1 | #29 `fe086c9e2427956874e2feaf9bd258bbd20d86f9` | `research/finger-millet-scientific-knowledge-011` | Owner approves correction chain, pathologist/curator/scientists review v2 and 2013 distinctions |
| D2 | #23 (after authorized #29 integration, refreshed resulting commit) | `main` | A + D1 + review and combined validator; do NOT merge uncorrected 9249f820 baseline |
| C | #4 `188e316fea69dde20ba3602b908ee4ccf740c32f`, #7 `7b630eaacc1db964caef1655751cd49b7b49d6fd`, #12 `223efb71e4ec5564729e50cde117c92592636bbc`, #25 `f5a1bd19ebdcca5da5b3c22c2c25fb6c1753ea2b` | `main` as separately reviewed reports | Referenced crop head SHA remains resolvable; do not infer audit approval |
| E | No source PR; reviewed combined commit, to be recorded | repository candidate baseline | All combined validations and rights gates; owner separately decides tag/release |

## Recovery
Before each actual merge, record exact `main` head and tested tree. Stop on conflicts or failed checks; do not force-push/rebase others. If an authorized merge later fails validation, revert the merge with a traceable owner-approved commit or restore protected deployment ref per repository policy; never erase historical candidate versions. Proposed order is risk-based, not mandatory numerical sequencing.
**Evidence limit (10 December 2026):** GitHub branch, pull request, file lists, selected original repository documents and representative records were inspected. The full combined candidate tree was NOT checked out; a local Git merge, complete record-by-record cross-pack check, Python validation of the combined tree and independent scientific or rights review were NOT executed. All integration recommendations are conditional; no approval is implied.
