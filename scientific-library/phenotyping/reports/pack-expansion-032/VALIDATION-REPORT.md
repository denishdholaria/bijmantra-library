# PACK-EXPAND-032 validation report

**Mission:** PACK-EXPAND-032 — quinoa remaining leaf and panicle descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `f682ed22df1e380d79f361d607adda7225c1efe5`.
**Research date:** 2026-12-23.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 032 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_032.py` | **OK** — 9 tests |
| Targeted earlier tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_031.py` | **OK** — 49 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 284 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-032.json` | **0 defects**; 3,826 records, 158 sources, 3,826 unique ID/version pairs, 45 packs; 3,826/3,826 locks verified |
| Source hash verification | `sha256sum /tmp/opencode/manuals/quinoa.pdf` | **MATCH** — `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| CO_367 workbook hash | `sha256sum scientific-library/resources/CO_367.xlsx` | **MATCH** — `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c` |
| Source 01 hash | `sha256sum scientific-library/phenotyping/crops/quinoa/0.1.0/sources/01-source.json` | **UNCHANGED** — `40fd2cff7a95166bbac400d7731cee707312ead0a652ade0722241ea577f023f` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

No earlier test file, record file, expected SHA-256, embedded lock hash,
baseline value or validation coverage was modified or deleted for this
mission. The quinoa README was authored so the historical PACK-EXPAND-031
phrase (`144 records` / `36 trait slugs`) remains present and the 031 snapshot
assertions continue to pass unchanged.

## What the 032 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_032.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 144 to 184
   records and from 36 to 46 trait slugs (scoped to suffix ≤ 184 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 145–184
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/01-source.json`); all IDs and local codes are
   unique.
2. **Pre-existing records and source byte-unchanged** — all 144 pre-032
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries its
   legacy release string, `licence_status: unverified`,
   `redistribution_allowed: false`, the recorded title/publisher/URL and the
   PDF SHA-256 locator; the baseline records the exact PDF SHA-256, 2013
   citation, hash match and legacy metadata disclosure (including records
   145–184 using `-2013-` and `source_release: "2013"`).
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected descriptor/name/page locator, minimum-descriptor
   marker where applicable, `source_release: "2013"` and accessed date
   `2026-12-23`, contains no review/approval wording anywhere in its JSON,
   uses *Chenopodium quinoa* scope with the trait-specific domain and stage,
   and resolves variable chains to trait/method/scale records with the same
   local-code base and namespace, with `experimental_verification: none`,
   `comparability: insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics** — nominal scales use printed `allowed_values`
   `[1,2,3]` for 7.7.7/7.7.8, `[0,1,2,3,4]` for 7.7.9, `[1,2,3,4]` for
   7.8.2 and `[1..14,99]` for 7.8.3; 7.7.3 is continuous in `teeth per leaf`
   with definitional minimum 0; 7.7.4/7.7.5/7.7.6/7.8.6 are continuous in `cm`
   with definitional minimum 0; no printed numeric maximum or thresholds are
   invented; descriptions match the printed state labels and caveats.
6. **Scope stages and anatomy** — 7.7.3–7.7.8 at full flowering on leaf
   blade/petiole/lamina mid-third-main-stem scopes (7.7.3 scope records the
   basal-versus-mid-third conflict); 7.7.9 at full flowering on leaf granules;
   7.8.2 at flowering on panicle; 7.8.3 at physiological maturity on panicle;
   7.8.6 at physiological maturity on main panicle maximum width.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions; tests check the 7.7.3 basal-versus-mid-third window
   and fractional-mean/continuous semantics; Fig. 5 reliance and unstated
   device/endpoints/plane/rounding for 7.7.4–7.7.6; missing separate stage,
   colour chart, section and ordered-severity cautions for 7.7.7/7.7.8;
   7.7.9 absent-versus-colour states and missing granule definition;
   7.8.2 purple-and-red mixture restriction; 7.8.3 compound states and
   99-other/7.10 Remarks; and 7.8.6 maximum main-panicle width with at least
   10 plants and unstated device/plane/rounding.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,826-record
   and 158-source post-032 snapshot (append-only).
9. **Pack report, locks and docs** — report total, `coverage_domains`, new
   unresolved items and validation note match; every lock hash matches the
   current file and earlier lock values are unchanged; README records the 032
   mission and 184-record / 46-trait total; crosswalk records all CO_367
   candidate lookups, non-candidates and "candidate only"/no-mapping language.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2013
  quinoa manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded. Printed Fig. 5 is not
  reproduced.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- The 7.7.3 basal-leaf versus section 7.7 mid-third-leaf position conflict was
  preserved, not resolved by assumption.
- No CO mapping was accepted; the tracked local CO_367 workbook was inspected
  for candidate cross-references only, and all candidates require human
  review.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the grouped states or sampling protocols are
suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
