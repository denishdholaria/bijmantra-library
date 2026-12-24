# PACK-EXPAND-042 validation report

**Mission:** PACK-EXPAND-042 — sesame remaining inflorescence and capsule
descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `cbb633323b3b9b2dea5dbda0aa8ec93c01accdc0`.
**Research date:** 2026-12-24.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 042 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_042.py` | **OK** — 9 tests |
| Targeted earlier and 042 tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_007.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_022.py scientific-library/phenotyping/validation/test_pack_expand_023.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_036.py scientific-library/phenotyping/validation/test_pack_expand_037.py scientific-library/phenotyping/validation/test_pack_expand_038.py scientific-library/phenotyping/validation/test_pack_expand_039.py scientific-library/phenotyping/validation/test_pack_expand_040.py scientific-library/phenotyping/validation/test_pack_expand_041.py scientific-library/phenotyping/validation/test_pack_expand_042.py` | **OK** — 117 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 374 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-042.json` | **0 defects**; 4,194 records, 158 sources, 4,194 unique ID/version pairs, 45 packs; all locks verified; minimum pack records 64; sesame 344/344 locks verified |
| Source PDF hash verification | `sha256sum /tmp/opencode/manuals/sesame.pdf` | **MATCH** — `b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9` |
| Source 01 hash | `sha256sum scientific-library/phenotyping/crops/sesame/0.1.0/sources/ipgri2004.json` | **UNCHANGED** — `4959e87dce17e3afc120249ecf249c10e45a4777ad27f982af71e55ec0a969cd` |
| Local CO workbook registry check | `ls scientific-library/resources/CO_*.xlsx \| wc -l` | 38 workbooks; none for sesame/Sesamum — crosswalk index absent (not searched) |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

No earlier test file, record file, expected SHA-256, embedded lock hash, or
baseline value for earlier missions was modified or deleted for this mission.
The sesame README retains earlier snapshot phrasings so earlier assertions
continue to pass unchanged: `304 records` / `76 source-specific` (now in the
PACK-EXPAND-041 history bullet), `264 records` / `66 source-specific`,
`224 records` / `56 source-specific`, `184 records` / `46 source-specific`,
`144 records` / `36 source-specific`, `104 records` / `26 source-specific`
and the current `344 records` / `86 source-specific` totals, while preserving
earlier mission history text and the candidate-only, no-mapping notices. The
full phenotyping suite, including `test_pack_expand_041.py`, passes unchanged.

## What the 042 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_042.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 304 to 344
   records and from 76 to 86 trait slugs (scoped to suffix ≤ 344 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 305–344
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/ipgri2004.json`); all IDs and local codes are
   unique and new slugs end in `-2004`.
2. **Pre-existing records and source byte-unchanged** — all 304 pre-042
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `2004`, `licence_status: unverified`, `redistribution_allowed: false`, the
   recorded title/URL and the PDF SHA-256 locator; the baseline records the
   exact PDF SHA-256 re-verified on 2026-12-24, the local CO workbook absence,
   direct-to-main foundation metadata and legacy metadata disclosure
   (including records 01–16, 17–64, 65–104, 105–144, 145–184, 185–224, 225–264,
   265–304 and 305–344 conventions).
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected descriptor/name/printed-page locator (7.6.7 on
   printed p.43), release string and accessed date `2026-12-24`, contains no
   review/approval wording anywhere in its JSON, uses *Sesamum indicum L.*
   scope with the trait-specific domains and anatomy, and resolves variable
   chains to trait/method/scale records with the same local-code base and
   namespace, with `experimental_verification: none`, `comparability:
   insufficient evidence` and `documentation_level: D2`.
5. **Scale semantics and units** — nominal scales preserve printed state
   lists ([0,1] for 7.5.19; [1,2,99] for 7.5.20; [0,1] for 7.5.21; [1,2] for
   7.6.3 and 7.6.5; [1,2,3,4] for 7.6.4 as shape classes; [1,2,3] for 7.6.7);
   ordinal scales preserve printed states [1,2,3] for 7.5.22 (relative
   stigma-position classes with value meanings) and [0,3,5,7] for 7.6.6
   (glabrous, weak or sparse, medium, strong or profuse with value meanings);
   continuous 7.5.18 uses `mm` with `minimum: 0`, no stored `maximum`, no
   allowed-value list and the printed measurement wording.
6. **Scope stages and anatomy** — no `stage` key is present for any of the
   ten descriptors because none is printed; anatomy values match the printed
   organ/scope for all ten descriptors.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions including a per-study declaration requirement; tests
   check descriptor-specific caveats: 7.5.18 longest-lip rule/endpoints/tube
   inclusion and preamble reconciliation; 7.5.19 foveola definition, Fig. 18
   and nominal presence/absence caveat; 7.5.20 three colour states, 99-other
   and distinctness; 7.5.21 gland boundary, nominal no-count caveat and
   distinctness; 7.5.22 printed cross-reference (4.2.6), positional ordinal
   classes not mm and no equal intervals; 7.6.3 printed cross-reference
   (4.2.15), class labels not numeric carpel counts and distinctness; 7.6.4
   printed cross-reference (4.2.14), middle-of-main-stem scope, Fig. 19,
   nominal classes not ordered size, bicarpellate-only restriction and no
   stage asserted; 7.6.5 Fig. 20, multicapsular capsule-count instruction and
   nominal binary caveat; 7.6.6 printed cross-reference (4.2.16), Fig. 6/10,
   ordinal no-intermediate-code caveat and distinctness; 7.6.7 Fig. 7,
   nominal no-length-measurement caveat and distinctness.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 4,194-record
   and 158-source post-042 snapshot (append-only).
9. **Pack report, locks and docs** — report total, preserved `coverage_domains`
   (existing domains; earlier domains remain), new unresolved items
   (including section 7.5 completion through 7.5.22, capsule progress through
   7.6.7 and remaining 7.6.9–7.6.12/7.6.14–7.6.15, scale semantics, stages and
   method gaps, legacy metadata, no local sesame workbook, remaining manual
   descriptors) and validation note match; every lock hash matches the
   current file and earlier lock values are unchanged; README records the 042
   mission, earlier pack history and 344-record / 86-trait total; crosswalk
   records all ten descriptor entries with no-local-CO-index language and no
   mapping accepted.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2004
  sesame manual was read from the verified local copy; only paraphrases with
  descriptor and printed-page locators are recorded. Figures were cited by
  reference only (Fig. 18 p.40; Fig. 19 and Fig. 20 p.42; Fig. 6 and Fig. 7
  p.31; Fig. 10 p.33), not reproduced or image-analysed.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Remaining manual descriptors (7.6.9–7.6.12, 7.6.14–7.6.15; 7.7.1, 7.7.3–7.7.5
  seed characters; evaluation 8.2.2/8.2.4/8.2.5/8.3.2/8.3.3; and sections
  9–14) were not encoded.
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
