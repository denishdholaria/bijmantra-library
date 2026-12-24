# PACK-EXPAND-041 validation report

**Mission:** PACK-EXPAND-041 — sesame inflorescence descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `1fefb4d053fc4508e1de9c4828f224a7f0488652`.
**Research date:** 2026-12-24.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 041 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_041.py` | **OK** — 9 tests |
| Targeted earlier and 041 tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_007.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_022.py scientific-library/phenotyping/validation/test_pack_expand_023.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_036.py scientific-library/phenotyping/validation/test_pack_expand_037.py scientific-library/phenotyping/validation/test_pack_expand_038.py scientific-library/phenotyping/validation/test_pack_expand_039.py scientific-library/phenotyping/validation/test_pack_expand_040.py scientific-library/phenotyping/validation/test_pack_expand_041.py` | **OK** — 108 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 365 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-041.json` | **0 defects**; 4,154 records, 158 sources, 4,154 unique ID/version pairs, 45 packs; all 4,154 locks verified; minimum pack records 64; sesame 304/304 locks verified |
| Source PDF hash verification | `sha256sum /tmp/opencode/manuals/sesame.pdf` | **MATCH** — `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` |
| Source 01 hash | `sha256sum scientific-library/phenotyping/crops/sesame/0.1.0/sources/ipgri2004.json` | **UNCHANGED** — `4959e87dce17e3afc120249ecf249c10e45a4777ad27f982af71e55ec0a969cd` |
| Local CO workbook registry check | `ls scientific-library/resources/CO_*.xlsx \| wc -l` | 38 workbooks; none for sesame/Sesamum — crosswalk index absent (not searched) |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

No earlier test file, record file, expected SHA-256, embedded lock hash,
baseline value or validation coverage was modified or deleted for this
mission. The sesame README retains earlier snapshot phrasings so earlier
assertions continue to pass unchanged: `264 records` / `66 source-specific`
(now in the PACK-EXPAND-041 history bullet), `224 records` /
`56 source-specific`, `184 records` / `46 source-specific`, `144 records` /
`36 source-specific`, `104 records` / `26 source-specific` and the current
`304 records` / `76 source-specific` totals, while preserving the earlier
mission history text and the candidate-only, no-mapping notices. The full
phenotyping suite, including `test_pack_expand_040.py`, passes unchanged.

## What the 041 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_041.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 264 to 304
   records and from 66 to 76 trait slugs (scoped to suffix ≤ 304 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 265–304
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/ipgri2004.json`); all IDs and local codes are
   unique and new slugs end in `-2004`.
2. **Pre-existing records and source byte-unchanged** — all 264 pre-041
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `2004`, `licence_status: unverified`, `redistribution_allowed: false`, the
   recorded title/URL and the PDF SHA-256 locator; the baseline records the
   exact PDF SHA-256 re-verified on 2026-12-24, the local CO workbook absence,
   direct-to-main foundation metadata and legacy metadata disclosure
   (including records 01–16, 17–64, 65–104, 105–144, 145–184, 185–224, 225–264
   and 265–304 conventions).
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected descriptor/name/page locator, release string and
   accessed date `2026-12-24`, contains no review/approval wording anywhere in
   its JSON, uses *Sesamum indicum L.* scope with the trait-specific domains
   and anatomy (no anatomy key for 7.5.1, consistent with days-to-50%-
   flowering), and resolves variable chains to trait/method/scale records with
   the same local-code base and namespace, with `experimental_verification:
   none`, `comparability: insufficient evidence` and `documentation_level:
   D2`.
5. **Scale semantics and units** — nominal scales preserve printed state
   lists ([1,2,99] for 7.5.8; [1,2,3] for 7.5.11 and 7.5.13; [1..9,99] for
   7.5.15 with state 9 light maroon distinct from exterior 7.5.14 maroon;
   [0,1,2,3,4,99] for 7.5.16 as pattern/location categories; [0,1] for 7.5.17);
   ordinal 7.5.10 and 7.5.12 preserve printed states [0,3,5,7] with value
   meanings glabrous (hair absent), weak or sparse, medium, strong or profuse;
   continuous 7.5.1 uses `days` with printed symbol `[d]` and 7.5.9 uses `mm`,
   each with `minimum: 0`, no stored `maximum`, no allowed-value list and the
   printed day-zero/mean wording.
6. **Scope stages and anatomy** — no `stage` key is present for any of the ten
   descriptors because none is printed; anatomy values match the printed
   organ/scope for all descriptors that carry anatomy.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions including a per-study declaration requirement; tests
   check descriptor-specific caveats: 7.5.1 dual sowing/first-irrigation
   origin, first-flower-initiation definition, days unit and preamble
   reconciliation; 7.5.8 calyx-tip boundary, 99-other and distinctness;
   7.5.9 average of five fully developed flowers, endpoints and preamble
   reconciliation; 7.5.10 Fig. 6/10 and ordinal no-intermediate-code caveat;
   7.5.11 Fig. 7 and nominal no-length-measurement caveat; 7.5.12 printed
   cross-reference (4.2.8), Fig. 6/10 and ordinal caveat; 7.5.13 Fig. 7 and
   nominal caveat; 7.5.15 interior states including state 9 light maroon and
   99-other caveat; 7.5.16 dark violet/purple/red flake note, pattern/location
   not ordered severity, 7.5.19 foveola cross-reference and region-boundary
   declaration; 7.5.17 printed cross-reference (4.2.3), binary nominal caveat
   and no stage.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 4,154-record
   and 158-source post-041 snapshot (append-only).
9. **Pack report, locks and docs** — report total, preserved `coverage_domains`
   (all ten new traits map to existing `phenology`, `morphology`,
   `reproductive` and `quality`; earlier domains remain), new unresolved items
   (including section 7.5 progress through 7.5.17, scale semantics, stages and
   method gaps, legacy metadata, no local sesame workbook, remaining manual
   descriptors) and validation note match; every lock hash matches the current
   file and earlier lock values are unchanged; README records the 041 mission,
   earlier pack history and 304-record / 76-trait total; crosswalk records all
   ten descriptor entries with no-local-CO-index language and no mapping
   accepted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2004
  sesame manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded. Figures 6, 7 and 10 were
  cited by reference only, not reproduced or image-analysed.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Remaining manual descriptors (7.5.18–7.5.22; section 7.6 capsules; 7.7.1,
  7.7.3–7.7.5 seed characters; evaluation 8.2.2/8.2.4/8.2.5/8.3.2/8.3.3; and
  sections 9–14) were not encoded.
- No local sesame CO workbook exists; no CO mapping or equivalence was
  accepted and the crosswalk records index absent (not searched).
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that stage/measurement protocols are suitable for a
particular trial, or that the source may be redistributed. Those remain human
questions.
