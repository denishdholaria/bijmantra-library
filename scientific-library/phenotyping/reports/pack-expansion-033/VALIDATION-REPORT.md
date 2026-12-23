# PACK-EXPAND-033 validation report

**Mission:** PACK-EXPAND-033 — quinoa stem, branch, panicle and grain descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `2ede2488cc075756e8bd0b41d2f73d615e95a291`.
**Research date:** 2026-12-23.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 033 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_033.py` | **OK** — 9 tests |
| Targeted earlier tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_031.py scientific-library/phenotyping/validation/test_pack_expand_032.py` | **OK** — 58 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 293 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-033.json` | **0 defects**; 3,866 records, 158 sources, 3,866 unique ID/version pairs, 45 packs; 3,866/3,866 locks verified |
| Source hash verification | `sha256sum /tmp/opencode/manuals/quinoa.pdf` | **MATCH** — `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| CO_367 workbook hash | `sha256sum scientific-library/resources/CO_367.xlsx` | **MATCH** — `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c` |
| Source 01 hash | `sha256sum scientific-library/phenotyping/crops/quinoa/0.1.0/sources/01-source.json` | **UNCHANGED** — `40fd2cff7a95166bbac400d7731cee707312ead0a652ade0722241ea577f023f` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

No earlier test file, record file, expected SHA-256, embedded lock hash,
baseline value or validation coverage was modified or deleted for this
mission. The quinoa README retains the 184-record / 46-trait phrasing from the
PACK-EXPAND-032 snapshot (and the 144-record / 36-trait phrasing from
PACK-EXPAND-031) while stating the current 224-record / 56-trait totals, so
earlier snapshot assertions continue to pass unchanged.

## What the 033 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_033.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 184 to 224
   records and from 46 to 56 trait slugs (scoped to suffix ≤ 224 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 185–224
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/01-source.json`); all IDs and local codes are
   unique.
2. **Pre-existing records and source byte-unchanged** — all 184 pre-033
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries its
   legacy release string, `licence_status: unverified`,
   `redistribution_allowed: false`, the recorded title/publisher/URL and the
   PDF SHA-256 locator; the baseline records the exact PDF SHA-256, 2013
   citation, hash match and legacy metadata disclosure (including records
   185–224 using `-2013-` and `source_release: "2013"`).
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected descriptor/name/page locator, minimum-descriptor
   marker where applicable, `source_release: "2013"` and accessed date
   `2026-12-23`, contains no review/approval wording anywhere in its JSON,
   uses *Chenopodium quinoa* scope with the trait-specific domain, stage or
   no-stage, and resolves variable chains to trait/method/scale records with
   the same local-code base and namespace, with
   `experimental_verification: none`, `comparability: insufficient evidence`
   and `documentation_level: D2`.
5. **Scale semantics** — nominal scales use printed `allowed_values`
   `[1,2,3,4,99]` for 7.5.6, `[1,2]` for 7.6.3, `[1,2,3]` for 7.8.7,
   `[1,2]` for 7.9.2, `[1..15,99]` for 7.9.3, `[1,2]` for 7.9.9 and `[1,2]`
   for 7.9.11; 7.5.7 is continuous in `%` with definitional minimum 0 and
   maximum 100; 7.9.5 is continuous in `mm` with definitional minimum 0 and no
   maximum; 7.9.7 is continuous in `g/cm³` with definitional minimum 0 and
   no maximum; no printed numeric threshold is invented; descriptions match
   the printed state labels and caveats.
6. **Scope stages and anatomy** — 7.5.6 at full flowering on striae in the
   middle part of the mid third; 7.9.2 at physiological maturity on the
   perigonium; 7.5.7, 7.6.3, 7.8.7, 7.9.3, 7.9.5, 7.9.7, 7.9.9 and 7.9.11
   carry no `stage` key (source prints none) with their respective anatomy
   scopes.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions; tests check the 7.5.6 printed 7.9 Remarks versus
   7.10 discrepancy and unstated colour details; 7.5.7 lodged/total ratio and
   7.5.7.1 phenological-phase qualifier with no printed states; 7.6.3 no
   stage/branch definition; 7.8.7 no stage and three nominal states; 7.9.2
   state 2 covers the grain at physiological maturity; 7.9.3 coffee series,
   7.10 elaboration and no stage; 7.9.5 20-grain average excluding
   perigonium with no stage/device/orientation; 7.9.7 literal g/cm³ and
   known-volume wording with no stage and no silent unit conversion; 7.9.9
   literal "Sucrose" label not a sucrose-content measurement; 7.9.11
   vitreous/opaque with no stage/preparation.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,866-record
   and 158-source post-033 snapshot (append-only).
9. **Pack report, locks and docs** — report total, `coverage_domains`,
   new unresolved items and validation note match; every lock hash matches the
   current file and earlier lock values are unchanged; README records the 033
   mission, earlier pack history and 224-record / 56-trait total; crosswalk
   records all CO_367 candidate lookups, non-candidates and "candidate only"/
   no-mapping language.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2013
  quinoa manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Sub-descriptor 7.5.7.1 was not modeled as a separate trait: source prints no
  phase states or vocabulary; it remains a declared method qualifier.
- No CO mapping was accepted; the tracked local CO_367 workbook was inspected
  for candidate cross-references only, and all candidates require human
  review.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that grouped states or scoring protocols are suitable
for a particular trial, or that the source may be redistributed. Those remain
human questions.
