# PACK-EXPAND-016 validation report

**Mission:** PACK-EXPAND-016 — sweetpotato quality/nutrition/postharvest
completion.
**Branch:** `research/pack-expand-016-sweetpotato-quality`.
**Base:** `research/pack-expand-015-legume-completions` at
`e1006ee13232a230736f4e84dc3583e1f6ec6fe3` (draft PR #68, unmerged).
**Date:** 2026-12-16.

All commands below were run from the repository root. Results are copied from
the actual terminal output, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 153 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-016.json` | 3,186 records, 158 sources, 3,186 unique ID/version pairs, 45 packs |

The validator prints the standing notice that every scientific definition is a
synthetic candidate and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 016 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_016.py` adds seven
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 96 records
   and from 16 to 24 trait slugs; the 32 new records occupy ID/file suffixes
   65–96 with no gaps; the eight new slugs are exactly the 1991 quality set.
2. **Pre-existing records byte-unchanged** — every one of the 64 pre-016
   record files still matches the SHA-256 captured in
   `EXPANSION-BASELINE.json` before generation.
3. **Source metadata** — the new source record carries the full-manual URL,
   the exact PDF SHA-256, `licence_status: unverified`, and
   `redistribution_allowed: false`.
4. **New-record integrity** — every new record is `candidate`, cites only the
   new source, carries the SHA-256 and a 6.2.x descriptor locator, contains no
   approval wording, and resolves its variable chain to records in the same
   namespace.
5. **Scale semantics** — the six continuous scales carry the source's units
   and bounds; keeping quality is ordinal with exactly 3/5/7; sprouting
   ability is a non-negative count per root.
6. **Pack report and locks** — the report totals match the manifest, the
   quality/nutrient/postharvest domains are recorded, the 016 unresolved
   items and validation note are present, and every lock hash matches the
   current file.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,186-record
   snapshot (append-only).

## Append-only snapshot-test adjustments

Later missions may grow a pack without rewriting earlier evidence, so three
earlier snapshot tests now allow growth only where this mission (or its 015
foundation) actually added records:

- `test_pack_expand_002.py` — the sweetpotato “era 002” records are filtered to
  suffix ≤ 64; 016 records are covered by the 016 test instead.
- `test_pack_expand_014.py` — the 45-pack audit remains exact except for the
  three legume packs completed by 015 and sweetpotato, which may only grow.
- `test_pack_expand_015.py` — the 015 programme audit remains exact except for
  sweetpotato, which 016 may only grow.

No earlier expected SHA-256, record file, or lock value was changed. The
adjustments only relax exact equality to “at least” for the named grown packs
and leave every other pack exact.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 1991 manual
  was read as page images (the scan has no usable text layer); only
  paraphrases with descriptor and page locators are recorded.
- No cited methodology (Hammett et al. 1966; Pharr and Sox 1982; Jones et al.
  1977; Hodge and Hofreiter 1972; Reddy and Sistrunk 1981) was retrieved or
  inspected. The records require studies to declare and cite the exact assay.
- No field trial, laboratory proficiency test, scorer-agreement study or
  storage trial was performed. `experimental_verification` remains `none`.
- No CO mapping was approved. Crosswalk entries are reviewer candidates only.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are scientifically
complete, that the cited methods are suitable, or that the source may be
redistributed. Those remain human review questions.
