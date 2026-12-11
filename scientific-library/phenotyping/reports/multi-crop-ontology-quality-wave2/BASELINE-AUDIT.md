# Wave 2 — Baseline audit (Batch A)

- **Starting commit:** `c69529a0e27aec3d925fdc7d52bdbae2f2f3d59c` (verified = `origin/main` at preflight; includes owner cross-taxon safeguard for CO_348 — preserved throughout this mission).
- **Branch:** `main` (direct commits per owner authorisation; no open PRs at start).

## Live-verified baseline (recomputed, not assumed)

| Item | Live value | Source |
|---|---|---|
| Workbooks in `scientific-library/resources/` | 38 xlsx + 2 guideline PDFs + 1 TD-template xlsm = 41 files | `SOURCE-INVENTORY.json` (Mission: ingestion) |
| Fully indexed packages | 37 (`manifest.json` + `variables.tsv.gz`) | `COVERAGE-MATRIX.json` |
| Empty/defective | 1 — CO_369 (empty worksheet) | registry + sainfoin-co369 manifest |
| Internal export provenance | all 38: openpyxl, 2025-04-10T16:59:21Z | Mission 048 registry |
| Definition conflicts (reused IDs) | 0 in all non-empty workbooks | framework audits |
| ID anomalies | CO_331 ×1, CO_340 ×95 = 96 | registry |
| Upstream Planteome repo found | 33/38 (CO_335 without release); none found: CO_333, CO_348, CO_356, CO_357, CO_374 | Mission 048 observations |
| Token candidates (new packages) | 48 across 8 crops | Phase D files |
| Hand reconciliations | CO_321: 7, CO_322: 6, CO_358: pre-existing CO358-002/003 | respective dirs |
| Automatically approved exact mappings | **0** | all candidate files |

Note on matrix count: `COVERAGE-MATRIX.json` `with_bijmantra_pack=8` counts only the 8 *newly token-reconciled*
pack crops (rice, sorghum, pearl-millet, soybean, groundnut, chickpea, pigeonpea, brassica→indian-mustard);
including hand-reconciled wheat/maize/cotton the pack-linked total is **11**.

## Validation coverage at baseline
`validate.py` PASS (18 packs) · phenotyping suite 55 OK · knowledge-operations 28 OK · CO358 14 OK ·
framework 3 OK · registry 5 OK · wheat/maize package tests 5+5 OK · CI `co-ingestion.yml` +
`foundation-validation.yml` green on main.

## Open issues carried into Wave 2
CO_369 recovery (§3) · CO_340/CO_331 ID anomalies (§4) · 5 upstream-unverified ontologies (§5) ·
upstream drift vs 2025-04-10 snapshot (§6) · 48 token candidates need deep review (§7–8) ·
scale/unit audit (§9) · ranking improvements (§10) · quality scoring (§11).
