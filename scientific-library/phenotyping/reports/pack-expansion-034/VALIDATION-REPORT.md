# PACK-EXPAND-034 validation report

**Mission:** PACK-EXPAND-034 — quinoa remaining characterization descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `b8efa914e51bf20440075e7e78e611599eac7f1a`.
**Research date:** 2026-12-23.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 034 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_034.py` | **OK** — 9 tests |
| Targeted earlier tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_031.py scientific-library/phenotyping/validation/test_pack_expand_032.py scientific-library/phenotyping/validation/test_pack_expand_033.py` | **OK** — 67 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 302 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-034.json` | **0 defects**; 3,874 records, 158 sources, 3,874 unique ID/version pairs, 45 packs; 3,874/3,874 locks verified |
| Source hash verification | `sha256sum /tmp/opencode/manuals/quinoa.pdf` | **MATCH** — `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |
| CO_367 workbook hash | `sha256sum scientific-library/resources/CO_367.xlsx` | **MATCH** — `a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c` |
| Source 01 hash | `sha256sum scientific-library/phenotyping/crops/quinoa/0.1.0/sources/01-source.json` | **UNCHANGED** — `40fd2cff7a95166bbac400d7731cee707312ead0a652ade0722241ea577f023f` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

No earlier test file, record file, expected SHA-256, embedded lock hash,
baseline value or validation coverage was modified or deleted for this
mission. The quinoa README retains the 224-record / 56-trait phrasing from
the PACK-EXPAND-033 snapshot (as well as the 184-record / 46-trait and
144-record / 36-trait earlier snapshots) while stating the current 232-record
/ 58-trait totals, so earlier snapshot assertions continue to pass unchanged.

## What the 034 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_034.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 224 to 232
   records and from 56 to 58 trait slugs (scoped to suffix ≤ 232 for
   append-only tolerance); the 8 new records occupy ID/file suffixes 225–232
   with no gaps; the two new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/01-source.json`); all IDs and local codes are
   unique.
2. **Pre-existing records and source byte-unchanged** — all 224 pre-034
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries its
   legacy release string, `licence_status: unverified`,
   `redistribution_allowed: false`, the recorded title/URL and the PDF
   SHA-256 locator; the baseline records the exact PDF SHA-256, 2013
   citation, hash match and legacy metadata disclosure (including records
   225–232 using `-2013-` and `source_release: "2013"`).
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected descriptor/name/page locator, minimum-descriptor
   marker where applicable, `source_release: "2013"` and accessed date
   `2026-12-23`, contains no review/approval wording anywhere in its JSON,
   uses *Chenopodium quinoa* scope with the trait-specific domain and
   anatomy, and resolves variable chains to trait/method/scale records with
   the same local-code base and namespace, with
   `experimental_verification: none`, `comparability: insufficient evidence`
   and `documentation_level: D2`.
5. **Scale semantics** — both scales are nominal with no unit or numeric
   bounds: 7.2 `allowed_values` `[1,2]` (1 herbaceous, 2 shrubby) and 7.9.12
   `allowed_values` `[1,2,3,4,5,6,7,8,99]` (transparent, white, cream, light
   coffee, coffee, dark coffee, reddish coffee, black, 99 other elaborated
   in descriptor 7.10 Remarks; minimum descriptor). No printed numeric
   threshold is invented; descriptions match the printed state labels and
   caveats.
6. **Scope stages and anatomy** — neither descriptor carries a `stage` key
   because the source prints no observation stage. Anatomies are whole plant
   (type of growth) for 7.2 and grain episperm for 7.9.12.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions; tests check 7.2's printed states, absence of
   stage/sample/basis/woodiness threshold, non-silent application of the
   quantitative-descriptor preamble, nominal non-averaging, distinctness from
   growth habit (7.3), and exclusion of 7.1 sowing density as a
   trial-management descriptor; and 7.9.12's asterisked minimum status,
   states 1–8 + 99/7.10 Remarks, no stage/sample/lighting/magnification/
   preparation/colour chart, no imported physiological maturity, nominal
   coffee-series handling, distinct grain layers/aspects and per-study
   preparation declaration.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,874-record
   and 158-source post-034 snapshot (append-only).
9. **Pack report, locks and docs** — report total, `coverage_domains`, new
   unresolved items and validation note match; every lock hash matches the
   current file and earlier lock values are unchanged; README records the
   034 mission, earlier pack history and 232-record / 58-trait total;
   crosswalk records all CO_367 candidate lookups, non-candidates and
   candidate-only/no-mapping language.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2013
  quinoa manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Trial-management descriptors 7.1 and 8.1, ambiguous-formula 8.12 and
  analyte-list 8.14/8.14.1 were not encoded.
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
