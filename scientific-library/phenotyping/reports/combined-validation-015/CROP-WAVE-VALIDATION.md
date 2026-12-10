# Executed crop-wave validation

| Wave | Source PRs | Git merge | Validator | Existing 30 tests |
| --- | --- | --- | --- | --- |
| 1: wheat, maize | #5, #6 | both PASS | PASS after each crop | 30/30 after each crop |
| 2: chickpea, pigeonpea | #8, #9 | both PASS | PASS after each crop | 30/30 after each crop |
| 3: cotton, rice | #2, #3 | both PASS | PASS after each crop | 30/30 after each crop |
| 4: groundnut, sorghum, pearl millet | #15, #16, #20 | all PASS | PASS after each crop | 30/30 after each crop |

The foundation was tested before waves; the corrected finger millet pack, then final combined crop and review-report states, were also tested. In all, 13 validator executions and 13 unit-suite executions passed. The logged test suite had 30 tests per execution (390 repeated test-case executions).

The original-wave source head, local resulting commit and tree identifiers are retained in the workflow's machine log rather than invented in this report. This measures engineering compatibility only, not crop-scientist approval of measurement methods.

Evidence: https://github.com/denishdholaria/bijmantra-library/actions/runs/48534154151.
