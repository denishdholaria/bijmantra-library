# PACK-EXPAND-030 validation report

**Mission:** PACK-EXPAND-030 — remaining grapevine evaluation and rootstock
descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `b209a03acfde362e9fe58e5d939562fcaeda6c29`.
**Research date:** 2026-12-23.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 030 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_030.py` | **OK** — 9 tests |
| Targeted earlier grape tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py` | **OK** — 23 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 266 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-030.json` | **0 defects**; 3,746 records, 158 sources, 3,746 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/grape.pdf` | **MATCH** — `9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a` |
| CO_356 workbook hash | `sha256sum scientific-library/resources/CO_356.xlsx` | **MATCH** — `28eae3dc6dec259730fb818c41e634a3a60ef3271869d512204953bef8d9406f` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

None. The existing tests required no edits for the new grape records:
`test_pack_expand_004.py` already scopes its suffix≤64 checks while continuing
generic candidate/no-review/no-approval/single-source/SHA/trait-reference
checks for later records; `test_pack_expand_014.py` and
`test_pack_expand_015.py` already include `"grape"` in their post-snapshot
growth sets; `test_pack_expand_020.py` pins its own suffix≤104 era and
`>=` programme totals. No earlier test, expected SHA-256, embedded lock hash
or record file was changed and no test was deleted.

## What the 030 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_030.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 104 to 136
   records and from 26 to 34 trait slugs (scoped to suffix ≤ 136 for
   append-only tolerance); the 32 new records occupy ID/file suffixes 105–136
   with no gaps; the eight new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/01-source.json`); all IDs and local codes are
   unique; the baseline before/after counts match the generated pack.
2. **Pre-existing records and source byte-unchanged** — all 104 pre-030
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain in the lock file, and source 01 matches its
   pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries
   `release: "1997"`, `licence_status: unverified`,
   `redistribution_allowed: false`, the IPGRI publisher/title/URL and its
   original locator with the PDF SHA-256; the baseline records the exact PDF
   SHA-256, release and hash match, plus the disclosure that the pre-existing
   7.1.1 method record (suffix 54) said 7.1.2 was not encoded.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected evaluation descriptor/name/page locator,
   `source_release: "1997"` and accessed date `2026-12-23`, contains no
   review/approval wording anywhere in its JSON, uses *Vitis spp.* scope with
   the trait-specific stage (`BBCH 5-9 (bud burst)` for 7.1.2, `61-68` for
   7.1.3, `89` for 7.1.16–7.1.18, `00` for 7.1.19) and no scope stage for
   7.1.20/7.1.21; resolves variable chains to trait/method/scale records with
   the same local-code base and namespace, with
   `experimental_verification: none`,
   `comparability: insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics** — all eight scales are `ordinal` with
   `allowed_values` exactly as printed: `[1,3,5,7,9]` for 7.1.2, 7.1.18,
   7.1.19, 7.1.20 and 7.1.21; `[1,2,3,4]` for 7.1.3; `[3,5,7]` for 7.1.16
   and 7.1.17. Scales carry no `unit`, no invented minimum/maximum, and state
   descriptions matching the printed labels (including approximate sugar
   labels, 7.1.18 acid units and 7.1.16 conversion note).
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; tests
   check 7.1.2 non-fruit restriction, starred status, parallel-to-7.1.1
   warning, UPOV [U-2] and no OIV code; 7.1.3 fractional boundaries, no
   averaging rule and printed reference 6.2.2; 7.1.16 only three states, no
   numeric thresholds and 1.3 hl/ha→kg/ha conversion factor; 7.1.17
   approximate ~15/~18/~21% labels and 7.2 Notes requirement; 7.1.18
   milliequivalents, healthy fully turgescent berries of all bunches of 10
   shoots, tartaric/sulphuric columns and only state 1 printing ≤; 7.1.19
   stage [00], example rootstocks and unstated subdescriptor headings
   7.1.19.1/7.1.19.2; 7.1.20 25-30°C upper-end woody cuttings and 7.2 Notes;
   7.1.21 normal propagation conditions, woody cuttings and 7.2 Notes; and
   no invented numeric thresholds or stages for 7.1.20/7.1.21.
7. **Stage scope and descriptor locators** — trait locators carry the exact
   descriptor code, OIV/UPOV bracket, printed reference, page and
   no-stage-bracket note where applicable; 7.1.20/7.1.21 have no `stage` key
   in scope while the others carry the printed bracket/full scope.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,746-record
   and 158-source post-030 snapshot (append-only).
9. **Pack report, locks and docs** — report total, `coverage_domains`, new
   unresolved items and validation note match; every lock hash matches the
   current file and earlier lock values are unchanged; README records the 030
   mission and 136-record / 34-trait total plus caveats; crosswalk records
   all CO_356 candidate lookups, exclusions and "candidate only"/no-mapping
   language.

## What was not done

- No source PDF, table, figure or long quotation is committed. The IPGRI 1997
  manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted; the tracked local CO_356 workbook was inspected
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
