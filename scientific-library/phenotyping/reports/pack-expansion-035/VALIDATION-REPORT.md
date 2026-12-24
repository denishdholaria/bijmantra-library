# PACK-EXPAND-035 validation report

**Mission:** PACK-EXPAND-035 — bambara groundnut yield, seed-dimension and quality descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `10db5d748d67592c331e622d3d1766d451bc7aa2`.
**Research date:** 2026-12-24.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 035 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_035.py` | **OK** — 9 tests |
| Targeted earlier tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_001.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_022.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_031.py scientific-library/phenotyping/validation/test_pack_expand_032.py scientific-library/phenotyping/validation/test_pack_expand_033.py scientific-library/phenotyping/validation/test_pack_expand_034.py` | **OK** — 87 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 311 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-035.json` | **0 defects**; 3,914 records, 158 sources, 3,914 unique ID/version pairs, 45 packs; 3,914/3,914 locks verified; minimum pack records 64 |
| Source hash verification | `sha256sum /tmp/opencode/manuals/bambara.pdf` | **MATCH** — `711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9` |
| CO_366 workbook hash | `sha256sum scientific-library/resources/CO_366.xlsx` | **MATCH** — `94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe` |
| Source 01 hash | `sha256sum scientific-library/phenotyping/crops/bambara-groundnut/0.1.0/sources/01-source.json` | **UNCHANGED** — `d9557400c7559710ff5768cbfdf685742b8833a0c164e8769c07fac4c97fac68` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## Earlier tests changed for append-only growth

No earlier test file, record file, expected SHA-256, embedded lock hash,
baseline value or validation coverage was modified or deleted for this
mission. The bambara groundnut README retains the 104-record / 26-trait
phrasing from the PACK-EXPAND-022 snapshot (as well as the 16-record /
4-concept original-pack history) while stating the current 144-record /
36-trait totals, so earlier snapshot assertions continue to pass unchanged.

## What the 035 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_035.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 104 to 144
   records and from 26 to 36 trait slugs (scoped to suffix ≤ 144 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 105–144
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/01-source.json`); all IDs and local codes are
   unique and new slugs end in `-2000`.
2. **Pre-existing records and source byte-unchanged** — all 104 pre-035
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `2000 (revision of IBPGR/IITA/GTZ 1987)`, `licence_status: unverified`,
   `redistribution_allowed: false`, the recorded title/URL and the PDF
   SHA-256 locator; the baseline records the exact PDF SHA-256, 163-row CO
   workbook metadata, direct-to-main foundation metadata and legacy metadata
   disclosure (including records 105–144 using `-2000-` and accessed
   `2026-12-24`).
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256, expected descriptor/name/page locator, release string and
   accessed date `2026-12-24`, contains no review/approval wording anywhere in
   its JSON, uses *Vigna subterranea* scope with the trait-specific domain and
   anatomy, and resolves variable chains to trait/method/scale records with
   the same local-code base and namespace, with
   `experimental_verification: none`, `comparability: insufficient evidence`
   and `documentation_level: D2`.
5. **Scale semantics and units** — all ten scales are continuous with
   `minimum: 0`, no stored `maximum` and no `allowed_values`, preserving
   literal units: `d`, `mm`, `1/100 mm`, `%`, `seeds per pod`, `g/m2`,
   `% DW`. Descriptions carry the printed timing/sample sizes and explicit
   minimum/no-maximum language; seeds per pod is flagged as a count-derived
   continuous mean that may be fractional; shell thickness notes the unit is
   not converted; yield notes `g/m2` is literal; shelling percentage notes
   formula/moisture protocol unstated; protein notes dry-weight and analytical
   method unstated.
6. **Scope stages and anatomy** — 8.1.14, 8.2.8 and 8.3.1 carry no `stage`
   key because the source prints no stage; 8.2.1–8.2.4, 8.2.6, 8.2.9 and
   8.2.10 carry `within two months after harvest`; anatomy values match the
   printed organ/scope for all ten descriptors.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions including a per-study declaration requirement; tests
   check the descriptor-specific caveats: 8.1.14 no printed maturity
   definition/proportion/planting-or-emergence baseline and distinctness from
   7.2.1/7.2.2; 8.2.1/8.2.2 no printed axes/endpoints, beak/shell inclusion,
   widest point, instrument, hydration or selection/rounding; 8.2.3 literal
   1/100 mm not converted (equals 10 micrometres), no shell position; 8.2.4
   12% moisture/10-pod timing but no formula/denominator/pooling/moisture
   protocol and 0–100 proportion semantics disclosed without inventing a
   source maximum; 8.2.6 10-pod average and fractional count mean, no seed
   definition; 8.2.8 dried-seed 12% moisture basis, no harvest area/plot
   size/drying/shelling status/cleaning/replication and no silent conversion;
   8.2.9/8.2.10 10-seed average, no axis/hilum/hydration/instrument; 8.3.1
   literal % DW, no analytical method/conversion factor/sample preparation/
   dry-weight determination or stage.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,914-record
   and 158-source post-035 snapshot (append-only).
9. **Pack report, locks and docs** — report total, `coverage_domains`, new
   unresolved items (including all CO candidate IDs, conflicts and non-matches)
   and validation note match; every lock hash matches the current file and
   earlier lock values are unchanged; README records the 035 mission, earlier
   pack history and 144-record / 36-trait total; crosswalk records all CO_366
   candidate lookups, non-candidates, conflicts and candidate-only/no-mapping
   language.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2000
  bambara groundnut manual was read from the verified local copy; only
  paraphrases with descriptor and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Remaining manual descriptors (including 7.1.5, 7.2.3, 7.2.4, 7.4.2.2,
  7.4.2.3, 8.3.2, 8.3.3, 9.1/9.2 and multi-state/marker sections) were not
  encoded; 8.2.5 was already present at suffix 61.
- No CO mapping was accepted; the tracked local CO_366 workbook was inspected
  for candidate cross-references only, and all candidates require human
  review.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that grouped states or measurement protocols are
suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
