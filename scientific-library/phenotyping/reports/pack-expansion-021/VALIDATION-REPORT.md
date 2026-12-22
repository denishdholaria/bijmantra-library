# PACK-EXPAND-021 validation report

**Mission:** PACK-EXPAND-021 — quinoa evaluation/stress descriptor completion.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `b9a1f27489d4cb437afc8edf35524ffa080e5e02`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 193 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-021.json` | 3,358 records, 158 sources, 3,358 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum` of verified local manual against source 01 record | **MATCH** — `ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d` |

The validator prints the standing notice that every scientific definition is
a synthetic candidate and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 021 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_021.py` adds
eight offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 104 records
   and from 16 to 26 trait slugs; the 40 new records occupy ID/file suffixes
   65–104 with no gaps; the ten new slugs are exactly the selected descriptor
   set, use `-2013` tokens, namespace `bm-quinoa-wave3` and ID prefix
   `c3670001-0000-4000-8000-`; source list stays at one source.
2. **Pre-existing records byte-unchanged** — all 64 pre-021 record files still
   match the SHA-256 captured in `EXPANSION-BASELINE.json` before generation.
3. **Source metadata unchanged** — existing source 01 still carries the exact
   2013 PDF SHA-256 in its locator, the recorded release string,
   `licence_status: unverified` and `redistribution_allowed: false`; the
   baseline records CGSPACE item `10568/69165` and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the
   SHA-256 and expected `descriptor 8.x/9.x` locator on the printed page (plus
   the section 9 scale page reference), sets `source_release: 2013`, contains
   no review/approval wording, uses `Chenopodium quinoa Willd.` scope, and
   resolves variable chains to records with the same local-code base in the
   same namespace with `experimental_verification: none`.
5. **Scale semantics and units** — ordinal scales carry exactly the source's
   allowed states (1/2/3, 0/3/5/7, 1/3/5/7/9) with no unit; integer-day scales
   carry unit `days` and minimum 0; the continuous protein scale carries unit
   `% DW` with 0–100 percentage bounds; each has a value-domain description.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement;
   descriptor-specific caveats cover unstated sample sizes, 100%/50% event
   thresholds, missing physiological-maturity criterion, "Eflusion" spelling
   and 0.5 g/5 ml foam test, nitrogen-to-protein conversion and % DW basis,
   natural-condition frost season, four-week diurnal drought rule, hail event
   recording, and the direction of the section 9 susceptibility scale.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,358-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report totals, `abiotic-stress` coverage
   domain, unresolved items (including the legacy `-2010-`/`source_release`
   note) and validation note match; every lock hash matches the current file;
   README records the mission and 104-record total; crosswalk records the
   mission's CO candidate additions.

## Updates to earlier regression tests (append-only tolerance)

Adding quinoa records changes live counts that earlier snapshot tests pinned:

- `test_pack_expand_003.py`: the 003-era counts for quinoa are now scoped to
  suffix <=64 (the same append-only pattern used for barley suffix <=36); all
  003-era expected lock hashes and PREEXISTING_LOCKS remain unchanged. New
  021 records continue to be checked by the 003 new-record integrity test as
  well.
- `test_pack_expand_014.py`: `post_014_growth` now includes `quinoa` so the
  014 coverage snapshot allows append-only growth; exact snapshot checks for
  all other packs remain.
- `test_pack_expand_015.py`: `post_015_growth` now includes `quinoa` so the
  015 coverage snapshot allows append-only growth; exact snapshot checks for
  all other packs remain.
- `test_pack_expand_016.py`–`test_pack_expand_020.py` assert append-only lower
  bounds on programme totals and pass unchanged.

No earlier expected SHA-256 or lock value was changed. No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2013 manual
  was read from the verified local copy; only paraphrases with descriptor and
  page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was approved. Crosswalk records none-found outcomes for all
  ten descriptors after local CO_367 lookups; no candidate was invented.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the evaluation protocol is suitable, or that the
source may be redistributed. Those remain human review questions.
