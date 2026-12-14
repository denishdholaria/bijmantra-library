# GSS-011 — Validation report

Command (repository root):

```
python3 scientific-library/seed-standards/missions/gss-011/scripts/validate_gss011.py
python3 scientific-library/seed-standards/missions/gss-011/scripts/build_gss011.py   # regeneration check
```

Result at base `4bd063e081867fff8f0b7fc9496fc4c8762d0a02` (run 14 December 2026):

```
canonical=104 counts={'wheat': 33, 'hybrid_maize': 20, 'cotton_conventional': 23, 'cotton_hybrid': 28}
legacy_entries=59
pdf_sha256=fdaa3db625c6bc17d2f7cf2f6bc3daf7875bd16fcc345e7865ec2d911c668c33
GSS-011 validation: 5238 checks, 0 failures, 1 warnings
  WARN pre-existing untracked __pycache__ excluded (not GSS-011)
RESULT: PASS (candidate validation only; not scientific/regulatory approval)
```

## What the validator actually proves

- All four GSS-011 JSON artefacts parse; canonical IDs/semantic keys unique; required fields present; controlled operator/phase/crop values only (crop allowlist = owner scope).
- Every record: candidate status, unverified current legal effect, null effective dates, explicit method-not-established status, explicit denominator/basis, restricted-evidence rights flag.
- Traceability per record: India transcription and printed-text files exist; printed page within transcription `source_pages`; `===== page N =====` marker in printed-text; row label and numeric value present in the transcription text.
- Legacy coverage recomputed independently from GSS-001/002/003/004/005 registers: exact set equality with the 59 reconciliation entries; all canonical/discrepancy references resolve; not-extracted (rice) entries carry no canonical IDs.
- Source PDF SHA-256 recomputed from disk and matched to registry.
- Working-tree scope guard: no changed files outside `missions/gss-011/` (pre-existing untracked `phenotyping/validation/__pycache__/` excluded and warned, untouched).

## Limits

Value-presence is textual (value token present in transcription), not a cell-level parse of every hand-rebuilt table; the conditional border-row table is validated as a preserved conditional record, not decoded into a function. Structural/provenance pass ≠ scientific correctness of interpretation, ≠ regulatory currentness (GSS-012), ≠ rights clearance. Independent seed-scientist, regulatory and rights review remain outstanding (0 approvals).
