# PACK-EXPAND-009 validation report (Phase C-1)

All commands run on `main` after the six crop commits (`d612574` rice …
`1e97f70` wheat) and consolidation tests. Actual output recorded verbatim
(tail lines); full runs exit 0.

Phase C rule applied: every new trait carries an inspected primary protocol
(scale + sampling + conditions) quoted from a re-fetched/retained source.
Descriptor-list mentions without such a protocol are deferred/gaps in
DROPPED (generator + crop report), never encoded.

## validate.py

```
$ python3 scientific-library/phenotyping/validation/validate.py
PASS: 20 locked scientific fixtures, 2 synthetic examples, 45 independent candidate packs, 9 legacy mutations
NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.
(exit 0)
```

Run after every per-crop commit — PASS each time, before pushing.

## Unit suites

```
$ python3 -m unittest discover -s scientific-library/phenotyping/validation
Ran 121 tests — OK
(includes 4 new tests in test_pack_expand_009.py; Wave-8 baseline was 117)

$ python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
Ran 28 tests — OK

$ python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Ran 26 tests — OK
```

Registry / crop-specific suites (all OK): wheat-co321 5, planteome-releases
14, crop-ontology-workbooks (registry) 5, maize-co322 5, cotton-co358 17,
sainfoin-co369 3, plant-003-mapping-audit 4. Mission-045/046 suites pass
outright within the 121 (no skips).

## Wave-8 test adjustment (transparent)

`test_pack_expand_008.py` was scoped to pre-Wave-9 records (records marked
PACK-EXPAND-009 excluded from its era counts/audit/ID-continuity checks;
records_candidate now checked against the live manifest total). No Wave-8
assertion for pre-Wave-9 records was weakened — pre-existing lock hashes,
audit coverage, and Wave-8 suffix contiguity are still asserted exactly.

## New test file: validation/test_pack_expand_009.py (4 tests)

- `test_counts_and_id_continuity` — baseline/manifest/report/locks agree;
  new suffixes exactly the contiguous range after each pack's pre-Wave-9
  maximum; new local_codes disjoint from pre-existing codes.
- `test_prewave9_traits_audited_or_wave8` — every pre-Wave-9 trait record
  is in the Wave-8 claim audit or is a Wave-8 addition.
- `test_preexisting_content_unchanged` — every record file at start commit
  `cbe27c0` hashes to its embedded lock value.
- `test_new_records_sound` — candidate, no review/approval, licence
  unverified/false, locator token (descriptor/characteristic/trait/
  Table/printed) + recomputed source SHA-256, refs resolve, numeric scales
  carry units, ordinal/nominal scales carry allowed values.

## Source SHA re-verification (2026-12-15, this wave)

| Source | Bytes | SHA-256 recomputed | Pack locator | Result |
|---|---|---|---|---|
| Rice SES 5th ed. (source 1) | 1133079 | 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002 | same | MATCH |
| Sorghum insect screening manual 1992 (source 2) | 3208100 | b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585 | same | MATCH |
| Sorghum Grain Mold IB 72, 2006 (source 10) | 1199238 | cc9cf45609d0da778806a6783d656f8e9feabd7b0a4cda03557294c21644bee1 | same | MATCH |
| Pearl millet Ergot IB 24, 1988 (source 9) | 1108834 | 63c38461390f6fa43c148763692efa1fb0570e514dca99c82799470929751ad6 | same | MATCH |
| Pigeonpea diseases bulletin IB 9, 1981, scanned (source 6) | 2541351 | f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312 | same | MATCH |
| Groundnut rosette/LLS Frontiers 2022, HTML as retrieved (source 8) | 1366465 | 8b21657205f582a559238adf1802b4d881621bcb487b4fae7ebf362f34b32f25 | same | MATCH |
| Wheat CIMMYT field guide 2012 (source 1) | 4454908 | c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9 | same | MATCH |

Pigeonpea bulletin read via rendered page images (printed pagination
cited). Retrieval notes: sorghum insect manual first download timed out,
succeeded on retry; sorghum mold PDF via oar.icrisat.org/4942/1/ path
(oar7 host forbids). No source SHA transcription error found this wave.

## GitHub Actions

Final-SHA Actions result is recorded in the mission chat handoff (this
consolidation commit is pushed last; check the `main` run for its SHA).
