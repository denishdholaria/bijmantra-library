# PACK-EXPAND-007 handoff — Phase B thin packs wave (9 crops)

**Mission:** PACK-EXPAND-007 (Wave 7 of the PACK-EXPAND program — Phase B
thin packs in the EXPAND-001 roadmap: chickpea, sesame, indian-mustard,
barnyard-millet, foxtail-millet, soybean, kodo-millet, little-millet,
proso-millet).
**Starting commit:** `66e7cd12af0abed424dd96afdc59c706a5d37a65` (origin/main
at preflight, after merges of PRs #63/#64/#66).
**Final:** consolidation commit on top of `8dc254e` (see git log).
**Branch/worktree:** direct-to-`main` per program instruction (no branches
or PRs for this work); session worktree on `main`, pushed after validation
per crop. No other agent's branch/PR touched this wave.

## Commits

- `331b084` chickpea: +12 traits candidate expansion
- `73780ac` sesame: +12 traits candidate expansion
- `d4e25d8` indian-mustard: +12 traits candidate expansion
- `803bdef` barnyard-millet: +12 traits candidate expansion
- `b5e27f9` foxtail-millet: +11 traits candidate expansion (5 → 16 traits)
- `c41f61e` soybean: +12 traits candidate expansion
- `18d0e19` kodo-millet: +12 traits candidate expansion
- `69fefd1` little-millet: +12 traits candidate expansion
- `83bac90` proso-millet: +12 traits candidate expansion
- `8dc254e` foxtail-millet: correct source SHA-256 in locators
  (transcription fix) — the consolidation SHA re-check found the foxtail
  locator SHA differed from the re-fetched file by one hex digit
  (`…ed9529…` vs correct `…ed9429…`, index 29) in all 44 new Wave-7
  records. Corrected in those records only (generator patched, locks
  refreshed); no v1 record touched. History preserved in git.
- Final consolidation: baseline/crop report + this handoff + validation
  report + `validation/test_pack_expand_007.py` (4 tests). (Generator
  committed with the correction commit.)

## Before → after

Every pack: 16 → 64 records, 4 → 16 traits (foxtail 20 → 64 records,
5 → 16 traits). New concepts come from each pack's already-registered
sources, re-fetched and SHA-256-verified this wave; v1 records unchanged
(lock-hash proven at `66e7cd1`). Per-crop locators and deferred sets are
in CROP-EXPANSION-REPORT.md. Notable in-record flags: kodo source uses
descriptor number 4.1.6 twice (lodging packed, senescence deferred);
Panicum 1985 is a shared little/proso list (figures exemplify
*P. miliaceum* races — flagged in little-millet shape/compactness
records); Panicum `0/+` presence coding encoded as 0/1 with mapping
stated; shattering retained as % remaining (direction caution recorded).

## Source re-verification

Eight distinct source files re-fetched 2026-12-14 (see VALIDATION-REPORT
table); all recomputed SHAs match pack locators after the `8dc254e`
correction. Little-millet expansion uses its packed 1985 Panicum source
because the 2021 paper PDF (source 1) could not be re-downloaded this
wave (OAR downloads timed out repeatedly) — 2021-paper traits already
packed are untouched and 1985 readings are suffixed `-1985`. All sources
licence unverified / redistribution false; zero approvals. CO candidates
are recorded per concept (chickpea/soybean/sesame/mustard workbook
matches where found; millets have no local CO index — none-found recorded).

## Validation

See VALIDATION-REPORT.md (112 validation tests incl. 4 new; validate.py
PASS after every crop commit and after the correction; KO 28,
CO-ingestion 26, registry/sainfoin/cotton/wheat/maize/planteome/plant-003
53 all OK). GitHub Actions final-SHA result recorded in the chat handoff.

## Program state / next recommendation

Waves 1–7 complete (Phase A waves 1–6 + Phase B thin packs). Remaining
roadmap: Wave 8 Phase B deep packs, Wave 9 Phase C advanced traits.
Queued completions unchanged: cassava-Fukuda (access permitting),
barley/banana full manuals, little-millet 2021 paper re-retrieval.
Recommend Wave 8 begin with the deep-pack source-retrieval/SHA pattern
used here (re-fetch pack sources, recompute SHAs, expand additively).
