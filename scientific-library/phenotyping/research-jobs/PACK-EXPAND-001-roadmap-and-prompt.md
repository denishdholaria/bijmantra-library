# PACK-EXPAND-001 — Scientific coverage baseline, expansion roadmap, and first mission prompt

**Prepared by:** Scientific Research Lead (this conversation) · **For execution by:** IDE agent on `main`
**Live baseline verified:** HEAD `b5583f583bd39adda17641e0b053bb22a2fd85cf` (2026-12-14); PACK-HARDEN-002 final `db7b5ff`.
Open PRs at preparation: #63 PLANT-003 (draft), #64 CO358-004 (draft) — neither is part of this program; do not touch.

## 1. Coverage baseline (all 45 packs)

Domain key (15 expansion domains): MOR morphology/architecture · PHE phenology · BIO biomass/vegetative ·
REP reproductive · YLD yield/components · QUA quality · GER germination/vigour · BIOt biotic stress ·
ABI abiotic stress · PHY physiology · NUT nutrient · ROT roots/belowground · HAR harvestability/lodging ·
POST postharvest/storage · SPE specialized. (Heuristic keyword mapping from trait definitions; indicative, not exact.)

| Pack | Traits | Domains | Existing traits |
|---|---:|---:|---|
| cowpea | 4 | 4 | days-to-50pct-flowering, growth-habit, pod-length, hundred-seed-weight |
| lentil | 4 | 5 | days-to-50pct-flowering, days-to-physiological-maturity, plant-height, hundred-seed-weight |
| mungbean | 4 | 3 | time-of-flowering-dus2007, plant-growth-habit-dus2007, plant-height-dus2007, pod-length-dus2007 |
| faba-bean | 4 | 4 | growth-habit, plant-height, days-to-flowering, pod-length |
| bambara-groundnut | 4 | 4 | growth-habit-2000, days-sowing-to-50pct-flowering-2000, plant-height-2000, hundred-seed-weight-2000 |
| common-bean | 4 | 5 | plant-growth-habit-2009, days-sowing-to-50pct-flowering-2009, days-emergence-to-90pct-pod-maturity-2009, hundred-seed-weight-2009 |
| barley | 4 | 3 | growth-class-2009, plant-height-2009, row-number-2009, kernel-covering-2009 |
| oat | 4 | 3 | time-of-panicle-emergence-upov20, plant-length-upov20, panicle-length-upov20, grain-husk-upov20 |
| sweetpotato | 4 | 3 | plant-growth-habit, ground-cover, vine-internode-length, storage-root-shape |
| potato | 4 | 3 | tuber-outline-shape, depth-of-tuber-eyes, predominant-tuber-flesh-colour, stem-pigmentation |
| yam | 4 | 4 | days-to-emergence-1997, stem-length-20dae-1997, internode-number-1997, plant-type-1997 |
| cassava | 6 | 8 | storage-root-dry-matter-pct, fresh-storage-root-weight-per-plant, harvest-index (v1+v2), hcn-class, aboveground-fresh-biomass-per-plant |
| apple | 4 | 5 | tree-vigor-upov14, fruit-weight-upov14, fruit-height-upov14, fruit-diameter-upov14 |
| blueberry | 4 | 4 | fruit-weight-td, fruit-diameter-td, plant-height-td, bud-chilling-requirement-td |
| strawberry | 4 | 4 | plant-growth-habit-upov22, plant-vigor-upov22, fruit-length-width-ratio-upov22, fruit-size-upov22 |
| banana | 4 | 3 | pseudostem-height, fruit-length, plant-crop-cycle, bunch-weight |
| grape | 4 | 1 | bunch-size-1997, bunch-density-1997, berry-size-1997, bunch-peduncle-length-1997 |
| brachiaria | 4 | 5 | plant-height-td, leaf-length-td, leaf-width-td, ivdmd-chemical-td |
| sainfoin | 4 | 4 | canopy-height-td, leaflet-length-td, forage-dry-matter-pct-td, seed-yield-per-area-td |
| castor | 4 | 5 | plant-height-td, days-to-first-flowering-td, hundred-seed-dry-weight-td, days-to-maturity-td |
| sunflower | 4 | 3 | time-of-beginning-flowering-upov81, plant-natural-height-hybrid-upov81, head-diameter-upov81, seed-thickness-relative-width-upov81 |
| sugar-beet | 4 | 3 | plant-height-cpvo, leaf-blade-length-cpvo, root-position-in-soil-cpvo, root-length-cpvo |
| sugar-kelp | 4 | 3 | blade-length-td, blade-width-widest-td, blade-thickness-td, blade-count-per-plot-td |
| quinoa | 4 | 4 | plant-height, grain-width, thousand-grain-weight, seed-yield-per-plant |
| red-clover | 4 | 3 | plant-natural-height-no-vernalization-upov5, cotyledon-length-upov5, time-of-flowering-upov5, stem-length-upov5 |
| coconut | 4 | 3 | stem-girth-20cm-2009, stem-height-2009, fruit-weight-2009, nut-weight-2009 |
| woody-plant | 4 | 2 | tree-height-357, stem-diameter-dbh-357, tree-circumference-357, specific-leaf-area-357 |
| barnyard-millet | 4 | 3 | days-to-flowering-1983, plant-height-1983, inflorescence-shape-1983, inflorescence-compactness-1983 |
| foxtail-millet | 5 | 4 | days-to-fifty-percent-flowering-2023, plant-height-2023, basal-tiller-number-2023, growth-habit-2023, inflorescence-compactness-2023 |
| kodo-millet | 4 | 3 | days-to-flowering-1983, plant-height-1983, growth-habit-1983, inflorescence-length-1983 |
| little-millet | 4 | 3 | days-to-fifty-percent-flowering-2021, plant-height-2021, basal-tillers-number-2021, hundred-seed-weight-2021 |
| proso-millet | 4 | 3 | days-to-flowering-1985, plant-height-1985, growth-habit-1985, inflorescence-compactness-1985 |
| chickpea | 4 | 4 | co-variety-group, dus07-flowering-threshold, dus07-hundred-seed-mass, dus07-seed-type |
| soybean | 4 | 3 | days-to-flowering-r1-1984, plant-height-at-r1-1984, stem-determination-1984, hundred-seed-weight-1984 |
| sesame | 4 | 3 | days-to-fifty-percent-flowering-2004, plant-height-at-flower-initiation-2004, capsule-dehiscence-2004, days-to-physiological-maturity-2004 |
| indian-mustard | 4 | 2 | flowering-time-band-juncea, plant-height-band-juncea, siliqua-length-band-juncea, maturity-period-band-juncea |
| finger-millet | 32 | 9 | fifty-percent-main-ear-emergence, productive-basal-tiller-count, plant-height-dough-ear-tip, ear-shape, finger-branching, longest-finger-length… |
| cotton | 19 | 4 | half-plants-first-open-boll, boll-opening-habit-india, fibre-uhml, fibre-2p5-span-length, fibre-bundle-strength… |
| groundnut | 8 | 5 | main-stem-height-1992, plant-spread-1992, mature-pod-length-1992, hundred-seed-mass-1992, late-leaf-spot-modified-1995… |
| maize | 14 | 7 | anthesis-50, silking-50, asi-50, plant-height, ear-height, grain-mass-plot… |
| pearl-millet | 19 | 13 | female-flowering-fifty-percent, plant-height-at-dough, seedling-vigour-18-days, productive-spikes-at-dough, spike-density-at-maturity… |
| pigeonpea | 9 | 7 | growth-habit, flowering-pattern, half-flowering-days, maturity-75-days, racemes, seeds-per-pod… |
| rice | 16 | 7 | plant-height, grain-yield, leaf-blast, bacterial-blight, drought-injury, drought-recovery… |
| sorghum | 15 | 10 | days-to-fifty-percent-flowering, main-stalk-height-at-flowering, panicle-compactness-and-shape, hundred-seed-mass-twelve-percent, grain-number-per-panicle-five… |
| wheat | 8 | 8 | heading-gs55, anthesis-gs61, maturity-gs87, grain-yield-dry, canopy-temperature, rust-severity-cobb… |

