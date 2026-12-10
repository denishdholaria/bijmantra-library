# Mission 032 — Oilseed Candidate Audit & Independent-Review Preparation

- **Status:** `BLOCKED_HUMAN_REVIEW` — agent audit is **not** qualified independent human sign-off.
- **Branch:** `research/oilseed-independent-review-032` · **Base:** `8259a47…`
- Evidence: `AUDIT-MATRIX.json` from actual branch tips (soybean `a350144…`, sesame `b84f9ce…`, mustard `ad710f0…`) via disposable worktrees. Existing groundnut pack on main retains M019 risks (cohort denominators) — unchanged, not settled here.

## Candidate-quality matrix (12 variables; per-record locators in JSON)

| Pack | Tuples | Key semantic risks for reviewer |
|---|---|---|
| soybean (M029) | 4 | R1 flowering (50% plants ≥1 open flower) ≠ UPOV 10% criterion; height locked to R1 not R8; 100-seed wt at 13–15% moisture ≠ dry-basis masses; protein/oil assays absent (gap, not assumed) |
| sesame (M030) | 4 | Height at flower initiation ≠ final height; dehiscence class ≠ seed-loss % (genotype×environment×maturity dependent); 75%-plant maturity criterion explicit |
| Indian mustard (M031) | 4 | B. juncea bands only — carinata/rapa/napus bands differ; DUS notes ≠ certification thresholds; MG/MS + stage codes must travel with values; siliqua bands ≠ counts |

## Cross-crop distinctions (do not pool)
- Soybean pod/flower concepts ≠ sesame capsule concepts ≠ Brassica siliqua concepts (different fruits/organs).
- Band variables (mustard) are ordinal DUS groupings — pooling with raw numeric heights/maturities from other packs would be scale flattening (cf. M020 incompatible_scale).
- Soybean 13–15% moisture seed mass ≠ sesame/mustard (no mass encoded) ≠ millet 12% masses.

## Exact correction requests
1. Soybean reviewer: confirm R1-stage locking and moisture basis; supply protein/oil assay originals if composition tuples wanted.
2. Sesame reviewer: confirm dehiscence-class-only encoding; flag any loss-% claims (none present).
3. Brassica reviewer: confirm juncea-only scope; commission carinata/rapa/napus packs only from their own guidelines.
4. Rights steward: PPV&FRA guideline reuse terms (mustard source) + IPGRI/IBPGR figure policies.

**Acceptance:** reviewer-ready audit; human gates open. No record edited in M032.
