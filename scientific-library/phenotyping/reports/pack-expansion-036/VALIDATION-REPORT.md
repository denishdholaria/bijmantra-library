# PACK-EXPAND-036 validation report

**Mission:** PACK-EXPAND-036 — bambara groundnut characterization, quality, abiotic-stress and ploidy descriptors.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `25ca3dddb8477b391168d678a87f65a6a53f1497`.
**Research date:** 2026-12-24.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 036 regression tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_036.py` | **OK** — 9 tests |
| Targeted earlier tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_001.py scientific-library/phenotyping/validation/test_pack_expand_004.py scientific-library/phenotyping/validation/test_pack_expand_014.py scientific-library/phenotyping/validation/test_pack_expand_015.py scientific-library/phenotyping/validation/test_pack_expand_020.py scientific-library/phenotyping/validation/test_pack_expand_021.py scientific-library/phenotyping/validation/test_pack_expand_022.py scientific-library/phenotyping/validation/test_pack_expand_030.py scientific-library/phenotyping/validation/test_pack_expand_031.py scientific-library/phenotyping/validation/test_pack_expand_032.py scientific-library/phenotyping/validation/test_pack_expand_033.py scientific-library/phenotyping/validation/test_pack_expand_034.py scientific-library/phenotyping/validation/test_pack_expand_035.py scientific-library/phenotyping/validation/test_pack_expand_036.py` | **OK** — 105 tests |
| Repository validator | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations |
| Phenotyping test suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py'` | **OK** — 320 tests |
| Knowledge-operations suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests -p 'test_*.py'` | **OK** — 28 tests |
| CO ingestion suite | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `PYTHONDONTWRITEBYTECODE=1 python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-036.json` | **0 defects**; 3,954 records, 158 sources, 3,954 unique ID/version pairs, 45 packs; 3,954/3,954 locks verified; minimum pack records 64 |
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
PACK-EXPAND-022 snapshot phrasing and the 144-record / 36-trait
PACK-EXPAND-035 snapshot phrasing while stating the current 184-record /
46-trait totals, so earlier snapshot assertions continue to pass unchanged.

## What the 036 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_036.py` adds nine
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 144 to 184
   records and from 36 to 46 trait slugs (scoped to suffix ≤ 184 for
   append-only tolerance); the 40 new records occupy ID/file suffixes 145–184
   with no gaps; the ten new slugs are exactly the selected descriptors and
   each has one trait, method, scale and variable record; the source list
   stays at one source (`sources/01-source.json`); all IDs and local codes are
   unique and new slugs end in `-2000`.
2. **Pre-existing records and source byte-unchanged** — all 144 pre-036
   record files still match the SHA-256 captured before generation, those
   earlier hashes remain unchanged in the lock file, and source 01 matches
   its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `2000 (revision of IBPGR/IITA/GTZ 1987)`, `licence_status: unverified`,
   `redistribution_allowed: false`, the recorded title/URL and the PDF
   SHA-256 locator; the baseline records the exact PDF SHA-256, 163-row CO
   workbook metadata, direct-to-main foundation metadata and legacy metadata
   disclosure (including records 145–184 using `-2000-` and accessed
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
5. **Scale semantics and units** — nominal scales preserve printed state
   lists ([1,2,3] for 7.1.5; [0,1] for 7.2.4; 1–12 plus 99 for 7.4.2.2; 1–19
   plus 99 for 7.4.2.3); continuous scales have `minimum: 0`, no stored
   `maximum` and no allowed-value lists, preserving `mm` for 7.2.3 and literal
   `% DW` for 8.3.2/8.3.3; ordinal stress scales use printed states
   [1,3,5,7,9] with the section 9 susceptibility descriptors; integer 13.2
   ploidy uses minimum 1, no stored maximum, unit `x (ploidy level)` and no
   closed state list, with the open `2x, 3x, 4x, etc.` examples and label
   mapping disclosure.
6. **Scope stages and anatomy** — no `stage` key is present for 7.1.5,
   7.2.3, 7.2.4, 7.4.2.2, 8.3.2, 8.3.3, 9.1, 9.2 or 13.2 because the source
   prints no stage for them; 7.4.2.3 carries `within two months after harvest`
   with the source wording caveat; anatomy values match the printed
   organ/scope for all ten descriptors.
7. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions including a per-study declaration requirement; tests
   check descriptor-specific caveats: 7.1.5 no photoperiod treatment/protocol;
   7.2.3 sample ambiguity, endpoints and no explicit stage; 7.2.4 no stage,
   lighting, colour reference or either/both rule; 7.4.2.2 no timing line,
   no Munsell codes, combined background/eye encoding; 7.4.2.3 two-month
   wording, no start point/pattern boundary rules, combined background/eye/
   pattern encoding; 8.3.2/8.3.3 no printed analytical method or dry-weight
   determination and literal % DW; 9.1/9.2 artificial/natural condition
   requirement, susceptibility direction, no inversion/averaging or pooling;
   13.2 no printed assay/tissue/bounds, integer x representation and open
   examples.
8. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,954-record
   and 158-source post-036 snapshot (append-only).
9. **Pack report, locks and docs** — report total, `coverage_domains`
   (including newly added `physiology` and `abiotic-stress`), new unresolved
   items (including all CO candidate IDs, conflicts and non-matches) and
   validation note match; every lock hash matches the current file and earlier
   lock values are unchanged; README records the 036 mission, earlier pack
   history and 184-record / 46-trait total; crosswalk records all CO_366
   candidate lookups, non-candidates, conflicts and candidate-only/no-mapping
   language.

## What was not done

- No source PDF, table, figure or long quotation is committed. The 2000
  bambara groundnut manual was read from the verified local copy; only
  paraphrases with descriptor and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- Remaining manual descriptors (including 13.1 chromosome number, 13.3
  meiosis chromosome associations, 13.4 other cytological characters, section
  14 identified genes, section 10 biotic stress susceptibility, passport /
  management / site sections, and biochemical/molecular marker sections) were
  not encoded.
- No CO mapping or equivalence was accepted; the tracked local CO_366 workbook
  was inspected for candidate cross-references only, and all candidates
  require human review.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that grouped states or measurement protocols are
suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