**Domain gaps across the library:** biotic stress 6/45 crops, abiotic stress 6/45, physiology 6/45,
nutrient 2/45, harvestability/lodging 2/45, reproductive 4/45, postharvest 4/45.
33 of 45 packs have exactly 4 traits. The 9 genuinely deep packs are finger-millet, cotton,
pearl-millet, rice, sorghum, maize, pigeonpea, groundnut, wheat.

## 2. The source dividend (why expansion is cheap and rigorous now)

PACK-HARDEN-002 retrieved and SHA-verified the primary manuals behind the 27 MVP packs.
Those same documents contain far more than the 4 packed traits:

| Pack | Verified primary source(s) | Unused material (approx.) |
|---|---|---|
| yam | Descriptors for Yam (IPGRI 1997) | ~316 descriptor numbers |
| grape | Descriptors for grapevine (IPGRI 1997) | ~196 |
| bambara-groundnut | Descriptors for bambara groundnut (2000) | ~188 |
| quinoa | Descriptors for quinoa (2013) | ~161 |
| blueberry / sainfoin / castor / brachiaria / sugar-kelp | CO trait dictionaries (TD) | 161 / 118 / 70 / 68 / 68 traits in TD |
| apple, oat, strawberry, sunflower, red-clover | UPOV TG tables | ~26–43 characteristics each; 4 packed |
| cowpea, lentil, mungbean, faba-bean, common-bean, cassava, sweetpotato, potato, banana, coconut, barley | Key descriptor booklets (2009–2010) | 12–29 descriptors each; plus DUS tables for cowpea/mungbean |
| sugar-beet | CPVO protocol 1.2 | full characteristic table |

