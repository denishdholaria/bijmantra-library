# Mission 047 — Handoff: CO_321/CO_322 pinned intake + wheat/maize reconciliation candidates

**Candidate research only. No exact mapping, approval, or pack-record change is claimed.**

## What was done
User-supplied Crop Ontology workbooks in `resources/` (outside repo) were pinned by SHA-256 following the
CO358-001 pattern: stdlib-only importers, deterministic ID-only `variables.tsv.gz` indexes, manifests with
all approvals `false`, workbooks **not** checked in. Wheat: 519 vars / 354 traits / 365 methods / 139 scales
(465 unspecified, 54 obsolete). Maize: 368 / 212 / 261 / 85 (360 unspecified, 8 obsolete). 0 definition conflicts.

## Scientific result
- **Wheat:** CO heading variables corroborate CIMMYT DS55 logic, but count days from sowing (pack: DAE) →
  conditional. CO anthesis is labelled **DS65** vs pack GS61 → label-similarity only, **blocking conflict**.
- **Maize:** CO (DTMA 2009) variables agree on 50% events and `ASI=DTS−DTA`, but use an N=20/35 subsample
  at fixed time vs pack whole-plot denominator → all conditional, ASI closest. GDD/ordinal/thermal variants incompatible.
- 13 candidates total (7 wheat, 6 maize), `reviewed_equivalent=0`. See each dir’s `RECONCILIATION.md`.

## Validation (2026-12-11, branch base main @ `7e34c5d`)
- `import_co321.py/co322.py --verify` with byte-matching workbooks: **verified**
- Offline tests: wheat-co321 **5 OK**, maize-co322 **5 OK**
- Repo validator **PASS** (18 packs); phenotyping suite **52 OK**; knowledge-operations **28 OK**;
  pre-existing CO358 tests **14 OK** (unaffected); new wheat/maize index+reconciliation tests **5+5 OK**.
  Packs untouched, so validator behaviour is unchanged apart from the new merged 045/046 tests.

## Remaining gates
Exact CO release/edition of the supplied bytes unverified; item-level CC BY rights review pending;
reviewer Q-W1/Q-W2, Q-M1/Q-M2 must be ruled before any mapping is promoted. Other `resources/CO_*.xlsx`
workbooks (36 more) remain unpinned — intake them one ontology at a time under their own missions, as with CO358.
