# PACK-EXPAND-005 validation report

All commands run on `main` after the six crop commits (final pack state at
red-clover commit `cbf921c`, plus the consolidation test file). Actual
output recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every crop commit (brachiaria, sainfoin, castor, sunflower,
sugar-beet, red-clover) — PASS each time, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 103 tests — OK
(includes 6 new tests in test_pack_expand_005.py; Wave-4 baseline was 97)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 14,
sainfoin-co369 3.

## New test file: validation/test_pack_expand_005.py (6 tests)

- `test_counts_and_id_continuity` — all six packs 16 traits; files
  64 each except sainfoin 66 (64 ID suffixes 1..64 plus its 2 pre-existing
  method-v2 duplicates); new traits identified by PACK-EXPAND-005 marker.
- `test_v1_identity_vs_wave4_and_no_duplicates` — live v1 (version-1) sets
  equal Wave-4 rows; (id,version) uniqueness incl. sainfoin method-v2
  records at IDs 2/6 asserted intact.
- `test_preexisting_content_unchanged` — all 98 pre-existing files
  (16×5 packs + sainfoin 18) hash to start-commit `77745f8` lock values.
- `test_new_records_sound` — candidate, no review/approval, licence
  unverified/false, locator token + full source SHA per pack (TD packs use
  full SHAs from SOURCE-FETCH-002 where pack locators were truncated),
  refs resolve, scale sanity.
- `test_upov_cpvo_grouped_not_numeric` — new sunflower/sugar-beet/
  red-clover scales all ordinal/nominal, no cm/mm/days units.
- `test_sunflower_height_variety_types_separate` — inbred (char. 27) and
  hybrid/OP (char. 28) height traits coexist as distinct slugs.

## Source SHA re-verification (2026-12-14, this wave)

| Source | Bytes | SHA-256 recomputed | Reference | Result |
|---|---|---|---|---|
| brachiaria CO_345 TD v1.0 csv | 38896 | 125985077f7cfb77ce6c661e673d34008d924d9c1230be17aa76dec596566f61 | SOURCE-FETCH-002 (pack locator truncated prefix matches) | MATCH |
| sainfoin CO_369 TD v1.2 csv | 144266 | bc054085b54c2225a76aa5c2c664cb73e0eb2436113f6a4e156271bad0f0114a | pack locator + fetch | MATCH |
| castor CO_347 TD v1.0 csv | 33729 | a0f9d4eb27fb04cd3e7c6ec05524fe469db78e73114302a72df5e03982e96885 | SOURCE-FETCH-002 (pack locator truncated prefix matches) | MATCH |
| sunflower UPOV TG/81/7 | 1223256 | f6983cf2f2818e092d7f2951704fc01f04696cdb9a8b3c2a30ac371754f4571f | pack locator + fetch | MATCH |
| sugar-beet CPVO-TP/Sugarbeet/1 | 268015 | ab4bbbd520972cac62c58b2a54ed5191a1946f5bfda5aa1efd3f77113efa6043 | pack locator + fetch | MATCH |
| red-clover UPOV TG/5/8 | 749546 | 11ec8413530d39c1e664045e023b9cade8b0a23c91fefa6cb49b26459053aabb | pack locator + fetch | MATCH |

States/stages/sampling re-read from re-fetched sources before encoding
(TD variables/methods/scales/codes; sunflower TG Table + key (a); CPVO
Table + Ad. 1/2/3/9–17; red-clover TG Table + keys (a)/(b) + Ad. 1–8).

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
