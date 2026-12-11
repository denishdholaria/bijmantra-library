# Wheat Crop Ontology CO_321 — source intake (Mission 047)

**Status: candidate source evidence only. No scientific, terminology, rights, or publication approval.**
Follows the CO358-001 intake pattern. Supplements, never overwrites, the wheat pack
(`crops/wheat/0.1.0/`, Mission 045 v2 merged). No crop records, locks or application code changed.

## Pinned source

- User-supplied file `CO_321.xlsx` (outside repo, `resources/`), SHA-256
  `03664c69…b6688`, 281,201 bytes; worksheet “Template for submission”, 519 variables, 128 effective columns.
- Institutions: CIMMYT 498 rows, JIC 21. Statuses: unspecified 465, obsolete 54 (incl. “Obsolete/legacy”).
  Blank status = *unknown*, not active. 0 conflicting definitions under reused trait/method/scale IDs.
- Upstream portal declares CC BY 4.0 for crop ontologies; **this snapshot’s exact release/edition is not
  verified** (`exact_release_verified=false`). Rights steward decision still required before any republication
  beyond IDs/short paraphrase. The workbook binary is **not** checked in; reproduction needs a byte-matching copy.
- `variables.tsv.gz`: deterministic ID index (row, variable/trait/method/scale IDs, verbatim status + bucket,
  three class labels). Decompressed SHA-256 `074027b2…b206a`, compressed `22b827f1…1554`. Copyrighted full text excluded.

## Reconciliation outcome (see `RECONCILIATION.md` / `candidate-reconciliation.json`)

Heading candidates exist and corroborate CIMMYT (Pask 2012 ref) — but CO counts **days from sowing**
(pack: DAE) and labels its anthesis **DS65** while pack is **GS61**. Verdicts: 2 conditional (heading),
1 incompatible (ordinal), 1 incompatible (thermal), 2 label-similarity-only (anthesis, blocking conflict),
1 incompatible (thermal). `reviewed_equivalent = 0`.

## Validation

```bash
python3 import_co321.py /path/to/CO_321.xlsx --verify   # with byte-matching workbook
python3 -m unittest -v test_index                        # offline, committed index only
python3 ../../validation/validate.py                     # (repo validator, unaffected)
```
