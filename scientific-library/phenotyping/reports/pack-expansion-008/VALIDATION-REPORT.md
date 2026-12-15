# PACK-EXPAND-008 validation report

All commands run on `main` after the nine crop expansion commits
(`526eca6` rice … `241aa37` finger-millet), the claim-audit register, and
the consolidation test fixes noted below. Actual output recorded verbatim
(tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every per-crop expansion commit — PASS each time, before pushing.

## Claim-level audit (precondition, roadmap §6)

`CLAIM-AUDIT-008.json` (generator `build_claim_audit_008.py`, committed with
the rice commit) grades all 140 pre-existing trait records in the nine deep
packs by locator specificity (descriptor/characteristic/page numbering)
and in-locator ambiguity flags, carrying each pack's unresolved items
verbatim. Grades: supported_locator_complete 95, partially_supported
(locator partial) 27, partially_supported (ambiguity-flagged) 18.
Per pack — rice 16 complete; sorghum 8/3/4; pearl-millet 12/5/2;
groundnut 1/3/4; pigeonpea 8/0/1; wheat 7/1/0; maize 14/0/0; cotton
12/5/2; finger-millet 17/9/6 (complete/partial/flagged). Grade distribution
was used only to avoid duplicating/pooling ambiguous existing concepts;
no existing definition was graded as re-inspected here.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 117 tests — OK
(includes 5 new tests in test_pack_expand_008.py; Wave-7 baseline was 112)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17,
sainfoin-co369 3, plant-003-mapping-audit 4.

## Legacy test fixes (transparent, TDD-style)

Expanding wheat/maize exposed that `test_wheat_phenology_045` and
`test_maize_phenology_046` enumerated LIVE files against their base commit,
so additive records turned byte-identity checks into skips (2 skipped).
Both tests now enumerate BASE entries (preserving every original assertion
for base files; post-base additions are rights/format-checked without a
base comparison). After the fix both suites pass outright (wheat 10, maize
12) — i.e. all original wheat/maize records are verified byte-identical to
base `e10f45d`, and no original lock entry changed.

## New test file: validation/test_pack_expand_008.py (5 tests)

- `test_counts_and_id_continuity` — baseline/manifest/report/locks agree;
  new suffixes are exactly the contiguous range after each pack's
  pre-existing maximum; new local_codes disjoint from pre-existing codes
  (handles wheat/maize/finger-millet v1+v2 duplicate suffixes).
- `test_audit_covers_preexisting_traits` — CLAIM-AUDIT-008.json has 140
  rows and covers every pre-existing trait record (pack, id, version).
- `test_preexisting_content_unchanged` — every record file at start commit
  `8a56440` hashes to its embedded lock value (no v1/v2 record touched).
- `test_new_records_sound` — candidate, no review/approval, licence
  unverified/false, descriptor/characteristic/trait token + recomputed
  source SHA-256 in every locator, refs resolve, numeric scales carry
  units, ordinal/nominal scales carry allowed values.
- `test_maize_new_source` — maize has exactly 8 sources; source 8 is the
  1991 descriptor book with matching SHA-256, unverified/false.

## Source SHA re-verification (2026-12-15, this wave)

| Source | Bytes | SHA-256 recomputed | Pack locator | Result |
|---|---|---|---|---|
| Rice SES 5th ed. (pack source 1) | 1133079 | 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002 | same | MATCH |
| Sorghum descriptors 1993 (source 1) | 431432 | 0b0658debb61a5bc7026328f2e4813e806589cdd10a463a5a5dfa329815431a9 | same | MATCH |
| Pearl millet descriptors 1993, scanned (source 1) | 1252655 | 168954a31e09f04314ff3ae68ea28fd3829776eb2e1bbde38aa2e63fcb59b3a9 | same | MATCH |
| Groundnut descriptors 1992 original scan, CGSpace 10568/72881 (source 2 transcription link) | 1334099 | 725b8d421bc0779d93dd05d7f098f0bc4de348763498095f6828f20a145628f9 | same | MATCH |
| Groundnut rust/leaf-spot bulletin 1995 (source 3) | 1609698 | 7abf0719e7f7ce11bd68a038433debdabf689b7db76ead9df6a025380270e8fb | same | MATCH |
| Pigeonpea descriptors 1993 (source 2) | 319529 | d761300f5fe2f68b3b98e2de033b00ade9fdf3fe1468b0e0f3929620d9500812 | same | MATCH |
| Wheat UPOV TG/3/12 Rev. (source 2) | 1260630 | e6c1e9ef3555a210f6112fca8bc96952f08c4c755a86b6d9de680c7da52699cf | same | MATCH |
| Cotton UPOV TG/88/7 (source 1) | 1063786 | b155585d1326c0d1af8347194510012f63472b0161419d588e34eef34d494c5d | same | MATCH |
| Maize descriptors 1991, CGSpace 10568/72886 (NEW source 8) | 367105 | bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e | same | MATCH |
| Finger millet descriptors 1985 original scan (source 1 transcription link) | 961250 | 9066cc82871ddad0fe457a04dde3d408eeb942dcc536c0df4dccd5f9ac1f512e | same | MATCH |

Scanned books (pearl millet, groundnut, finger millet) were read via
rendered page images; printed pagination is cited in every locator.
Retrieval gaps recorded, no traits encoded from uninspected copies: CIMMYT
maize drought/heat manuals bot-walled (Anubis) on re-fetch; PPV&FRA portal
unreachable ("no healthy upstream") for maize/wheat/finger DUS PDFs;
pigeonpea 1981 disease bulletin (scanned) not image-read this wave.

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
