# Mission 018 — Post-Merge Scientific Library Integrity Audit

- **Status:** `CANDIDATE_READY` (candidate research/audit only — **no scientific approval claimed**)
- **Branch:** `research/phenotyping-postmerge-integrity-018` · **Base:** `origin/main@8259a47ceeddcd8b79dc4f41644a4c960d8be255`
- **Tree:** `8ea01a34de7182f3026da3516f454f5d5ce928a8` (1253 files) · Preflight: 0 open PRs, no 018–033 collision. Planning commit `9a0274c` differs only by the plan merge PR #35.
- Machine evidence: `INVENTORY.json` (from `check_postmerge.py`), `COMMAND-LOG.md`.

## Component verdicts

| Component | Verdict | Evidence |
|---|---|---|
| Phenotyping validator (actual merged tree) | **PASS** | validate.py exit 0: 10 packs + 20 locked fixtures + 9 mutations |
| Phenotyping unit tests | **PASS** | 30 tests OK |
| Post-merge checker (new, read-only) | **PASS** | 0 defects: 487 records / 112 sources, 487 unique `(id,version)`, 10 unique pack IDs, all records+packs `candidate`, all `source_ids` resolve in-pack, manifest closure exact (no orphans/missing), no symlinks/unsafe paths, locks verify 487/487 |
| BTO-002 contract validator | **PASS** | exit 0, 18 adversarial cases rejected |
| BTO test suites (003/005/006) | **PASS** | 64 tests OK |
| BTO benchmark reruns (005/006 scripts) | **NOT_EXECUTED** | synthetic; not needed for integrity, not claimed |
| GSS structural integrity | **PASS (structural only)** | 239 files, 44/44 JSON parse, no Python validator exists under `seed-standards/` — no regulatory-compliance claim made or implied |
| Finger-millet history | **PASS** | v1=61 + v2=10 records preserved; lock hashes identical to M011 branch for original 57 (0 changed) and to M013 branch 71/71 |
| Programme separation | **PASS (textual)** | No phenotyping crop JSON references seed-certification standards; BTO docs label examples synthetic. No cross-programme content edited. |

Per-pack counts (records/sources/locks): chickpea 16/13/16, cotton 50/12/50, finger-millet 71/15/71, groundnut 35/15/35, maize 56/7/56, pearl-millet 53/16/53, pigeonpea 36/9/36, rice 92/5/92, sorghum 48/12/48, wheat 30/8/30.

## Defects found
None in library content. Gaps (not defects): GSS has no executable validator (structural check substituted); BTO benchmark scripts not rerun locally; self-consistent locks do not by themselves prove history — mitigated here by direct comparison against merged M011/M013 branch blobs.

## Tooling change
`.github/workflows/foundation-validation.yml`: added least-privilege `permissions: contents: read` and a step running `check_postmerge.py`. No validator/schema/record changes.

## Gates carried forward
Scientific/terminology/rights approvals remain absent (Missions 014/016 registers) → Mission 019. Passing structural validation is **not** scientific correctness or redistribution rights.
