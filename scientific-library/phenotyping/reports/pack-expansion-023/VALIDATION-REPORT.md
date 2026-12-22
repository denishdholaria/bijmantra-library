# PACK-EXPAND-023 validation report

**Mission:** PACK-EXPAND-023 — sesame evaluation and seed-quality descriptor
completion.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `a96667f3c47db78907072ccf18fedbbfec82ace2`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 023 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_023.py` | **OK** — 8 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 209 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-023.json` | 3,438 records, 158 sources, 3,438 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/sesame.pdf` | **MATCH** — `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 023 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_023.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 104 records
   and from 16 to 26 trait slugs; the 40 new records occupy ID/file suffixes
   65–104 with no gaps; the ten new slugs are exactly the selected descriptor
   set, use `-2004` tokens, namespace `bm-sesame-m030` and ID prefix
   `f0300001-0000-4000-8000-`; each slug has one trait, method, scale and
   variable record; source list stays at one source (`sources/ipgri2004.json`);
   all IDs and local codes are unique.
2. **Pre-existing records and source byte-unchanged** — all 64 pre-023 record
   files still match the SHA-256 captured before generation, and the source 01
   JSON file matches its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `2004`, `licence_status: unverified`, `redistribution_allowed: false`, URL
   `https://hdl.handle.net/10568/72609` and its original locator; the baseline
   records the exact PDF SHA-256, CGSPACE item and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the
   SHA-256 and expected `evaluation descriptor 8.x.x` locator on the printed
   page, sets `source_release: "2004"` and accessed date `2026-12-22`, contains
   no review/approval wording anywhere in its JSON, uses *Sesamum indicum L.*
   scope, and resolves variable chains to trait/method/scale records with the
   same local-code base and namespace, with `experimental_verification: none`,
   `comparability: insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics and units** — nine continuous scales have a minimum of 0,
   no maximum, no allowed values, and the printed units `days`, `cm`, `g`, `%`,
   `g/100g DW` and `% DW`; lodging susceptibility remains ordinal with
   `allowed_values: [0, 3, 5, 7]`, explicit value meanings, no unit, no numeric
   minimum and a description recording the `[%]` heading and missing cut-offs.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; records
   also check descriptor-specific caveats for emergence day zero and 50%
   threshold, stem/branch and lowest-branch/first-capsule definitions,
   lodging ordinals, biomass and moisture bases, yield definitions, harvest
   index pooling, protein conversion factors, oil extraction/references and
   verbatim quality units.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,438-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report total, `coverage_domains` including
   the new `harvestability` and `biomass` domains, unresolved items (lodging
   ordinals, underspecified sampling, unprinted quality methods, legacy
   locators, absent sesame CO workbook, partial supersession of the earlier
   no-oil-records note) and validation note match; every lock hash matches the
   current file and earlier lock values are unchanged; README records the
   mission and 104-record total; crosswalk records the mission's ten
   index-absent lookups; every new trait domain appears in the report.

## Updates to earlier regression tests (append-only tolerance)

Adding sesame records changes live counts that earlier snapshot tests pinned:

- `test_pack_expand_007.py`: new `POST_007_GROWTH = {"sesame"}` allows the
  sesame pack to grow above the 007-era 64 records / 16 slugs / 12 new traits
  while keeping exact snapshot assertions for the other eight 007 packs. For
  sesame, suffixes must form a contiguous sequence starting at 1, the
  pre-existing 007-era count is restricted to suffix ≤ 16 so the earlier 16
  records remain the compared baseline, the 007 marker still finds exactly 12
  traits, and all pre-existing 007-era record hashes remain exact. No earlier
  expected SHA-256 or lock value was changed and no test was deleted.
- `test_pack_expand_014.py`: `post_014_growth` now includes `sesame` so the 014
  coverage snapshot allows append-only growth; exact snapshot checks for all
  other packs remain.
- `test_pack_expand_015.py`: `post_015_growth` now includes `sesame` so the 015
  coverage snapshot allows append-only growth; exact snapshot checks for all
  other packs remain.
- `test_pack_expand_001.py` and the other expansion tests required no change.

No earlier expected SHA-256 or lock value was changed. No test was deleted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2004 manual
  was read from the verified local copy; only paraphrases with descriptor and
  page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted. No local sesame CO workbook exists in the
  tracked registry, and no external CO was queried; crosswalk records index
  absent (not searched).
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the sampling protocols are suitable, that the
ordinal lodging scale has been correctly interpreted, or that the source may
be redistributed. Those remain human questions.
