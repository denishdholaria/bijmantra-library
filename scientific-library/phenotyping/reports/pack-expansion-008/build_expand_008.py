#!/usr/bin/env python3
"""PACK-EXPAND-008 expansion generator (Phase B deep packs).

Usage: python3 build_expand_008.py --crop <pack>

Adds candidate trait->method->scale->variable sets to ONE existing deep
pack, continuing its ID sequence (prefix derived from existing records).
Existing records are never modified. Manifest (records; plus sources for
maize's newly retrieved 1991 descriptor book), locks, pack report and
ONTOLOGY-CROSSWALK.md are updated additively.

Precondition: build_claim_audit_008.py has been run on the pre-expansion
state (CLAIM-AUDIT-008.json) so new concepts do not duplicate audited
existing definitions.

Sources re-fetched 2026-12-15; SHAs computed on retrieved bytes:
  rice SES 2013      1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002 (pack source 1)
  sorghum 1993       0b0658debb61a5bc7026328f2e4813e806589cdd10a463a5a5dfa329815431a9 (pack source 1)
  pearl millet 1993  168954a31e09f04314ff3ae68ea28fd3829776eb2e1bbde38aa2e63fcb59b3a9 (pack source 1, scanned)
  groundnut 1992     725b8d421bc0779d93dd05d7f098f0bc4de348763498095f6828f20a145628f9 (pack source 2 transcription; CGSpace 10568/72881 scan, page-image read)
  groundnut rust95   7abf0719e7f7ce11bd68a038433debdabf689b7db76ead9df6a025380270e8fb (pack source 3)
  pigeonpea 1993     d761300f5fe2f68b3b98e2de033b00ade9fdf3fe1468b0e0f3929620d9500812 (pack source 2)
  wheat UPOV TG/3/12 e6c1e9ef3555a210f6112fca8bc96952f08c4c755a86b6d9de680c7da52699cf (pack source 2)
  cotton UPOV TG/88/7 b155585d1326c0d1af8347194510012f63472b0161419d588e34eef34d494c5d (pack source 1)
  maize 1991         bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e (NEW pack source 8; CGSpace 10568/72886)
  finger millet 1985 9066cc82871ddad0fe457a04dde3d408eeb942dcc536c0df4dccd5f9ac1f512e (pack source 1 transcription; original scan read via page images)
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-15"
CREATED_BY = "PACK-EXPAND-008 Phase B deep-packs expansion (agent)"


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
SO_SHA = "0b0658debb61a5bc7026328f2e4813e806589cdd10a463a5a5dfa329815431a9"
PE_SHA = "168954a31e09f04314ff3ae68ea28fd3829776eb2e1bbde38aa2e63fcb59b3a9"
GN_SHA = "725b8d421bc0779d93dd05d7f098f0bc4de348763498095f6828f20a145628f9"
GR_SHA = "7abf0719e7f7ce11bd68a038433debdabf689b7db76ead9df6a025380270e8fb"
PP_SHA = "d761300f5fe2f68b3b98e2de033b00ade9fdf3fe1468b0e0f3929620d9500812"
WH_SHA = "e6c1e9ef3555a210f6112fca8bc96952f08c4c755a86b6d9de680c7da52699cf"
CT_SHA = "b155585d1326c0d1af8347194510012f63472b0161419d588e34eef34d494c5d"
MZ_SHA = "bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e"
FM_SHA = "9066cc82871ddad0fe457a04dde3d408eeb942dcc536c0df4dccd5f9ac1f512e"

CO_NONE = "no candidate verdict asserted in this wave: local CO index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review"

CONCEPTS = {
# ---------------- rice (SES 2013, pack source 1) ----------------
"rice": [
 C("seedling-vigour-ses", "Seedling/vegetative vigour (rice, SES)",
   "Seedling or vegetative vigour scored 1-9 at seedling stage (growth stage 2) or vegetative stage (stage 3), integrating tillering, height, leaf number/area/greenness as printed (SES trait 1 Vg).",
   "Score vigour into source states 1,3,5,7,9 at seedling/vegetative stage (SES trait 1).",
   "At seedling (stage 2) or vegetative (stage 3) stage, score population vigour 1 extra vigorous to 9 very weak per SES state definitions (tiller presence at leaf stages as printed).",
   "plot population at growth stage 2 (seedling) or 3 (vegetative), per study declaration", ["Stage basis (seedling vs vegetative) MUST be declared per study — SES prescribes both stages for this trait; never pool across stages.", "Composite score (tillering/height/leaf factors interact as printed) — record basis per study. Distinct from packed traits; no seedling-vigour trait existed in pack."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 extra vigorous (5-6 leaf plants with 2+ tillers in majority); 3 vigorous (4-5 leaf, 1-2 tillers); 5 normal (4-leaf); 7 weak (3-4 leaves, no tillers); 9 very weak (stunted, yellowing)."), ["physiology"],
   f"IRRI Standard Evaluation System for Rice, fifth edition (2013), trait 1 Seedling/Vegetative Vigor (Vg), printed p.12. PDF sha256 {RI_SHA}.", stage="seedling/vegetative (stages 2-3)", anatomy="whole plant (seedling/vegetative)", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("tillering-ability-ses", "Tillering ability (rice, SES)",
   "Degree of tillering ability scored 1-9 at growth stage 5, representing most plants in the plot (SES trait 2 Ti; environment/nutrient/spacing caveats as printed).",
   "Score tillering ability into source states 1,3,5,7,9 at stage 5 (SES trait 2).",
   "At growth stage 5, score tillering as very high (1) to very low (9) per SES tiller-count bands, representing most plants in the plot.",
   "plot plants at growth stage 5 (20x20 cm spacing note as printed)", ["Spacing/nutrient/environment strongly influence the score as printed — declare per study.", "State 3 printed as '20/25 tillers/plant' (ambiguous slash retained verbatim in scale description) — flag for reviewer; do not silently reinterpret."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very high (>25 tillers/plant); 3 good ('20/25 tillers/plant' as printed); 5 medium (10-19); 7 low (5-9); 9 very low (<5)."), ["morphology"],
   f"IRRI SES fifth edition, trait 2 Tillering Ability (Ti), printed p.12. PDF sha256 {RI_SHA}.", stage="growth stage 5", anatomy="tillers", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("lodging-incidence-ses", "Lodging incidence, % plants lodged (rice, SES)",
   "Percentage of plants lodged, indicated at growth stages 6-9 (SES trait 4 Lg; no class scale printed).",
   "Record percentage of lodged plants at stages 6-9 (SES trait 4).",
   "At growth stages 6-9, count lodged plants and record percentage.",
   "plot plants at growth stages 6-9 (percentage basis per study)", ["SES gives the measure (% plants lodged) with no class bands — record raw percentage and counting rule per study.", "Distinct from packed culm-strength push-test concept (trait 3) — incidence outcome vs stiffness test; never pool."],
   "continuous", {"description": "Percentage of plants lodged (0-100), stages 6-9; counting rule per study.", "minimum": 0, "maximum": 100}, ["harvestability"],
   f"IRRI SES fifth edition, trait 4 Lodging Incidence (Lg), printed p.13. PDF sha256 {RI_SHA}.", stage="growth stages 6-9", anatomy="whole plant (lodging)", unit="%", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("maturity-days-ses", "Days to maturity (rice, SES)",
   "Number of days from seeding to grain ripening when 85% of grains on the panicle are mature (SES trait 11 Mat).",
   "Count days from seeding to 85% mature grains on panicle (SES trait 11).",
   "Count days from seeding until 85% of grains on panicle are mature.",
   "plot/panicles (85% criterion), single seeding", ["Origin is seeding as printed (not transplanting/emergence) — declare per study; distinct phenology origin from any other basis.", "Completes phenology arc (no days-to-flowering/maturity trait was packed; SES agronomic list prescribes no flowering-days trait)."],
   "integer", {"description": "Days from seeding to 85% grains mature (minimum 0).", "minimum": 0}, ["phenology"],
   f"IRRI SES fifth edition, trait 11 Maturity (Mat), printed p.14. PDF sha256 {RI_SHA}.", stage="grain ripening (85% mature)", anatomy="panicle/grain", unit="days", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("panicle-exsertion-ses", "Panicle exsertion (rice, SES)",
   "Extent to which the panicle is exserted above the flag leaf sheath, scored 1-9 at growth stages 7-9 near maturity (SES trait 7 Exs).",
   "Score panicle exsertion into source states 1,3,5,7,9 at stages 7-9 (SES trait 7).",
   "Near maturity (stages 7-9), score exsertion from enclosed (1) to well exserted (9) per panicle-base vs flag-leaf-collar definitions as printed.",
   "panicles at growth stages 7-9 (basis per study)", ["Panicle-base position definitions as printed — record basis per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 enclosed; 3 partly exserted (base slightly beneath flag-leaf collar); 5 just exserted (base coincides with collar); 7 moderately well exserted; 9 well exserted."), ["morphology", "reproductive"],
   f"IRRI SES fifth edition, trait 7 Panicle Exsertion (Exs), printed p.14. PDF sha256 {RI_SHA}.", stage="growth stages 7-9 (near maturity)", anatomy="panicle", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("salt-injury-ses", "Salt injury (rice, SES, problem soils)",
   "Salt injury scored 1-9 at growth stages 3-4 against resistant/susceptible checks, salt-specific symptom wording (whitish/rolled leaves) as printed (SES traits 70-71 Alk/Sal shared scale).",
   "Score salt injury into source states 1,3,5,7,9 at stages 3-4 (SES traits 70-71, salt variants).",
   "At stages 3-4, score salt injury 1 (near normal) to 9 (almost all dead/dying) using salt symptom states, with resistant/susceptible checks as printed.",
   "field/greenhouse plots at growth stages 3-4 vs standard checks", ["SES prints ONE shared Alk/Sal scale; this record encodes the SALT symptom variants only — alkali variants deferred separately (never pool salt and alkali scores).", "Field heterogeneity caveat and replication note as printed — declare per study. Addresses pack unresolved 'full salinity regimes' only for this seedling-stage injury score; full stress regimes remain unresolved."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states (salt variants): 1 growth/tillering nearly normal; 3 nearly normal, some tillering reduction, whitish/rolled leaves; 5 growth/tillering reduced, most leaves whitish/rolled, few elongating; 7 growth ceases, most leaves dry, some dying; 9 almost all dead/dying."), ["abiotic-stress"],
   f"IRRI SES fifth edition, traits 70-71 Alkali/Salt Injury (Sal salt variants), printed p.34. PDF sha256 {RI_SHA}.", stage="growth stages 3-4", anatomy="whole plant", co=CO_NONE.replace("CO index", "CO_320 index")),
],
# ---------------- sorghum (1993 descriptors, pack source 1) ----------------
"sorghum": [
 C("leaf-midrib-colour-1993", "Leaf midrib colour (sorghum, IBPGR descriptors)",
   "Leaf midrib colour at harvest scored with RHS colour codes: white, dull green, yellow, brown, purple or other (descriptor 4.1.5).",
   "Classify leaf midrib colour into source states 1-6 with RHS codes (descriptor 4.1.5).",
   "At harvest, classify midrib colour (white 1, dull green 2, yellow 3, brown 4, purple 5, other 6 specify in NOTES 4.4) with RHS groups as printed.",
   "leaf midribs at harvest (basis per study)", ["RHS chart edition must be declared per study."],
   "nominal", ORD([1, 2, 3, 4, 5, 6], "Source states: 1 white (white group 155B); 2 dull green (greyed-green 191C); 3 yellow (yellow group 7A/7B); 4 brown (greyed-orange 165C); 5 purple (greyed-purple 183A-D); 6 other (specify NOTES 4.4)."), ["morphology"],
   f"IBPGR/ICRISAT Descriptors for Sorghum (1993), descriptor 4.1.5, printed p.15. PDF sha256 {SO_SHA}.", stage="harvest", anatomy="leaf midrib", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("waxy-bloom-1993", "Waxy bloom (sorghum, IBPGR descriptors)",
   "Waxy bloom (epicuticular bloom) presence scored slightly present through completely bloomy (descriptor 4.1.6, states 3/5/7/9).",
   "Score waxy bloom into source states 3,5,7,9 (descriptor 4.1.6).",
   "Score bloom as slightly present (3), medium (5), mostly bloomy (7) or completely bloomy (9).",
   "plants (basis per study)", ["Grouped states as printed — record basis/stage per study (descriptor gives no stage)."],
   "ordinal", ORD([3, 5, 7, 9], "Source states: 3 slightly present; 5 medium; 7 mostly bloomy; 9 completely bloomy."), ["morphology"],
   f"IBPGR/ICRISAT Descriptors for Sorghum (1993), descriptor 4.1.6, printed p.16. PDF sha256 {SO_SHA}.", anatomy="plant surface (bloom)", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("grain-covering-1993", "Grain covering by glumes (sorghum, IBPGR descriptors)",
   "Amount of grain covered by glumes at maturity: 25%, 50%, 75%, fully covered, or glumes longer than grain (descriptor 4.2.4, Fig. 3).",
   "Classify grain covering into source states 1,3,5,7,9 at maturity (descriptor 4.2.4).",
   "At maturity, classify glume covering per Fig. 3 states (25% covered to glumes longer than grain).",
   "grains/panicles at maturity (basis per study)", ["Figure-based (Fig. 3) — record basis per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 25% grain covered; 3 50% covered; 5 75% covered; 7 grain fully covered; 9 glumes longer than grain."), ["morphology", "seed"],
   f"IBPGR/ICRISAT Descriptors for Sorghum (1993), descriptor 4.2.4 + Fig. 3, printed p.17. PDF sha256 {SO_SHA}.", stage="maturity", anatomy="glumes/grain", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("shattering-1993", "Shattering (sorghum, IBPGR descriptors)",
   "Shattering scored very low through very high (descriptor 4.2.6, states 1/3/5/7/9).",
   "Score shattering into source states 1,3,5,7,9 (descriptor 4.2.6).",
   "Score shattering as very low (1), low (3), intermediate (5), high (7) or very high (9).",
   "panicles/plants (basis per study)", ["Descriptor gives no stage/sampling — declare per study; harvestability domain was uncovered in pack."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very low; 3 low; 5 intermediate; 7 high; 9 very high (shattering)."), ["harvestability"],
   f"IBPGR/ICRISAT Descriptors for Sorghum (1993), descriptor 4.2.6, printed p.18. PDF sha256 {SO_SHA}.", anatomy="panicle (shattering)", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("seedling-vigour-1993", "Seedling vigour (sorghum, IBPGR descriptors)",
   "Seedling vigour observed 15 days after emergence, scored low/intermediate/high (evaluation descriptor 6.1.1, states 3/5/7).",
   "Score seedling vigour at 15 days after emergence into states 3,5,7 (descriptor 6.1.1).",
   "15 days after emergence, score vigour as low (3), intermediate (5) or high (7).",
   "seedlings at 15 days after emergence (basis per study)", ["Timing is descriptor-prescribed — record emergence basis per study."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 low; 5 intermediate; 7 high (seedling vigour, 15 days after emergence)."), ["physiology"],
   f"IBPGR/ICRISAT Descriptors for Sorghum (1993), evaluation descriptor 6.1.1, printed p.24. PDF sha256 {SO_SHA}.", stage="15 days after emergence", anatomy="seedling", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("lodging-susceptibility-1993", "Lodging susceptibility (sorghum, IBPGR descriptors)",
   "Lodging susceptibility scored low/intermediate/high (evaluation descriptor 6.1.2, states 3/5/7).",
   "Score lodging susceptibility into states 3,5,7 (descriptor 6.1.2).",
   "Score lodging susceptibility as low (3), intermediate (5) or high (7) (stage per study).",
   "whole stand/plants (basis per study)", ["Descriptor gives no stage — declare scoring stage/basis per study; harvestability domain was uncovered in pack."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 low; 5 intermediate; 7 high (lodging susceptibility)."), ["harvestability"],
   f"IBPGR/ICRISAT Descriptors for Sorghum (1993), evaluation descriptor 6.1.2, printed p.24. PDF sha256 {SO_SHA}.", anatomy="whole plant (lodging)", co=CO_NONE.replace("CO index", "CO_324 index")),
],
# ---------------- pearl millet (1993 descriptors scanned, pack source 1) ----------------
"pearl-millet": [
 C("stem-diameter-1993", "Stem diameter (pearl millet, IBPGR descriptors)",
   "Stem diameter in mm between the 3rd and 4th node from the top at dough stage (descriptor 4.1.2).",
   "Measure stem diameter (mm) between 3rd-4th nodes from top at dough stage (descriptor 4.1.2).",
   "At dough stage, measure stem diameter between the third and fourth nodes from the top (mm).",
   "stems at dough stage (node-position basis per study)", ["Node position/stage are descriptor-defined — record per study.", "Scanned source read via page images; printed pages cited from book pagination."],
   "continuous", {"description": "Stem diameter in mm, between 3rd-4th nodes from top at dough stage (minimum 0).", "minimum": 0}, ["morphology"],
   f"Descriptors for Pearl Millet (IBPGR/ICRISAT 1993), descriptor 4.1.2, printed p.13 (scanned PDF read via page images). PDF sha256 {PE_SHA}.", stage="dough stage", anatomy="stem", unit="mm", co=CO_NONE.replace("CO index", "CO_327 index")),
 C("tillering-attitude-1993", "Tillering attitude (pearl millet, IBPGR descriptors)",
   "Tillering attitude at head emergence: erect, intermediate or spreading (descriptor 4.1.4, states 3/5/7).",
   "Score tillering attitude at head emergence into states 3,5,7 (descriptor 4.1.4).",
   "At head emergence, score tillering attitude as erect (3), intermediate (5) or spreading (7).",
   "plants at head emergence (basis per study)", ["Stage descriptor-defined — record per study. Distinct from packed productive-tiller count (4.1.6)."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 erect; 5 intermediate; 7 spreading (tillering attitude at head emergence)."), ["morphology"],
   f"Descriptors for Pearl Millet (1993), descriptor 4.1.4, printed p.14 (page-image reading). PDF sha256 {PE_SHA}.", stage="head emergence", anatomy="tillers (attitude)", co=CO_NONE.replace("CO index", "CO_327 index")),
 C("lodging-susceptibility-1993", "Lodging susceptibility (pearl millet, IBPGR descriptors)",
   "Lodging susceptibility at dough stage scored low/intermediate/high (descriptor 4.1.9, states 3/5/7).",
   "Score lodging susceptibility at dough stage into states 3,5,7 (descriptor 4.1.9).",
   "At dough stage, score lodging susceptibility as low (3), intermediate (5) or high (7).",
   "whole stand/plants at dough stage (basis per study)", ["Stage descriptor-defined — record per study; harvestability domain was uncovered in pack."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 low; 5 intermediate; 7 high (lodging susceptibility at dough stage)."), ["harvestability"],
   f"Descriptors for Pearl Millet (1993), descriptor 4.1.9, printed p.14 (page-image reading). PDF sha256 {PE_SHA}.", stage="dough stage", anatomy="whole plant (lodging)", co=CO_NONE.replace("CO index", "CO_327 index")),
 C("spike-shape-1993", "Spike shape (pearl millet, IBPGR descriptors)",
   "Spike shape at dough stage: cylindrical through globose or other, figure-defined (descriptor 4.2.1 + Fig. 1, states 1-10).",
   "Classify spike shape at dough stage into source states 1-10 per Fig. 1 (descriptor 4.2.1).",
   "At dough stage, classify shape as cylindrical (1), conical (2), spindle (3), club (4), candle (5), dumb-bell (6), lanceolate (7), oblanceolate (8), globose (9) or other (10 specify in NOTES 4.5) per Fig. 1.",
   "spikes at dough stage (figure basis per study)", ["Figure-based (Fig. 1) — side-profile definitions as printed in descriptor text; record basis per study."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 1 cylindrical; 2 conical; 3 spindle; 4 club; 5 candle; 6 dumb-bell; 7 lanceolate; 8 oblanceolate; 9 globose; 10 other (specify NOTES 4.5) — spike shape at dough, Fig. 1."), ["morphology"],
   f"Descriptors for Pearl Millet (1993), descriptor 4.2.1 + Fig. 1, printed pp.15-16 (page-image reading). PDF sha256 {PE_SHA}.", stage="dough stage", anatomy="spike", co=CO_NONE.replace("CO index", "CO_327 index")),
 C("spike-length-1993", "Spike length (pearl millet, IBPGR descriptors)",
   "Spike length in cm at dough stage (descriptor 4.3.1).",
   "Measure spike length at dough stage in cm (descriptor 4.3.1).",
   "At dough stage, measure spike length (cm) on sampled spikes per study protocol.",
   "spikes at dough stage (sample basis per study)", ["Descriptor heading/unit only — endpoints (bristle inclusion) per study must be declared; do not invent protocol. Distinct from packed spike thickness/density."],
   "continuous", {"description": "Spike length in cm at dough stage (minimum 0); endpoints per study.", "minimum": 0}, ["morphology"],
   f"Descriptors for Pearl Millet (1993), descriptor 4.3.1, printed p.18 (page-image reading). PDF sha256 {PE_SHA}.", stage="dough stage", anatomy="spike", unit="cm", co=CO_NONE.replace("CO index", "CO_327 index")),
 C("seed-colour-1993", "Seed colour (pearl millet, IBPGR descriptors)",
   "Seed colour after threshing scored with RHS codes from ivory through a white/grey grain mixture on the same spike (descriptor 4.4.1, states 1-10).",
   "Classify seed colour after threshing into source states 1-10 with RHS codes (descriptor 4.4.1).",
   "After threshing, classify seed colour (ivory 1 to purplish black 9, mixture of white and grey grains on same spike 10) per RHS groups as printed.",
   "seed lots after threshing (sample basis per study)", ["RHS chart edition must be declared per study."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 1 ivory (yellow-white 158A); 2 cream (orange-white 159A); 3 yellow (yellow 8C); 4 grey (grey 201); 5 deep grey (black 202B); 6 grey brown (brown 199); 7 brown (brown 200); 8 purple (purple 79B); 9 purplish black; 10 mixture of white and grey grains on same spike."), ["seed", "quality"],
   f"Descriptors for Pearl Millet (1993), descriptor 4.4.1, printed p.19 (page-image reading). PDF sha256 {PE_SHA}.", stage="after threshing", anatomy="seed", co=CO_NONE.replace("CO index", "CO_327 index")),
],
# ---------------- groundnut (1992 descriptors pack source 2; rust bulletin source 3) ----------------
"groundnut": [
 C("growth-habit-1992", "Growth habit (groundnut, IBPGR/ICRISAT descriptors)",
   "Growth habit recorded at podding stage for plants at 10-15 cm interplant spacing: procumbent-1, procumbent-2, decumbent-1/2/3, erect or other (descriptor 4.1.2, Fig. 1).",
   "Classify growth habit at podding into source states 1-7 per Fig. 1 (descriptor 4.1.2).",
   "At podding stage (10-15 cm spacing), classify habit as procumbent-1 (1), procumbent-2 (2), decumbent-1 (3), decumbent-2 (4), decumbent-3 (5), erect (6) or other (7 specify in NOTES 4.8) per Fig. 1.",
   "plants at podding stage, 10-15 cm spacing (figure basis per study)", ["Spacing is descriptor-prescribed — declare actual spacing per study.", "Original book read via page images (printed pp.53-54); pack source 2 is the Genesys transcription of the same 1992 descriptors."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7], "Source states: 1 procumbent-1; 2 procumbent-2; 3 decumbent-1; 4 decumbent-2; 5 decumbent-3; 6 erect; 7 other (specify NOTES 4.8) — growth habit at podding, Fig. 1."), ["morphology"],
   f"Descriptors for Groundnut (IBPGR/ICRISAT 1992), descriptor 4.1.2 + Fig. 1, printed pp.53-54 (original scan read via page images; pack source 2 Genesys transcription). PDF sha256 {GN_SHA} (CGSpace 10568/72881).", stage="podding stage", anatomy="whole plant (habit)", co=CO_NONE.replace("CO index", "CO_337 index")),
 C("branching-pattern-1992", "Branching pattern (groundnut, IBPGR/ICRISAT descriptors)",
   "Branching pattern determined on (n+1) cotyledonary lateral branches: alternate, sequential, irregular with/without flowers on main stem, or other (descriptor 4.2.1, Fig. 2).",
   "Classify branching pattern on (n+1) cotyledonary laterals into source states 1-5 per Fig. 2 (descriptor 4.2.1).",
   "On (n+1) cotyledonary lateral branches, classify as alternate (1), sequential (2), irregular with flowers on main stem (3), irregular without flowers on main stem (4) or other (5 specify in NOTES) per Fig. 2.",
   "(n+1) cotyledonary lateral branches (figure basis per study)", ["Figure-based (Fig. 2, reproductive branch = 0 in figure legend) — record basis per study."],
   "nominal", ORD([1, 2, 3, 4, 5], "Source states: 1 alternate; 2 sequential; 3 irregular with flowers on main stem; 4 irregular without flowers on main stem; 5 other (specify NOTES 4.8) — branching pattern, Fig. 2."), ["morphology"],
   f"Descriptors for Groundnut (1992), descriptor 4.2.1 + Fig. 2, printed pp.55-56 (page-image reading; pack source 2 transcription). PDF sha256 {GN_SHA}.", anatomy="branches (cotyledonary laterals)", co=CO_NONE.replace("CO index", "CO_337 index")),
 C("standard-petal-colour-1992", "Standard petal colour (groundnut, IBPGR/ICRISAT descriptors)",
   "Colour of the front face of the standard petal of fresh, fully opened flowers, RHS-coded from white through garnet/brick red or other (descriptor 4.3.2).",
   "Classify standard petal front-face colour into source states 1-8 with RHS codes on fresh fully opened flowers (descriptor 4.3.2).",
   "On fresh fully opened flowers, classify front-face standard petal colour (white 1 to garnet/brick red 7, other 8 specify in NOTES) per RHS groups as printed.",
   "fresh fully opened flowers (basis per study)", ["Fresh-flower condition is descriptor-prescribed — record per study; RHS edition declared per study."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8], "Source states: 1 white (orange-white 159D); 2 lemon yellow (yellow 6C); 3 yellow (yellow 9B); 4 orange-yellow/yellow-orange (orange 25B); 5 orange (orange 24A); 6 dark orange (orange 28A); 7 garnet/brick red (red 53A); 8 other (specify NOTES 4.8)."), ["morphology", "reproductive"],
   f"Descriptors for Groundnut (1992), descriptor 4.3.2, printed p.57 (page-image reading; pack source 2 transcription). PDF sha256 {GN_SHA}.", stage="fresh fully opened flower", anatomy="standard petal", co=CO_NONE.replace("CO index", "CO_337 index")),
 C("peg-pigmentation-1992", "Peg pigmentation (groundnut, IBPGR/ICRISAT descriptors)",
   "Peg pigmentation scored absent or present (0 / + as printed) (descriptor 4.3.4).",
   "Score peg pigmentation absent (0) vs present ('+' encoded as 1 with mapping recorded) (descriptor 4.3.4).",
   "Score peg pigmentation as absent (0) or present (+ in source).",
   "pegs (basis per study)", ["Source presence coding 0/+ — '+' encoded as 1 in allowed_values with mapping stated here; do not silently recode in pooling."],
   "nominal", ORD([0, 1], "Source states: 0 absent; + present (encoded 1 here, '+' in source) — peg pigmentation."), ["morphology"],
   f"Descriptors for Groundnut (1992), descriptor 4.3.4, printed p.58 (page-image reading; pack source 2 transcription). PDF sha256 {GN_SHA}.", anatomy="peg", co=CO_NONE.replace("CO index", "CO_337 index")),
 C("leaflet-length-1992", "Leaflet length (groundnut, IBPGR/ICRISAT descriptors)",
   "Length in mm of the apical leaflet of the third leaf of the main stem when fully expanded, mean of 10 leaflets from different plants (descriptor 4.4.2).",
   "Measure apical leaflet length (mm), mean of 10 leaflets, third leaf main stem fully expanded (descriptor 4.4.2).",
   "On fully expanded third-leaf apical leaflets of main stems, measure length (mm) and average over 10 leaflets from different plants.",
   "10 leaflets from different plants (third-leaf apical, main stem)", ["Sampling (mean of 10) and leaf position are descriptor-prescribed — record per study."],
   "continuous", {"description": "Apical leaflet length in mm, third leaf of main stem fully expanded, mean of 10 leaflets (minimum 0).", "minimum": 0}, ["morphology"],
   f"Descriptors for Groundnut (1992), descriptor 4.4.2, printed p.58 (page-image reading; pack source 2 transcription). PDF sha256 {GN_SHA}.", stage="third leaf fully expanded", anatomy="leaflet (apical)", unit="mm", co=CO_NONE.replace("CO index", "CO_337 index")),
 C("seeds-per-pod-pattern-1992", "Number of seeds per pod, pattern codes (groundnut, IBPGR/ICRISAT descriptors)",
   "Seed-number pattern per pod coded by seed-size sequence classes (e.g. 2-1, 2-3-1/2-1-3) or other (descriptor 4.5.1, codes 1,2,3,4,6,7,8,9,10 as printed — no code 5 in source).",
   "Classify seeds-per-pod pattern into printed source codes (descriptor 4.5.1).",
   "Classify pod seed pattern into printed codes 1,2,3,4,6,7,8,9 or other (10 specify in NOTES) exactly as printed (sequences in scale description).",
   "mature pods (basis per study)", ["Code 5 does not occur in the printed list — encoded values reproduce the printed set exactly; do not renumber.", "Sequence-code meanings transcribed from printed p.62 — record basis per study. Distinct from a raw seeds-per-pod count."],
   "nominal", ORD([1, 2, 3, 4, 6, 7, 8, 9, 10], "Source states as printed: 1 '2-1'; 2 '2-3-1/2-1-3'; 3 '3-2-1/3-1-2'; 4 '2-3-4-1/2-4-3-1/2-3-1-4/2-4-1-3/2-1-3-4/2-1-4-3-5/3-2-4-1/3-2-1-4'; 6 '3-4-2-1/3-4-1-2'; 7 '4-3-2-1/4-2-3-1'; 8 '4-3-1-2/4-2-1-3'; 9 '3- or 4-seeded with occasional 5-seeded pods'; 10 other (specify NOTES 4.8) — no code 5 printed."), ["yield-components", "seed"],
   f"Descriptors for Groundnut (1992), descriptor 4.5.1, printed p.62 (page-image reading; pack source 2 transcription). PDF sha256 {GN_SHA}.", stage="mature pod", anatomy="pod (seed pattern)", co=CO_NONE.replace("CO index", "CO_337 index")),
 C("pod-constriction-1992", "Pod constriction (groundnut, IBPGR/ICRISAT descriptors)",
   "Pod constriction scored none through very deep (descriptor 4.5.3, Fig. 5; states 0/3/5/7/9).",
   "Score pod constriction into states 0,3,5,7,9 per Fig. 5 (descriptor 4.5.3).",
   "Score constriction as none (0), slight (3), moderate (5), deep (7) or very deep (9) per Fig. 5.",
   "mature pods (figure basis per study)", ["Figure-based (Fig. 5) — record basis/stage per study."],
   "ordinal", ORD([0, 3, 5, 7, 9], "Source states: 0 none; 3 slight; 5 moderate; 7 deep; 9 very deep (pod constriction, Fig. 5)."), ["morphology"],
   f"Descriptors for Groundnut (1992), descriptor 4.5.3 + Fig. 5, printed p.62 (page-image reading; pack source 2 transcription). PDF sha256 {GN_SHA}.", stage="mature pod", anatomy="pod", co=CO_NONE.replace("CO index", "CO_337 index")),
 C("rust-reaction-modified-1995", "Rust reaction, modified 9-point scale (groundnut screening bulletin)",
   "Groundnut rust field-screening reaction on the modified 9-point scale (score 1 no disease to 9 almost all leaves withered; severity % bands 0 to 81-100) (1995 bulletin Table 3).",
   "Score rust reaction 1-9 on the modified scale with severity bands (1995 bulletin Table 3).",
   "In field screening (infector rows/inoculation per bulletin methods), score rust 1-9 per Table 3 descriptions; record paired severity % band alongside.",
   "field screening entries (bulletin infector-row methods; twice-scoring at pod-filling/harvest timing as printed)", ["MODIFIED scale (Table 3) only — the original 9-point Table 2 scale is a different basis and is deferred, never pooled with this record.", "Distinct pathogen (rust, Puccinia arachidis) from packed late-leaf-spot modified trait (Table 4) — never pool. Screening protocol details (inoculum, spacing, irrigation) are bulletin-prescribed; declare actuals per study."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (Table 3 modified scale): 1 no disease (0%); 2 sparse pustules lower leaves (1-5%); 3 many pustules lower leaves, necrosis (6-10%); 4 numerous pustules lower/middle, severe necrosis lower (11-20%); 5 severe necrosis lower/middle (21-30%); 6 extensive lower damage, middle necrotic (31-40%); 7 severe lower/middle, dense pustules top (41-60%); 8 100% lower/middle damage (61-80%); 9 almost all leaves withered, bare stems (81-100%)."), ["disease"],
   f"Screening Methods and Sources of Resistance to Rust and Late Leaf Spot of Groundnut (ICRISAT bulletin, 1995), Table 3 modified 9-point rust scale, printed p.8. PDF sha256 {GR_SHA}.", source=3, stage="field screening (pod-filling/harvest scorings)", anatomy="leaf (rust pustules)", co=CO_NONE.replace("CO index", "CO_337 index")),
],
# ---------------- pigeonpea (1993 descriptors, pack source 2) ----------------
"pigeonpea": [
 C("plant-height-1993", "Plant height at maturity (pigeonpea, IBPGR/ICRISAT descriptors)",
   "Plant height in cm at maturity (descriptor 4.1.2).",
   "Measure plant height at maturity in cm (descriptor 4.1.2).",
   "At maturity, measure plant height (cm) on sampled plants per study protocol.",
   "plants at maturity (sample basis per study)", ["Descriptor gives heading/unit/stage only — endpoints/sampling per study must be declared; do not invent protocol."],
   "continuous", {"description": "Plant height in cm at maturity (minimum 0); endpoints/sampling per study.", "minimum": 0}, ["morphology"],
   f"Descriptors for Pigeonpea (IBPGR/ICRISAT 1993), descriptor 4.1.2, printed p.13. PDF sha256 {PP_SHA}.", source=2, stage="maturity", anatomy="whole plant", unit="cm", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("stem-colour-1993", "Stem colour (pigeonpea, IBPGR/ICRISAT descriptors)",
   "Stem colour scored green, sun red, purple or dark purple with RHS codes (descriptor 4.1.5).",
   "Classify stem colour into source states 1-4 with RHS codes (descriptor 4.1.5).",
   "Classify stem colour as green (1), sun red (2), purple (3) or dark purple (4) per RHS groups as printed.",
   "stems (basis/stage per study)", ["Descriptor gives no stage — declare per study; RHS edition declared per study."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 green (yellow-green group 144B); 2 sun red (greyed-red 178B); 3 purple (greyed-purple 183A); 4 dark purple (greyed-purple 187A)."), ["morphology"],
   f"Descriptors for Pigeonpea (1993), descriptor 4.1.5, printed p.14. PDF sha256 {PP_SHA}.", source=2, anatomy="stem", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("leaflet-shape-1993", "Leaflet shape (pigeonpea, IBPGR/ICRISAT descriptors)",
   "Leaflet shape: lanceolate, narrow-elliptic, broad-elliptic or obcordate (descriptor 4.1.8).",
   "Classify leaflet shape into source states 1-4 (descriptor 4.1.8).",
   "Classify leaflet shape as lanceolate (1), narrow-elliptic (2), broad-elliptic (3) or obcordate (4).",
   "leaflets (basis per study)", ["Morphology only — record leaf basis per study."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 lanceolate; 2 narrow-elliptic; 3 broad-elliptic; 4 obcordate (leaflet shape)."), ["morphology"],
   f"Descriptors for Pigeonpea (1993), descriptor 4.1.8, printed p.14. PDF sha256 {PP_SHA}.", source=2, anatomy="leaflet", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("base-flower-colour-1993", "Base flower colour (pigeonpea, IBPGR/ICRISAT descriptors)",
   "Main (base) petal colour scored ivory through orange-yellow with RHS codes (descriptor 4.2.5).",
   "Classify main petal colour into source states 1-4 with RHS codes (descriptor 4.2.5).",
   "Classify base (main) petal colour as ivory (1), light yellow (2), yellow (3) or orange-yellow (4) per RHS groups as printed.",
   "flowers/petals (basis per study)", ["RHS edition declared per study; distinct from packed flowering-pattern trait (4.2.8)."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 ivory (green-yellow group 1); 2 light yellow (yellow group 6D); 3 yellow (yellow-orange 14A); 4 orange-yellow (orange-red 31A) — base flower colour."), ["reproductive", "morphology"],
   f"Descriptors for Pigeonpea (1993), descriptor 4.2.5, printed p.15. PDF sha256 {PP_SHA}.", source=2, anatomy="petal (base colour)", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("pod-colour-1993", "Pod colour (pigeonpea, IBPGR/ICRISAT descriptors)",
   "Main pod colour scored green, purple, mixed green/purple or dark purple with RHS codes (descriptor 4.2.11).",
   "Classify main pod colour into source states 1-4 with RHS codes (descriptor 4.2.11).",
   "Classify main pod colour as green (1), purple (2), mixed green and purple (3) or dark purple (4) per RHS groups as printed.",
   "pods (basis/stage per study)", ["Descriptor gives no stage — declare per study; RHS edition declared per study."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 green (yellow-green 144A); 2 purple (greyed-purple 183A); 3 mixed, green and purple; 4 dark purple (greyed-purple 187A) — pod colour."), ["morphology"],
   f"Descriptors for Pigeonpea (1993), descriptor 4.2.11, printed p.17. PDF sha256 {PP_SHA}.", source=2, anatomy="pod", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("base-seed-colour-1993", "Base seed colour (pigeonpea, IBPGR/ICRISAT descriptors)",
   "Base (major) seed-coat colour scored white through dark grey with RHS codes (descriptor 4.3.2, states 1-10).",
   "Classify base seed colour into source states 1-10 with RHS codes (descriptor 4.3.2).",
   "Classify base seed colour (white 1 to dark grey 10) per RHS groups as printed (state list in scale description).",
   "seeds (sample basis per study)", ["RHS edition declared per study; seed-colour-pattern (4.3.1) and second colour (4.3.3) deferred separately — never pool pattern with base colour."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 1 white (yellow-white 158C); 2 cream (greyed-white 156C); 3 orange (greyed-orange 163B); 4 light brown (yellow-orange 22C); 5 reddish-brown (200D); 6 light grey (grey-brown 199B); 7 grey (greyed-green 197A); 8 purple (greyed-purple 187A); 9 dark purple (black 202A); 10 dark grey (black 202B)."), ["seed", "quality"],
   f"Descriptors for Pigeonpea (1993), descriptor 4.3.2, printed p.18. PDF sha256 {PP_SHA}.", source=2, anatomy="seed coat", co=CO_NONE.replace("CO index", "CO_341 index")),
 C("seed-shape-1993", "Seed shape (pigeonpea, IBPGR/ICRISAT descriptors)",
   "Seed shape: oval (egg-shaped), globular (pea-shaped), square (angular) or elongate (descriptor 4.3.6, Fig. 3).",
   "Classify seed shape into source states 1-4 per Fig. 3 (descriptor 4.3.6).",
   "Classify seed shape as oval (1), globular (2), square (3) or elongate (4) per Fig. 3.",
   "seeds (figure basis per study)", ["Figure-based (Fig. 3) — record basis per study."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 oval (egg shaped); 2 globular (pea shaped); 3 square (angular); 4 elongate (seed shape, Fig. 3)."), ["seed", "morphology"],
   f"Descriptors for Pigeonpea (1993), descriptor 4.3.6 + Fig. 3, printed p.19. PDF sha256 {PP_SHA}.", source=2, anatomy="seed", co=CO_NONE.replace("CO index", "CO_341 index")),
],
# ---------------- wheat (UPOV TG/3/12, pack source 2) ----------------
"wheat": [
 C("seed-colour-upov", "Seed colour (wheat, UPOV TG/3/12)",
   "Seed colour: white, reddish, purple or bluish (UPOV characteristic 1, TG/3/12 Rev.).",
   "Classify seed colour into source notes 1-4 (UPOV characteristic 1).",
   "Classify seed colour as white (1), reddish (2), purple (3) or bluish (4).",
   "seed samples (basis per study)", ["UPOV example varieties include durum (s) types in the guideline — this record is bread-wheat (w) scope only; durum examples never pooled."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 white; 2 reddish; 3 purple; 4 bluish (seed colour, UPOV char. 1)."), ["seed", "quality"],
   f"UPOV TG/3/12 Rev. Wheat guideline (2017-04-05 + 2022-10-25), characteristic 1 Seed: color, printed p.9. PDF sha256 {WH_SHA}.", source=2, anatomy="seed", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("coleoptile-anthocyanin-upov", "Coleoptile anthocyanin coloration (wheat, UPOV TG/3/12)",
   "Coleoptile anthocyanin coloration from absent/very weak through very strong at stages 09-11 (UPOV characteristic 3).",
   "Score coleoptile anthocyanin into source notes 1,3,5,7,9 at stages 09-11 (UPOV characteristic 3).",
   "At stages 09-11, score coleoptile anthocyanin as absent/very weak (1), weak (3), medium (5), strong (7) or very strong (9).",
   "coleoptiles at stages 09-11 (basis per study)", ["Stage window is guideline-prescribed — declare actual stage per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 absent or very weak; 3 weak; 5 medium; 7 strong; 9 very strong (coleoptile anthocyanin, stages 09-11)."), ["morphology"],
   f"UPOV TG/3/12 Rev., characteristic 3 Coleoptile: anthocyanin coloration, printed p.9. PDF sha256 {WH_SHA}.", source=2, stage="stages 09-11", anatomy="coleoptile", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("plant-growth-habit-upov", "Plant growth habit (wheat, UPOV TG/3/12)",
   "Plant growth habit from erect through prostrate at stages 25-29 (UPOV characteristic 4).",
   "Score plant growth habit into source notes 1,3,5,7,9 at stages 25-29 (UPOV characteristic 4).",
   "At stages 25-29, score habit as erect (1), semi-erect (3), intermediate (5), semi-prostrate (7) or prostrate (9).",
   "plants at stages 25-29 (basis per study)", ["Stage window guideline-prescribed — declare per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 erect; 3 semi erect; 5 intermediate; 7 semi prostrate; 9 prostrate (plant growth habit, stages 25-29)."), ["morphology"],
   f"UPOV TG/3/12 Rev., characteristic 4 Plant: growth habit, printed p.9. PDF sha256 {WH_SHA}.", source=2, stage="stages 25-29", anatomy="whole plant (habit)", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("flag-leaf-sheath-glaucosity-upov", "Flag leaf sheath glaucosity (wheat, UPOV TG/3/12)",
   "Glaucosity of the flag leaf sheath from absent/very weak through very strong at stages 60-65 (UPOV characteristic 8).",
   "Score flag-leaf sheath glaucosity into source notes 1,3,5,7,9 at stages 60-65 (UPOV characteristic 8).",
   "At stages 60-65, score sheath glaucosity as absent/very weak (1) to very strong (9) per guideline states.",
   "flag leaf sheaths at stages 60-65 (basis per study)", ["Blade/ear/culm-neck glaucosity characteristics (9/10/11) are separate deferred concepts — never pool across organs."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 absent or very weak; 3 weak; 5 medium; 7 strong; 9 very strong (flag leaf sheath glaucosity, stages 60-65)."), ["morphology"],
   f"UPOV TG/3/12 Rev., characteristic 8 Flag leaf: glaucosity of sheath, printed p.10. PDF sha256 {WH_SHA}.", source=2, stage="stages 60-65", anatomy="flag leaf sheath", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("plant-length-upov", "Plant length, grouped note states (wheat, UPOV TG/3/12)",
   "Plant length grouped by measurement (MG) into very short through very long note states at stages 75-92 (UPOV characteristic 13).",
   "Record plant length and classify into grouped source notes 1,3,5,7,9 (UPOV characteristic 13).",
   "Measure plant length (MG per guideline explanations) at stages 75-92 and record grouped note state (very short 1 to very long 9); retain raw measurement alongside.",
   "plants at stages 75-92 (MG measurement basis per study)", ["GROUPED characteristic: UPOV prescribes note classes, not cm thresholds in the table — raw measurements must be retained and never back-converted from notes.", "Distinct from any measured-height basis (none packed); Mission-045 GS-numbering caveat in pack unresolved retained."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very short; 3 short; 5 medium; 7 long; 9 very long (plant length, MG grouped notes, stages 75-92)."), ["morphology"],
   f"UPOV TG/3/12 Rev., characteristic 13 Plant: length, printed p.11. PDF sha256 {WH_SHA}.", source=2, stage="stages 75-92", anatomy="whole plant", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("ear-density-upov", "Ear density (wheat, UPOV TG/3/12)",
   "Ear density from very lax through very dense at stages 80-92 (UPOV characteristic 15).",
   "Score ear density into source notes 1,3,5,7,9 at stages 80-92 (UPOV characteristic 15).",
   "At stages 80-92, score ear density as very lax (1), lax (3), medium (5), dense (7) or very dense (9).",
   "ears at stages 80-92 (basis per study)", ["Stage window guideline-prescribed — declare per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very lax; 3 lax; 5 medium; 7 dense; 9 very dense (ear density, stages 80-92)."), ["morphology", "reproductive"],
   f"UPOV TG/3/12 Rev., characteristic 15 Ear: density, printed p.12. PDF sha256 {WH_SHA}.", source=2, stage="stages 80-92", anatomy="ear", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("ear-scur-or-awn-upov", "Ear scurs or awns presence (wheat, UPOV TG/3/12)",
   "Ear scurs/awns: both absent, scurs present, or awns present (UPOV characteristic 17, QL at stages 80-92).",
   "Classify scur/awn presence into source notes 1,2,3 (UPOV characteristic 17).",
   "At stages 80-92, classify as both absent (1), scurs present (2) or awns present (3).",
   "ears at stages 80-92 (basis per study)", ["Scur length is separate characteristic 18 (deferred) — presence only here."],
   "nominal", ORD([1, 2, 3], "Source states: 1 both absent; 2 scurs present; 3 awns present (ear scurs or awns, stages 80-92)."), ["morphology", "reproductive"],
   f"UPOV TG/3/12 Rev., characteristic 17 Ear: scurs or awns, printed p.12. PDF sha256 {WH_SHA}.", source=2, stage="stages 80-92", anatomy="ear (scurs/awns)", co=CO_NONE.replace("CO index", "CO_321 index")),
 C("seasonal-type-upov", "Seasonal type (wheat, UPOV TG/3/12)",
   "Seasonal (development) type: winter, alternative or spring type (UPOV characteristic 27, PQ).",
   "Classify seasonal type into source notes 1,2,3 (UPOV characteristic 27).",
   "Classify variety seasonal type as winter (1), alternative (2) or spring (3) per guideline definitions.",
   "varieties (classification basis per study)", ["Variety-level PQ characteristic — record classification basis (vernalization requirement evidence) per study; never infer from a single trial's phenology dates."],
   "nominal", ORD([1, 2, 3], "Source states: 1 winter type; 2 alternative type; 3 spring type (seasonal type)."), ["phenology"],
   f"UPOV TG/3/12 Rev., characteristic 27 Seasonal type, printed p.14. PDF sha256 {WH_SHA}.", source=2, anatomy="whole plant (development type)", co=CO_NONE.replace("CO index", "CO_321 index")),
],
# ---------------- maize (IBPGR/CIMMYT 1991 descriptors, NEW pack source 8) ----------------
"maize": [
 C("root-lodging-1991", "Root lodging % (maize, IBPGR/CIMMYT descriptors)",
   "Percentage of plants root-lodged, two weeks before harvest (descriptor 4.1.10).",
   "Record percentage root-lodged plants two weeks before harvest (descriptor 4.1.10).",
   "Two weeks before harvest, count root-lodged plants and record percentage.",
   "plot plants two weeks before harvest (percentage basis per study)", ["Timing descriptor-prescribed — declare actual timing/counting rule per study.", "Distinct from stalk lodging (4.1.11) — never pool root vs stalk lodging percentages."],
   "continuous", {"description": "Percentage of plants root-lodged (0-100), two weeks before harvest.", "minimum": 0, "maximum": 100}, ["harvestability"],
   f"Descriptors for Maize (IBPGR/CIMMYT 1991), descriptor 4.1.10 Root lodging, printed p.38. PDF sha256 {MZ_SHA} (CGSpace 10568/72886).", source=8, stage="two weeks before harvest", anatomy="whole plant (root lodging)", unit="%", co=CO_NONE.replace("CO index", "CO_322 index")),
 C("stalk-lodging-1991", "Stalk lodging % (maize, IBPGR/CIMMYT descriptors)",
   "Percentage of plants stalk-lodged, two weeks before harvest (descriptor 4.1.11).",
   "Record percentage stalk-lodged plants two weeks before harvest (descriptor 4.1.11).",
   "Two weeks before harvest, count stalk-lodged plants and record percentage.",
   "plot plants two weeks before harvest (percentage basis per study)", ["Timing descriptor-prescribed — declare per study. Distinct from root lodging (4.1.10)."],
   "continuous", {"description": "Percentage of plants stalk-lodged (0-100), two weeks before harvest.", "minimum": 0, "maximum": 100}, ["harvestability"],
   f"Descriptors for Maize (1991), descriptor 4.1.11 Stalk lodging, printed p.39. PDF sha256 {MZ_SHA}.", source=8, stage="two weeks before harvest", anatomy="stalk (lodging)", unit="%", co=CO_NONE.replace("CO index", "CO_322 index")),
 C("husk-cover-1991", "Husk cover (maize, IBPGR/CIMMYT descriptors)",
   "Husk cover quality scored poor/intermediate/good after harvest on all ears of at least 20 representative plants (descriptor 4.2.1, states 3/5/7).",
   "Score husk cover into states 3,5,7 after harvest (descriptor 4.2.1).",
   "After harvest, score husk cover as poor (3), intermediate (5) or good (7) using all ears on at least 20 representative plants per accession.",
   "ears of >=20 representative plants after harvest (section basis)", ["Section sampling (>=20 plants, all ears) is descriptor-prescribed — record per study."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 poor; 5 intermediate; 7 good (husk cover)."), ["morphology"],
   f"Descriptors for Maize (1991), descriptor 4.2.1 Husk cover, printed p.39. PDF sha256 {MZ_SHA}.", source=8, stage="after harvest", anatomy="husk/ear cover", co=CO_NONE.replace("CO index", "CO_322 index")),
 C("kernel-rows-number-1991", "Number of kernel rows (maize, IBPGR/CIMMYT descriptors)",
   "Number of kernel rows counted in the central part of the uppermost ear (descriptor 4.2.4).",
   "Count kernel rows in central part of uppermost ear (descriptor 4.2.4).",
   "On the uppermost ear, count kernel rows in its central part.",
   "uppermost ears (count basis per study; section >=20 representative plants)", ["Ear position/counting zone descriptor-defined — record per study. Distinct from packed kernels-per-ear (a count of kernels, not rows)."],
   "integer", {"description": "Kernel row count, central part of uppermost ear (minimum 0).", "minimum": 0}, ["yield-components"],
   f"Descriptors for Maize (1991), descriptor 4.2.4 Number of kernel rows, printed p.41. PDF sha256 {MZ_SHA}.", source=8, stage="after harvest (uppermost ear)", anatomy="ear (kernel rows)", unit="rows per ear", co=CO_NONE.replace("CO index", "CO_322 index")),
 C("ear-length-1991", "Ear length (maize, IBPGR/CIMMYT descriptors)",
   "Ear length in cm, further-characterization ear data after harvest on at least 20 representative plants (descriptor 6.2.2, Fig. 3).",
   "Measure ear length in cm after harvest (descriptor 6.2.2).",
   "After harvest (>=20 representative plants basis), measure ear length (cm) per Fig. 3 on sampled ears.",
   "ears after harvest (section >=20-plant basis; sample per study)", ["Descriptor heading/unit + figure only — endpoints per study must be declared (Fig. 3 basis recorded here, not invented beyond it)."],
   "continuous", {"description": "Ear length in cm after harvest (minimum 0); endpoints per study (Fig. 3).", "minimum": 0}, ["yield-components"],
   f"Descriptors for Maize (1991), descriptor 6.2.2 Ear length + Fig. 3, printed p.47. PDF sha256 {MZ_SHA}.", source=8, stage="after harvest", anatomy="ear", unit="cm", co=CO_NONE.replace("CO index", "CO_322 index")),
 C("root-volume-1991", "Root volume class (maize, IBPGR/CIMMYT descriptors)",
   "Root volume scored small/medium/large after milk stage (further-characterization descriptor 6.1.7, states 3/5/7).",
   "Score root volume after milk stage into states 3,5,7 (descriptor 6.1.7).",
   "After milk stage, score root volume as small (3), medium (5) or large (7) (excavation basis per study).",
   "root systems after milk stage (basis per study)", ["Descriptor gives class states only — excavation/measurement basis per study must be declared; no volume unit invented. Roots domain was targeted by Wave 8."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 small; 5 medium; 7 large (root volume after milk stage)."), ["physiology"],
   f"Descriptors for Maize (1991), descriptor 6.1.7 Root volume, printed p.45. PDF sha256 {MZ_SHA}.", source=8, stage="after milk stage", anatomy="root system", co=CO_NONE.replace("CO index", "CO_322 index")),
],
# ---------------- cotton (UPOV TG/88/7, pack source 1) ----------------
"cotton": [
 C("flower-petal-colour-upov", "Flower petal colour (cotton, UPOV TG/88/7)",
   "Petal colour whitish or yellow at stage 65 (UPOV TG/88/7 characteristic 2, QL).",
   "Classify petal colour into source notes 1,2 at stage 65 (UPOV characteristic 2).",
   "At stage 65, classify petal colour as whitish (1) or yellow (2).",
   "flowers at stage 65 (basis per study)", ["Yellow-intensity (char. 3) applies only within yellow petals and is deferred — never pool."],
   "nominal", ORD([1, 2], "Source states: 1 whitish; 2 yellow (flower petal colour, stage 65)."), ["morphology", "reproductive"],
   f"UPOV TG/88/7 Cotton guideline (2018-10-30), characteristic 2 Flower: color of petal, printed p.8. PDF sha256 {CT_SHA}.", stage="stage 65", anatomy="petal", co=CO_NONE.replace("CO index", "CO_358 index")),
 C("leaf-pubescence-upov", "Leaf pubescence (cotton, UPOV TG/88/7)",
   "Leaf pubescence from absent/very weak through very strong at stages 65-69 (UPOV characteristic 11).",
   "Score leaf pubescence into source notes 1,3,5,7,9 at stages 65-69 (UPOV characteristic 11).",
   "At stages 65-69, score leaf pubescence as absent/very weak (1) to very strong (9).",
   "leaves at stages 65-69 (basis per study)", ["Stem pubescence (char. 13) is a separate deferred concept — never pool across organs."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 absent or very weak; 3 weak; 5 medium; 7 strong; 9 very strong (leaf pubescence, stages 65-69)."), ["morphology"],
   f"UPOV TG/88/7, characteristic 11 Leaf: pubescence, printed p.9. PDF sha256 {CT_SHA}.", stage="stages 65-69", anatomy="leaf", co=CO_NONE.replace("CO index", "CO_358 index")),
 C("leaf-nectaries-upov", "Leaf nectaries presence (cotton, UPOV TG/88/7)",
   "Presence of leaf nectaries absent or present at stages 65-69 (UPOV characteristic 12, QL; notes 1/9 as printed).",
   "Classify leaf nectary presence into source notes 1,9 (UPOV characteristic 12).",
   "At stages 65-69, classify nectaries as absent (1) or present (9) per guideline notes.",
   "leaves at stages 65-69 (basis per study)", ["QL characteristic with notes 1/9 as printed — encoded exactly; do not recode to 0/1 in pooling."],
   "nominal", ORD([1, 9], "Source states: 1 absent; 9 present (leaf nectaries presence, stages 65-69; notes as printed)."), ["morphology"],
   f"UPOV TG/88/7, characteristic 12 Leaf: presence of nectaries, printed p.9. PDF sha256 {CT_SHA}.", stage="stages 65-69", anatomy="leaf (nectaries)", co=CO_NONE.replace("CO index", "CO_358 index")),
 C("boll-shape-longitudinal-upov", "Boll shape in longitudinal section (cotton, UPOV TG/88/7)",
   "Boll shape in longitudinal section: circular, narrow elliptic, broad elliptic or ovate at stages 71-75 (UPOV characteristic 18, PQ).",
   "Classify boll longitudinal shape into source notes 1-4 at stages 71-75 (UPOV characteristic 18).",
   "At stages 71-75, classify boll shape in longitudinal section as circular (1), narrow elliptic (2), broad elliptic (3) or ovate (4).",
   "bolls at stages 71-75 (basis per study)", ["Section-plane definition is guideline-prescribed — record basis per study."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 circular; 2 narrow elliptic; 3 broad elliptic; 4 ovate (boll shape in longitudinal section, stages 71-75)."), ["morphology"],
   f"UPOV TG/88/7, characteristic 18 Boll: shape in longitudinal section, printed p.10. PDF sha256 {CT_SHA}.", stage="stages 71-75", anatomy="boll", co=CO_NONE.replace("CO index", "CO_358 index")),
 C("boll-peduncle-length-upov", "Boll peduncle length, grouped notes (cotton, UPOV TG/88/7)",
   "Boll peduncle length grouped (MS/VG) from very short through very long at stages 71-75 (UPOV characteristic 20).",
   "Record peduncle length and classify into grouped source notes 1,3,5,7,9 (UPOV characteristic 20).",
   "At stages 71-75, measure/classify boll peduncle length into grouped notes very short (1) to very long (9); retain raw measurement alongside where taken.",
   "boll peduncles at stages 71-75 (basis per study)", ["Grouped characteristic — notes are guideline classes; retain raw lengths where taken and never back-convert."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very short; 3 short; 5 medium; 7 long; 9 very long (boll peduncle length, stages 71-75)."), ["morphology"],
   f"UPOV TG/88/7, characteristic 20 Boll: length of peduncle, printed p.10. PDF sha256 {CT_SHA}.", stage="stages 71-75", anatomy="boll peduncle", co=CO_NONE.replace("CO index", "CO_358 index")),
 C("seed-fuzz-density-upov", "Seed fuzz density (cotton, UPOV TG/88/7)",
   "Density of seed fuzz from absent/very sparse through very dense at stage 99 (UPOV characteristic 26).",
   "Score seed fuzz density into source notes 1,3,5,7,9 at stage 99 (UPOV characteristic 26).",
   "At stage 99, score fuzz density as absent/very sparse (1), sparse (3), medium (5), dense (7) or very dense (9).",
   "seeds at stage 99 (basis per study)", ["Fuzz colour (char. 27) deferred separately — density only here."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 absent or very sparse; 3 sparse; 5 medium; 7 dense; 9 very dense (seed fuzz density, stage 99)."), ["seed", "morphology"],
   f"UPOV TG/88/7, characteristic 26 Seed: density of fuzz, printed p.12. PDF sha256 {CT_SHA}.", stage="stage 99", anatomy="seed fuzz", co=CO_NONE.replace("CO index", "CO_358 index")),
],
# ---------------- finger millet (1985 descriptors, pack source 1) ----------------
"finger-millet": [
 C("ear-size-1985", "Ear size (finger millet, IBPGR descriptors)",
   "Ear size at dough stage scored small/intermediate/large (descriptor 4.2.5, states 3/5/7).",
   "Score ear size at dough stage into states 3,5,7 (descriptor 4.2.5).",
   "At dough stage, score ear size as small (3), intermediate (5) or large (7).",
   "ears (main ears basis per study)", ["Overall size class as printed (no dimensions given) — record basis per study. Distinct from packed ear-shape traits.", "Original book read via page images; pack source 1 is the Genesys transcription of the same 1985 descriptors."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 small; 5 intermediate; 7 large (ear size at dough stage)."), ["morphology"],
   f"Descriptors for Finger Millet (IBPGR 1985), descriptor 4.2.5, printed p.9 (original scan read via page images; pack source 1 Genesys transcription). PDF sha256 {FM_SHA} (CGSpace).", source=1, stage="dough stage", anatomy="ear (size)", co="no local CO index for finger-millet in external-sources (2026-12-15) — none-found recorded (index absent)"),
 C("grains-per-spikelet-1985", "Grains per spikelet, grouped (finger millet, IBPGR descriptors)",
   "Grains per spikelet at maturity in printed groups: low (4 grains), intermediate (6 grains), high (8 grains) (descriptor 4.2.12, states 3/5/7).",
   "Classify grains per spikelet into printed groups 3,5,7 at maturity (descriptor 4.2.12).",
   "At maturity, classify grains per spikelet as low (3, 4 grains), intermediate (5, 6 grains) or high (7, 8 grains) exactly as printed.",
   "spikelets at maturity (basis per study)", ["GROUPED as printed with gaps (5/7-grain counts have no printed state) — encode printed groups only, retain raw counts alongside where taken; flag for reviewer."],
   "ordinal", ORD([3, 5, 7], "Source states as printed: 3 low (4 grains); 5 intermediate (6 grains); 7 high (8 grains) — grains per spikelet at maturity (grouped, gaps as printed)."), ["yield-components"],
   f"Descriptors for Finger Millet (1985), descriptor 4.2.12, printed p.10 (page-image reading; pack source 1 transcription). PDF sha256 {FM_SHA}.", source=1, stage="maturity", anatomy="spikelet", co="no local CO index for finger-millet — none-found recorded (index absent)"),
 C("grain-colour-1985", "Grain colour (finger millet, IBPGR descriptors)",
   "Grain colour post-harvest: white, light brown, copper-brown, purple-brown or other (descriptor 4.3.1, states 1-5).",
   "Classify grain colour post-harvest into source states 1-5 (descriptor 4.3.1).",
   "Post-harvest, classify grain colour as white (1), light brown (2), copper-brown (3), purple-brown (4) or other (5 specify in NOTES descriptor 11).",
   "grains post-harvest (sample basis per study)", ["Morphology/quality only — no nutritional inference from colour."],
   "nominal", ORD([1, 2, 3, 4, 5], "Source states: 1 white; 2 light brown; 3 copper-brown; 4 purple-brown; 5 other (specify NOTES descriptor 11) — grain colour post-harvest."), ["seed", "quality"],
   f"Descriptors for Finger Millet (1985), descriptor 4.3.1, printed p.10 (page-image reading; pack source 1 transcription). PDF sha256 {FM_SHA}.", source=1, stage="post-harvest", anatomy="grain", co="no local CO index for finger-millet — none-found recorded (index absent)"),
 C("lodging-susceptibility-1985", "Lodging susceptibility (finger millet, IBPGR descriptors)",
   "Lodging susceptibility at maturity scored low/intermediate/high (further-characterization descriptor 6.1.10, states 3/5/7).",
   "Score lodging susceptibility at maturity into states 3,5,7 (descriptor 6.1.10).",
   "At maturity, score lodging susceptibility as low (3), intermediate (5) or high (7).",
   "whole stand/plants at maturity (basis per study)", ["Stage descriptor-defined — record per study; harvestability domain was uncovered in pack."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 low; 5 intermediate; 7 high (lodging susceptibility at maturity)."), ["harvestability"],
   f"Descriptors for Finger Millet (1985), further-characterization descriptor 6.1.10, printed p.12 (page-image reading; pack source 1 transcription). PDF sha256 {FM_SHA}.", source=1, stage="maturity", anatomy="whole plant (lodging)", co="no local CO index for finger-millet — none-found recorded (index absent)"),
],
}

DROPPED = {
 "rice": "Deferred: alkali injury variants (SES traits 70-71 share one Alk/Sal scale — salt variants packed here, alkali deferred separately, never pooled), iron toxicity, phosphorus/zinc deficiency scales, cold tolerance (seedling 10C protocol), panicle threshability, phenotypic acceptability (location-specific composite), morphological-character set (seedling height, leaf pubescence/colour, flag-leaf angle, culm number/angle/internode colour, panicle length/type/branching/axis, awns), grain amylose/aroma lab traits, hybrid/parental-line traits (male sterility groups, pollen sterility assay), insect/disease score sets beyond packed leaf/panicle blast and bacterial blight. Pack unresolved retained: CO_320 pinned release/licence, disease scoring boundary/inoculum, full salinity/drought regimes (only SES seedling salt-injury score added), Indian screening comparison.",
 "sorghum": "Deferred: plant colour 4.1.2, stalk juiciness/flavour 4.1.3-4 (sweet-sorghum packed soluble-solids trait is distinct), glume colour 4.2.3, awns 4.2.5 (0/+), grain colour/lustre/sub-coat/plumpness/form 4.3.1-4.3.7 subset, endosperm texture/colour/type 4.3.8-4.3.10, overall plant aspect 6.1.4 (composite), photosensitivity 6.2.1 (ratio-based), flowering stems/synchrony 6.2.2-6.2.3, inflorescence exsertion 6.2.4 (Fig. 7, encodable, cap-deferred), inflorescence width 6.2.6, restoration/male-sterility system 6.2.7-6.2.8, grain hardness 6.3.1 (kg crack weight, cap-deferred), threshability % 6.3.2 (printed bands skip ranges), weathering/protein/lysine/tannin 6.3.3-6.3.6 (lab/testa deferred), generic 1-9 abiotic/biotic chapters 7-8 (no per-stress protocol packed without review). Pack unresolved retained (1996 GLAD equation, 2020 sensor protocol, mould intermediate states, DUS edition, sugar conversion).",
 "pearl-millet": "Deferred: total tillers 4.1.5 and nodal tillers 4.1.7 (packed productive-tiller count retained), plant aspect 4.1.8 (composite), spikelet shattering/threshing 4.2.2, bristle length 4.2.3, synchrony of ear maturity 4.2.7, ear exsertion type/distance 4.2.9-4.2.10, seed covering 4.4.2, days-to-flowering emergence-basis duplicates (packed 4.2.4 already), evaluation-stage yields/protein/minerals beyond packed Fe/Zn traits. Scanned source read via page images. Pack unresolved retained (1981/2009 descriptor crosswalks, CO_327 IDs, infector-row denominator, Fe/Zn calibration, drought-trial context, 2026 DUS amendment).",
 "groundnut": "Deferred: life form 4.1.1, number of branches 4.2.2, stem pigmentation 4.2.5 (0/+), stem surface 4.2.6, inflorescence type 4.3.1, petal marking colour 4.3.3, leaf colour 4.4.1, leaflet width/shape/surface/margin/tip 4.4.3-4.4.7, pod beak 4.5.2/pod reticulation, pod width, seed colour pattern/primary/secondary colours, seed length/width, emergence/flowering/maturity days (transcription data-type free text / grouped maturity bands — deferred pending original-text verification per descriptor), dormancy notes-format traits, nodulation capacity 0/3/7 legend (transcription scale incomplete — deferred), dried-pod yield/shelling % (encodable, cap-deferred), protein/oil/oil-quality lab set. Original 9-point rust scale Table 2 deferred (modified Table 3 packed). Pack unresolved retained incl. 1992 printed pages not independently inspected for NON-packed descriptors (packed descriptors here were page-image verified) and aflatoxin/nitrogen-fixation methods not inspected.",
 "pigeonpea": "Deferred: plant stand 4.1.3, branch numbers 4.1.4.1-3, stem thickness grouped 4.1.6, leaf size 4.1.7, leaf hairiness 4.1.9, flowering duration 4.2.2, second flower colour 4.2.6, streak pattern 4.2.7 (Fig. 1, cap-deferred), pod form/hairiness/bearing length 4.2.12-4.2.14, seed colour pattern/second colour/eye colour/eye width/hilum strophiole 4.3.1/4.3.3-4.3.7, harvest index/shelling % 6.1.1-6.1.2 (encodable, cap-deferred), protein/dhal-milling/cooking lab set 6.2.1-6.2.4, 1981 disease-screening bulletin scales (scanned source 6 not image-read this wave — deferred, not invented). Pack unresolved retained (2026 DUS table not retrieved, sampling-allocation ambiguity in packed traits, CO_341 version/licence).",
 "wheat": "Deferred UPOV: phenol colouration char. 2 (lab), recurved flag-leaf frequency char. 5, auricle anthocyanin char. 6, glaucosity blade/ear/culm-neck chars. 9-11, lower-glume hairiness/shoulder/beak chars. 12/21-26 detail set, straw pith char. 14, ear length/shape-profile chars. 16/20, scur/awn length char. 18, ear colour char. 19. CIMMYT guide additional measured traits (flag-leaf dimensions, lodging, etc.) deferred beyond packed phenology/canopy/rust set. India DUS 2023 guideline (pack source 3) not re-fetched this wave (portal unreachable) — no traits encoded from it. Pack unresolved retained (rust challenge method, sensor calibration, Mission-045 GS rulings, durum/winter scope).",
 "maize": "New source added this wave: Descriptors for Maize (IBPGR/CIMMYT 1991) as pack source 8 (CGSpace 10568/72886) because pack CIMMYT drought/heat manuals (sources 1-2) are bot-walled on re-fetch and India DUS (source 5) portal unreachable — both recorded as retrieval gaps, no traits encoded from uninspected copies. Deferred 1991 descriptors: days to ear-leaf senescence 4.1.3 (packed leaf-senescence concept is manual-scored — different basis, not duplicated), foliage 4.1.6, leaves above ear 4.1.7, tillering index 4.1.8, stem colour 4.1.9, sheath pubescence 4.1.12, tassel type 4.1.13, ear damage 4.2.2, kernel row arrangement 4.2.3, kernel type/colour 4.3.1-4.3.2, 1000-kernel weight 4.3.3 (10% moisture), leaves/leaf dimensions/venation/orientation/ligule 6.1.1-6.1.6, GDU traits 6.1.15-6.1.16, stay-green 6.1.17, prolificacy/ear+peduncle diameters/kernels-per-row/cob colour/grain shedding 6.2.1-6.2.11 subset, kernel dimensions 6.3.1-6.3.3, stress/pest susceptibility sections. Pack unresolved retained (2026 DUS pages not inspected, CO_322 frozen release, Mission-046 rulings).",
 "cotton": "Deferred UPOV: flowering clustered type char. 1, yellow intensity char. 3 (yellow-petals only), petal spot char. 4, pollen colour char. 5, stigma position char. 6, foliage density char. 7, leaf green intensity/size chars. 8/10, stem pubescence/colour chars. 13/14, bract dentation/size chars. 15/16, boll size/pitting/tip prominence chars. 17/19/21, plant shape char. 22, boll opening degree char. 25, seed fuzz colour char. 27, fibre elongation char. 32, fibre colour char. 34. Already-packed UPOV concepts (leaf shape, plant height, boll opening time, lint content, seed mass, fibre length/strength) not duplicated. Pack unresolved retained (boll-open denominator, India DUS edition, stress/insect/disease protocols).",
 "finger-millet": "Selective deep-pack addition only (+4; pack already deepest). Deferred 1985 descriptors: discontinuity of spikelets 4.2.7 (0/+), glume length grouped mm 4.2.10, grain covering 4.2.13, culm thickness 6.1.1, leaf number/sheath/blade dimensions 6.1.2-6.1.9 subset, stomatal frequency grouped 6.1.7, green-fodder composite 6.1.11, peduncle length 6.2.1, synchrony of ear maturity 6.2.5 (0/+). Pack unresolved retained (1985 figures page comparison, current DUS edition, blast denominators, mineral SOPs, CO_328 IDs/licence, 2012 maturity-stage restriction). Original 1985 scan SHA cited with pack Genesys-transcription source linkage.",
}

MAIZE_NEW_SOURCE = {
    "title": "Descriptors for maize/Descriptores para maiz/Descripteurs pour le mais",
    "publisher": "IBPGR and CIMMYT",
    "url": "https://cgspace.cgiar.org/server/api/core/bitstreams/afe74e02-40fb-4643-8960-bbd42c9a07cf/content",
    "source_type": "original-publication",
    "accessed_date": DATE,
    "evidence_locator": "1991 descriptor book (100 pp., English/Spanish/French); descriptors 4.1.10-4.1.11, 4.2.1, 4.2.4, 6.1.7, 6.2.2 used by PACK-EXPAND-008. PDF sha256 " + MZ_SHA + " (CGSpace 10568/72886).",
    "licence_status": "unverified",
    "redistribution_allowed": False,
    "release": "1991",
    "sha256": MZ_SHA,
    "notes": "Retrieved 2026-12-15 for PACK-EXPAND-008 targeted retrieval (Wave 8 roadmap: pack sources + manuals). Pack CIMMYT drought/heat manuals (sources 1-2) were bot-walled on re-fetch and India DUS portal unreachable; no traits encoded from uninspected copies.",
}


def ensure_maize_source(base, man):
    if any("Descriptors for maize" in load(base / rel).get("title", "") for rel in man["source_files"]):
        return man
    first = load(base / man["source_files"][0])
    prefix = first["id"][: first["id"].rfind("-") + 1]
    n = len(man["source_files"]) + 1
    src = {"id": f"{prefix}{n:012d}", **MAIZE_NEW_SOURCE}
    rel = f"sources/{n:02d}-source.json"
    dump(base / rel, src)
    man["source_files"].append(rel)
    dump(base / "manifest.json", man)
    print("maize: added new source", rel, src["id"])
    return man


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crop", required=True, choices=sorted(CONCEPTS))
    a = ap.parse_args()
    pack = a.crop
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    if pack == "maize":
        man = ensure_maize_source(base, man)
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
    val["notes"] = (val.get("notes", "") + f" PACK-EXPAND-008 ({DATE}) added {len(concepts)} candidate traits from pack sources (pre-existing records unchanged); see reports/pack-expansion-008/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-008 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-008", "start_commit": "8a5644065957f6518f91abc78c5657e46b745fe7", "crops": {}}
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
        rep_p.write_text("# PACK-EXPAND-008 crop expansion report\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review. Pre-existing trait claims were audited in CLAIM-AUDIT-008.json before additions.\n", encoding="utf-8")
    existing_text = rep_p.read_text(encoding="utf-8")
    if f"## {pack} (" not in existing_text:
        sec = [f"\n## {pack} (+{len(concepts)} traits: {len(before_slugs)} distinct slugs / {before_trait_records} trait records → {len(before_slugs) + len(concepts)} / {before_trait_records + len(concepts)})", ""]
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
