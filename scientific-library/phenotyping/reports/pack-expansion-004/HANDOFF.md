# PACK-EXPAND-004 handoff — Fruit & perennial expansion wave

**Mission:** PACK-EXPAND-004 (Wave 4 of the PACK-EXPAND program; roadmap
EXPAND-001 §3/§6 + EXPAND-003 handoff recommendation. No separate Wave-4
roadmap file existed, so scope followed the roadmap: apple, strawberry,
banana, grape, blueberry, coconut, woody-plant from pack-verified sources,
12–16 traits bounded by each source's descriptor list).
**Starting commit:** `757f541ecef1da8acbbdf1f8a18af5ebb9e3672d` (origin/main at preflight; worktree on `main`, clean apart from pycache).
**Final:** consolidation commit on top of `44504a0` (see git log).
**Branch:** `main` (direct commits, pushed after each crop; PLANT-003 PR #63 and CO358-004 PR #64 untouched).

## Commits by crop

- `019dcdd` apple +12 · `5bdaec2` strawberry +12 · `65fd8f7` banana +9 ·
  `ea862cb` grape +12 · `84be695` blueberry +12 · `bdd6fe6` coconut +12 ·
  `44504a0` woody-plant +12
- Final consolidation: generator + baseline/report registers + this handoff +
  `validation/test_pack_expand_004.py` (6 tests).

## Before → after

| Pack | Records | Traits | Notes |
|---|---|---|---|
| apple | 16 → 64 | 4 → 16 | UPOV TG/14 chars 2,5,6,10,17,26,29,32,39,45,49,50; keys (a)–(f) recorded per trait |
| strawberry | 16 → 64 | 4 → 16 | UPOV TG/22 chars 2,4,7,8,16,19,28,32,35,40,42,43; keys (a)/(b)/(d) recorded |
| banana | 16 → 52 | 4 → **13** | Booklet exhausted (13 state/count-bearing descriptors total) |
| grape | 16 → 64 | 4 → 16 | Vegetative + berry + phenology (bud burst, veraison) sets; BBCH stages recorded |
| blueberry | 16 → 64 | 4 → 16 | CO_371 TD v1.0 rows (source-identical variables, identity noted) |
| coconut | 16 → 64 | 4 → 16 | Stem (6/10-yr, 30-palm preamble), fruit/FCA components, yield counts |
| woody-plant | 16 → 64 | 4 → 16 | CO_357 workbook rows (source-identical variables, identity noted) |

81 new traits / 324 new records, all candidate, all single-source from
re-fetched SHA-MATCH primaries (see VALIDATION-REPORT.md). Domains added
include reproductive (apple flower diameter, strawberry inflorescence/
flower, coconut pollination), harvestability-adjacent yield counts
(coconut bunches/fruits per year), and full phenology arcs (apple
flowering→harvest, strawberry flowering→ripening, grape bud-burst→veraison).

## Crosswalks

Additive PACK-EXPAND-004 appendices in each pack's ONTOLOGY-CROSSWALK.md.
Apple CO_370 (53 vars): all none-found (lenticel-rot count explicitly
incompatible with shoot lenticels). Strawberry: flower-diameter/fruit-shape/
skin-colour/achene-colour/flesh-colour/flowering-relative candidates with
variant-scale cautions. Banana: bunch position/shape/apex/relicts/hands
candidates, second-hand and taste related-only. Grape: berry shape,
budburst, veraison, single-berry-weight OIV candidates; shoot/leaf sets
none-found. Coconut: H150 girth, 10-internode height, polar section,
husk/shell/water, bunch-yield candidates; nut shape, endosperm thickness,
fruit-count none-found. Blueberry/woody-plant: source is the CO TD/workbook
itself — entries cite the source variable rows (identity noted, following
the woody v1 table precedent); no external mapping claimed.

## Notable dropped/deferred/gaps

- Banana: booklet exhausted at 13; drought + 4 biotic listings scale-less → gaps.
- Apple/strawberry/grape: large encodable deferred sets documented per crop
  in CROP-EXPANSION-REPORT.md (cap discipline), incl. apple flesh firmness
  (lab basis) and strawberry IPGRI scanned descriptors still unused (no text layer).
- Blueberry flower colour: TD scale categories not enumerated in TD row —
  encoded 0–9 range with explicit verification flag (gap inside record).
- Coconut: copra-weight formula (4.12.7) and Soxhlet oil % are derivation/
  lab-assay candidates deferred; strong-wind resistance has a sourced 1–9
  scale (deferred candidate, not a gap); drought/biotic listings scale-less.
- Woody-plant tree-shape scoring deferred (workbook lists only 0/10 endpoints).

## Validation

See VALIDATION-REPORT.md (97 validation tests incl. 6 new; validate.py PASS
after every crop; KO 28, CO-ingestion 26, registry/wheat/maize/cotton/
sainfoin/planteome 46 all OK). GitHub Actions final-SHA result recorded in
the mission chat handoff.

## Approvals / rights

Zero approvals. All sources licence_status=unverified,
redistribution_allowed=false. Genus scopes retained (Musa spp., Vitis spp.,
Vaccinium sect. Cyanococcus, generic woody CO_357 scope).

## Next-wave recommendation

Wave 5 — Forage & industrial (brachiaria, sainfoin, castor, sunflower,
sugar-beet, red-clover) per roadmap, all from pack TD/UPOV/CPVO sources
already verified in PACK-HARDEN-002. Queued completions unchanged:
cassava-Fukuda (access permitting), barley/banana Phase-B full manuals.
