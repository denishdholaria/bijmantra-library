# PACK-EXPAND-005 handoff — Forage & industrial expansion wave

**Mission:** PACK-EXPAND-005 (Wave 5 of the PACK-EXPAND program; roadmap
EXPAND-001 §3/§6 + EXPAND-004 handoff. Scope followed the roadmap table:
brachiaria, sainfoin, castor, sunflower, sugar-beet, red-clover from
pack-verified TD/UPOV/CPVO sources, 12–16 traits bounded by source lists).
**Starting commit:** `77745f864cb3b91675adb380be2502b39bd064d8` (origin/main at preflight; worktree on `main`).
**Final:** consolidation commit on top of `cbf921c` (see git log).
**Branch:** `main` (direct commits, pushed after each crop; PLANT-003 PR #63 and CO358-004 PR #64 untouched).

## Commits by crop

- `bf13d32` brachiaria +12 · `1a6b614` sainfoin +12 · `4e696d8` castor +12 ·
  `2e7f206` sunflower +12 · `78afc4a` sugar-beet +12 · `cbf921c` red-clover +12
- Final consolidation: generator + baseline/report registers + this handoff +
  `validation/test_pack_expand_005.py` (6 tests).

## Before → after

| Pack | Records | Traits | Notes |
|---|---|---|---|
| brachiaria | 16 → 64 | 4 → 16 | CO_345 TD chemical-quality + biomass/root/leaf-area/yield/physiology set; NIR/FW/image variants deferred, not pooled |
| sainfoin | 18 → 66 files | 4 → 16 | 64 ID suffixes + 2 pre-existing method-v2 records (IDs 2/6) intact; TD v1.2 rows |
| castor | 16 → 64 | 4 → 16 | CO_347 TD yield/raceme/seed set; TD anomalies flagged in-record (seed-length method text, spineness category code) |
| sunflower | 16 → 64 | 4 → 16 | UPOV chars 27 (inbred height, scoped) + 2,6,10,17,29,32,33,36,37,39,1 — all grouped, inbred/hybrid heights kept separate |
| sugar-beet | 16 → 64 | 4 → 16 | CPVO chars 1–7,10,11,12,13,16 (17 deferred); Ad. 1/2 germination protocols encoded for germity/anthocyanin-% |
| red-clover | 16 → 64 | 4 → 16 | UPOV chars 1,3,4,6,7,8,12,13,14,17,18,19; keys (a)/(b) recorded; CO_374 (28 vars) none-found for all |

72 new traits / 290 new records (sainfoin new = 48; pack totals above),
all candidate, all single-source from re-fetched SHA-MATCH primaries.
Domains added include roots (brachiaria root biomass/length), physiology
(chlorophyll CCI, sainfoin SPAD), reproductive (sainfoin inflorescence/
raceme), seedling (sunflower hypocotyl, sugar-beet hypocotyl %, red-clover
cotyledon), and full phenology context (red-clover vernalization traits).

## Crosswalks

Additive PACK-EXPAND-005 appendices. TD packs (brachiaria/sainfoin/castor):
source is the CO TD itself — entries cite source variable rows (identity
noted, Wave-4 precedent). Sunflower: leaf shape/size related candidates,
branching family related-only, most others none-found in agronomic CO_359.
Sugar-beet: germity/leaf colour/undulation/glossiness/blistering related
candidates; petiole/root continuous CO variants related-only vs grouped
CPVO. Red-clover: CO_374 none-found for all new traits (node-count
related-only note for internodes).

## Notable deferred/gaps

- TD duplicate-method variants everywhere deferred with explicit no-pooling
  notes (NIR vs chemical, FW vs DW, image-prediction vs ruler, per-plant vs
  per-plot/per-acre, computed vs measured 1000-seed weights).
- Vegetal/CIELAB/HSV vector colour variables (sainfoin flower/seed colour,
  scale class Code) deferred — not single numeric scales.
- Castor tolerance 1to5 variables carry a mismatched TD scale name
  ('Seed yield FW basis') — flagged deferred pending reviewer confirmation of
  scale identity; ricin/ricinine lab contents deferred.
- Sunflower/sugar-beet/red-clover remaining UPOV/CPVO characteristics
  documented per crop in CROP-EXPANSION-REPORT.md (cap discipline).

## Validation

See VALIDATION-REPORT.md (103 validation tests incl. 6 new; validate.py PASS
after every crop; KO 28, CO-ingestion 26, registry/sainfoin/cotton/wheat/
maize/planteome 46 all OK). GitHub Actions final-SHA result recorded in the
mission chat handoff.

## Approvals / rights

Zero approvals. All sources licence_status=unverified,
redistribution_allowed=false. Scopes retained: Brachiaria/Urochloa TD scope,
Onobrychis (pack species note retained), Ricinus communis, Helianthus
annuus (ornamentals excluded per TG), Beta vulgaris var. altissima
(commercial hybrids excluded per CPVO subject clause), Trifolium pratense.

## Next-wave recommendation

Wave 6 — Specialized: sugar-kelp (TD in pack; growth-stage variants need
care per roadmap). Phase-A MVP waves then complete (waves 1–6); remaining
program is Phase B thin packs (new retrieval: chickpea/soybean/sesame/
indian-mustard/millets), Phase B deep packs, plus queued completions
(cassava-Fukuda access, barley/banana full manuals).
