# PACK-EXPAND-001 handoff — Pulses & legumes expansion wave

**Starting commit:** `4bd063e081867fff8f0b7fc9496fc4c8762d0a02` · **Final:** this consolidation commit (see git log).
**Branch:** `main` (direct commits; PLANT-003 PR #63 and CO358-004 PR #64 untouched).

## Commits by crop
- `4eae0d2` cowpea +10 traits (40 records) — initially committed by accident onto the concurrent
  `research/gss-011-architectural-reconciliation` branch in the shared worktree; cherry-picked to
  `main` via an isolated worktree. The GSS branch was **not** rewritten by this mission; its tip
  contains the duplicate cowpea commit `cfa9866` locally (unpushed at the time) which the GSS
  owner may drop (`git reset --hard HEAD~1` before their next push) since the content is on `main`.
- `1289765` lentil +12 (48) · `1f1004c` mungbean +12 (48) · `fcfa910` faba-bean +11 (44) ·
  `a010628` bambara-groundnut +12 (48) · `5518bcb` common-bean +8 (32)
- Final consolidation: tests + validation report + this handoff.

## Before → after (traits per pack)
cowpea 4→14 · lentil 4→16 · mungbean 4→16 · faba-bean 4→15 · bambara-groundnut 4→16 · common-bean 4→12.
65 new traits / 260 new records, all candidate, all single-source from pack-verified primaries
(SHAs re-verified 2026-12-14, all MATCH). Domains added include lodging/pod-shattering
(harvestability), nodulation (roots/nutrient, bambara), seedling hypocotyl (mungbean),
complete phenology arcs, and full seed/pod quality sets. Per-trait locators, dropped/deferred
candidates and gaps: `CROP-EXPANSION-REPORT.md` + `EXPANSION-BASELINE.json`.

## Crosswalks
Additive candidate appendices in each pack's `ONTOLOGY-CROSSWALK.md` with variable-level CO
candidates found in local indexes (e.g. lentil CO_339 growth habit/seeds-per-pod/biological
yield; bambara CO_366 pod texture/spread/nodulation; common-bean CO_335 flower colours/
brilliance/seed shape; faba CO_365 wing petal/pod angle/testa/shattering). Most are
related-candidates pending state-by-state scale comparison — no equivalences claimed.
Cowpea CO_340 growth-habit conflict preserved untouched.

## Notable dropped/deferred (documented, not invented)
- Lentil harvest index (heading only), cowpea seed protein (heading only), faba 100-seed weight
  (blank definition in source — pre-existing pack gap retained), common-bean phaseolin type
  (states not enumerated in key booklet), bambara eye/mixed seed-colour subgroups (composite
  state sets deferred), all unscored stress-reaction listings.

## Validation
See `VALIDATION-REPORT.md` (79 validation tests incl. 3 new; validate.py PASS; all other suites OK).
GitHub Actions final-SHA result recorded in the mission chat handoff.

## Approvals / rights
Zero approvals. All sources licence_status=unverified, redistribution_allowed=false.

## Next wave recommendation
Wave 2 — Roots & tubers (sweetpotato, potato, yam, cassava) per roadmap: yam manual (~316
descriptor numbers) and cassava via Fukuda 2010 (50 descriptors, already retrieved) first.
