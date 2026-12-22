# PACK-EXPAND-020 validation report

**Mission:** PACK-EXPAND-020 — grape evaluation descriptor completion.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `12a93b4726128690e37a032a21b333df8f1a1a6f`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 185 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-020.json` | 3,318 records, 158 sources, 3,318 unique ID/version pairs, 45 packs |
| Source retrieval hash check | CGSPACE DSpace REST bitstream `23d2764b-dd2a-419e-b0b8-fd8ace0ed8c8` | **MATCH** — `9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a` |

The validator prints the standing notice that every scientific definition is
a synthetic candidate and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 020 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_020.py` adds
eight offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 104 records
   and from 16 to 26 trait slugs; the 40 new records occupy ID/file suffixes
   65–104 with no gaps; the ten new slugs are exactly the selected descriptor
   set; namespace and ID prefix continue pack conventions.
2. **Pre-existing records byte-unchanged** — all 64 pre-020 record files still
   match the SHA-256 captured in `EXPANSION-BASELINE.json` before generation.
3. **Source metadata unchanged** — existing source 01 still carries the exact
   1997 PDF SHA-256 in its locator, release 1997, `licence_status: unverified`
   and `redistribution_allowed: false`; the baseline records the CGSPACE
   bitstream retrieval and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the
   SHA-256 and expected `descriptor 7.1.x` locator on the printed page,
   uses `Vitis spp.` scope at stage 89, sets `source_release: 1997`, contains
   no review/approval wording, and resolves its variable chain to records in
   the same namespace with `experimental_verification: none`.
5. **Scale semantics and units** — all ten scales are ordinal with exactly the
   source's allowed states (1/3/5/7/9, 3/5/7, 1/2/3 or 1–5), a state
   description, and no invented continuous unit.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit, assumptions with explicit declaration requirements, and
   descriptor-specific caveats covering missing thresholds, class gaps,
   epidermis/hypodermis and Fig. 21, 3000 rpm centrifugation, maximum-sugar
   maturity, >2 cm axillary shoots, mm classes, flowers-per-inflorescence
   denominator and 10-shoot bunch-weight mean.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,318-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report totals, unresolved items
   (including the pre-existing `source_release: "2010"` note) and validation
   note match; every lock hash matches the current file; README and crosswalk
   record the mission.

## Updates to earlier regression tests (append-only tolerance)

Adding grape records changes live counts that earlier snapshot tests pinned:

- `test_pack_expand_004.py`: the 004-era counts for grape are now scoped to
  suffix <=64 (the same append-only pattern used when banana grew beyond
  suffix 52); all 004-era expected lock hashes and the 64-record baseline
  remain unchanged. New 020 records continue to be checked by the 004
  new-record integrity test as well.
- `test_pack_expand_014.py`: `post_014_growth` now includes `grape` so the 014
  coverage snapshot allows append-only growth; exact snapshot checks for all
  other packs remain.
- `test_pack_expand_015.py`: `post_015_growth` now includes `grape` so the 015
  coverage snapshot allows append-only growth; exact snapshot checks for all
  other packs remain.
- `test_pack_expand_016.py`–`test_pack_expand_019.py` assert append-only lower
  bounds on programme totals and pass unchanged.

No earlier expected SHA-256 or lock value was changed. No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 1997 manual
  was re-downloaded only for verification and read from the verified local
  copy; only paraphrases with descriptor and page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was approved. Crosswalk entries are reviewer candidates only;
  scale-class, state-range, terminology and blank-stage conflicts remain
  unresolved.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the evaluation protocol is suitable, or that the
source may be redistributed. Those remain human review questions.
