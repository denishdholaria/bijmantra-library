# PACK-EXPAND-009 handoff — Phase C-1 advanced screening wave (6 crops)

**Mission:** PACK-EXPAND-009 (Wave 9 Phase C-1 of the PACK-EXPAND program:
disease/insect resistance scales + stress screening protocols with
inspected primary protocols — scale + sampling + conditions — on the
Wave-8-audited deep packs. Header/roadmap rule: descriptor-list presence
alone creates a recorded gap, never a trait.)
**Starting commit:** `cbe27c0569f8ec93f2f7e170e1d766676bfab2b9` (origin/main
at preflight, after GSS-013 PR #67 merge — seed-standards only, no overlap;
its branch left untouched).
**Final:** consolidation commit on top of `1e97f70` (see git log).
**Branch/worktree:** direct-to-`main` per program instruction; validated
push after each crop.

## Commits

- `d612574` rice: +5 traits (brown spot, bacterial leaf streak, green
  leafhopper, stem-borer deadhearts, seedling cold tolerance) — generator
  committed here
- `81ce78a` sorghum: +4 traits (stem-borer leaf feeding, midge chaffy %,
  midge visual rating, grain-mold PGMR field screening)
- `80325df` pearl-millet: +1 trait (ergot severity % inoculated screening)
- `20d7436` pigeonpea: +3 traits (wilt, phytophthora blight, sterility
  mosaic reactions, bulletin Table 1)
- `341e876` groundnut: +1 trait (rosette severity 1-5)
- `1e97f70` wheat: +2 traits (spike-tipping proportion, lodging proportion)
- Final consolidation: baseline/crop report + validation report + this
  handoff + `validation/test_pack_expand_009.py` (4 tests) + transparent
  Wave-9 scoping fix in `test_pack_expand_008.py` (era-008 assertions
  scoped to pre-Wave-9 records; nothing weakened for those records).

## Before → after (distinct trait slugs / total records)

rice 22/116 → 27/136 · sorghum 21/72 → 25/88 · pearl-millet 25/77 → 26/81 ·
pigeonpea 16/64 → 19/76 · groundnut 16/67 → 17/71 · wheat 14/72 → 16/80.
maize/cotton/finger-millet unchanged this wave (documented gaps below).
Pre-existing records byte-unchanged (lock proofs at `cbe27c0` here and
`8a56440` in Wave-8 tests). Every pre-Wave-9 trait is Wave-8-audited or a
Wave-8 addition (test-asserted).

## Protocol fidelity notes (in-record flags)

Rice: BLS scale text inconsistencies transcribed verbatim; salt/alkali and
eyespor/l-smut scale-sharing neighbours deferred; cold tolerance packed
for seedling 10°C±1 scale only (vegetative/reproductive scales deferred).
Sorghum: stem-borer leaf-feeding vs deadheart/chafy columns and midge
counted-% vs visual rating encoded as separate never-pool concepts; PGMR
packed, TGMR deferred per bulletin preference. Pearl: continuous %
infected florets from IB24 protocol (Fig. 15 pictorial classes deferred
to reviewer plate check). Pigeonpea: Table 1 transcribed verbatim
including rating-5/7 boundary overlap at 20% and 20-50-plant precondition;
sick-plot/pot and inoculation variants declared-basis within each concept.
Groundnut: severity only (incidence % and HTP proxy models deferred).
Wheat: lodging Eq. 20.1 example/angle-class inconsistency flagged verbatim.

## Gaps with no additions (recorded, not encoded)

maize — CIMMYT manuals still bot-walled on re-fetch, no other inspected
Phase C protocol in pack sources. cotton — no screening manual in pack
sources. finger-millet — blast/drought already deeply packed and audited;
no additional distinct prescribed scale found. Pigeonpea >50-plant rating
scale, sorghum head-bug rating table, rice virus-vector protocols, and
nutrient-deficiency (P/Zn) equations remain deferred candidates for
Phase C-2.

## Validation

See VALIDATION-REPORT.md (121 validation tests incl. 4 new, no skips;
validate.py PASS after every crop; KO 28, CO-ingestion 26,
registry/sainfoin/cotton/wheat/maize/planteome/plant-003 53 all OK; all
seven source SHAs recomputed MATCH). GitHub Actions final-SHA result
recorded in the chat handoff. Approvals granted: 0.

## Program state / next recommendation

PACK-EXPAND Waves 1–9 Phase C-1 complete. Phase C-2 candidates, in order:
(1) nutrient-deficiency screening (rice P/Zn SES equations already
inspected), (2) sorghum head-bug + stem-borer deadheart columns and pearl
smut/downy-mildew denominator closure, (3) pigeonpea >50-plant scale +
spreader-row field bases as separate concepts if reviewer wants them,
(4) maize if CIMMYT manuals become retrievable. Queued completions
unchanged: cassava-Fukuda, barley/banana full manuals, little-millet 2021
paper. Recommend Phase C-2 begin with the rice nutrient-deficiency pair
(PDef/ZDef) since protocols are already SHA-verified and inspected.
