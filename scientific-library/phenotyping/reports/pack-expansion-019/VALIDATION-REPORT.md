# PACK-EXPAND-019 validation report

**Mission:** PACK-EXPAND-019 — maize deferred 1991 descriptor completion.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `82368a47a09f2538b886ea028d4a940790f3210f`.
**Date:** 2026-12-21.

All commands below were run from the repository root. Results are copied from
the actual terminal output, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 177 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-019.json` | 3,278 records, 158 sources, 3,278 unique ID/version pairs, 45 packs |

The validator prints the standing notice that every scientific definition is
a synthetic candidate and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 019 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_019.py` adds
eight offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 96 to 136 records
   and from 17 to 27 trait slugs; the 40 new records occupy ID/file suffixes
   81–120 with no gaps; the ten new slugs are exactly the selected descriptor
   set; namespace and ID prefix continue pack conventions.
2. **Pre-existing records byte-unchanged** — all 96 pre-019 record files still
   match the SHA-256 captured in `EXPANSION-BASELINE.json` before generation.
3. **Source metadata unchanged** — existing source 08 still has the exact 1991
   PDF SHA-256, `licence_status: unverified`, and `redistribution_allowed: false`.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 08, carries the
   SHA-256 and the expected `descriptor x.y` locator on the printed page,
   uses `Zea mays L.` scope, contains no review/approval wording, and resolves
   its variable chain to records in the same namespace with
   `experimental_verification: none`.
5. **Scale semantics and units** — ordinal scales 4.1.6 and 4.1.12 carry
   states [3, 5, 7]; nominal scales 4.1.13 and 4.2.3 carry source state sets
   [1, 2, 3] and [1, 2, 3, 4]; integer/continuous scales carry the source's
   units (leaves per plant, tillers per plant, g, cm) with minimum 0; categorical
   scales have no unit and no invented quantitative range.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions; descriptor-specific caveats cover total-leaf-surface
   benchmark, count rules, tiller definition, sheath sample/scale, Fig. 1/2
   reliance, ear selection, 10% moisture vs 12.5% ontology mismatch, same-leaf
   pairing and landmarks.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,278-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report totals, `sources_checked: 8`
   correction, 019 unresolved items and validation note match; every lock hash
   matches the current file; README and crosswalk record the mission.

## Updates to earlier regression tests (append-only tolerance)

Adding maize records changes live counts that earlier snapshot tests pinned:

- `test_pack_expand_008.py`: 008-era maize counts are now scoped to exclude
  PACK-EXPAND-019 records (via `is_post008`), keeping the embedded 008-era
  counts (96 records / 17 slugs / 20 trait records / 56 pre-008 records) and
  all pre-existing 008 lock hashes unchanged. The source-8 check still expects
  eight maize sources and the 1991 source metadata.
- `test_pack_expand_014.py`: `post_014_growth` now includes `maize` so the 014
  coverage snapshot allows append-only growth; exact snapshot checks for all
  other packs remain.
- `test_pack_expand_015.py`: `post_015_growth` now includes `maize` so the 015
  coverage snapshot allows append-only growth; exact snapshot checks for all
  other packs remain.
- `test_maize_phenology_046.py` was re-run unchanged and passes.

No earlier expected SHA-256 or lock value was changed. No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 1991 manual
  was read from the verified local copy; only paraphrases with descriptor and
  page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was approved. Crosswalk entries are reviewer candidates only;
  scale, stage and moisture-basis conflicts remain unresolved.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the evaluation protocol is suitable, or that the
source may be redistributed. Those remain human review questions.
