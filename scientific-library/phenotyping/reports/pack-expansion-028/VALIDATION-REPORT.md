# PACK-EXPAND-028 validation report

**Mission:** PACK-EXPAND-028 — remaining strawberry flower and fruit descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `b2e2aeb467035f951204e32076641c730a159b1d`.
**Research date:** 2026-12-22 (committed 2026-12-23 UTC).

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 028 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_028.py` | **OK** — 8 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 249 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-028.json` | 0 defects; 3,690 records, 158 sources, 3,690 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/strawberry.pdf` | **MATCH** — `f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

No earlier regression test or expected hash/lock value needed changing for
028; the earlier append-only strawberry tolerances added in 027 already cover
growth past 112 records. The test file itself was corrected during the
mission to match printed wording ("Char. 31 excludes the neck"), expand
abbreviated CO_372 identifiers to full IDs in prose, and tidy docstring
text. No pre-existing SHA-256 or lock value was changed.

## What the 028 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_028.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 112 to 176
   records and from 28 to 44 trait slugs (scoped to suffix ≤ 176 for
   append-only tolerance); the 64 new records occupy ID/file suffixes 113–176
   with no gaps; the sixteen new slugs are exactly the selected characteristic
   set; each slug has one trait, method, scale and variable record; source
   list stays at one source (`sources/01-source.json`); all IDs and local
   codes are unique; the final 44-slug set is the 28 pre-existing slugs plus
   the sixteen new slugs.
2. **Pre-existing records and source byte-unchanged** — all 112 pre-028 record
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
   morphology plus reproductive to chars. 21–25 and 44, morphology plus
   quality to chars. 29–39, and quality alone to char. 41, and resolves
   variable chains to trait/method/scale records with the same local-code base
   and namespace, with `experimental_verification: none`,
   `comparability: insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics** — nine QN scales are `ordinal`, five PQ scales are
   `nominal` and two QL scales (chars. 22, 44) are `nominal` with
   `allowed_values: [1, 9]` exactly as printed (1 absent, 9 present); scales
   carry consecutive printed integers, no `unit`, no invented
   minimum/maximum, and state descriptions matching the printed UPOV states;
   the 3/2/4/3/6/3/5/4/9/4/3/3/3/5/4/2-state scales are exact for chars. 21,
   22, 23, 24, 25, 29, 30, 31, 33, 34, 36, 37, 38, 39, 41 and 44.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; tests
   check key (b) for chars. 21–25 (full flower, excluding the terminal
   flower, first flush for remontant varieties), key (d) for chars. 29–39 and
   41 (picking ripeness, excluding terminal fruits of infructescences), no
   printed key for char. 44 with timing not assumed, asterisk status for
   chars. 21/22/25/34/37/38/39/44, Ad. 21/23/29/30/31/33/34/36/37/38/39/41
   diagrams and observation directions, absent Ad. 22/24/25/44, char. 31's
   exclusion of the neck, char. 33's 1/3/5/7/9 diagrams only, char. 36's
   defined-area counting example [e.g. a 1 cm square], char. 39's sepals held
   flat, char. 41's "See Ad. 40" cross-reference and Ad. 40's excluding-the-core
   note, and no invented ratios, cut-offs, angles, depths, area counts,
   pigment codes or thresholds.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,690-record
   and 158-source snapshot (append-only).
8. **Pack report, locks and docs** — report total, `coverage_domains`, the new
   unresolved items (chars. 21, 22, 23, 24, 25, 29, 30, 31, 33, 34, 36, 37, 38,
   39, 41, 44; keys (b)/(d) and no-key char. 44; asterisk status;
   Ad. 21/23/29/30/31/33/34/36/37/38/39/41; absent Ad. 22/24/25/44; QL/ PQ/
   QN encoding; CO_372 none-found/incompatible rationale; legacy and
   prior-mission metadata disclosure) and validation note match; every lock
   hash matches the current file and earlier lock values are unchanged;
   README records the 028 mission and 176-record / 44-trait total while
   retaining earlier Wave 3 / PACK-EXPAND-004 / PACK-EXPAND-027 milestone
   strings; crosswalk records all sixteen lookups and verified CO_372
   incompatibilities; every new trait domain appears in the report.

## What was not done

- No source PDF, table, figure or long quotation is committed. The UPOV
  TG/22/11 manual was read from the verified local copy; only paraphrases with
  characteristic/explanation and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted; CO_372 was inspected locally in full and no
  compatible candidate was found for the sixteen characteristics.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the grouped UPOV states or sampling protocols
are suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
