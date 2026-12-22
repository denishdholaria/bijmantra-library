# PACK-EXPAND-027 validation report

**Mission:** PACK-EXPAND-027 — strawberry stolon, leaf, petiole, stipule and
petal descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `5c1781a244ad2a60ce2f646ec1c7719500a869a4`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 027 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_027.py` | **OK** — 8 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 241 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-027.json` | 0 defects; 3,626 records, 158 sources, 3,626 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/strawberry.pdf` | **MATCH** — `f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

The 027 test file was corrected during the mission: the README growth check
matches the wording "16 source-specific trait tuples" and the crosswalk check
uses the printed characteristic names and characteristics rather than trait
slugs (the crosswalk records human-readable trait labels, not local-code
slugs). No pre-existing SHA-256 or lock value was changed.

## What the 027 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_027.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 112 records
   and from 16 to 28 trait slugs (scoped to suffix ≤ 112 for append-only
   tolerance); the 48 new records occupy ID/file suffixes 65–112 with no gaps;
   the twelve new slugs are exactly the selected characteristic set; each slug
   has one trait, method, scale and variable record; source list stays at one
   source (`sources/01-source.json`); all IDs and local codes are unique; the
   final 28-slug set is the 16 pre-existing slugs plus the 12 new slugs.
2. **Pre-existing records and source byte-unchanged** — all 64 pre-027 record
   files still match the SHA-256 captured before generation, those earlier
   hashes remain in the lock file, and source 01 matches its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `TG/22/11 (2023-08-31)`, `licence_status: unverified`,
   `redistribution_allowed: false`, the UPOV publisher/title/URL and its
   original locator with the PDF SHA-256; the baseline records the exact PDF
   SHA-256, release and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256 and expected characteristic/type/assessment/plus/key/page
   locator, sets `source_release: "TG/22/11 (2023-08-31)"` and accessed date
   `2026-12-22`, contains no review/approval wording anywhere in its JSON,
   uses *Fragaria × ananassa* scope with the trait-specific stage, assigns
   morphology to eleven traits and morphology plus reproductive to char. 20,
   and resolves variable chains to trait/method/scale records with the same
   local-code base and namespace, with `experimental_verification: none`,
   `comparability: insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics** — eleven QN scales are `ordinal` and one PQ scale
   (char. 12) is `nominal`, with consecutive integer `allowed_values` `1..N`,
   no `unit`, no invented minimum/maximum, and state descriptions matching the
   printed UPOV states; the 9/5/5/3/4/3/3/5/3/4/5/3-state scales are exact
   (chars. 5, 6, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20).
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; tests
   check key (a)/(b)/(c) stages, the missing remontant timing for key (c),
   Ad. 6 middle third of stolons, Ad. 9 diagrams, Ad. 10 upper leaf side,
   Ad. 12/13 diagrams, Ad. 14 arrows-only diagram with no numeric cut-offs or
   unit, Ad. 15 profiles, Ad. 17 hair attitudes, Ad. 20 petal arrangements,
   absent Ad. 5/11/18, asterisk status for chars. 9/10/11/17/20, key (b)
   terminal-flower exclusion and first flush for remontant varieties, and no
   invented numeric stolon counts, pigment values, gloss values, ratio
   cut-offs, angles, incision units or overlap measurements.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,626-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report total, `coverage_domains`, the
   new unresolved items (chars. 5, 6, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20;
   keys (a)/(b)/(c); asterisk status; Ad. 6/9/10/12/13/14/15/17/20; absent
   Ad. 5/11/18; CO_372 none-found/incompatible rationale; legacy and
   prior-mission metadata disclosure) and validation note match; every lock
   hash matches the current file and earlier lock values are unchanged;
   README records the 027 mission and 112-record / 28-trait total while
   retaining earlier Wave 3 / PACK-EXPAND-004 milestone strings; crosswalk
   records all twelve lookups and the verified CO_372 incompatibilities; every
   new trait domain appears in the report.

## Earlier regression tests

Two kinds of append-only tolerance were needed for earlier snapshot tests:

- `test_pack_expand_004.py`: the era-004 cutoff map now scopes strawberry to
  suffix ≤ 64 (alongside apple/grape), so the 004 assertions still check the
  original 64 strawberry records while the 027 additions are covered by
  `test_pack_expand_027.py`.
- `test_pack_expand_014.py` and `test_pack_expand_015.py`: `"strawberry"` was
  added to the post-014/post-015 growth sets so those snapshot audits check
  "at least" the snapshot for strawberry while all other packs still match
  exactly.

Those tolerances only allow growth; no assertion was weakened for a
pre-027 record, no expected SHA-256 or lock value was changed, and no test was
deleted. All earlier phenotyping tests pass unchanged otherwise, giving 241
tests in total with the eight new 027 tests (233 prior + 8 new).

## What was not done

- No source PDF, table, figure or long quotation is committed. The UPOV
  TG/22/11 manual was read from the verified local copy; only paraphrases with
  characteristic/explanation and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted; CO_372 was inspected locally and no compatible
  candidate was found for the twelve characteristics.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the grouped UPOV states or sampling protocols
are suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
