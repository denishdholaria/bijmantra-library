# PACK-EXPAND-025 validation report

**Mission:** PACK-EXPAND-025 — apple leaf, flower and fruit quantitative
descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `868dcb81a470f221a54e10ec87ed7cbbecb768af`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 025 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_025.py` | **OK** — 8 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 225 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-025.json` | 0 defects; 3,534 records, 158 sources, 3,534 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/apple.pdf` | **MATCH** — `905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 025 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_025.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 112 to 160
   records and from 28 to 40 trait slugs; the 48 new records occupy ID/file
   suffixes 113–160 with no gaps; the twelve new slugs are exactly the selected
   characteristic set; each slug has one trait, method, scale and variable
   record; source list stays at one source (`sources/01-source.json`); all
   IDs and local codes are unique.
2. **Pre-existing records and source byte-unchanged** — all 112 pre-025 record
   files still match the SHA-256 captured before generation, those earlier
   hashes remain in the lock file, and source 01 matches its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `TG/14/10 (2023-10-24)`, `licence_status: unverified`,
   `redistribution_allowed: false`, the UPOV publisher/title/URL and its
   original locator with the PDF SHA-256; the baseline records the exact PDF
   SHA-256, release and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256 and expected characteristic/type/method/key/stage/page locator,
   sets `source_release: "TG/14/10 (2023-10-24)"` and accessed date
   `2026-12-22`, contains no review/approval wording anywhere in its JSON,
   uses *Malus domestica* scope, and resolves variable chains to
   trait/method/scale records with the same local-code base and namespace,
   with `experimental_verification: none`, `comparability: insufficient
   evidence` and `documentation_level: D2`.
5. **Scale semantics** — all twelve scales are `ordinal`, with consecutive
   integer `allowed_values` `1..N`, no `unit`, no invented minimum/maximum,
   and state descriptions matching the printed UPOV states; the 9-state
   scales for leaf length, leaf length/width ratio, young-fruit over-colour
   area and over-colour intensity, the 5-state scales for leaf/petiole ratio,
   petiole anthocyanin extent and filament anthocyanin coloration, the
   3-state scales for leaf glossiness, stigma position, ribbing, calyx
   crowning and stripe conspicuousness are exact.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; tests
   check characteristic-specific caveats including key (c) leaf sampling,
   Ad. 7/9/15 references and no printed unit, absent individual explanations
   (Ad. 11, 16, 21, 27, 28, 31, 34), key (d) second/subsequent flowers at
   anther dehiscence, Ad. 20 just after petal drop and the explicit
   non-reconciliation note, no key and young-fruit timing for char. 21, key
   (f) second colour flush and no absent intensity state for char. 31, key
   (e) only for stripe conspicuousness, and no invented stripe counts or
   dimensions.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,534-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report total, `coverage_domains`, the
   new unresolved items (chars. 7, 9, 11, 15, 16, 19, 20, 21, 27, 28, 31, 34;
   key (c), key (d) and Ad. 20 timing; no key for char. 21; no absent state
   for char. 31; absent individual explanations; CO_370 none-found/incompatible
   rationale; legacy and prior-mission metadata disclosure) and validation
   note match; every lock hash matches the current file and earlier lock
   values are unchanged; README records the 025 mission and 160-record total
   while retaining earlier 024-era milestone strings; crosswalk records all
   twelve lookups and the verified CO_370 incompatibilities; every new trait
   domain appears in the report.

## Earlier regression tests

No earlier test needed an edit for PACK-EXPAND-025. The append-only tolerances
introduced with PACK-EXPAND-024 already scope `test_pack_expand_004.py` to
apple suffixes ≤ 64 and list `"apple"` in `post_014_growth` and
`post_015_growth` for `test_pack_expand_014.py` and
`test_pack_expand_015.py`. Those tests, `test_pack_expand_024.py`, and the
rest of the 217 earlier phenotyping tests all pass unchanged, giving 225 tests
in total with the eight new 025 tests.

- No expected SHA-256 or lock value was changed.
- No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The UPOV
  TG/14/10 manual was read from the verified local copy; only paraphrases with
  characteristic/explanation and printed-page locators are recorded. The Ad. 7
  diagram on printed p.28 was visually checked for the measurement markings
  and absence of a numeric unit.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted; CO_370 was inspected locally and no compatible
  candidate was found for the twelve characteristics.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the grouped UPOV states or sampling protocols
are suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
