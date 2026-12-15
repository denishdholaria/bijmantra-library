#!/usr/bin/env python3
"""PACK-EXPAND-009 expansion generator (Phase C-1: disease/insect/stress
screening protocols from inspected primary manuals, deep audited packs).

Usage: python3 build_expand_009.py --crop <pack>

Phase C rule (PACK-EXPAND-001 roadmap §3): a trait enters only with an
inspected primary protocol (scale + sampling + conditions). Every concept
below quotes its protocol conditions; descriptor-list mentions without a
prescribed scale/protocol are recorded as deferred/gaps in DROPPED.

Pre-existing trait claims for these packs were audited in Wave 8
(reports/pack-expansion-008/CLAIM-AUDIT-008.json); the generator refuses
any slug already packed. Existing records never modified.

Sources re-fetched / retained-download SHAs recomputed 2026-12-15:
  rice SES 2013        1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002 (pack source 1)
  sorghum insects 1992 b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585 (pack source 2)
  sorghum mold IB72    cc9cf45609d0da778806a6783d656f8e9feabd7b0a4cda03557294c21644bee1 (pack source 10)
  pearl ergot IB24     63c38461390f6fa43c148763692efa1fb0570e514dca99c82799470929751ad6 (pack source 9)
  pigeonpea dis. 1981  f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312 (pack source 6, scanned)
  groundnut rosette    8b21657205f582a559238adf1802b4d881621bcb487b4fae7ebf362f34b32f25 (pack source 8, Frontiers HTML as retrieved)
  wheat CIMMYT guide   c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9 (pack source 1)
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-15"
CREATED_BY = "PACK-EXPAND-009 Phase C advanced screening expansion (agent)"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha_bytes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def C(slug, label, trait_def, method_def, procedure, sampling, assumptions, scale_type, domain, domains, locator, source=1, stage=None, anatomy=None, unit=None, co=None):
    return dict(slug=slug, label=label, trait_def=trait_def, method_def=method_def, procedure=procedure,
                sampling=sampling, assumptions=assumptions, scale_type=scale_type, domain=domain,
                domains=domains, locator=locator, source=source, stage=stage, anatomy=anatomy, unit=unit, co=co)


def ORD(vals, desc):
    return {"description": desc, "allowed_values": vals}


RI_SHA = "1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002"
SG_SHA = "b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585"
SM_SHA = "cc9cf45609d0da778806a6783d656f8e9feabd7b0a4cda03557294c21644bee1"
PE_SHA = "63c38461390f6fa43c148763692efa1fb0570e514dca99c82799470929751ad6"
PP_SHA = "f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312"
GN_SHA = "8b21657205f582a559238adf1802b4d881621bcb487b4fae7ebf362f34b32f25"
WH_SHA = "c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9"

CO_NONE = "no candidate verdict asserted in this wave: local CO index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review"

CONCEPTS = {
# ---------------- rice (SES 2013 source 1) ----------------
"rice": [
 C("brown-spot-ses", "Brown spot severity % leaf area (rice, SES)",
   "Brown spot (Cochliobolus miyabeanus / Bipolaris oryzae) severity scored as % leaf area diseased on the SES 0-9 scale (0 no disease to 9 = 76-100%).",
   "Score brown spot severity (% leaf area) on SES scale 0,1,2,...,9 (SES Brown Spot).",
   "Score % leaf area diseased into SES bands (0 none; 1 <1%; 2 1-3%; 3 4-5%; 4 6-10%; 5 11-15%; 6 16-25%; 7 26-50%; 8 51-75%; 9 76-100%), recording the raw % basis per study.",
   "leaf area (severity basis per study; stage per study)", ["SES note states this scale may also be used for eyespot (Drechslera gigantea) — that reuse is a different disease basis and is NOT encoded here; never pool brown spot with eyespot scores.", "Distinct pathogen/scale from packed leaf blast and bacterial blight traits."],
   "ordinal", ORD([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (% leaf area): 0 no disease; 1 <1%; 2 1-3%; 3 4-5%; 4 6-10%; 5 11-15%; 6 16-25%; 7 26-50%; 8 51-75%; 9 76-100%."), ["disease"],
   f"IRRI SES fifth edition (2013), Brown Spot (BS) scale, printed p.20. PDF sha256 {RI_SHA}.", anatomy="leaf", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("bacterial-leaf-streak-ses", "Bacterial leaf streak severity (rice, SES)",
   "Bacterial leaf streak (Xanthomonas oryzae pv. oryzicola) severity scored on the SES affected-leaf-area scale at growth stages 3-6 (states 0,1,3,5,7,9 as printed).",
   "Score bacterial leaf streak at stages 3-6 into source states 0,1,3,5,7,9 (SES Bacterial Leaf Streak).",
   "At growth stages 3-6, score severity (no lesions 0 to >75% leaf area 9) per SES state definitions as printed, retaining raw % where taken.",
   "leaves at growth stages 3-6 (severity basis per study)", ["SES scale text inconsistencies retained verbatim (state 5 wording references blast lesions and 4-10% band; state 3 references a scale-2 lesion type) — transcribed as printed in scale description, flagged for reviewer; never silently corrected.", "SES note reuses this scale for leaf smut (Entyloma) — different disease, NOT encoded here. Packed bacterial BLIGHT is a different pathogen/trait — never pool."],
   "ordinal", ORD([0, 1, 3, 5, 7, 9], "Source states as printed: 0 no lesions; 1 pin-point/small brown specks without sporulating center; 3 same lesion type as scale 2 but significant number on upper leaves; 5 'typical blast lesions infecting 4-10% of leaf area' (wording as printed); 7 'typical blast lesions 26-50%'; 9 >75% leaf area affected."), ["disease"],
   f"IRRI SES fifth edition, Bacterial Leaf Streak (BLS) scale, traits printed p.20 (stages 3-6). PDF sha256 {RI_SHA}.", stage="growth stages 3-6", anatomy="leaf", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("green-leafhopper-ses", "Green leafhopper injury (rice, SES)",
   "Green leafhopper (Nephotettix spp.) injury scored 0-9 at growth stage 2 (greenhouse) or stages 3-9 (field) (SES Green Leafhopper scale).",
   "Score green leafhopper injury into source states 0,1,3,5,7,9 (SES Green Leafhopper; stage/test basis declared).",
   "Score injury from no injury (0) to all plants dead (9) per SES states (leaf yellowing/stunting progression as printed); declare greenhouse stage-2 vs field stages 3-9 basis.",
   "plants (greenhouse stage 2 or field stages 3-9; patchiness noted as printed)", ["Test basis (greenhouse seedling vs field) MUST be declared and never pooled — SES prescribes both settings for this scale.", "Insect loads (hopper numbers per hill) in refs are exposure context, not the score — record actuals per study."],
   "ordinal", ORD([0, 1, 3, 5, 7, 9], "Source states: 0 no injury; 1 very slight injury; 3 first/second leaves yellowing; 5 all leaves yellow, pronounced stunting or both; 7 more than half plants dead/wilting, rest severely stunted; 9 all plants dead."), ["disease"],
   f"IRRI SES fifth edition, Green Leafhopper (GLH) scale, printed pp.28-29. PDF sha256 {RI_SHA}.", stage="stage 2 greenhouse / stages 3-9 field", anatomy="whole plant (hopper injury)", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("stem-borer-deadhearts-ses", "Stem borer deadhearts % (rice, SES)",
   "Stem borer injury as % deadhearts (tiller basis) at growth stages 3-5 on the SES deadheart scale, with susceptible-check validity thresholds as printed (SES Stem Borers).",
   "Record % deadhearts (tiller count) at stages 3-5 into SES bands (SES Stem Borers deadheart scale).",
   "At stages 3-5, count deadheart tillers / total tillers (%) and classify 0 none to 9 >=61%; record susceptible-check deadheart average (test valid only if >20% as printed) and check %; dissect stems per SES note for species identification where required.",
   "tillers at growth stages 3-5 (deadheart % basis; susceptible check recorded)", ["Deadhearts (vegetative, tiller basis) ONLY — whiteheads (stages 8-9, productive-tiller basis, separate SES scale) deferred separately, never pooled.", "Species list as printed is broad (multiple borer species incl. Diopsis exception for whiteheads) — record identified species per study; stem-dissection note as printed."],
   "ordinal", ORD([0, 1, 3, 5, 7, 9], "Source states (% deadhearts): 0 no injury; 1 1-10%; 3 11-20%; 5 21-30%; 7 31-60%; 9 61% and above (tiller-count basis; susceptible check must average >20% deadhearts for a valid test as printed)."), ["disease"],
   f"IRRI SES fifth edition, Stem Borers (SB) deadheart scale, printed p.30. PDF sha256 {RI_SHA}.", stage="growth stages 3-5 (deadhearts)", anatomy="tiller (deadheart)", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("cold-tolerance-seedling-ses", "Cold tolerance, seedling scale (rice, SES stress protocol)",
   "Seedling cold tolerance scored 0-9 under 10°C±1 exposure (SES Cold Tolerance seedling scale; vegetative/reproductive 17-18°C±1 scales are separate deferred concepts).",
   "Score seedling cold damage 0-9 after 10°C±1 exposure (SES Cold Tolerance, seedling scale).",
   "Expose seedlings at 10°C±1 (duration per study protocol declared) and score 0-1 no damage (strongly tolerant) through 8-9 most seedlings dead/dying (highly sensitive) per SES grouped states; retain exact score alongside group.",
   "seedlings at 10°C±1 (exposure duration per study)", ["SEEDLING scale only (10°C±1, states 0-1/2-3/4-5/6-7/8-9 grouped ranges) — vegetative (17-18°C±1) and reproductive/booting scales printed separately are deferred; never pool stages/temperatures.", "SES stage note lists seeding (1), vegetative (3-4) and reproductive (5-9) observation stages for the trait family — this record is the seedling-temperature protocol as printed; declare exposure/stage per study."],
   "ordinal", ORD([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (grouped as printed): 0-1 no damage, normal leaf color (strongly tolerant); 2-3 leaf tips slightly dried/folded, light green (tolerant); 4-5 some seedlings moderately folded/wilted, 30-50% dried, pale green-yellowish (moderately tolerant); 6-7 severely rolled/dried, reddish-brown leaves (sensitive); 8-9 most seedlings dead/dying (highly sensitive) — seedling scale at 10°C±1."), ["abiotic-stress", "physiology"],
   f"IRRI SES fifth edition, Cold Tolerance (Ctol) seedling scale (Temp 10°C±1), printed pp.34-35, trait 75. PDF sha256 {RI_SHA}.", stage="seedling (10°C±1 exposure)", anatomy="seedling", co=CO_NONE.replace("CO index", "CO_320 index")),
],
# ---------------- sorghum (insects 1992 source 2; grain mold IB72 source 10) ----------------
"sorghum": [
 C("stem-borer-leaf-feeding-1992", "Spotted stem borer leaf-feeding score (sorghum screening manual)",
   "Spotted stem borer (Chilo partellus) leaf feeding scored 1-9 (Table 3 leaf-feeding columns: leaves with feeding symptoms and leaf area eaten mm2) 1 week after artificial infestation (5-7 first-instar larvae per whorl, 15-20-day plants) or at 3 and 6 weeks after emergence under natural infestation; leaf-feeding index = % plants showing symptoms x score (manual § Spotted Stem Borer, Evaluation).",
   "Score leaf feeding 1-9 per Table 3 (manual evaluation protocol).",
   "After artificial infestation of 15-20-day plants (5-7 larvae/plant whorl, morning) record at 1 week; under natural infestation record at 3 and 6 weeks after emergence: total plants, plants with feeding symptoms, and 1-9 score per Table 3/Fig. 9; compute leaf-feeding index (% symptomatic x score) where the index is reported.",
   "field screening entries (artificial 15-20-day infestation or natural 3/6-week scoring; totals recorded)", ["Leaf-feeding basis ONLY — deadhearts and chaffy/broken panicle columns of the same Table 3 are separate deferred concepts from the same screening; never pool across columns/stages.", "Shoot-fly control interference note and infestation schedule in manual — declare actual screening conditions per study."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (Table 3 leaf feeding): score 1: 1-2 leaves, <150 mm2; 2: 1-2 leaves, 150-300; 3: 2-3, 300-450; 4: 2-3, 450-600; 5: 3-4, 600-750; 6: 3-4, 750-900; 7: 4-5, 900-1050; 8: 4-5, 1050-1200; 9: 5-6, >1200 mm2 eaten (Fig. 9)."), ["disease"],
   f"Techniques to Screen Sorghums for Resistance to Insect Pests (ICRISAT manual, 1992), Spotted Stem Borer evaluation + Table 3/Fig. 9, printed p.19. PDF sha256 {SG_SHA}.", source=2, stage="1 wk after artificial infestation / 3+6 wk natural", anatomy="leaf (borer feeding)", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("midge-chaffy-spikelets-pct-1992", "Sorghum midge chaffy spikelets % counted (screening manual)",
   "Midge-damaged chaffy spikelets % counted in a 500-spikelet sample: five panicles tagged at half-anthesis per genotype, primary branches from top/middle/bottom bulked, secondary branches mixed, red-ooze spikelets counted at 15 days after flowering (manual Midge damage evaluation).",
   "Count chaffy/midge-damaged spikelet % in 500-spikelet sample (manual protocol).",
   "Tag 5 panicles/genotype at half-anthesis; at 15 days after flowering collect 5 primary branches each from top/middle/bottom, bulk across tagged panicles, remove secondaries, mix, count chaffy spikelets in random 500-spikelet sample (squeeze test: red ooze = midge-damaged); express as %.",
   "500 spikelets from 5 tagged panicles (15 days after flowering; harvest timing variant as printed)", ["Counted-% basis ONLY — visual 1-9 rating at maturity (separate concept below) never pooled with counted %.", "Manual warns natural sterility/head-bug chaffiness mimics midge chaffiness — pupal-case/exit-hole checks as printed must be recorded per study."],
   "continuous", {"description": "Midge-damaged chaffy spikelets % in 500-spikelet sample (0-100), 15 days after flowering protocol.", "minimum": 0, "maximum": 100}, ["disease"],
   f"Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Midge damage evaluation (chaffy spikelets), printed pp.31-32. PDF sha256 {SG_SHA}.", source=2, stage="15 days after flowering", anatomy="spikelets (midge damage)", unit="%", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("midge-visual-damage-1992", "Sorghum midge visual damage rating 1-9 (screening manual)",
   "Midge damage visually rated 1-9 at crop maturity (% midge-damaged spikelets bands <10% to >80%, Plate 17) (manual Visual Damage Rating).",
   "Rate midge damage visually 1-9 at maturity (manual scale).",
   "At maturity, visually rate midge-damaged spikelets 1 (<10%) through 9 (>80%) per manual bands with Plate 17 guide.",
   "panicles at maturity (visual rating basis per study)", ["Visual-rating basis ONLY — counted 500-spikelet % (separate concept) never pooled; natural-sterility mimicry caveat as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states: 1 <10%; 2 11-20%; 3 21-30%; 4 31-40%; 5 41-50%; 6 51-60%; 7 61-70%; 8 71-80%; 9 >80% midge-damaged spikelets (visual rating at maturity)."), ["disease"],
   f"Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Visual Damage Rating + Plate 17, printed p.32. PDF sha256 {SG_SHA}.", source=2, stage="crop maturity", anatomy="spikelets (midge damage)", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("grain-mold-pgmr-2006", "Panicle grain mold rating PGMR, field screening (sorghum IB 72)",
   "Panicle grain mold rating (PGMR) 1-9 at physiological maturity under field screening without artificial inoculation: 2-row 4-m plots, susceptible/resistant checks per maturity group, five plants with uniform flowering tagged per row, sprinkler irrigation 1-2x daily 30-60 min on rain-free afternoons (80-100% RH) from flowering to physiological maturity (IB 72 §5.1.1.1).",
   "Rate PGMR 1-9 at physiological maturity under sprinkler field screening (IB 72 protocol).",
   "Plant entries in 2 rows x 4 m with maturity-group checks; tag 5 uniform-flowering plants/row; sprinkler-irrigate afternoons 30-60 min 1-2x/day rain-free days from flowering to physiological maturity; rate PGMR 1-9 (bands below) at physiological maturity (black layer at hilum in most mid-panicle grains) on tagged plants; record per-fungus colonization % where symptomatic.",
   "tagged plants (5/row) at physiological maturity; maturity-group checks included", ["PGMR (panicle, at physiological maturity) ONLY — threshed-grain TGMR (same 1-9 scale, ~1 week later after drying/threshing) is a separate deferred stage; bulletin itself notes PGMR preferred and saprophytic-growth overscoring risk in TGMR.", "Distinct protocol basis from packed grain-mould-visual-symptoms-2021 trait (field-monitoring endpoints) — never pool ratings across protocols.", "Natural inoculum only (no artificial inoculation in field protocol as printed) — declare environment/RH per study."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (% grain molded; reaction class): 1 no mold — highly resistant; 2 1-5% — resistant; 3 6-10%; 4 11-20% — moderately resistant; 5 21-30%; 6 31-40% — susceptible; 7 41-50%; 8 51-75% — highly susceptible; 9 76-100%."), ["disease"],
   f"Sorghum Grain Mold Information Bulletin No. 72 (ICRISAT, 2006), §5.1.1.1 Field screening + 1-9 scale table, printed pp.10-11. PDF sha256 {SM_SHA}.", source=10, stage="physiological maturity", anatomy="panicle grain (mold)", co=CO_NONE.replace("CO index", "CO_324 index")),
],
# ---------------- pearl millet (ergot IB24 source 9) ----------------
"pearl-millet": [
 C("ergot-severity-inoculated-1988", "Ergot severity % under inoculated screening (pearl millet IB 24)",
   "Mean % florets infected with ergot (Claviceps fusiformis) per genotype under bagged-panicle conidial inoculation at maximum fresh-stigma stage, sprinkler-maintained humidity, scored 15-20 days after inoculation with the Fig. 15 standard scale (IB 24 Resistance screening technique).",
   "Score % infected florets 15-20 days after inoculation (IB 24 screening protocol).",
   "Bag panicles at boot-leaf stage; remove bag after 3-4 days at maximum fresh-stigma stage, spray-inoculate with conidial suspension (c.10^8 conidia/ml as printed) and rebag immediately; sprinkler-irrigate 2-3x daily until bags removed 10-15 days after inoculation; score each panicle 15-20 days after inoculation (% florets infected, Fig. 15 scale) and average per genotype.",
   "bagged inoculated panicles (mean % severity per genotype)", ["Protocol conditions are the trait basis (inoculation timing at maximum fresh stigma, humidity maintenance, scoring window) — declare actuals per study; field/natural-infection severity is a different basis, never pooled.", "Fig. 15 class pictorial scale not text-transcribed here — encoded measure is the stated % florets infected (continuous), figure classes deferred to reviewer check against bulletin plate."],
   "continuous", {"description": "Mean % ergot-infected florets per genotype, 15-20 days after bagged-panicle inoculation (0-100).", "minimum": 0, "maximum": 100}, ["disease"],
   f"Ergot Disease of Pearl Millet, Information Bulletin 24 (ICRISAT), Resistance screening technique, printed pp.14-17 (Fig. 15 scale p.18). PDF sha256 {PE_SHA}.", source=9, stage="15-20 days after inoculation", anatomy="floret/panicle (ergot severity)", unit="%", co=CO_NONE.replace("CO index", "CO_327 index")),
],
# ---------------- pigeonpea (diseases bulletin 1981 source 6, scanned) ----------------
"pigeonpea": [
 C("wilt-reaction-1981", "Wilt reaction rating 1-9 (pigeonpea disease screening)",
   "Wilt (Fusarium udum) reaction on the bulletin 9-point rating scale (Table 1 wilt column: mortality bands) under sick-plot (multi-season inoculum build-up, susceptible checks 90-100% wilt) or sick-soil pot screening (200 g infested sand-pigeonpea-flour medium per pot, susceptible check per 10 pots).",
   "Rate wilt 1,3,5,7,9 by % mortality (bulletin Table 1, wilt column).",
   "Screen in sick plot (every 3rd row susceptible check in screening years; checks must show 90-100% wilt) or sick-soil pots per bulletin steps (infested medium preparation, 15-cm/direct-sowing variants as printed — declare variant); rate by mortality: 1 none, 3 <=10%, 5 11-20%, 7 20-50%, 9 >=51% (Table 1).",
   "test lines of 20-50 plants (scale precondition as printed) with susceptible checks", ["Table 1 scale applies ONLY when test-line plant number varies 20-50 as printed (different scale if >50 — not encoded); rating 7 band printed '20-50%' overlaps rating-5 boundary at 20% as printed — transcribed verbatim, flagged.", "Sick-plot vs sick-soil pot basis MUST be declared and never pooled; interpretation: 1 resistant, 3 moderately resistant, 5 tolerant, 7 moderately susceptible, 9 susceptible (printed p.14). Scanned source read via page images."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states (Table 1 wilt): 1 no symptoms on any plant; 3 10% or less mortality; 5 11-20% mortality; 7 20-50% mortality (as printed); 9 51% or more mortality. Interpretation: 1 resistant, 3 moderately resistant, 5 tolerant, 7 moderately susceptible, 9 susceptible."), ["disease"],
   f"Pigeonpea Diseases: Resistance-Screening Techniques (ICRISAT Information Bulletin 9, 1981), Wilt sick-plot/pot screening + Table 1 Rating Scale, printed pp.1-4 and 14 (scanned PDF read via page images). PDF sha256 {PP_SHA}.", source=6, anatomy="whole plant (wilt mortality)", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("phytophthora-blight-reaction-1981", "Phytophthora blight reaction rating 1-9 (pigeonpea)",
   "Phytophthora blight (Phytophthora drechsleri f. sp. cajani) reaction on Table 1 blight column (% plants with symptoms) under field stem inoculation (1-month plants, mycelial mash + carborundum, flood irrigation, symptoms ~10 days, reinoculate symptomless at 1 month) or pot soil-drench/spray variants as printed.",
   "Rate blight 1,3,5,7,9 by % symptomatic plants (bulletin Table 1, blight column).",
   "Inoculate per bulletin field stem method (or declared pot variant: soil drench 100 ml/pot on 5-10-day seedlings, final observation 10 days; spray method with humidity cover as printed); rate: 1 none, 3 symptoms on <=10% plants, 5 11-20%, 7 20-50%, 9 >=51% (Table 1).",
   "test lines of 20-50 plants with susceptible check every 10th row (field)", ["Method variant (field stem / soil drench / spray) MUST be declared and never pooled.", "20-50-plant scale precondition and rating-7 boundary wording as printed (see wilt record note); interpretation 1 resistant to 9 susceptible as printed."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states (Table 1 blight): 1 no symptoms on any plant; 3 symptoms on 10% or fewer plants; 5 symptoms on 11-20% of plants; 7 symptoms on 20-50% of plants (as printed); 9 symptoms on 51% or more plants."), ["disease"],
   f"Pigeonpea Diseases: Resistance-Screening Techniques (1981), Phytophthora Blight field/pot screening + Table 1, printed pp.5-8 and 14 (page-image reading). PDF sha256 {PP_SHA}.", source=6, anatomy="stem/whole plant (blight symptoms)", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("sterility-mosaic-reaction-1981", "Sterility mosaic reaction rating 1-9 (pigeonpea)",
   "Sterility mosaic reaction on Table 1 mosaic column (symptom % plus sterility outcome) under leaf-stapling mite transmission (10-15-day seedlings, diseased leaflet stapled to primary leaves, symptoms from 5 days on new trifoliates, final observations at flowering/podding) or spreader-row field screening as printed.",
   "Rate sterility mosaic 1,3,5,7,9 per Table 1 mosaic column (bulletin protocol).",
   "Inoculate 10-15-day seedlings by folded-leaf stapling (one diseased leaflet per primary leaf, lower surfaces in contact; two-leaflet variant for small leaflets as printed) or declared spreader-row method; record incubation period, infected-plant counts and symptom type; final rating at flowering/podding: 1 none, 3 symptoms <=10% plants, 5 ring spots on most plants disappearing with age and no sterility, 7 mild mosaic on most plants with partial sterility, 9 severe mosaic on most plants with almost complete sterility.",
   "test lines of 20-50 plants (scale precondition); final rating at flowering/podding", ["Mosaic column mixes symptom incidence with sterility outcome by design — encode exactly as printed; never convert to a pure % incidence.", "Transmission basis (leaf stapling vs spreader rows) MUST be declared; mite-vector availability checks as printed. Scale precondition/interpretation as in wilt/blight records."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states (Table 1 sterility mosaic): 1 no symptoms on any plant; 3 symptoms on 10% or fewer plants; 5 ring spot symptoms on most plants but disappearing with age, no sterility; 7 mild mosaic symptoms on most plants causing partial sterility; 9 severe mosaic on most plants, almost complete sterility."), ["disease"],
   f"Pigeonpea Diseases: Resistance-Screening Techniques (1981), Sterility Mosaic leaf-stapling/spreader screening + Table 1, printed pp.8-14 (page-image reading). PDF sha256 {PP_SHA}.", source=6, stage="final observations at flowering/podding", anatomy="leaf/whole plant (mosaic + sterility)", co=CO_NONE.replace("CO index", "CO_341 index")),
],
# ---------------- groundnut (rosette paper pack source 8) ----------------
"groundnut": [
 C("rosette-severity-2022", "Groundnut rosette severity score 1-5 (Waliyar scale as applied 2022)",
   "Groundnut rosette disease (GRD) severity scored 1-5 (1 no visible foliar symptoms / highly resistant to 5 severe symptoms on 71-100% foliage, stunted or dead / highly susceptible; Waliyar et al. 2007 scale Table 3 as applied in the 2022 Uganda study at R2/R4/R7/R8).",
   "Score rosette severity 1-5 per Waliyar Table 3 at declared growth stages (2022 application).",
   "Score foliar rosette symptoms 1-5 per Table 3 (% foliage bands + stunting/death states as printed) at beginning peg formation (R2), beginning pod formation (R4), beginning maturity (R7) and/or harvest maturity (R8) — declare stage per observation; rain-fed hotspot screening context as in study.",
   "plots at R2/R4/R7/R8 stages (stage declared per score)", ["Severity (foliage %) basis ONLY — GRD incidence % collected in the same study (R2-R7, Equation 1) is a different measure and is deferred, never pooled with severity scores.", "Late-leaf-spot 1-9 visual scores in same study use Subrahmanyam scale already packed via 1995 bulletin modified scale — different publication basis flagged in pack; rosette is a distinct virus disease, never pooled with LLS."],
   "ordinal", ORD([1, 2, 3, 4, 5], "Source states (Table 3): 1 no visible symptoms (highly resistant); 2 rosette symptoms on 1-20% foliage, no obvious stunting (resistant); 3 symptoms on 21-50% foliage and stunting (moderately resistant); 4 severe symptoms on 51-70% foliage and stunting (susceptible); 5 severe symptoms on 71-100% foliage, stunted or dead plants (highly susceptible)."), ["disease"],
   f"Exploration of Alternative Approaches to Phenotyping of Late Leaf Spot and Groundnut Rosette Virus Disease (Frontiers in Plant Science, 2022), Table 3 GRD severity scale (Waliyar et al. 2007) applied at R2/R4/R7/R8. HTML sha256 {GN_SHA} (as retrieved).", source=8, anatomy="foliage (rosette severity)", co=CO_NONE.replace("CO index", "CO_337 index")),
],
# ---------------- wheat (CIMMYT guide pack source 1, Ch.20) ----------------
"wheat": [
 C("spike-tipping-proportion-2012", "Spike tipping, proportion of spikes affected (wheat field guide)",
   "Proportion of spikes in the plot affected by spike tipping (premature senescence of upper spike half from induced spikelet sterility) scored 0-10 in 10% increments around mid grain-filling or within a few days of a stress event, with a second assessment 7-10 days later (Guide Ch. 20; 10 plants/culms per plot, aim 30 per treatment; DAE/stage/cause recorded).",
   "Score proportion of tipped spikes 0-10 (10% increments) per Guide Ch. 20 protocol.",
   "From 45-degree plot view plus close culm inspection, rate proportion of spikes affected 0 (0%) to 10 (100%) in 10% increments around mid grain-filling (stress effects) or within a few days of an exceptional event (e.g. frost); repeat after 7-10 days; record DAE, developmental stage and probable cause; calibrate observers (one observer per replicate).",
   "10 plants/culms per plot (aim 30 per treatment); two assessments", ["Proportion-of-spikes basis ONLY — within-spike severity proportion (second Ch. 20 sub-score, Fig. 20.2) is a separate deferred concept; never pool.", "Subjective scoring with observer-calibration requirement as printed — record observer(s) per study."],
   "ordinal", ORD([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 0 (0%) to 10 (100%) in increments of 10% — proportion of spikes within the plot affected by tipping (Ch. 20 scoring i)."), ["physiology"],
   f"Physiological Breeding II: A Field Guide to Wheat Phenotyping (CIMMYT, 2012; dataset v2.1 2017), Chapter 20 Spike tipping scoring, printed pp.113-114. PDF sha256 {WH_SHA}.", source=1, stage="around mid grain-filling / post-event + 7-10 d", anatomy="spike (tipping)", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("lodging-proportion-2012", "Lodging, proportion of culms affected (wheat field guide)",
   "Proportion of culms affected by lodging (stem and/or root lodging distinguished) scored 0-10 in 10% increments as soon as possible after the lodging event and re-assessed at least every 7-10 days, with average stem angle class (0 vertical / 1 to 45° / 2 45-90°) and lodging-score formula recorded (Guide Ch. 20, Eq. 20.1).",
   "Score proportion lodged 0-10 (10% increments) plus angle class/formula per Guide Ch. 20.",
   "As soon as possible after lodging event (angle changes with time), rate proportion of culms affected 0-10 in 10% increments and average angle class (0, 1 to 45°, 2 45-90° from vertical), record lodging type (stem vs root); re-assess at least every 7-10 days; compute LS = proportion x degree per Eq. 20.1 where reported (example: 0.50 x 30 = 15 as printed).",
   "plot culms post-anthesis (10 plants/culms per plot sampling in Ch. 20 general protocol)", ["Proportion basis is the encoded scale; angle class and LS formula are companion records per study. Guide inconsistency flagged: Eq. 20.1 example multiplies by 30 (degrees) while scoring ii defines 0/1/2 angle classes — transcribe both as printed, flag for reviewer, never silently reconcile.", "Post-anthesis timing/protocol as printed — declare event timing per study."],
   "ordinal", ORD([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 0 (0%) to 10 (100%) in increments of 10% — proportion of culms within the plot affected by lodging (Ch. 20 scoring i); companion angle scale 0/1/2 and LS formula in method text."), ["harvestability"],
   f"Physiological Breeding II (CIMMYT 2012), Chapter 20 Lodging scoring + Eq. 20.1, printed p.115. PDF sha256 {WH_SHA}.", source=1, stage="post-anthesis, as soon as possible after event; re-assess 7-10 d", anatomy="culm (lodging proportion)", co=CO_NONE.replace("CO index", "CO_321 index")),
],
}

DROPPED = {
 "rice": "Phase C deferred (no scale+sampling+conditions package encoded): panicle blast (packed leaf-blast trait exists; panicle-blast severity formula in SES not encoded this wave), narrow brown leaf spot/leaf scald/bacterial leaf streak eyespot-leafsmut reuses, virus/MLO set (tungro/grassy stunt/ragged stunt/yellow dwarf/RYMV/hoja blanca — symptom scales exist but vector/inoculation protocols not packaged here), sheath blight/rot, grain discoloration (postharvest-adjacent, deferred), false/kernel smut, udbatta/bakanae/stem rot/ufra, rodent/bird injury, brown planthopper (near-duplicate GLH-type scale — one hopper concept packed this wave), whitebacked planthopper/delphacid (same scale family, deferred), stem-borer whiteheads (separate SES scale/stage, deferred), leaffolder/gall midge/caseworm/whorl maggot/rice bug/thrips, alkali injury (shared Alk/Sal scale — salt packed Wave 8, alkali still deferred), iron toxicity, phosphorus deficiency (relative-tiller % + greenhouse/field equations inspected — deferred to nutrient family), zinc deficiency, vegetative/reproductive cold scales (17-18°C±1, different temps/scales), heat tolerance spikelet-fertility scale (overlaps packed spikelet-fertility basis), drought/submergence (packed injury/recovery/survival traits).",
 "sorghum": "Deferred: shoot-fly deadheart visual 1-9 and cage techniques (packed shootfly deadheart incidence-28dae trait covers field basis; manual visual-scale variant not duplicated), stem-borer deadhearts + chaffy/broken panicle columns of Table 3 (same screening, separate columns/stages — cap-deferred), stem-borer staging/tunneling observations, midge grain-yield-loss % (paired infested/noninfested basis), head-bug (mirid) screening/damage rating (manual describes cage/infester-row methods; damage-rating table not fully extracted this wave — deferred rather than partially encoded), grain-mold TGMR threshed stage + laboratory/greenhouse individual-fungus screens (IB72 §5.1.1.2-3, deferred), per-fungus colonization % (recorded alongside PGMR/TGMR in IB72 — deferred as separate concepts).",
 "pearl-millet": "Deferred: ergot Fig. 15 pictorial class scale as ordinal classes (continuous % encoded; figure classes need reviewer plate check), smut screening (IB24/companion sources not packaged here), downy-mildew (packed traits exist; unresolved denominator/infector-row protocol retained from Wave 8 audit), pollen-pigment/ergot pollen-management variants (control measures, not traits).",
 "pigeonpea": "Deferred: wilt pot direct-sowing vs transplanting variants encoded as declared-basis alternatives within the single wilt concept procedure (never pooled) — separate variant traits not created; phytophthora pot soil-drench/spray variants likewise declared-basis within one concept; sterility-mosaic spreader-row field variant declared-basis within one concept; multiple-disease-resistance combined screening (printed p.13) not encoded as a composite trait; rating scale for >50-plant lines (bulletin states scale differs — not printed here, gap recorded).",
 "groundnut": "Deferred: GRD incidence % (Equation 1 pathway in 2022 study — different measure from severity, deferred), HTP proxy indices (NDVI/RGB/thermal models predicting visual scores — prediction models, not primary disease scales; recorded as methods context only), LLS visual scores under 2022 study (Subrahmanyam 1-9 as applied there duplicates packed 1995 modified-scale basis — not duplicated).",
 "wheat": "Deferred: within-spike tipping severity proportion (Ch.20 scoring ii, Fig. 20.2), vegetative-damage proportion/severity pair (Ch.20, generic damage scoring with cause recorded — no single disease-specific scale), rust Fig. 20.5 (adapted Cobb image — packed rust-severity-cobb trait already covers; full rust challenge method remains pack unresolved), septoria (guide references measurement literature only, no protocol chapter), frost/heat damage scoring beyond tipping/lodging events.",
 "maize": "No Phase C-1 additions: pack CIMMYT drought/heat manuals remain bot-walled on re-fetch and no other inspected disease/stress screening protocol exists in pack sources (Frontiers 2012/Biology 2024 phenology contents already packed in Waves 4/8 bases). Recorded gap — revisit if manuals become retrievable.",
 "cotton": "No Phase C-1 additions: no inspected disease/insect/stress screening manual in pack sources (UPOV/USDA/CIRCOT sources cover morphology/fibre/yield already packed in Waves 8 bases). Pack unresolved for stress/insect/disease candidate protocols retained verbatim.",
 "finger-millet": "No Phase C-1 additions: blast/pathology already deeply packed (neck/leaf/finger/floret traits, Waves pre-8 + audit); 1985/2010/2012-2024 sources inspected in Wave 8 contain no additional distinct prescribed screening scale not already represented — adding further blast variants would duplicate audited concepts. Drought physiology (RWC, field exposure) already packed.",
}

EXPECTED_SHA = {
    "rice": [RI_SHA],
    "sorghum": [SG_SHA, SM_SHA],
    "pearl-millet": [PE_SHA],
    "pigeonpea": [PP_SHA],
    "groundnut": [GN_SHA],
    "wheat": [WH_SHA],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crop", required=True, choices=sorted(CONCEPTS))
    a = ap.parse_args()
    pack = a.crop
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    srcs = [load(base / rel) for rel in man["source_files"]]
    existing = [load(base / rel) for rel in man["record_files"]]
    existing_slugs = {r["local_code"].removesuffix("-trait") for r in existing if r["kind"] == "trait"}
    for c in CONCEPTS[pack]:
        if c["slug"] in existing_slugs:
            raise SystemExit(f"refusing duplicate concept {c['slug']} in {pack} (already packed)")
    seq = max(int(r["id"].split("-")[-1]) for r in existing)
    taxon = man.get("taxon_scientific_name")
    namespace = existing[0]["namespace"]
    id_prefix = existing[0]["id"][: existing[0]["id"].rfind("-") + 1]
    concepts = CONCEPTS[pack]
    before_slugs = existing_slugs
    before_trait_records = sum(1 for r in existing if r["kind"] == "trait")
    before_files = len(man["record_files"])
    before_domains = sorted({d for r in existing if r["kind"] == "trait" for d in (r["details"].get("trait_domains") or [])})
    new_files, added = [], []
    for c in concepts:
        src = srcs[c["source"] - 1]
        ids, files = {}, {}
        for kind in ["trait", "method", "scale", "variable"]:
            seq += 1
            ids[kind] = f"{id_prefix}{seq:012d}"
            files[kind] = base / "records" / f"{seq:02d}-{c['slug']}-{kind}.json"
            if files[kind].exists():
                raise SystemExit(f"refusing to overwrite {files[kind]}")

        def rec(kind, label, definition, details):
            return {"schema_version": "0.1.0", "id": ids[kind], "version": 1, "kind": kind,
                    "namespace": namespace, "local_code": f"{c['slug']}-{kind}", "label": label,
                    "definition": definition, "status": "candidate", "origin": "bijmantra",
                    "evidence_class": "verified-primary", "source_ids": [src["id"]],
                    "provenance": {"created_by_type": "agent", "created_by": CREATED_BY, "accessed_date": DATE,
                                   "evidence_locator": c["locator"],
                                   "source_release": src.get("release", "")},
                    "scope": {"taxon": taxon, **({"stage": c["stage"]} if c.get("stage") else {}), **({"anatomy": c["anatomy"]} if c.get("anatomy") else {})},
                    "details": details}

        sd = {"scale_type": c["scale_type"], "value_domain": c["domain"]}
        if c.get("unit"):
            sd["unit"] = c["unit"]
        objs = [
            rec("trait", c["label"], c["trait_def"],
                {"trait_domains": c["domains"], "research_purposes": ["source-specific fingerprinting and experimental phenotyping"], "documentation_level": "D2"}),
            rec("method", c["label"] + " — method", c["method_def"],
                {"procedure": c["procedure"], "sampling_unit": c["sampling"], "assumptions": c["assumptions"]}),
            rec("scale", c["label"] + " — scale", c["trait_def"], sd),
            rec("variable", c["label"] + " — variable",
                f"Source-specific combination of trait, method and scale: {c['label']}.",
                {"trait_ref": {"id": ids["trait"], "version": 1},
                 "method_ref": {"id": ids["method"], "version": 1},
                 "scale_ref": {"id": ids["scale"], "version": 1},
                 "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}),
        ]
        for kind, obj in zip(["trait", "method", "scale", "variable"], objs):
            dump(files[kind], obj)
            new_files.append(f"records/{files[kind].name}")
        added.append({"trait": c["slug"], "label": c["label"], "locator": c["locator"],
                      "source_id": src["id"], "co_candidate": c.get("co"), "domains": c["domains"]})
    append_manifest(base, man, new_files)
    rep = load(base / "report.json")
    rep["records_candidate"] = len(man["record_files"])
    cov = list(rep.get("coverage_domains") or [])
    for c in concepts:
        for d in c["domains"]:
            if d not in cov:
                cov.append(d)
    rep["coverage_domains"] = cov
    val = rep.setdefault("validation", {})
    val["notes"] = (val.get("notes", "") + f" PACK-EXPAND-009 ({DATE}) added {len(concepts)} Phase C candidate traits from inspected screening protocols (pre-existing records unchanged); see reports/pack-expansion-009/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-009 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-009", "start_commit": "cbe27c0569f8ec93f2f7e170e1d766676bfab2b9", "crops": {}}
    reg["crops"][pack] = {"before_distinct_trait_slugs": len(before_slugs),
                          "before_trait_records": before_trait_records,
                          "before_domains": before_domains,
                          "before_records": before_files,
                          "after_distinct_trait_slugs": len(before_slugs) + len(concepts),
                          "after_trait_records": before_trait_records + len(concepts),
                          "after_domains": sorted(set(before_domains) | {d for c in concepts for d in c["domains"]}),
                          "after_records": len(man["record_files"]),
                          "added": added, "dropped_or_deferred": DROPPED.get(pack, "")}
    dump(reg_p, reg)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    if not rep_p.is_file():
        rep_p.write_text("# PACK-EXPAND-009 crop expansion report (Phase C-1)\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. Phase C rule: every concept has an inspected primary protocol (scale + sampling + conditions). All new records are candidates pending independent review. Pre-existing claims audited in reports/pack-expansion-008/CLAIM-AUDIT-008.json.\n", encoding="utf-8")
    existing_text = rep_p.read_text(encoding="utf-8")
    if f"## {pack} (" not in existing_text:
        sec = [f"\n## {pack} (+{len(concepts)} traits: {len(before_slugs)} distinct slugs → {len(before_slugs) + len(concepts)})", ""]
        for c in concepts:
            sec.append(f"- **{c['label']}** — `{c['slug']}` · locator: {c['locator']} · domains: {', '.join(c['domains'])}")
        sec += ["", f"Dropped/deferred: {DROPPED.get(pack, '')}", ""]
        with open(rep_p, "a", encoding="utf-8") as fh:
            fh.write("\n".join(sec))
    print(pack, "added", len(concepts), "traits;", len(new_files), "records; seq now", seq)
    return 0


def append_manifest(base, man, new_files):
    for rel in new_files:
        if rel not in man["record_files"]:
            man["record_files"].append(rel)
    dump(base / "manifest.json", man)
    locks = load(base / "record-locks.sha256.json")
    for rel in new_files:
        locks["files"][rel] = sha_bytes(base / rel)
    dump(base / "record-locks.sha256.json", locks)


if __name__ == "__main__":
    raise SystemExit(main())
