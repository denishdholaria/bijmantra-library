# GSS-013 — Validation report

```
python3 scientific-library/seed-standards/missions/gss-013/scripts/build_gss013.py
python3 scientific-library/seed-standards/missions/gss-013/scripts/validate_gss013.py
```

Result at base `25ad208b2d8ca6af800a64c59f9b78a282da0fe7` (15 December 2026):

```
records=66 numeric=27
GSS-013 validation: 2164 checks, 0 failures, 0 warnings
RESULT: PASS (candidate validation only; not approval)
```

## Proved

- 66 records, unique IDs/keys, complete required fields, controlled operators, explicit denominators, null method/effective fields (unknown ≠ zero), candidate status.
- **Coverage:** every General Standards section I–XXXIII maps to ≥1 record (validator-derived from `source_section`).
- **Traceability per record:** India transcription + printed-text files exist; printed page within the file's frontmatter `source_pages`; printed-text page marker present; section/row token present in transcription; numeric values (27) present in transcription (incl. formatting variants such as `20,000`, `99.00`, `5,00 gm`).
- **Applicability:** every `applies_to_gss011_crops` entry is a real GSS-011 crop; genetic-purity routing resolves; all 16 appendices dispositioned with resolving record references.
- Discrepancies D-GSS013-01…07 contiguous and referenced correctly.
- Scope guard: changes confined to `missions/gss-013/`.

## Limits

Token-presence checks prove values/sections exist in the transcription, not cell-level table semantics (genetic-purity table read as printed rows). §XVII tolerance direction, quintal conversion and hybrid-maize purity sourcing remain open discrepancies regardless of this pass.
