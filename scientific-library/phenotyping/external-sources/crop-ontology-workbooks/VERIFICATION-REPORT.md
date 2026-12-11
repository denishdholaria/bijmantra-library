# Mission 048 — Verification of the 38 supplied Crop Ontology workbooks

**Question:** Mission 047 left `exact_release_verified=false` and per-snapshot rights unverified for
CO_321/CO_322, and 36 further `resources/CO_*.xlsx` files unexamined. What can actually be verified?

**Answer in one line:** all 38 files are internally intact **2025-04-10 openpyxl exports** of Crop Ontology
data; 33 have a Planteome GitHub repo (32 with a latest release), 5 have none found; **none is byte-identical
to an upstream release artifact** (upstream publishes TD/ontology files, not these xlsx), and per-snapshot
rights coverage remains a steward decision despite the project-level CC BY 4.0 claim.

## Method (2026-12-11, deterministic + observed-upstream)

1. **Local integrity (stdlib verifier `verify_workbooks.py`):** SHA-256, byte size, worksheet rows/columns,
   variable/trait/method/scale distinct counts, ID uniqueness, canonical `CO_<code>:<7 digits>` pattern
   anomalies, status buckets, reused-ID definition conflicts, `docProps` provenance. `--verify` regenerates
   `WORKBOOK-REGISTRY.json` byte-for-byte.
2. **Internal provenance:** every file’s `docProps/core.xml` says creator `openpyxl`, created **and** modified
   `2025-04-10T16:59:21Z` — a single scripted export run, *not* 38 independent original Excel files.
   Row-level dates/institutions inside are far older (e.g. maize/cotton rows from 2009–2024 curation).
3. **Upstream identity:** GitHub REST search `org:Planteome CO_* in:name` + per-repo `releases/latest` and
   `pushed_at` (embedded in registry; re-observation needs network). Portal About page fetched 2026-12-11:
   “The CO provides the crop ontologies under a CC BY 4.0 license” (short paraphrase in registry).
4. **Spot ID-set checks (HEAD TD files):** CO_321 workbook 519 IDs ⊆ upstream `wheat_TD.csv` (825 IDs);
   CO_322 upstream `Maize_TD.csv` 352 IDs ⊆ workbook 368 (16 workbook-only). CO_358 verdict stands on the
   merged CO358-003 pinned comparison. No other workbook was content-compared upstream.
5. **Cross-checks:** registry CO_358/CO_321/CO_322 hashes+counts match the pins made in CO358-001 (main)
   and Mission 047 (PR #61) — asserted in `test_registry.py`.

## Findings

- **Integrity:** 35/38 `verified_local`; CO_331 (1 malformed ID `CO_331:20000`) and CO_340 (95 eight-digit
  IDs `CO_340:00001000…`) `verified_local_with_id_anomalies`; **CO_369 defective: empty worksheet** (4,778 B,
  header absent) despite its upstream repo existing (latest release v1.2, 2025-05-29 — *after* the export date).
- **Conflicts:** 0 reused-ID definition conflicts in all 37 non-empty workbooks.
- **Upstream repos:** found 33 (320,321,322,323,324,325,326,327,330,331,334,335,336,337,338,339,340,341,343,
  345,346,347,350,358,359,360,365,366,367,369,370,371,372); CO_335 repo exists with **no release**;
  none found for CO_333 (sugar beet), CO_348 (brassica), CO_356 (vitis), CO_357 (woody plant), CO_374 (red clover).
- **Upstream drift is real:** several repos were pushed *after* 2025-04-10 (e.g. CO_334 2025-05-15,
  CO_325 2026-09-17), so HEAD content ≠ workbook snapshot. Byte-identity to upstream is therefore
  **not_verifiable/not claimed** for every entry.
- **Rights:** project-level CC BY 4.0 claim **verified** on the portal About page (2026-12-11).
  Whether it covers these specific 2025-04-10 snapshot bytes remains **unverified** — steward decision.
  Nothing here republishes workbook text; registry holds counts/IDs/verdicts only.

## Per-workbook table

See `WORKBOOK-REGISTRY.json` (machine-readable, 38 entries). Summary: variables range 28 (CO_374) –
561 (CO_358); statuses are mostly blank/unspecified (unknown ≠ active) with obsolete subsets in 15 files
and source-claimed-standard subsets in CO_323/324/357/358/370. Crop labels include case variants
(e.g. CO_324 “Sorghum”/“sorghum”) recorded verbatim in the registry.

## Limits

Upstream observations are a 2026-12-11 snapshot (GitHub API); two spot checks only (CO_321/CO_322) plus
CO358-003’s prior cotton work. Portal term pages require login, so live-portal ID checks were not used.
Verification of structure/provenance is **not** scientific validation of any term.
