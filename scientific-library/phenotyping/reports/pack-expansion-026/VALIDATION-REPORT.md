# PACK-EXPAND-026 validation report

**Mission:** PACK-EXPAND-026 — final apple fruit descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `e3879908f92a128f20cff0bc98b6b697f2e0318c`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 026 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_026.py` | **OK** — 8 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 233 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-026.json` | 0 defects; 3,578 records, 158 sources, 3,578 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/apple.pdf` | **MATCH** — `905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

The 026 test file was corrected during the mission: the `1 cm²` needle check
now serialises with `ensure_ascii=False` so the superscript in the source
paraphrase is matched, the domain expectation for the three flesh-colour
traits (chars. 46–48) is `quality`, and the report-caveat needle matches the
recorded "No numeric depth" wording. No pre-existing test was edited.

## What the 026 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_026.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 160 to 204
   records and from 40 to 51 trait slugs; the 44 new records occupy ID/file
   suffixes 161–204 with no gaps; the eleven new slugs are exactly the selected
   characteristic set; each slug has one trait, method, scale and variable
   record; source list stays at one source (`sources/01-source.json`); all IDs
   and local codes are unique; the final slug set is the complete 51-trait
   TG/14/10 set.
2. **Pre-existing records and source byte-unchanged** — all 160 pre-026 record
   files still match the SHA-256 captured before generation, those earlier
   hashes remain in the lock file, and source 01 matches its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `TG/14/10 (2023-10-24)`, `licence_status: unverified`,
   `redistribution_allowed: false`, the UPOV publisher/title/URL and its
   original locator with the PDF SHA-256; the baseline records the exact PDF
   SHA-256, release and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256 and expected characteristic/type/assessment/key/stage/page
   locator, sets `source_release: "TG/14/10 (2023-10-24)"` and accessed date
   `2026-12-22`, contains no review/approval wording anywhere in its JSON,
   uses *Malus domestica* scope with stage `89 (ripe for eating)`, assigns
   morphology to the eight russet/lenticel/section traits and quality to the
   three flesh traits, and resolves variable chains to trait/method/scale
   records with the same local-code base and namespace, with
   `experimental_verification: none`, `comparability: insufficient evidence`
   and `documentation_level: D2`.
5. **Scale semantics** — nine QN scales are `ordinal` and two PQ scales
   (chars. 46, 48) are `nominal`, with consecutive integer `allowed_values`
   `1..N`, no `unit`, no invented minimum/maximum, and state descriptions
   matching the printed UPOV states; the three-state russet scales, three-state
   calyx-eye scale, five-state lenticel/stalk-cavity/eye-basin/eye-basin/extent
   scales, eight-state secondary-colour scale and five-state reddish-
   distribution scale are exact.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; tests
   check characteristic-specific caveats including key (e) ripe-for-eating
   fruits at stage 89, Ad. 35/36/37 russet definitions and regions, Ad. 38
   central-fruit counting in a defined area (example 1 cm²) or visual density,
   Ad. 40 central-axis sectioning with a knife or scalpel and larger-side rule,
   no Ad. 41 printed, Ad. 42/43 references to Ad. 40, Ad. 45 main/secondary
   colour rule, Ad. 46/47 references to Ad. 45, no explicit exclusion for
   char. 47, Ad. 48 cross-section observation, and no invented numeric depth,
   width, count, percentage, colour-chart or pigment values.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,578-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report total, `coverage_domains`, the
   new unresolved items (chars. 35, 36, 37, 38, 40, 41, 42, 43, 46, 47, 48;
   key (e) stage 89; Ad. 35–38 and 40; no Ad. 41; Ad. 45 rule; char. 47 no
   explicit exclusion; CO_370 none-found/incompatible rationale; legacy and
   prior-mission metadata disclosure; all 51 characteristics covered) and
   validation note match; every lock hash matches the current file and earlier
   lock values are unchanged; README records the 026 mission and 204-record /
   51-trait total while retaining earlier 024/025-era milestone strings;
   crosswalk records all eleven lookups and the verified CO_370
   incompatibilities; every new trait domain appears in the report.

## Earlier regression tests

No earlier test needed an edit for PACK-EXPAND-026. The append-only tolerances
introduced with PACK-EXPAND-024 scope `test_pack_expand_004.py` to apple
suffixes ≤ 64 and list `"apple"` in `post_014_growth` and `post_015_growth`
for `test_pack_expand_014.py` and `test_pack_expand_015.py`. The earlier
`test_pack_expand_025.py` assertions use lower-bound growth tolerances, so
they pass unchanged. Those tests, `test_pack_expand_024.py`, and the rest of
the 225 earlier phenotyping tests all pass unchanged, giving 233 tests in
total with the eight new 026 tests.

- No expected SHA-256 or lock value was changed.
- No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The UPOV
  TG/14/10 manual was read from the verified local copy; only paraphrases with
  characteristic/explanation and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted; CO_370 was inspected locally and no compatible
  candidate was found for the eleven characteristics.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the grouped UPOV states or sectioning/sampling
protocols are suitable for a particular trial, or that the source may be
redistributed. Those remain human questions.
