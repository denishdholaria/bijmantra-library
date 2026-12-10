# Source-head freshness against Mission 015 executable rehearsal
**Inspected:** GitHub remote branch listing on 2026-12-10; authoritative pinned list: `combined-validation-015/VERIFIED-SOURCE-COMMITS.md`. All listed source commit values below matched at this inspection. Only exact values support reuse of the past run.

| Input | Pinned in 015 = current inspected head |
| --- | --- |
| main | `44fd80155266442cf373aa51d27fb414643bed44` |
| Foundation #1 | `4461e24e43eaa96678999a488586fb99f3ba7460` |
| Cotton #2 | `1cda8e1cbb2f885485fdc8e07205de13e204903e` |
| Rice #3 | `676190868cedad647c8d188f0f27150815428603` |
| Wheat #5 | `9ef6f57a86cbcdfa7a64c708ce273a962bda13cf` |
| Maize #6 | `e39254005b549c44554d0c54cd4946bb27cd5af6` |
| Chickpea #8 | `f0cc22b1b459c49f64e62cbc3bde6f1a64fb6390` |
| Pigeonpea #9 | `fb7c17c8bd274f8b4f2b208a7774a3b7af3e2d8c` |
| Groundnut #15 | `c2c4759e0762eb396e9ad99a573399146eba349e` |
| Sorghum #16 | `2efef4c488f57967f1d70ebf06c9cca6d377d9e2` |
| Pearl millet #20 | `0dd3eaca6665beb2076efcb4c0e5fdbd2148a181` |
| Finger millet original #23 | `9249f82014ebbc1ed0d5c7596d2211ad682df526` |
| Finger millet correction #29 | `fe086c9e2427956874e2feaf9bd258bbd20d86f9` |
| Audit #4 | `188e316fea69dde20ba3602b908ee4ccf740c32f` |
| Audit #7 | `7b630eaacc1db964caef1655751cd49b7b49d6fd` |
| Audit #12 | `223efb71e4ec5564729e50cde117c92592636bbc` |
| Audit #25 | `f5a1bd19ebdcca5da5b3c22c2c25fb6c1753ea2b` |
| Mission 014 #30 | `eb73cc9af74f17028d065375d381ce81eb9d8e50` |

## Reuse of prior result
Mission 015 final workflow [#48534523161](https://github.com/denishdholaria/bijmantra-library/actions/runs/48534523161) shows `completed / success` at its final head `d9f6149f8fb5b9a878fe1327893468046c293341`. Its documented disposable combined tree is `6e3adaf464619cf8c3b51840cf66e62b2a9ad848`, unpushed. It ran 13 validators, 13 unit-test suites, with 487 versioned records / 112 sources and all crop waves. No new candidate, schema or original-source head was observed since the rehearsal. **Decision: reuse exact prior engineering evidence; re-execution not justified now.**

## Freshness contract for future owner-approved merges
If **any** source head, main, corrected PR #23 target, schema, validator, manifest or merge order changes, compare changed-file scopes and rerun Mission 015's isolated procedure where relevant. A report-only branch created by this mission does not itself rewrite a tested crop head, but neither does its future inclusion substitute for a new merge-time check. This is a remote-metadata check, not a locally rerun validation in Mission 016.
