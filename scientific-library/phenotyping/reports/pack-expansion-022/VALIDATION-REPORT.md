# PACK-EXPAND-022 validation report

**Mission:** PACK-EXPAND-022 — bambara groundnut vegetative evaluation
descriptor completion.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `8e1ea742b502c4b3b84c6700ad95f2af7bdb1be2`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 201 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-022.json` | 3,398 records, 158 sources, 3,398 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum` of verified local manual against source 01 record | **MATCH** — `711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9` |

The validator prints the standing notice that every scientific definition is
a synthetic candidate and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 022 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_022.py` adds
eight offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 104 records
   and from 16 to 26 trait slugs; the 40 new records occupy ID/file suffixes
   65–104 with no gaps; the ten new slugs are exactly the selected descriptor
   set, use `-2000` tokens, namespace `bm-bambara-wave3` and ID prefix
   `c3660001-0000-4000-8000-`; each slug has one trait, method, scale and
   variable record; source list stays at one source.
2. **Pre-existing records byte-unchanged** — all 64 pre-022 record files still
   match the SHA-256 captured in `EXPANSION-BASELINE.json` before generation.
3. **Source metadata unchanged** — existing source 01 still carries the exact
   2000 PDF SHA-256 in its locator, the recorded revision release string,
   `licence_status: unverified` and `redistribution_allowed: false`; the
   baseline records CGSPACE item `10568/72704` and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the
   SHA-256 and expected `descriptor 8.1.x` locator on the printed page, sets
   `source_release` to the revision string, contains no review/approval
   wording anywhere in its JSON, uses *Vigna subterranea* (L.) Verdc. scope,
   and resolves variable chains to records with the same local-code base in
   the same namespace with `experimental_verification: none`.
5. **Scale semantics and units** — all ten scales are continuous with a
   minimum of 0 and no invented maximum; length scales use `mm`; the five
   averaged count measures use their count-derived unit and state that the
   count-derived continuous mean may be fractional; all have value-domain
   descriptions.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement;
   descriptor-specific caveats cover 10-peduncle sampling, leaf-counting
   ambiguity, three-leaves/fourth-node sampling ambiguity, internode
   selection and fourth-internode counting direction, harvest timing, node and
   branch definitions, fractional count means, and distinctness of stems,
   branches and nodes.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,398-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report totals, `morphology` coverage
   domain, unresolved items (count means, underspecified sampling,
   instruments/rounding, legacy release strings, CO_366 discrepancies) and
   validation note match; every lock hash matches the current file; README
   records the mission and 104-record total; crosswalk records the mission's
   ten CO_366 candidate lookups.

## Updates to earlier regression tests (append-only tolerance)

Adding bambara groundnut records changes live counts that earlier snapshot
tests pinned:

- `test_pack_expand_014.py`: `post_014_growth` now includes
  `bambara-groundnut` so the 014 coverage snapshot allows append-only growth;
  exact snapshot checks for all other packs remain.
- `test_pack_expand_015.py`: `post_015_growth` now includes
  `bambara-groundnut` so the 015 coverage snapshot allows append-only growth;
  exact snapshot checks for all other packs remain.
- `test_pack_expand_001.py` passed unchanged: its output-presence lower bounds,
  exact 001-marked record count, v1 identity preservation, lock verification
  and new-record integrity checks all hold alongside the 022 records.
- `test_pack_expand_016.py`–`test_pack_expand_021.py` assert append-only lower
  bounds on programme totals and pass unchanged.

No earlier expected SHA-256 or lock value was changed. No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2000 manual
  was read from the verified local copy; only paraphrases with descriptor and
  page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted. Crosswalk records candidate matches for all ten
  descriptors after local CO_366 lookups, including workbook discrepancies;
  none is asserted as equivalent.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the sampling protocols are suitable, or that the
source may be redistributed. Those remain human review questions.
