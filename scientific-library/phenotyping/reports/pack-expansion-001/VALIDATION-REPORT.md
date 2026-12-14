# PACK-EXPAND-001 validation report

All suites actually run on the final tree (2026-12-14, in isolated worktree on `main`):

| Suite | Result |
|---|---|
| `validation/validate.py` | PASS — 20 locked fixtures, 2 examples, 45 packs, 9 legacy mutations |
| `validation/` discover (incl. new `test_pack_expand_001.py`, 3 tests) | 79 OK |
| `knowledge-operations/tests/` | 28 OK |
| `external-sources/co-ingestion/` | 26 OK |
| registry / sainfoin / cotton-co358 / wheat / maize / planteome-releases | 5 / 3 / 14 / 5 / 5 / 14 OK |

Source re-verification at mission start: all 7 pulse source files re-fetched 2026-12-14;
SHA-256 MATCH with pack locators and SOURCE-FETCH-002.json (cowpea key e177067b…, cowpea DUS
dbf4b96f…, lentil 92ade693…, mungbean d34c1d9a…, faba bd7ee837…, bambara 711190de…, common bean b0c9461a…).

New tests assert: per-pack record/trait counts (cowpea 56/14, lentil 64/16, mungbean 64/16,
faba-bean 60/15, bambara-groundnut 64/16, common-bean 48/12); ID sequence continuity 1..N;
v1 identity set equals Wave-4 matrix per pack with no local_code duplication; locks match file
hashes; new records candidate-only, single-source, licence unverified, locators carry SHAs,
variable refs resolve, categorical scales have allowed values, numeric scales have units.

GitHub Actions: see final handoff (recorded after the consolidation push).
