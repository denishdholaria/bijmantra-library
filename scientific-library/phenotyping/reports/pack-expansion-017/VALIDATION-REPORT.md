# PACK-EXPAND-017 validation report

**Mission:** PACK-EXPAND-017 — sweetpotato boiled-root sensory completion.
**Branch:** `research/pack-expand-017-sweetpotato-sensory`.
**Base:** `research/pack-expand-016-sweetpotato-quality` at
`90c7a8316e4ff457f4c3d58678d4c63d0613ebd2` (draft PR #69, unmerged).
**Date:** 2026-12-16.

All commands below were run from the repository root. Results are copied from
the actual terminal output, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 161 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-017.json` | 3,202 records, 158 sources, 3,202 unique ID/version pairs, 45 packs |

The validator prints the standing notice that every scientific definition is a
synthetic candidate and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 017 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_017.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 96 to 112 records
   and from 24 to 28 trait slugs; the 16 new records occupy ID/file suffixes
   97–112 with no gaps; the four new slugs are exactly the 6.2.9 set.
2. **Pre-existing records byte-unchanged** — all 96 pre-017 record files still
   match the SHA-256 captured in `EXPANSION-BASELINE.json` before generation.
3. **Source metadata** — the records reuse the 1991 source with the exact PDF
   SHA-256, `licence_status: unverified`, and `redistribution_allowed: false`.
4. **New-record integrity** — every new record is `candidate`, cites only the
   1991 source, carries the SHA-256 and a 6.2.9.x descriptor locator, is
   scoped to the boiled storage root, contains no approval wording, and
   resolves its variable chain to records in the same namespace.
5. **Scale semantics** — consistency is ordinal 1–9; undesirable colour is
   nominal 0–9; texture is ordinal 1/3/5/7/9; sweetness is ordinal 1/3/5/7;
   no sensory scale carries an invented unit.
6. **Sensory method caveats** — every method records the boiling protocol and
   at least three assessors; the colour method records that nominal classes
   must not be averaged and that a modal class or full distribution is needed.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,202-record
   snapshot (append-only).
8. **Pack report and locks** — the report totals and 017 notes match, and every
   lock hash matches the current file.

## Append-only interaction with earlier missions

The 016 snapshot tests are already growth-tolerant, so 017 does not rewrite
them. The 015/014/002 snapshot tests also allow only the named packs to grow.
No earlier expected SHA-256 or lock value was changed.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 1991 manual
  was read as page images; only paraphrases with descriptor and page locators
  are recorded.
- No panel trial, cooking trial, scorer-agreement study or laboratory
  proficiency test was performed. `experimental_verification` remains `none`.
- No CO mapping was approved. Crosswalk entries are reviewer candidates only;
  the CO state labels and the sweetness scale difference remain unresolved.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the sensory protocol is suitable, or that the
source may be redistributed. Those remain human review questions.
