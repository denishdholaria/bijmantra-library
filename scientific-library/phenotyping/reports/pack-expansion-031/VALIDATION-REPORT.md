# PACK-EXPAND-031 validation report

**Mission:** PACK-EXPAND-031 — quinoa characterization and abiotic-stress
descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `8c3ab13178da45786c47c80f99b54ff38800015e`.
**Research date:** 2026-12-23.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 031 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_031.py` | **OK** — 9 tests |
| Targeted earlier tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_030.py` | **OK** — 40 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 275 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-031.json` | **0 defects**; 3,786 records, 158 sources, 3,786 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/quinoa.pdf` | **MATCH** — `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| CO_367 workbook hash | `sha256sum scientific-library/resources/CO_367.xlsx` | **MATCH** — `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

`scientific-library/phenotyping/validation/test_pack_expand_021.py` asserted
the literal string `"104 records"` in the quinoa pack README. That assertion
was replaced with the growth-tolerant regex
`r"holds \d+ records across \d+ trait slugs"` so later append-only quinoa
expansions do not break the 021 snapshot test. No earlier record file,
expected SHA-256, embedded lock hash, baseline value or test coverage was
removed or changed, and no test was deleted.

## What the 031 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_031.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 104 to 144
   records and from 26 to 36 trait slugs (scoped to suffix ≤ 144 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 105–144
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/01-source.json`); all IDs and local codes are
   unique.
2. **Pre-existing records and source byte-unchanged** — all 104 pre-031
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries its
   legacy release string, `licence_status: unverified`,
   `redistribution_allowed: false`, the recorded title/publisher/URL and the
   PDF SHA-256 locator; the baseline records the exact PDF SHA-256, 2013
   citation, hash match and legacy metadata disclosure.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected characterization/evaluation descriptor/name/page
   locator, `source_release: "2013"` and accessed date `2026-12-23`, contains
   no review/approval wording anywhere in its JSON, uses *Chenopodium quinoa*
   scope with the trait-specific domain and stage, and resolves variable
   chains to trait/method/scale records with the same local-code base and
   namespace, with `experimental_verification: none`,
   `comparability: insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics** — nominal scales use printed `allowed_values`
   `[1,2]` for 7.5.1/7.7.1, `[0,1,2]` for 7.5.4, `[0,1]` for
   7.5.5/7.6.1/7.8.1 and `[1,2,3]` for 7.7.2; 7.5.2 is `continuous` in `mm`
   with definitional minimum 0 and no printed numeric maximum/thresholds; 9.2
   and 9.4 are `ordinal` `[1,3,5,7,9]` citing the section 9 susceptibility
   scale printed on p.38; descriptions match the printed state labels.
6. **Scope stages and anatomy** — 7.5.1/7.5.2 at physiological maturity on
   main stem bottom third; 7.5.4 at flowering on main stem/primary branch
   axils; 7.5.5 at flowering on main stem; 7.6.1 prints no stage and uses
   whole-plant branching scope; 7.7.1/7.7.2 at full flowering on mid third
   main-stem leaves; 7.8.1 at full flowering on flowers; 9.2/9.4 use whole
   plant scope without an invented extra stage.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions; tests check Fig. 4 reliance, 10-plant averaging and
   unstated measuring device/exact height/rounding, retained state 2
   Undetermined, no sample size for 7.5.5/7.6.1, section 7.7 preamble and
   at least 10-plant basis, categorical margin codes, male-sterility printed
   parentheticals and missing bagging/pollen protocols, warm-season and
   natural-condition restrictions, lower-score=lower-susceptibility direction,
   no heat/soil-moisture thresholds and no pooling with controlled or pot
   assays.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,786-record
   and 158-source post-031 snapshot (append-only).
9. **Pack report, locks and docs** — report total, `coverage_domains`, new
   unresolved items and validation note match; every lock hash matches the
   current file and earlier lock values are unchanged; README records the 031
   mission and 144-record / 36-trait total; crosswalk records all CO_367
   candidate lookups, non-candidates and "candidate only"/no-mapping language.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2013
  quinoa manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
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
