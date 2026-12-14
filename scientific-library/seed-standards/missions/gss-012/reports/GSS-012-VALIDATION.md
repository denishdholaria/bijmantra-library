# GSS-012 — Validation report

```
python3 scientific-library/seed-standards/missions/gss-012/scripts/build_gss012.py
python3 scientific-library/seed-standards/missions/gss-012/scripts/validate_gss012.py
```

Result at base `697c2788d380d7d4f15904ed8661a716baf5bc5f` (14 December 2026):

```
instruments=8 referenced=4 overlays=18 discrepancies=10
GSS-012 validation: 135 checks, 0 failures, 0 warnings
RESULT: PASS (candidate validation only; not regulatory/legal approval)
```

## Proved

- All GSS-012 JSON parses; 8 instruments with unique IDs and unique SHA-256 (the duplicated 2018 listing is one instrument counted once), CDN URLs, file numbers/dates/pages.
- 4 referenced-not-retrieved instruments registered; every instrument `references` entry resolves to a registered ID.
- 18 overlays with unique IDs resolve to registered instruments (plus the named 2013 base); screen additions appear in modified lists; wheat overlay encodes the annexure's deletion (1.8s) and additions (2.2s, 2.4s); cotton negative check present.
- 2022 "old" screen values match the India Appendix VII transcription on `main` (`1.80 s, 2.10 s, 2.30 s`; `6.40 r, 7.00 r`; paddy rows).
- Applicability: every finding's superseded list is empty as summarised ("0 of 104"); every referenced `GSS011-IN-*` ID exists in the GSS-011 canonical file.
- Discrepancies D-GSS012-01…10 contiguous; every D-ID referenced in overlays/applicability resolves.
- Scope guard: no changed files outside `missions/gss-012/` (deterministic aggregate check).

## Limits

Hashes/URLs attest to the retrieved scans as read on 2026-12-14; re-download can re-verify. Validation cannot prove central-chain completeness, legal effect, or that scanned-image readings (single-reader) are error-free — independent regulatory review remains the gate, and D-GSS012 items stay open regardless of this pass.
