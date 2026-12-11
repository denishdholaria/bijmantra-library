# Maize Crop Ontology CO_322 — source intake (Mission 047)

**Status: candidate source evidence only. No scientific, terminology, rights, or publication approval.**
Follows the CO358-001 intake pattern. Supplements, never overwrites, the maize pack
(`crops/maize/0.1.0/`, Mission 046 v2 merged). No crop records, locks or application code changed.

## Pinned source

- User-supplied file `CO_322.xlsx` (outside repo, `resources/`), SHA-256
  `24107940…0af`, 97,614 bytes; worksheet “Template for submission”, 368 variables, 47 columns.
- Institutions: CIMMYT 347 rows, GxE 4, blank 17. Statuses: unspecified 360, obsolete 8.
  Blank status = *unknown*, not active. 0 conflicting definitions under reused IDs.
- Candidate-row method refs are the DTMA 2009 CIMMYT drought-phenotyping protocol. Release/edition of these
  bytes is **not verified**; portal CC BY 4.0 declaration does not certify this snapshot — rights review required.
  Workbook binary **not** checked in. `variables.tsv.gz` is an ID-only deterministic index
  (decompressed SHA-256 `b33d71f0…a2680`, compressed `e1fb5921…47d3f`); full text excluded.

## Reconciliation outcome (see `RECONCILIATION.md` / `candidate-reconciliation.json`)

All anthesis/silking/ASI candidates are **conditionally comparable, none exact**: CO_322 uses a
known-number subsample (N=20 inbred/hybrid, N=35 OPV, same time daily, DTMA) whereas pack v2 uses the
2016 manuals’ whole-plot eligible denominator. ASI (`CO_322:0000800`, DTS−DTA) is the closest candidate
but inherits the input-method condition. GDD variant is incompatible-scale. `reviewed_equivalent = 0`.

## Validation

```bash
python3 import_co322.py /path/to/CO_322.xlsx --verify
python3 -m unittest -v test_index
```
