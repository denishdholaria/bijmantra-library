# Wave 2 consolidated report — multi-crop ontology quality & reconciliation

**Candidate research/engineering only. Zero scientific approvals granted; `reviewed_equivalent=0` everywhere.**

## What changed vs the Wave-1 baseline (`543618c`/`c69529a`)
| Area | Wave 1 | Wave 2 |
|---|---|---|
| CO_369 | empty workbook, recovery unknown | forensic proof of empty export + authentic upstream v1.2 snapshot recovered (141 vars, commit-pinned, separately versioned) |
| CO_340/CO_331 IDs | 96 anomalies unexplained | all verified verbatim upstream = authoritative; configured patterns + tests |
| 5 upstream-unverified | no repo found | all 5 identity-verified via portal OWL (100% ID containment); CO_348 brato repo found (stale); CO_374 curator still unknown |
| Upstream drift | spot checks only (CO_321/322/358) | 31 ontologies compared vs TD HEAD: 20 none, 1 minor, 4 moderate, 6 major, 7 unassessed (reasons recorded) |
| 48 candidates | name-token placeholders | deep-reviewed with CO+pack method/scale/stage/anatomy evidence: 6 candidate_equivalent_pending_review, 15 scale_mismatch, 20 related, 5 insufficient, 2 taxonomic_mismatch |
| Ranking | raw token overlap | IDF + verdict + entity features; 48/48 preserved; P1=9/P2=23/P3=16 |
| Scale audit | CO358 fibre case only | all-38 scan: 0 inverted limits, CO_358 sole 0–1/0–100 mixing, 119 multi-scale families (medium) |
| Quality | none | 11-dimension evidence scores for 38 ontologies (CO_369 lowest 0.30; missing ≠ zero) |

## Artifacts
Baseline/ownership (`BASELINE-AUDIT.md`, `DEPENDENCY-OWNERSHIP-MAP.md`) · CO_369 (`sainfoin-co369/RECOVERY.md` +
`recovered-v1.2/`) · anomalies (`ANOMALY-DOSSIER-CO340-CO331.md`) · upstreams (`UPSTREAM-DOSSIERS-5.md`,
`UPSTREAM-VERIFICATION-WAVE2.json`) · drift (`drift/`, `DRIFT-SUMMARY.md`) · deep reconciliation
(`DEEP-RECONCILIATION-SUMMARY.json`, per-package `deep_review`) · crop dossiers (`crop-dossiers/`) ·
scales (`SCALE-AUDIT.json`, `SCALE-REPORT.md`) · ranking (`RANKED-REVIEW-QUEUE.json`) ·
quality (`QUALITY-MATRIX.json`) · ledger (`EXECUTION-LEDGER.json`).

## Hard limits respected
No original IDs rewritten · no historical pack records touched · CO_348 safeguard intact (taxonomic_mismatch,
exact_mapping_eligible=false) · no scale conversions performed · upstream-newer ≠ superseding.
