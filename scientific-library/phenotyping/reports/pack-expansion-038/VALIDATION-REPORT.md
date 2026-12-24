# PACK-EXPAND-038 validation report

**Mission:** PACK-EXPAND-038 — sesame stem, branching, internode and leaf
descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `8c975b5830d0166496b4cc1fa2e888b9cc3163ab`.
**Research date:** 2026-12-24.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 038 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_038.py` | **OK** — 9 tests |
| Targeted earlier tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_007.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_022.py scientific-library/phenotyping/validation/test_pack_expand_023.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_036.py scientific-library/phenotyping/validation/test_pack_expand_037.py scientific-library/phenotyping/validation/test_pack_expand_038.py` | **OK** — 81 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 338 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-038.json` | **0 defects**; 4,034 records, 158 sources, 4,034 unique ID/version pairs, 45 packs; 4,034/4,034 locks verified; minimum pack records 64 |
| Source PDF hash verification | `sha256sum /tmp/opencode/manuals/sesame.pdf` | **MATCH** — `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` |
| Source 01 hash | `sha256sum scientific-library/phenotyping/crops/sesame/0.1.0/sources/ipgri2004.json` | **UNCHANGED** — `4959e87dce17e3afc120249ecf249c10e45a4777ad27f982af71e55ec0a969cd` |
| Local CO workbook registry check | `ls scientific-library/resources/CO_*.xlsx` | 38 workbooks; none for sesame/Sesamum — crosswalk index absent (not searched) |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

No earlier test file, record file, expected SHA-256, embedded lock hash,
baseline value or validation coverage was modified or deleted for this
mission. The sesame README retains the 144-record / 36-trait PACK-EXPAND-037
snapshot phrasing, the 104-record / 26-trait PACK-EXPAND-023 snapshot phrasing
and the 64-record / 16-trait PACK-EXPAND-007 snapshot phrasing while stating
the current 184-record / 46-trait totals, so earlier snapshot assertions
continue to pass unchanged.

## What the 038 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_038.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 144 to 184
   records and from 36 to 46 trait slugs (scoped to suffix ≤ 184 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 145–184
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/ipgri2004.json`); all IDs and local codes are
   unique and new slugs end in `-2004`.
2. **Pre-existing records and source byte-unchanged** — all 144 pre-038
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `2004`, `licence_status: unverified`, `redistribution_allowed: false`, the
   recorded title/URL and the PDF SHA-256 locator; the baseline records the
   exact PDF SHA-256 re-verified on 2026-12-24, the local CO workbook absence,
   direct-to-main foundation metadata and legacy metadata disclosure
   (including records 145–184 using `-2004-` and accessed `2026-12-24`).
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
   lists ([1,2] for 7.3.5; [0,1] for 7.3.6; [1,2,3,4] for 7.3.7 and 7.4.4;
   [1,2,3,4,99] for 7.4.1 with 99 other specified in descriptor 7.8 Remarks;
   [1,2,3] for 7.4.6); ordinal 7.4.2 uses printed states [0,3,5,7] with value
   meanings glabrous, weak or sparse, medium, strong or profuse; continuous
   7.3.9 uses `cm` with `minimum: 0`, no stored `maximum` and no allowed-value
   lists; integer 7.3.11 uses unit `secondary branches per plant`, `minimum: 0`,
   no stored `maximum` and no allowed-value lists.
6. **Scope stages and anatomy** — `onset of flowering` is present for 7.4.1
   and `beginning of flowering` for 7.4.4 per the printed lines; no `stage`
   key is present for the other eight because the source prints no stage for
   them; anatomy values match the printed organ/scope for all ten descriptors.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions including a per-study declaration requirement; tests
   check descriptor-specific caveats: 7.3.5 section height/plane, fresh or
   dried state, nominal two-state scale and no stage; 7.3.6 fasciation
   definition/threshold, nominal binary and distinctness from 7.3.5/7.3.7/7.3.8;
   7.3.7 node series, mixed rule, mixed as category and distinctness from
   7.4.4; 7.3.9 printed 10-distance/five-branch average, endpoints,
   preamble-mean reconciliation, no conversion and no stage; 7.3.11 no branch
   definition, integer count and unit, distinctness from 7.3.10; 7.4.1 onset
   of flowering, not apex/not physiological maturity, 99 handling and only main
   colours listed; 7.4.2 ventral surface of bottom leaves, Fig. 10, ordinal
   [0,3,5,7], no interpolation and no stage; 7.4.3 shared heading with 7.3.4,
   Fig. 7, nominal [1,2,3], distinct from amount scores and no stage; 7.4.4
   upper half of main stem at beginning of flowering, mixed as category, Fig.
   11 and distinctness from stem branching; 7.4.6 mid-blade cross-section,
   Fig. 13, adaxial/abaxial orientation and no stage.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 4,034-record
   and 158-source post-038 snapshot (append-only).
9. **Pack report, locks and docs** — report total, preserved `coverage_domains`
   (all ten new traits map to existing `morphology`; 037's `seedling` and
   `roots` remain), new unresolved items (including section 7.3 completeness,
   scale semantics, stage/method gaps, legacy metadata, no local sesame
   workbook, remaining manual descriptors) and validation note match; every
   lock hash matches the current file and earlier lock values are unchanged;
   README records the 038 mission, earlier pack history and 184-record /
   46-trait total; crosswalk records all ten descriptor entries with
   no-local-CO-index language and no mapping accepted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2004
  sesame manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded. Figures 7–11 and 13 were
  cited by reference only, not reproduced or image-analysed.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Remaining manual descriptors (7.4.7–7.4.22 beyond 7.4.6, including leaf
  dimensions, glands, angle and petiole characters; section 7.5 inflorescence;
  remaining 7.6 capsules; 7.7.1/7.7.3–7.7.5 seed characters; evaluation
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