Cassava additionally has Fukuda et al. 2010 (50 descriptors, IITA) already retrieved in 002.
Every Phase-A wave below therefore starts from **already-verified sources**; new retrieval is
needed only where noted. CO indexes (`external-sources/<crop>-coNNN/`) exist for 38 crops, so
every expansion trait can carry a candidate cross-reference check at birth.

## 3. Expansion roadmap

Target per MVP pack: **12–16 traits** (bounded by the source descriptor list, not by quota),
covering at minimum: complete phenology arc (emergence → flowering → maturity, with declared
origins), architecture set, yield-component set, and seed/organ quality — plus stress-reaction
traits **only where the source prescribes a scale** (many key booklets list reactions without
scales; those stay as recorded limitations, never invented).

| Wave | Family / crops | Primary expansion sources | CO index | New-source work |
|---|---|---|---|---|
| **1 (PACK-EXPAND-001 impl.)** | **Pulses:** cowpea, lentil, mungbean, faba-bean, bambara-groundnut, common-bean | Already in packs (key booklets; cowpea DUS 2019; mungbean DUS; bambara full manual) | CO_340, CO_339, CO_346, CO_365, CO_366, CO_335 (+new snapshot) | None |
| 2 | Roots & tubers: sweetpotato, potato, yam, cassava | In packs + Fukuda 2010 (cassava, retrieved) | CO_331, CO_330, CO_343, CO_334 (+new snapshot) | None |
| 3 | Cereals (MVP): barley, oat, quinoa | In packs (barley handle corrected in 002) | CO_323, CO_350, CO_367 | None |
| 4 | Fruit & perennial: apple, strawberry, banana, grape, blueberry, coconut, woody-plant | UPOV TGs / manuals / TDs in packs | CO_370, CO_372, CO_325, CO_356, CO_371, CO_326, CO_357 | None (apple UPOV full table) |
| 5 | Forage & industrial: brachiaria, sainfoin, castor, sunflower, sugar-beet, red-clover | TDs/UPOV/CPVO in packs | CO_345, CO_369, CO_347, CO_359, CO_333, CO_374 | None |
| 6 | Specialized: sugar-kelp | TD in pack (growth-stage variants need care) | CO_360 | Current-method variants only |
| 7 (Phase B) | Thin older packs: chickpea, soybean, sesame, indian-mustard, barnyard/foxtail/kodo/little/proso millets | Mostly 1-source packs — **new retrieval needed** (e.g. chickpea IPGRI descriptors + DUS; soybean descriptor manual) | CO_338, CO_336, + millet COs | Yes — one source mission per crop subgroup |
| 8 (Phase B deep) | Deepen deep packs: rice, sorghum, pearl-millet, groundnut, pigeonpea, wheat, maize, cotton, finger-millet | Pack sources + IRRI SES, ICRISAT manuals | existing | Targeted (stress physiology, roots, nutrient) |
| 9 (Phase C) | Advanced: disease/insect resistance scales, stress physiology, root phenotyping, nutrient-use efficiency, postharvest | Peer-reviewed/institutional protocols per trait | — | Yes — per-trait source missions, reviewer-gated |

Phase C rule: a trait enters only with an inspected primary protocol (scale + sampling +
conditions). Descriptor-list presence alone (e.g. "reaction to drought" with no scale) creates a
**recorded gap**, not a trait.

## 4. First bounded mission — summary

**PACK-EXPAND-001 (implementation): Pulses & legumes expansion wave.**
Six MVP packs (cowpea, lentil, mungbean, faba-bean, bambara-groundnut, common-bean), each
expanded from 4 traits to 12–16 traits using only sources already in the packs, verified in
PACK-HARDEN-002. New records continue each pack's ID sequence; v1 records untouched; candidate
CO cross-references added at variable level; deterministic tests; one validated commit per crop
(or per crop pair) directly to `main`. The complete executable prompt is §5 below — copy §5
verbatim to the IDE agent.

