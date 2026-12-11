# Mission 046 — Validation report

Branch `research/maize-reproductive-phenology-046`, base `main` @ `e10f45d…`. Run 2026-12-11.

## Commands and actual results

| Command | Result |
|---|---|
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** (exit 0): 20 locked fixtures, 2 synthetic examples, **18 packs**, 9 legacy mutations |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **42 tests OK** (30 pre-existing + 12 new Mission 046 tests) |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **28 tests OK** |
| `python3 scientific-library/phenotyping/reports/maize-phenology-046/build_046.py` | Regenerates 4 report JSONs deterministically; ASI fixture `all_pass=true` (12 scenarios) |
| Mission 042 engine (live) | anthesis≠silking `different_endpoint` (v1 & v2); ASI/cross-crop pairs `unknown`; `reviewed_equivalent=0` |

Corpus after Mission 046: **635 indexed records / 18 packs** (619 + 16 additive v2; PR #56 wheat v2 not on this base).

## Mission 046 test coverage (`test_maize_phenology_046.py`, 12 tests = §13 items 1–15)

1. All 56 v1 maize records byte-identical to base; original lock entries unchanged (16 appended).
2. Register references resolve to real records/sources. 3. (namespace, code, version) unique; predecessor links.
4. Concept preserved (kind/label/taxon); silking “uppermost ear” removal asserted.
5. v2 variable/protocol refs resolve to v2. 6. Derivation v2 pins: output ASI-variable v2,
   `ad`=anthesis-variable v2, `sd`=silking-variable v2, formula `sd - ad`, policies `not-computable`.
7. ASI sign: +3 / −3 / 0 cases. 8. Missing/censored → not computable, never 0.
9. Mismatched plot/origin/threshold rejected; normalized-origin path accepted; interval-censored → bounds `[2,4]` for synthetic (54–56, 58); first-threshold-day rule; swapped-subtraction mutation rejected.
10. Anthesis vs silking (and vs ASI/wheat) never `reviewed_equivalent` via live engine.
11. Rights unchanged: all 7 maize-pack sources byte-identical to base, `unverified`/false.
12. Reproducibility: builder JSON == committed files; `make_v2`/`make_derivation_v2` == committed records.

## ASI synthetic fixture results (`ASI-DERIVATION-VALIDATION.json`)

12/12 scenarios pass: +3, −3, 0, missing-anthesis, missing-silking, different-plots (reject),
different-origins (reject), origins-normalized (ok), different-thresholds (reject),
interval-censored (bounds), censored-event (not computable), repeated-observations first-≥50% day.
**Synthetic test fixture only — not field data, not a production service, not experimental validation.**

## Known limitations

- Day-zero/day-one, visit clock, barren/missing-ear eligibility and censoring models are **not** in the
  manuals; they remain declared-per-study / reviewer items (packet Q1–Q4). No values or offsets changed.
- Tool-037 baselines (anthesis/silking 0.7692, ASI 0.6154) are regex-over-text estimates; completeness
  JSON records tool artefacts and supersedes gaps with source-checked assessment.
- Passing tests prove record/derivation logic and immutability — not field reproducibility or approval.
