# PACK-EXPAND-003 handoff — Cereals MVP expansion wave

**Mission:** PACK-EXPAND-003 (Wave 3 of the PACK-EXPAND program per
EXPAND-001 roadmap §3/§6 and EXPAND-002 handoff; no separate roadmap file
existed for Wave 3, so scope followed the roadmap table verbatim: barley,
oat, quinoa from pack-verified sources, target 12–16 traits bounded by the
source descriptor list, not by quota).
**Starting commit:** `ea98c098709e1e2d5b8a3d2e728b41cec5a5df24` (origin/main at preflight; worktree on `main`, clean).
**Final:** consolidation commit on top of `7818f2a` (see git log).
**Branch:** `main` (direct commits, pushed after each crop; PLANT-003 PR #63 and CO358-004 PR #64 untouched).

## Commits by crop

- `e83dc19` barley: +5 traits (20 records) — booklet exhausted at 9 traits
- `ec799c8` oat: +12 traits (48 records)
- `7818f2a` quinoa: +12 traits (48 records)
- Final consolidation: generator + baseline/report registers + this handoff +
  `validation/test_pack_expand_003.py` (6 tests).

## Before → after

| Pack | Records | Traits | Notes |
|---|---|---|---|
| barley | 16 → 36 | 4 → **9** | Bounded by source: key booklet has only 9 state-bearing descriptors (7.1.1, 7.1.3, 7.2.3, 7.2.6, 7.2.7, 7.2.12, 7.3.1, 7.3.3, 7.3.5) — all now packed. 12–16 would need the full IPGRI 1994 barley manual (new retrieval, Phase B) |
| oat | 16 → 64 | 4 → 16 | UPOV TG/20/11 chars 1,2,3,4,5,7,8,9,10,11,12,22 added; chars 16–21 deferred |
| quinoa | 16 → 64 | 4 → 16 | Phenology arc 8.3→8.4→8.5 added; HI (8.12) and 50%-maturity days (8.9) documented gaps (see below) |

29 new traits / 116 new records, all candidate, all single-source from
re-fetched SHA-MATCH primaries (barley ff632a9c…, oat 6ac996e9…, quinoa
ec435f5a…). Domains added: quality/seed (barley lemma/aleurone colours),
phenology (oat seasonal type, quinoa flowering arc), harvestability
(quinoa dehiscence).

## Crosswalks

Additive candidate appendices in each pack's ONTOLOGY-CROSSWALK.md
(CO_323 barley, CO_350 oat, CO_367 quinoa workbooks searched by
name/entity/synonyms; no equivalences claimed). Highlights: barley awn-type
CO 1to3 vs 1to5 candidates related (hood states), rachilla coding 0-1 vs
key 1-2, lemma colour CO 1to5 vs key 1-4+99, aleurone none-found. Oat:
CO_350 is an agronomic ontology with no UPOV hairiness/glaucosity/attitude
traits — mostly none-found (recorded); growth habit CO_350:0005052 related
(0-9 rating vs UPOV notes), lemma colour related-only (grain/hull colour
scales), seasonal type none-found (winter-survival is explicitly different
per Ad. 22). Quinoa: panicle length candidate-exact pending, panicle shape
code alignment (1-3-5 vs 1-3) flagged, branch count vs branchiness score
related-only (not merged), dehiscence vs seed-shattering direction/scale
flagged, pericarp/grain-shape/saponin/phenology none-found in the small
CO_367 workbook (41 rows).

## Notable dropped/deferred/gaps (documented, not invented)

- Barley drought/yellow-rust/powdery-mildew/scald/net-blotch/spot-blotch:
  headings only, no scales in booklet → gaps. Heading-time still absent
  from key booklet (pre-existing unresolved retained).
- Oat primary-grain detail chars 16–21 (sativa-only): deferred candidates.
- Quinoa: harvest index (8.12) printed formula layout ambiguous → gap;
  days to 50% physiological maturity (8.9) definition blank as printed →
  gap; seed protein (8.13) assay unspecified → deferred lab-assay decision;
  stress chapters carry a generic 1-9 susceptibility scale (ch. 9 intro) —
  reactions deferred pending per-stress protocol review. Sowing density
  (7.1) is trial management, not a variety trait.
- Oat report.json v1 `coverage_domains` held a stray caveat sentence;
  preserved verbatim as history, real domains appended after it.

## Validation

See VALIDATION-REPORT.md (91 validation tests incl. 6 new; validate.py PASS
after every crop; all other suites OK). GitHub Actions final-SHA result
recorded in the mission chat handoff.

## Approvals / rights

Zero approvals. All sources licence_status=unverified,
redistribution_allowed=false.

## Next-wave recommendation

Wave 4 — Fruit & perennial (apple, strawberry, banana, grape, blueberry,
coconut, woody-plant) per roadmap, all from pack-verified UPOV/manual/TD
sources. Also queue two small completions when convenient: (1) cassava
Fukuda completion (7 traits) once CGSpace access is restored, and
(2) barley Phase-B completion from IPGRI Descriptors for Barley 1994 to
exceed the 9-trait key-booklet ceiling.
