# Mission 045 — Validation report

Branch `research/wheat-phenology-scientific-corrections-045`, base `main` @
`e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81`. All commands run 2026-12-11 on this branch.

## Commands and actual results

| Command | Result |
|---|---|
| `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** (exit 0): “20 locked scientific fixtures, 2 synthetic examples, 18 independent candidate packs, 9 legacy mutations” |
| `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **40 tests OK** (30 pre-existing + 10 new Mission 045 tests in `test_wheat_phenology_045.py`) |
| `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **28 tests OK** (PR #53 merged, so this regression suite was run per mission §9) |
| `python3 scientific-library/phenotyping/reports/wheat-phenology-045/build_045.py` | Regenerates the three report JSONs deterministically; second run produces no diff (reproducibility asserted in tests) |
| Mission 042 engine (`comparability.compare`, live) | heading≠anthesis (v1 & v2 variables) `different_endpoint`; wheat GS61 vs maize anthesis `unknown`; `reviewed_equivalent_count = 0` |

Indexed corpus after Mission 045: **629 records / 18 packs** (was 619; +10 additive v2 records).
Pack validation would fail if manifest/report/lock counts diverged — it passes.

## Mission 045 test coverage (test_wheat_phenology_045.py, 10 tests)

1. All 30 original pack records byte-identical to base commit (git-verified).
2. Original 30 lock entries unchanged; 10 new entries appended only.
3. Every register row references a real pack record; every `source_ids` resolves in-pack.
4. (namespace, local_code, version) unique; each v2 has `predecessor` v1 with same stable id.
5. Negative case: a mutated “GS59-as-GS55” trait is rejected by the semantics guard;
   v2 kind/label/taxon unchanged vs v1 (no silent concept redefinition).
6. v2 trait/variable records separate individual stage from 50% plot rule (details semantics asserted).
7. Heading vs anthesis never `reviewed_equivalent` at v1 or v2 (live Mission 042 engine);
   no GS59/GS65-labelled records exist.
8. Unresolved items stay non-verified (new-concept proposals are `requires_expert_review`,
   no proposed version; completeness unknowns remain visible: heading/anthesis each
   14 present / 1 unresolved / 1 ambiguous of 16).
9. Source rights not upgraded: all 8 pack sources byte-identical to base,
   `licence_status=unverified`, `redistribution_allowed=false`.
10. Reports reproducible: builder output equals committed JSON; `make_v2` output equals
    committed v2 files.

## Known limitations

- Tool-037 baseline ratios (0.6364 heading/anthesis, 0.70 maturity) contain regex artefacts
  (e.g. `time_origin` “missing” although the v1 scale states DAE); `MEASUREMENT-COMPLETENESS.json`
  records this and supersedes tool gaps with source-checked assessment. No score was raised by
  inventing values: eligibility/missed-visit fields remain `unresolved`.
- Zadoks (1974) original and Crop Ontology frozen heading/anthesis terms were **not** accessed
  (paywall / login wall) — classifications stay `verified_secondary`/`unresolved`.
- Validation is structural + semantic-guard checking only. It is **not** scientific approval,
  field replication, or rights clearance.
