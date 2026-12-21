# PACK-EXPAND-018 validation report

**Mission:** PACK-EXPAND-018 — banana evaluation descriptor completion.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `f97d12688461819c9051f461f39c767f0b17b45e`.
**Date:** 2026-12-21.

All commands below were run from the repository root. Results are copied from
the actual terminal output, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 169 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-018.json` | 3,238 records, 158 sources, 3,238 unique ID/version pairs, 45 packs |

The validator prints the standing notice that every scientific definition is
a synthetic candidate and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 018 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_018.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 100 records
   and from 16 to 25 trait slugs; the 36 new records occupy ID/file suffixes
   65–100 with no gaps; the nine new slugs are exactly the section 7 set.
2. **Pre-existing records byte-unchanged** — all 64 pre-018 record files still
   match the SHA-256 captured in `EXPANSION-BASELINE.json` before generation.
3. **Source metadata unchanged** — source 02 still has the exact 1996 PDF
   SHA-256, `licence_status: unverified`, and `redistribution_allowed: false`.
4. **New-record integrity** — every new record is `candidate`, cites only
   source 02, carries the SHA-256 and a `descriptor 7.x` locator on printed
   pp.49–50, uses `Musa spp.` scope, contains no review/approval wording, and
   resolves its variable chain to records in the same namespace with
   `experimental_verification: none`.
5. **Scale semantics** — all nine scales are integer or continuous with the
   source's units (days, cm, mm, g, counts/leaves), minimum 0, and no invented
   `allowed_values` ordinal states.
6. **Section 7 method caveats** — every method records cycle under evaluation,
   number of plants evaluated, and mean/standard deviation; descriptor-specific
   caveats cover the first bract, successive harvests, 1 m girth reference and
   circumference/diameter ambiguity, last leaf axil, bunch-level counting,
   central external fruit of the middle hand and axis ambiguity, collective
   hand-weight formula, and the undefined "functional" leaf threshold at
   flowering and harvest.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,238-record
   snapshot (append-only).
8. **Pack report and locks** — the report totals and 018 notes match, and every
   lock hash matches the current file.

## Updates to earlier regression tests (append-only tolerance)

Adding banana records changes live counts that earlier snapshot tests pinned:

- `test_pack_expand_012.py`: 012-era assertions are now scoped to record ID
  suffix <= 64 (the twelve PACK-EXPAND-012 records and their 52 predecessors),
  while total records/report counts are lower bounds and the source lookup
  matches by title instead of list position. All embedded 012 lock hashes and
  exact 012-era counts are unchanged.
- `test_pack_expand_014.py`: `post_014_growth` now includes `banana` so the
  014 coverage snapshot allows append-only growth for it; exact snapshot
  checks for all other packs remain.
- `test_pack_expand_015.py`: `post_015_growth` now includes `banana` so the
  015 coverage snapshot allows append-only growth for it; exact snapshot
  checks for all other packs remain.
- `test_pack_expand_004.py` already scoped banana to suffix <= 52 and needed
  no edit.

No earlier expected SHA-256 or lock value was changed. No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 1996 manual
  was read from the verified local copy; only paraphrases with descriptor and
  page locators are recorded.
- No re-measurement, field trial, sensory panel or laboratory assay was
  performed. `experimental_verification` remains `none`.
- No CO mapping was approved. Crosswalk entries are reviewer candidates only;
  the girth-height conflict, counting/calculation naming, diameter axis and
  functional-leaf threshold remain unresolved.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the evaluation protocol is suitable, or that the
source may be redistributed. Those remain human review questions.
