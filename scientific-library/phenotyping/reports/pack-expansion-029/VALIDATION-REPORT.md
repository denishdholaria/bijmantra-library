# PACK-EXPAND-029 validation report

**Mission:** PACK-EXPAND-029 — remaining oat primary-grain descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `034f27573698be5513b0e853e016ef0891d545c2`.
**Research date:** 2026-12-23.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 029 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_029.py` | **OK** — 8 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 257 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-029.json` | 0 defects; 3,714 records, 158 sources, 3,714 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/oat.pdf` | **MATCH** — `6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

Three existing regression test files received growth-tolerance updates only;
no expected SHA-256, embedded lock hash or record file was changed and no test
was deleted:

- `scientific-library/phenotyping/validation/test_pack_expand_003.py`: the
  era-003 cutoff map became `{"barley": 36, "quinoa": 64, "oat": 64}` so the
  64-record oat era stays pinned while later 029 records (suffixes 65–88) are
  excluded from that mission's count assertion; the existing oat
  grouped-scale and new-record checks still cover the 029 records.
- `scientific-library/phenotyping/validation/test_pack_expand_014.py`: added
  `"oat"` to `post_014_growth`, allowing the 014 coverage snapshot's oat slug,
  trait-record and total-record counts to grow (assertions remain
  `>=` snapshot).
- `scientific-library/phenotyping/validation/test_pack_expand_015.py`: added
  `"oat"` to `post_015_growth` for the same append-only reason.

No earlier test needed changes for 003's `PREEXISTING_LOCKS`, the Wave-3 v1
locks, or any source hash. All earlier lock values remain intact.

## What the 029 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_029.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 88 records
   and from 16 to 22 trait slugs (scoped to suffix ≤ 88 for append-only
   tolerance); the 24 new records occupy ID/file suffixes 65–88 with no gaps;
   the six new slugs are exactly the selected characteristic set; each slug
   has one trait, method, scale and variable record; source list stays at one
   source (`sources/01-source.json`); all IDs and local codes are unique; the
   final 22-slug set is the 16 pre-existing slugs plus the six new slugs.
2. **Pre-existing records and source byte-unchanged** — all 64 pre-029 record
   files still match the SHA-256 captured before generation, those earlier
   hashes remain in the lock file, and source 01 matches its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `TG/20/11, 2018-10-30`, `licence_status: unverified`,
   `redistribution_allowed: false`, the UPOV publisher/title/URL and its
   original locator with the PDF SHA-256; the baseline records the exact PDF
   SHA-256, release and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256 and expected characteristic/type/assessment/plus/key/page
   locator, sets `source_release: "TG/20/11, 2018-10-30"` and accessed date
   `2026-12-23`, contains no review/approval wording anywhere in its JSON,
   uses *Avena sativa* L.; *Avena nuda* L. scope with the trait-specific
   stage (`80-92` for chars. 16–19, `92` for chars. 20–21), assigns
   `morphology` to all six traits, and resolves variable chains to
   trait/method/scale records with the same local-code base and namespace,
   with `experimental_verification: none`,
   `comparability: insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics** — five QN scales are `ordinal` (chars. 17, 18, 19, 20,
   21) and one QL scale is `nominal` (char. 16) with
   `allowed_values: [1, 9]` exactly as printed (1 absent, 9 present); scales
   carry the printed consecutive values and no `unit`, no invented
   minimum/maximum, and state descriptions matching the printed UPOV states;
   the allowed-value sets `[1, 3, 5]` and `[1, 3, 5, 7, 9]` are exact for the
   remaining five traits.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; tests
   check key (a) printed in Explanations 8.1 p.15 and *A. sativa* L. only,
   stages 80-92 for chars. 16–19 and stage 92 for chars. 20–21, char. 16's
   conditional application only to varieties with brown or black seed lemma
   colour (and exclusion of white or yellow lemma), no asterisks (*), Ad.
   16/17/18/19/21 p.18 diagrams and observation directions, Ad. 19's mean
   number of awned grains in the panicle, char. 20's printed lack of (+) and
   absent Ad. 20, and no invented hair counts/densities, millimetres,
   awn-count/percentage cut-offs or lemma/rachilla length thresholds.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,714-record
   and 158-source post-029 snapshot (append-only).
8. **Pack report, locks and docs** — report total, `coverage_domains`, the new
   unresolved items (chars. 16–21; key (a) and *A. sativa* only; stages 80-92
   and 92; brown/black lemma condition; no asterisks; QL 1/9 and QN grouped
   ordinal encodings; Ad. 16/17/18/19/21 and absent Ad. 20; CO_350
   none-found/incompatible rationale; legacy and prior-mission metadata
   disclosure) and validation note match; every lock hash matches the current
   file and earlier lock values are unchanged; README records the 029 mission
   and 88-record / 22-trait total while retaining earlier Wave 3 /
   PACK-EXPAND-003 milestone strings; crosswalk records all six lookups and
   verified CO_350 incompatibilities; every new trait domain appears in the
   report.

## What was not done

- No source PDF, table, figure or long quotation is committed. The UPOV
  TG/20/11 manual was read from the verified local copy; only paraphrases with
  characteristic/explanation and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted; CO_350 was inspected locally in full and no
  compatible candidate was found for the six characteristics.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the grouped UPOV states or sampling protocols
are suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
