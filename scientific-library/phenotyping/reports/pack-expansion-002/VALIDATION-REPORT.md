# PACK-EXPAND-002 validation report

All commands run on `main` after the four crop commits (final pack state at
cassava commit `a6c842b`, plus the consolidation test file). Actual output
recorded verbatim (tail lines); full runs exit 0.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every crop commit (sweetpotato, potato incl. stem-pigmentation v2,
yam, cassava incl. DM% v2 + derivations) — PASS each time, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 85 tests in 6.377s — OK
(includes 6 new tests in test_pack_expand_002.py; Wave-1 baseline was 79)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK):

| Suite | Tests | Result |
|---|---:|---|
| external-sources/wheat-co321 | 5 | OK |
| external-sources/planteome-releases | 14 | OK |
| external-sources/crop-ontology-workbooks (registry) | 5 | OK |
| external-sources/maize-co322 | 5 | OK |
| external-sources/cotton-co358 | 14 | OK |
| external-sources/sainfoin-co369 | 3 | OK |

## New test file: validation/test_pack_expand_002.py (6 tests)

- `test_counts_and_id_continuity` — sweetpotato/potato/yam: 64/68/64 record
  files, 16 distinct trait slugs each; cassava: 51 files, 10 distinct trait
  slugs; ID suffix sets exactly 1..64 / 1..43 (cassava); report
  `records_candidate` and locks match files byte-for-byte (SHA-256 recomputed).
- `test_v1_identity_vs_wave4_and_no_duplicates` — live v1 (id,version) sets
  equal the Wave-4 RECORD-QUALITY-MATRIX rows per pack; (id,version) pairs
  unique; local_codes unique within each version.
- `test_preexisting_content_unchanged` — every pre-existing record file
  (73 files: sp/po/yam v1 16 each; cassava v1 + Batch-M HI-v2/aboveground/
  HI-derivation 25) hashes to its lock value at start commit `7cbf7e8`.
  This covers the cassava v1 subset and Batch-M v2/aboveground/derivation
  records whose IDs exceed 16.
- `test_new_records_sound` — new/v2 records: status candidate, no
  review/approval fields, source licence unverified + redistribution false,
  locator carries the pack SHA (89df4cf4… / fa60475b… / 020dda38… /
  314c5aec…; cassava DM v2 also carries f93780e1…), refs resolve, categorical
  scales have allowed_values, numeric scales have units, v2 predecessor links.
- `test_potato_stem_v2_completion` — v2 scale allowed_values [1..7,99] vs
  v1 truncated [1,2,3] (v1 untouched).
- `test_cassava_sg_derivations` — formulas exactly `158.3 * sg - 142` and
  `112.1 * sg - 106.4`; SG 1.10 → DM 32.13%, starch 16.91% (evaluated);
  Wa/(Wa−Ww) fraction example Wa=5.0, Ww=0.4545 → SG≈1.10 → same outputs;
  missing SG → not-computable (simulated engine returns None);
  Wa==Ww zero denominator raises (SG not computable);
  derivation input refs point at the SG variable; DM output is the v2
  variable; pre-existing HI derivation formula intact.

## Source SHA re-verification (2026-12-14, this wave)

| Source | Bytes | SHA-256 recomputed | Pack locator | Result |
|---|---|---|---|---|
| sweetpotato key descriptors | 136002 | 89df4cf4fcc14620ffb197775f91dea5bb9e6df54a54c09a6b20b2a45e2e0a52 | same (SOURCE-FETCH-002) | MATCH |
| potato key descriptors | 95164 | fa60475b612ac9b507acf84e7bd638c9f0d57023398f224975f45a0931940975 | same | MATCH |
| yam descriptors 1997 | 313955 | 020dda38c60933e774302dd47fe708ab72e9940a5dbd26209e51495dcec18223 | same | MATCH |
| cassava key descriptors | 52000 | f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759 | same | MATCH |
| cassava Fukuda et al. 2010 | — | could not recompute: CGSpace item 10568/88053 is Limited Access / metadata-only; bundles endpoint returns only LICENSE for anonymous; no mirror (CassavaBase FTP, OpenAlex/Unpaywall/AGRIS/archive.org/assistant search engines) yielded bytes | 314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1 (PACK-HARDEN-002 retrieval 2026-12-12) | NOT REVERIFIED — see HANDOFF |

All descriptor states printed pages were re-read from the re-fetched PDFs
(sweetpotato printed pp.2-7; potato pp.1-5; yam characterization printed
pp.23-24, 27, 29, 37-39) before encoding.

## GitHub Actions

Final-SHA Actions result is recorded with the mission handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
