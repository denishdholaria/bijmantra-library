# PACK-EXPAND-040 validation report

**Mission:** PACK-EXPAND-040 — sesame petiole and inflorescence descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `d21a06cb4a92c1d51b68fd6bd338f14a50d38788`.
**Research date:** 2026-12-24.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 040 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_040.py` | **OK** — 9 tests |
| Targeted earlier and 040 tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_007.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_022.py scientific-library/phenotyping/validation/test_pack_expand_023.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_036.py scientific-library/phenotyping/validation/test_pack_expand_037.py scientific-library/phenotyping/validation/test_pack_expand_038.py scientific-library/phenotyping/validation/test_pack_expand_039.py scientific-library/phenotyping/validation/test_pack_expand_040.py` | **OK** — 99 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 356 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-040.json` | **0 defects**; 4,114 records, 158 sources, 4,114 unique ID/version pairs, 45 packs; all locks verified; minimum pack records 64; sesame 264/264 locks verified |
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
assertions continue to pass unchanged: `224 records` / `56 source-specific`
(now in the PACK-EXPAND-040 history bullet), `184 records` /
`46 source-specific`, `144 records` / `36 source-specific`, `104 records` /
`26 source-specific` and `264 records` / `66 source-specific` current totals,
while preserving the earlier mission history text and the candidate-only,
no-mapping notices.

## What the 040 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_040.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 224 to 264
   records and from 56 to 66 trait slugs (scoped to suffix ≤ 264 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 225–264
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/ipgri2004.json`); all IDs and local codes are
   unique and new slugs end in `-2004`.
2. **Pre-existing records and source byte-unchanged** — all 224 pre-040
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `2004`, `licence_status: unverified`, `redistribution_allowed: false`, the
   recorded title/URL and the PDF SHA-256 locator; the baseline records the
   exact PDF SHA-256 re-verified on 2026-12-24, the local CO workbook absence,
   direct-to-main foundation metadata and legacy metadata disclosure
   (including records 01–16, 17–64, 65–104, 105–144, 145–184, 185–224 and
   225–264 conventions).
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected descriptor/name/page locator, release string and
   accessed date `2026-12-24`, contains no review/approval wording anywhere in
   its JSON, uses *Sesamum indicum L.* scope with the trait-specific domain and
   anatomy, and resolves variable chains to trait/method/scale records with
   the same local-code base and namespace, with
   `experimental_verification: none`, `comparability: insufficient evidence`
   and `documentation_level: D2`.
5. **Scale semantics and units** — nominal scales preserve printed state
   lists ([1,2,3,4,99] for 7.4.20; [1,2,3] for 7.4.22 and 7.5.5); ordinal
   7.4.21 preserves printed states [0,3,5,7] with value meanings glabrous
   (hair absent), weak or sparse, medium, strong or profuse; ordinal 7.5.4
   preserves printed states [1,2,3,4] with value meanings rudimentary, small,
   medium, large; continuous 7.4.17–7.4.19 use `cm` and 7.5.7 uses `mm`, with
   `minimum: 0`, no stored `maximum`, no allowed-value list and printed
   five-leaf / five-flower mean wording; integer 7.5.6 uses `unit: nodes`,
   `minimum: 0`, no maximum and no allowed-value list.
6. **Scope stages and anatomy** — no `stage` key is present for any of the ten
   descriptors because none is printed; anatomy values match the printed
   organ/scope for all ten descriptors.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions including a per-study declaration requirement; tests
   check descriptor-specific caveats: 7.4.17–7.4.19 basal/middle/top portion
   and five cm below apex wording, printed five-leaf mean and preamble
   reconciliation, stage and endpoint/portion declarations; 7.4.20
   fully-formed mature leaves, 99-other rule and not-a-quantity, leaf-condition
   not stage, distinction from leaf colour; 7.4.21 Fig. 6/10 and ordinal
   no-intermediate-code caveat; 7.4.22 Fig. 7 and nominal no-length-measurement
   caveat; 7.5.4 printed cross-reference (4.2.7), Fig. 17, ordinal
   development/size class caveat and no inferred dimensions; 7.5.5 three
   printed colours and no undeclared extensions; 7.5.6 printed cross-reference
   (4.2.10), observed on main stem, starting node/first-flower definitions,
   integer count unit caveat and no stage; 7.5.7 average of five fully
   developed flowers, preamble reconciliation and endpoints/fully-developed
   definition gaps.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 4,114-record
   and 158-source post-040 snapshot (append-only).
9. **Pack report, locks and docs** — report total, preserved `coverage_domains`
   (all ten new traits map to existing `morphology` and `reproductive`; earlier
   domains remain), new unresolved items (including section 7.4 completeness
   through 7.4.22, scale semantics, stages and method gaps, legacy metadata, no
   local sesame workbook, remaining manual descriptors) and validation note
   match; every lock hash matches the current file and earlier lock values are
   unchanged; README records the 040 mission, earlier pack history and
   264-record / 66-trait total; crosswalk records all ten descriptor entries
   with no-local-CO-index language and no mapping accepted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2004
  sesame manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded. Figures 6, 7, 10 and 17
  were cited by reference only, not reproduced or image-analysed.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Remaining manual descriptors (7.5.1; 7.5.8–7.5.22 apart from 7.5.14;
  section 7.6 capsules; 7.7.1/7.7.3–7.7.5 seed characters; evaluation
  8.2.2/8.2.4/8.2.5/8.3.2/8.3.3; and sections 9–14) were not encoded.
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
