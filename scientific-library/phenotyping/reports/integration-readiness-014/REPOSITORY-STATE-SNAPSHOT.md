# Repository snapshot — 2026-12-10
## Verified scope and coordination
- Default `main`: `44fd80155266442cf373aa51d27fb414643bed44` (contains mandatory `AGENTS.md`).
- Scientific foundation: `research/scientific-library-foundation-001` at `4461e24e43eaa96678999a488586fb99f3ba7460`. [PR #1](https://github.com/denishdholaria/bijmantra-library/pull/1) remains open and draft.
- `main` versus foundation: **diverged**, foundation ahead 8 commits / behind 1; merge-base `80d1da3a60ffd562c3999cb28317f4ff35826ea0`. Preserve the newer `main/AGENTS.md`.
- Mission 014 branch, PR, and branch-name search: no existing 014 at preflight. Mission is therefore claimed only by this new isolated audit branch.
- All **16** known phenotyping submissions remain open drafts at inspection time, with **zero GitHub submitted PR reviews** on each inspected PR.
- 10 crop manifests: unique pack IDs, version `0.1.0`, `candidate` status, empty `dependencies` arrays. The absence of manifest dependencies does not imply no logical biological dependency.

| PR | Mission | Change purpose | Head commit | Base |
|---|---|---|---|---|
| [PR #1](https://github.com/denishdholaria/bijmantra-library/pull/1) | 001/001B | Shared foundation | `4461e24e43eaa96678999a488586fb99f3ba7460` | main |
| [PR #4](https://github.com/denishdholaria/bijmantra-library/pull/4) | 003B | Cotton/rice review | `188e316fea69dde20ba3602b908ee4ccf740c32f` | foundation |
| [PR #7](https://github.com/denishdholaria/bijmantra-library/pull/7) | 005B | Four-crop review | `7b630eaacc1db964caef1655751cd49b7b49d6fd` | foundation |
| [PR #12](https://github.com/denishdholaria/bijmantra-library/pull/12) | 007B | Chickpea/pigeonpea review | `223efb71e4ec5564729e50cde117c92592636bbc` | foundation |
| [PR #25](https://github.com/denishdholaria/bijmantra-library/pull/25) | 012 | Finger millet independent audit | `f5a1bd19ebdcca5da5b3c22c2c25fb6c1753ea2b` | foundation |
| [PR #29](https://github.com/denishdholaria/bijmantra-library/pull/29) | 013 | Append-only correction branch | `fe086c9e2427956874e2feaf9bd258bbd20d86f9` | Mission 011 |
| [PR #2](https://github.com/denishdholaria/bijmantra-library/pull/2) | 002 | Cotton candidate pack | `1cda8e1cbb2f885485fdc8e07205de13e204903e` | scientific foundation |
| [PR #3](https://github.com/denishdholaria/bijmantra-library/pull/3) | 003 | Rice candidate pack | `676190868cedad647c8d188f0f27150815428603` | scientific foundation |
| [PR #5](https://github.com/denishdholaria/bijmantra-library/pull/5) | 004 | Wheat candidate pack | `9ef6f57a86cbcdfa7a64c708ce273a962bda13cf` | scientific foundation |
| [PR #6](https://github.com/denishdholaria/bijmantra-library/pull/6) | 005 | Maize candidate pack | `e39254005b549c44554d0c54cd4946bb27cd5af6` | scientific foundation |
| [PR #8](https://github.com/denishdholaria/bijmantra-library/pull/8) | 006 | Chickpea candidate pack | `f0cc22b1b459c49f64e62cbc3bde6f1a64fb6390` | scientific foundation |
| [PR #9](https://github.com/denishdholaria/bijmantra-library/pull/9) | 007 | Pigeonpea candidate pack | `fb7c17c8bd274f8b4f2b208a7774a3b7af3e2d8c` | scientific foundation |
| [PR #15](https://github.com/denishdholaria/bijmantra-library/pull/15) | 008 | Groundnut candidate pack | `c2c4759e0762eb396e9ad99a573399146eba349e` | scientific foundation |
| [PR #16](https://github.com/denishdholaria/bijmantra-library/pull/16) | 009 | Sorghum candidate pack | `2efef4c488f57967f1d70ebf06c9cca6d377d9e2` | scientific foundation |
| [PR #20](https://github.com/denishdholaria/bijmantra-library/pull/20) | 010 | Pearl millet candidate pack | `0dd3eaca6665beb2076efcb4c0e5fdbd2148a181` | scientific foundation |
| [PR #23](https://github.com/denishdholaria/bijmantra-library/pull/23) | 011 + 013 | Finger millet candidate pack | `9249f82014ebbc1ed0d5c7596d2211ad682df526` | scientific foundation |

## Concurrent unrelated streams (read-only)
- GSS-001–GSS-009 active; GSS-001 [PR #10](https://github.com/denishdholaria/bijmantra-library/pull/10) targets `main` at `7d1af7a7b6b5ded248eeb0cab25a595d86f86269`; GSS-009 [PR #27](https://github.com/denishdholaria/bijmantra-library/pull/27) targets GSS-008. The directory is `scientific-library/seed-standards/`.
- BTO-001 [PR #18](https://github.com/denishdholaria/bijmantra-library/pull/18) from foundation at `ea30fe621ab5d015252aee12e9bdbaecd3202acc`; BTO-002 [PR #19](https://github.com/denishdholaria/bijmantra-library/pull/19), BTO-003 [PR #22](https://github.com/denishdholaria/bijmantra-library/pull/22), BTO-005 [PR #28](https://github.com/denishdholaria/bijmantra-library/pull/28) form an active nested branch chain. Do NOT infer BTO-004 exists or is reserved from this branch inventory.
- Current branch and PR inventories and the full `AGENTS.md` were read before mutation. This report is a dated snapshot, not a substitute for refresh at merge time.
**Evidence limit (10 December 2026):** GitHub branch, pull request, file lists, selected original repository documents and representative records were inspected. The full combined candidate tree was NOT checked out; a local Git merge, complete record-by-record cross-pack check, Python validation of the combined tree and independent scientific or rights review were NOT executed. All integration recommendations are conditional; no approval is implied.
