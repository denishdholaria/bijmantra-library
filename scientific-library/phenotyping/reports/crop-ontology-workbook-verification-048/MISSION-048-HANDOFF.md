# Mission 048 — Handoff: verification of the unverified CO workbooks

**Candidate evidence only; no approval, exact-mapping, or republication claim.**

- **Scope verified:** all 38 `resources/CO_*.xlsx` (36 previously unexamined + CO_321/CO_322 from Mission 047).
- **Verified:** local integrity for 37 non-empty workbooks (0 definition conflicts; CO_331/CO_340 ID-pattern
  anomalies flagged); single internal provenance — openpyxl export `2025-04-10T16:59:21Z` for all 38;
  upstream Planteome repo found for 33 (32 with latest release; CO_335 none), not found for
  CO_333/348/356/357/374; project-level CC BY 4.0 portal claim (fetched 2026-12-11);
  CO_321/CO_322 ID-set spot corroboration vs upstream HEAD TD files (neither identical);
  CO_358/321/322 hashes match prior CO358-001/047 pins.
- **Defective/unverified:** CO_369 empty worksheet; byte-identity to any upstream release
  `not_verifiable` for all 38 (upstream artifacts differ in kind; several repos pushed after the export);
  per-snapshot rights coverage unverified; content-level upstream comparison done only for CO_321/CO_322 (+CO_358 prior).
- **Deliverables:** `external-sources/crop-ontology-workbooks/` (registry, stdlib verifier, tests, report, README).
  No pack records, locks, or Mission 047 files changed.
- **Validation:** verifier `--verify` deterministic; registry tests 5 OK; repo validator/suites run on branch (see PR).
- **Next:** steward rights decision per snapshot; then per-ontology intakes (CO358 pattern) for whichever
  crops are actually needed — do not bulk-import all 38. Re-observe upstream when a repo is pinned for use.