Definition of completion for the wave: every added trait traceable to a located descriptor/
characteristic in a retrieved source; no duplicates vs the existing 4; `validate.py` + full
validation suites pass; registers show per-crop trait/domain coverage before/after; handoff lists
dropped candidates with reasons (source-silent scales etc.).

## 5. IDE-agent implementation prompt (copy verbatim)

```text
GOAL: Execute PACK-EXPAND-001 (Pulses & legumes expansion wave) autonomously to completion on main.

Read first:
- AGENTS.md (repo coordination + BijMantra workspace rules)
- scientific-library/phenotyping/research-jobs/PACK-EXPAND-001-roadmap-and-prompt.md (baseline + roadmap)
- scientific-library/phenotyping/reports/pack-hardening-002/ (SOURCE-FETCH-002.json, SOURCE-VERIFICATION-REPORT.md, HANDOFF.md)
- Each target pack's manifest.json, report.json, records/, sources/, README.md, ONTOLOGY-CROSSWALK.md

PREFLIGHT (before any edit):
1. git fetch origin --prune; record HEAD and origin/main; git status clean check.
2. gh pr list (open) — known: #63 PLANT-003, #64 CO358-004. Do not touch their branches/paths.
   Protected paths: scientific-library/phenotyping/research-jobs/plant-003-mapping-audit/ and any PLANT-003/CO358 files.
3. Run validation baseline: python3 scientific-library/phenotyping/validation/validate.py (must PASS) and record counts.
4. Verify PACK-EXPAND-001 is unused (grep). Work directly on main, small commits, push after each crop. No branches/PRs.

SCOPE — expand exactly these 6 packs, from existing verified sources only (no new source hunting this wave):
- cowpea (sources: key descriptors 2010 handle 10568/73346 sha e177067b…; India DUS cowpea draft 2019 sha dbf4b96f…)
- lentil (key descriptors 2010, 10568/73368, sha 92ade693…)
- mungbean (India DUS green gram SG/08/2007, sha d34c1d9a…)
- faba-bean (key descriptors, 10568/73351, sha bd7ee837…; note 1985-based numbering)
- bambara-groundnut (Descriptors for bambara groundnut 2000, 10568/72704, sha 711190de…)
- common-bean (key descriptors 2009, 10568/73356, sha b0c9461a…; based on IBPGR 1982)
Full final URLs + SHAs: reports/pack-hardening-002/SOURCE-FETCH-002.json. Re-fetch each source, recompute SHA-256,
and confirm it matches the pack locator before encoding anything. If a SHA differs, STOP on that crop and report.

EXISTING TRAITS (do not duplicate — check local_code AND definition):
- cowpea: days-to-50pct-flowering, growth-habit, pod-length, hundred-seed-weight
- lentil: days-to-50pct-flowering, days-to-physiological-maturity, plant-height, hundred-seed-weight
- mungbean: time-of-flowering-dus2007, plant-growth-habit-dus2007, plant-height-dus2007, pod-length-dus2007
- faba-bean: growth-habit, plant-height, days-to-flowering, pod-length
- bambara-groundnut: growth-habit-2000, days-sowing-to-50pct-flowering-2000, plant-height-2000, hundred-seed-weight-2000
- common-bean: plant-growth-habit-2009, days-sowing-to-50pct-flowering-2009, days-emergence-to-90pct-pod-maturity-2009, hundred-seed-weight-2009

TARGET: +8 to +12 new traits per crop (12–16 total per pack), chosen from the source descriptor/characteristic
lists you inspect, prioritising in order: (1) complete phenology arc with declared time origins (emergence,
flowering %, maturity — only origins the source states); (2) architecture (habit variants not already packed,
height at defined stages, branching/twining, leaflet/leaf shape & size, stem pigmentation where scored);
(3) yield components (pods per plant, seeds per pod, pod length/width where not packed, seed weight variants);
(4) seed/pod quality (seed shape, seed coat colour/pattern, hilum/eye where scored, pod colour/curvature);
(5) reaction traits ONLY where the source prescribes states/scale (e.g. DUS characteristic tables); if the
source lists a reaction with no scale, record it as a documented gap in the crop expansion report — do not invent a scale.
Candidate shortlists are in the roadmap conversation; every trait must be verified in the retrieved source text
(descriptor number/characteristic number + states/units/sampling) before encoding. Drop unsupported candidates and say why.

RECORD RULES:
- New concepts only: trait → method → scale → variable, schema-valid, status candidate, evidence_class verified-primary.
- IDs CONTINUE each pack's existing sequence (cowpea/those packs currently end at sequential …0016; next is …0017).
  NEVER reuse make_pack.py's from-1 sequencing on an existing pack — write a small expansion generator (precedent:
  reports/pack-hardening-002/build_batch_m.py) or extend records manually with the same conventions.
- local_code: <slug>-<sourceyear-or-dus> e.g. pod-curvature-dus2019, seed-coat-colour-2010. Filenames:
  records/<nextseq>-<slug>-<kind>.json continuing numeric order; variables reference their own trait/method/scale v1.
- provenance.evidence_locator: exact descriptor/characteristic number + printed page where the source gives it + SHA.
  Method procedure: only what the source prescribes (states, sampling numbers, timing, instruments named);
  everything else declared as per-study parameters in assumptions (never invent sample sizes/instruments/scales).
- Scale records: full allowed_values with per-state meanings where source gives them (no ellipsis-only domains
  unless the source itself groups states — then say so). Numeric scales: unit + bounds as sourced.
- Predictions/cross-references to full text: paraphrase only. No copied tables. Licence stays unverified/false.
- Append new files to manifest record_files, update record-locks.sha256.json, and set report.json records_candidate
  to the new total (crop_packs validation enforces it). Update report.json coverage_domains/unresolved accordingly.
- ONTOLOGY-CROSSWALK.md: add CANDIDATE variable-level references only where a CO variable in the local index
  (external-sources/<crop>-coNNN/, and for common bean also snapshot-master-e489b43) matches on entity+method+scale.
  Distinguish exact-candidate / related / scale-or-method mismatch / incompatible. No equivalence claims.
  Cowpea caution: CO_340 has ID anomalies and a recorded growth-habit conflict (Wave-4) — preserve, do not smooth over.

DELIVERABLES:
- Expanded records in the 6 packs (manifests, locks, reports, crosswalks updated additively).
- reports/pack-expansion-001/: EXPANSION-BASELINE.json (per-crop trait/domain coverage before/after),
  CROP-EXPANSION-REPORT.md (per crop: added traits with locators, dropped candidates+reasons, gaps),
  VALIDATION-REPORT.md, HANDOFF.md. Generator script committed alongside (precedent: build_045.py/build_batch_m.py).
- Tests: extend validation/test_pack_harden_002.py style in a new test_pack_expand_001.py — no duplicate
  local_code/definition vs v1 432+existing; ID sequence continuity; every new variable's refs resolve;
  every new trait's locator descriptor token present in retrieved source registry (offline fixture = pack locator + SHA);
  report counts match manifests; no approval/review fields; CO_348 safeguard untouched.

VALIDATION (run all, record actual output):
python3 scientific-library/phenotyping/validation/validate.py
python3 -m unittest discover -s scientific-library/phenotyping/validation
python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Plus registry/sainfoin/cotton/wheat/maize/planteome suites if present. Check GitHub Actions on final SHA.

COMMITS: one per crop (or crop pair if tiny), directly to main, push without force, after running validate.py + new tests
and inspecting the diff. Fetch origin/main before each commit; if HEAD moved, rebase-free fast-forward check only —
never rewrite others' work. Commit messages: "PACK-EXPAND-001 <crop>: +N traits (source X) candidate expansion".

HARD RULES: never modify v1 records or their locks; never overwrite historical files (Wave-3/4 outputs read-only);
never fill reviewer/approval fields; never upgrade licence flags; never invent scales, thresholds, sample sizes,
instruments or formulas; if evidence is ambiguous, record the gap and continue other crops.

FINAL HANDOFF (in reports/pack-expansion-001/HANDOFF.md and your last message): starting/final SHAs, commits by crop,
per-crop before/after trait+domain counts, sources re-verified (SHAs), traits added/dropped with reasons,
crosswalk candidate outcomes, test + CI results, remaining gaps, next-wave recommendation (Roots & tubers per roadmap).
```

## 6. Roadmap governance

- Waves are sequential by family (1→6), then Phase B thin packs (7) and deep packs (8), then Phase C (9).
- Each wave = one bounded mission prompt in this file's style + definition of completion + tests + handoff.
- Claim-level audit (PACK-HARDEN-002 style) applies to the 18 older packs as its own mission before/within
  Phase B deepening — expansion additions there must not duplicate unaudited existing definitions.
- Independent scientist review, licensing, and PR merges remain human gates throughout.
