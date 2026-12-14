#!/usr/bin/env python3
"""PACK-EXPAND-001 expansion generator (Pulses & legumes wave).

Usage: python3 build_expand_001.py --crop cowpea|lentil|mungbean|faba-bean|bambara-groundnut|common-bean

Adds candidate trait->method->scale->variable sets to ONE existing MVP pack,
continuing its ID sequence (never reusing make_pack.py from-1 sequencing).
Existing v1 records are never modified. Manifest, record locks, pack report
(records_candidate + validation note) and ONTOLOGY-CROSSWALK.md (candidate
appendix) are updated additively. Per-crop evidence is accumulated into
reports/pack-expansion-001/EXPANSION-BASELINE.json and CROP-EXPANSION-REPORT.md.

All concepts below were extracted by direct inspection of the pack's already
SHA-verified primary source (PACK-HARDEN-002 SOURCE-FETCH-002.json; SHAs
re-verified at mission start, 2026-12-14). Procedures/states paraphrase the
source; anything the source does not prescribe is declared per-study.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-14"
CREATED_BY = "PACK-EXPAND-001 pulses expansion (agent)"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha_bytes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# concept fields: slug (with year/dus suffix), label, trait_def, method_def, procedure, sampling,
# assumptions, scale_type, unit, domain(dict), domains, locator, source (1-based pack source index),
# stage (optional), anatomy (optional), co (crosswalk candidate text or None)
CONCEPTS = {
"cowpea": [
 dict(slug="days-to-pod-maturity-2010", label="Days to pod maturity (cowpea, key descriptors 2010)",
      trait_def="Number of days from sowing until 95% of plants have mature pods.",
      method_def="Count days from sowing until 95% of plants have mature pods (key descriptor 4.2.X).",
      procedure="Count days from sowing until 95% of plants have mature pods; use a single sowing date at one location.",
      sampling="plot plants (95% threshold), same sowing date", assumptions=["Day origin is sowing as stated in source; observation frequency must be declared per study."],
      scale_type="integer", unit="days", domain={"description": "Days from sowing to 95% mature pods (minimum 0).", "minimum": 0},
      domains=["phenology"], locator="Key descriptors for cowpea (2010), descriptor 4.2.X, printed p.2. PDF sha256 e177067b6b7a1c75f4363903dbca59a2a362389056d7979fc1675eccf3941579.", source=1, stage="95% pod maturity",
      co="no candidate found in local CO_340 index by name/entity search (2026-12-14)"),
 dict(slug="testa-texture-2010", label="Testa texture (cowpea, key descriptors 2010)",
      trait_def="Seed testa texture from smooth to wrinkled (coarse folds).",
      method_def="Score testa texture into source states 1, 3, 5, 7, 9 on mature seed (key descriptor 4.3.2).",
      procedure="Assess testa texture on mature seeds and assign the source state (smooth to wrinkled gradient).",
      sampling="mature seeds (sample count per study)", assumptions=["Seed sample size not prescribed in source — declare per study."],
      scale_type="ordinal", domain={"description": "Source states: 1 smooth; 3 smooth to rough; 5 rough (fine reticulation); 7 rough to wrinkled; 9 wrinkled (coarse folds on the testa).", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["seed", "quality"], locator="Key descriptors for cowpea (2010), descriptor 4.3.2, printed p.2. PDF sha256 e177067b6b7a1c75f4363903dbca59a2a362389056d7979fc1675eccf3941579.", source=1, anatomy="seed",
      co="`CO_340:00001015` TesText_Est_1to9 (trait CO_340:0000661 Testa texture; CO scale nominal 1-9) — candidate related; CO granularity (1-9 nominal) differs from key states (1,3,5,7,9), verify before any verdict"),
 dict(slug="eye-colour-2010", label="Eye colour (cowpea, key descriptors 2010)",
      trait_def="Colour pattern around the hilum (eye) of the seed.",
      method_def="Classify eye colour into source states 0-9 (plus 99 other) on mature seed (key descriptor 4.3.4).",
      procedure="Assess eye colour/pattern around the hilum and assign the source state; record 'other' in Notes (99).",
      sampling="mature seeds (sample count per study)", assumptions=["Seed sample size not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 0 eye absent (white, cream); 1 brown splash or gray; 2 tan brown; 3 red; 4 green; 5 blue to black; 6 blue to black spots or mottle; 7 speckled; 8 mottled; 9 mottled and speckled; 99 other.", "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 99]},
      domains=["seed", "quality"], locator="Key descriptors for cowpea (2010), descriptor 4.3.4, printed p.2. PDF sha256 e177067b6b7a1c75f4363903dbca59a2a362389056d7979fc1675eccf3941579.", source=1, anatomy="seed",
      co="`CO_340:00001016` EyeCol_Est_0to9 (trait CO_340:0000662 Eye colour; nominal) — candidate; confirm CO state list matches key states incl. 0 and 99 handling"),
 dict(slug="seed-coat-colour-2010", label="Seed coat colour (cowpea, key descriptors 2010)",
      trait_def="Main seed coat colour recorded at maturity.",
      method_def="Classify seed coat colour into source states 1-6 (plus 99 other) at maturity (key descriptor 4.3.X).",
      procedure="At maturity, classify the main seed coat colour; record 'yellow'/'blue' or other colours under 99 in Notes.",
      sampling="mature seeds (sample count per study)", assumptions=["Seed sample size not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 cream; 3 brown; 4 red; 5 purple; 6 black; 99 other (e.g. yellow, blue — specify).", "allowed_values": [1, 2, 3, 4, 5, 6, 99]},
      domains=["seed", "quality"], locator="Key descriptors for cowpea (2010), descriptor 4.3.X, printed p.2. PDF sha256 e177067b6b7a1c75f4363903dbca59a2a362389056d7979fc1675eccf3941579.", source=1, stage="maturity", anatomy="seed",
      co="`CO_340:0000909` is seed coat *pattern* (trait CO_340:0000272), a different concept — no seed-coat-colour candidate asserted from that variable; search local index before any claim"),
 dict(slug="flower-colour-2010", label="Flower colour (cowpea, key descriptors 2010)",
      trait_def="Flower (standard/vexillum) colour.",
      method_def="Classify flower colour into source states 1-3 (plus 99 other) (key descriptor 6.2.2).",
      procedure="Classify flower colour as white, violet or mauve-pink; record other colours under 99 in Notes.",
      sampling="flowers (sample count per study)", assumptions=["Flower sample size and observation stage not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 violet; 3 mauve-pink; 99 other (specify).", "allowed_values": [1, 2, 3, 99]},
      domains=["morphology"], locator="Key descriptors for cowpea (2010), descriptor 6.2.2, printed p.3. PDF sha256 e177067b6b7a1c75f4363903dbca59a2a362389056d7979fc1675eccf3941579.", source=1, anatomy="flower",
      co="no candidate found in local CO_340 index by name/entity search (2026-12-14)"),
 dict(slug="pods-per-peduncle-2010", label="Pods per peduncle (cowpea, key descriptors 2010)",
      trait_def="Average number of pods per peduncle under total insect control.",
      method_def="Average pods over 10 randomly selected peduncles, recorded under total insect control (key descriptor 6.2.8).",
      procedure="Under total insect control, count pods on 10 randomly selected peduncles and average.",
      sampling="10 randomly selected peduncles", assumptions=["'Under total insect control' is a source condition — record pest-control regime per study."],
      scale_type="continuous", unit="pods per peduncle", domain={"description": "Mean pods per peduncle (minimum 0).", "minimum": 0},
      domains=["yield-components"], locator="Key descriptors for cowpea (2010), descriptor 6.2.8, printed p.3. PDF sha256 e177067b6b7a1c75f4363903dbca59a2a362389056d7979fc1675eccf3941579.", source=1, anatomy="pod/peduncle",
      co="`CO_340:00001011` is pod *attachment* to peduncle (different concept); peduncle length CO_340:00001003 is also different — no pods-per-peduncle candidate asserted"),
 dict(slug="pod-colour-2010", label="Pod colour at maturity (cowpea, key descriptors 2010)",
      trait_def="Colour of the mature pod.",
      method_def="Classify mature pod colour into source states 1-4 (plus 99 other) (key descriptor 6.2.12).",
      procedure="Classify mature pod colour as pale tan/straw, dark tan, dark brown, or black/dark purple; record other under 99.",
      sampling="mature pods (sample count per study)", assumptions=["Pod sample size not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 pale tan or straw; 2 dark tan; 3 dark brown; 4 black or dark purple; 99 other (specify).", "allowed_values": [1, 2, 3, 4, 99]},
      domains=["morphology", "quality"], locator="Key descriptors for cowpea (2010), descriptor 6.2.12, printed p.3. PDF sha256 e177067b6b7a1c75f4363903dbca59a2a362389056d7979fc1675eccf3941579.", source=1, stage="maturity", anatomy="pod",
      co="`CO_340:00001040` PodCol_Est_1to5 (trait CO_340:0000686 Pod colour; 1-5 nominal) — candidate related; CO 5-category scale vs key 4+99 states must be compared state-by-state"),
 dict(slug="twining-tendency-dus2019", label="Plant twining tendency (cowpea, DUS draft 2019)",
      trait_def="Presence or absence of twining tendency in grain cowpea at grand growth stage.",
      method_def="Assess twining tendency as absent/present at grand growth stage, 30-45 days after sowing (DUS grain cowpea characteristic 9, VG).",
      procedure="At grand growth stage (30-45 DAS), visually assess twining tendency (absent vs present) as a single group observation.",
      sampling="plants at grand growth stage (30 DAS window per DUS)", assumptions=["DUS assessment is a group visual score (VG); per-plant counts are a different variable."],
      scale_type="nominal", domain={"description": "DUS states: 1 absent; 9 present.", "allowed_values": [1, 9]},
      domains=["morphology"], locator="India DUS cowpea draft (2019), grain cowpea characteristic 9 (Table of characteristics; grouping characteristic), observations on 30 plants in 3 replications. PDF sha256 dbf4b96f4958e6065c3584de453915fc9b95d3cdd9b5b170ac71a09badaffb65.", source=2, stage="grand growth stage (30-45 DAS)", anatomy="whole plant",
      co="no candidate found in local CO_340 index by name/entity search (2026-12-14)"),
 dict(slug="leaflet-shape-dus2019", label="Terminal leaflet shape (cowpea, DUS draft 2019)",
      trait_def="Shape of the terminal leaflet of the fully expanded penultimate mature leaf from the tip of the plant.",
      method_def="Classify terminal leaflet shape (hastate to globose) at days to 50% flowering (DUS grain cowpea characteristic 7, VG).",
      procedure="At 50% flowering, classify the shape of the terminal leaflet of the fully expanded penultimate mature leaf.",
      sampling="penultimate mature leaf, tip of plant (per DUS explanation)", assumptions=["Leaf position definition follows DUS Explanation characteristic 7; record leaf sampled per study."],
      scale_type="nominal", domain={"description": "DUS states: 1 hastate; 2 sub-hastate; 3 sub-globose; 4 globose.", "allowed_values": [1, 2, 3, 4]},
      domains=["morphology"], locator="India DUS cowpea draft (2019), grain cowpea characteristic 7 + Explanation characteristic 7, at days to 50% flowering. PDF sha256 dbf4b96f4958e6065c3584de453915fc9b95d3cdd9b5b170ac71a09badaffb65.", source=2, stage="days to 50% flowering", anatomy="leaflet",
      co="`CO_340:00001008` TermLftShp_Est_1to4 (trait CO_340:0000654 Terminal leaflet shape; nominal) — candidate; confirm CO leaf-position definition matches DUS penultimate-leaf rule"),
 dict(slug="pods-per-plant-dus2019", label="Pods per plant, grouped (cowpea, DUS draft 2019)",
      trait_def="Grouped pods-per-plant class (low/high) measured at physiological maturity (DUS grouping, not a raw count).",
      method_def="Measure pods per plant (MS) at physiological maturity stage (60-90 DAS) and assign DUS group low (<15) or high (>15) (DUS grain cowpea characteristic 10).",
      procedure="At physiological maturity, measure pods per plant on sampled plants and assign the grouped state (note 1 low <15; note 9 high >15).",
      sampling="individual plants measured (MS); sample count per DUS test design", assumptions=["Grouped DUS scale — do NOT convert to a raw count variable; raw counts are a different variable. Boundary value 15 itself is unassigned in the DUS note — record actual counts alongside."],
      scale_type="ordinal", domain={"description": "DUS states: 1 low (<15 pods per plant); 9 high (>15 pods per plant).", "allowed_values": [1, 9]},
      domains=["yield-components"], locator="India DUS cowpea draft (2019), grain cowpea characteristic 10, at physiological maturity (60-90 DAS), MS. PDF sha256 dbf4b96f4958e6065c3584de453915fc9b95d3cdd9b5b170ac71a09badaffb65.", source=2, stage="physiological maturity (60-90 DAS)", anatomy="pod",
      co="no candidate found in local CO_340 index by name/entity search (2026-12-14); key-descriptor pods-per-peduncle concept is different and not merged"),
],
"lentil": [
 dict(slug="growth-habit-2010", label="Plant growth habit (lentil, key descriptors 2010)",
      trait_def="Plant growth habit observed after flowering: prostrate to erect.",
      method_def="Observe growth habit after flowering and assign source states 1-5 (plus 99 other/mixed) (descriptor 4.1.X).",
      procedure="After flowering, classify whole-plant growth habit as prostrate, semi-prostrate, intermediate, upright or erect; record 'mixed' under 99 in Notes.",
      sampling="whole plants after flowering", assumptions=["Observation timing is 'after flowering' per source; plant count per study."],
      scale_type="nominal", domain={"description": "Source states: 1 prostrate; 2 semi-prostrate; 3 intermediate; 4 upright; 5 erect; 99 other (mixed, specify).", "allowed_values": [1, 2, 3, 4, 5, 99]},
      domains=["morphology"], locator="Key descriptors for lentil, descriptor 4.1.X, printed p.1. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, stage="after flowering", anatomy="whole plant",
      co="`CO_339:0000222` GwthHab_Est_1to5 (trait CO_339:0000069 Growth habit; nominal) — candidate; confirm CO observation stage matches 'after flowering'"),
 dict(slug="seeds-per-pod-2010", label="Seeds per pod (lentil, key descriptors 2010)",
      trait_def="Average number of seeds per dry pod.",
      method_def="Average the seed number of 10 dry pods (descriptor 4.3.1).",
      procedure="Count seeds in 10 dry pods and average.",
      sampling="10 dry pods", assumptions=["Pod selection beyond 'dry pods' not prescribed — declare per study."],
      scale_type="continuous", unit="seeds per pod", domain={"description": "Mean seeds per dry pod (minimum 0).", "minimum": 0},
      domains=["yield-components"], locator="Key descriptors for lentil, descriptor 4.3.1, printed p.2. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, anatomy="pod/seed",
      co="`CO_339:0000234` NbSdpPod_Calc_Sd (trait CO_339:0000105 Number of seeds per pod; numerical) — candidate exact pending review; confirm CO sampling (10 dry pods) in method text"),
 dict(slug="seed-testa-ground-colour-2010", label="Ground colour of seed testa (lentil, key descriptors 2010)",
      trait_def="Ground (background) colour of the seed testa, observed on seeds less than three months old.",
      method_def="Classify testa ground colour into source states 1-5 on seed <3 months old (descriptor 4.3.3).",
      procedure="On seeds less than three months old, classify testa ground colour as green, grey, brown, black or pink.",
      sampling="mature seeds <3 months old (count per study)", assumptions=["Seed age condition (<3 months) is source-prescribed — record seed age/harvest date."],
      scale_type="nominal", domain={"description": "Source states: 1 green; 2 grey; 3 brown; 4 black; 5 pink.", "allowed_values": [1, 2, 3, 4, 5]},
      domains=["seed", "quality"], locator="Key descriptors for lentil, descriptor 4.3.3, printed p.2. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, anatomy="seed",
      co="`CO_339:0000221` SdCol_VisClsn_1to6 (trait CO_339:0000066 Ground colour of seed testa; nominal) — candidate; CO 1to6 range vs key 1-5 states must be compared"),
 dict(slug="seed-testa-pattern-2010", label="Pattern of seed testa (lentil, key descriptors 2010)",
      trait_def="Pattern on the seed testa: absent, dotted, spotted, marbled or complex.",
      method_def="Classify testa pattern into source states 0-4 (descriptor 4.3.4).",
      procedure="Classify testa pattern as absent, dotted, spotted, marbled, or complex (any combination of dotted/spotted/marbled).",
      sampling="mature seeds (count per study)", assumptions=["Seed sample size/age not prescribed for this descriptor — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 dotted; 2 spotted; 3 marbled; 4 complex (any combination of 1, 2 and 3).", "allowed_values": [0, 1, 2, 3, 4]},
      domains=["seed", "quality"], locator="Key descriptors for lentil, descriptor 4.3.4, printed p.2. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, anatomy="seed",
      co="`CO_339:0000236` TesPat_Est_1to5 (trait CO_339:0000111 Pattern of seed testa; nominal) — candidate related; CO coding starts at 1 vs key 0=absent — verify code alignment"),
 dict(slug="cotyledon-colour-2010", label="Cotyledon colour (lentil, key descriptors 2010)",
      trait_def="Cotyledon colour observed on seeds less than three months old.",
      method_def="Classify cotyledon colour into source states 1-3 on seed <3 months old (descriptor 4.3.6).",
      procedure="On seeds less than three months old (opened to expose cotyledons), classify cotyledon colour as yellow, orange-red or olive-green.",
      sampling="mature seeds <3 months old (count per study)", assumptions=["Seed age condition (<3 months) is source-prescribed."],
      scale_type="nominal", domain={"description": "Source states: 1 yellow; 2 orange-red; 3 olive-green.", "allowed_values": [1, 2, 3]},
      domains=["seed", "quality"], locator="Key descriptors for lentil, descriptor 4.3.6, printed p.2. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, anatomy="seed (cotyledon)",
      co="`CO_339:0000210` CotCol_Est_1to3 (trait CO_339:0000039 Cotyledon colour; nominal) — candidate; confirm seed-age condition in CO method"),
 dict(slug="lodging-susceptibility-2010", label="Lodging susceptibility (lentil, key descriptors 2010)",
      trait_def="Lodging susceptibility scored at maturity on the source scale (0 none to 7 high).",
      method_def="Score lodging susceptibility at maturity (descriptor 6.1.1; source states 0, 3, 5, 7).",
      procedure="At maturity, score lodging susceptibility as none (all plants standing), low, medium or high using source states 0, 3, 5, 7.",
      sampling="whole plot/stand at maturity", assumptions=["Source header says 'scale 1-9' but lists states 0, 3, 5, 7 — encode the listed states verbatim; do not invent intermediate grades."],
      scale_type="ordinal", domain={"description": "Source states: 0 none (all plants standing); 3 low; 5 medium; 7 high.", "allowed_values": [0, 3, 5, 7]},
      domains=["morphology", "harvestability"], locator="Key descriptors for lentil, descriptor 6.1.1, printed p.2. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, stage="maturity", anatomy="whole plant",
      co="`CO_339:0000229` LodgSuscp_Est_1to7 (trait CO_339:0000090 Lodging susceptibility) — candidate related; compare CO state meanings with key 0/3/5/7 before any verdict"),
 dict(slug="biological-yield-per-plant-2010", label="Biological yield per plant (lentil, key descriptors 2010)",
      trait_def="Yield (mass) of dried mature plants after pulling, per plant.",
      method_def="Pull mature plants, dry them, and weigh per plant (descriptor 6.1.2).",
      procedure="Pull mature plants, dry them, and record dried mature-plant mass per plant in g.",
      sampling="individual plants (count per study)", assumptions=["Drying protocol and plant count not prescribed in source — declare per study.", "Distinct from seed yield per plant and from yield per area (CO_339:0000201) — do not pool."],
      scale_type="continuous", unit="g per plant", domain={"description": "Dried mature-plant mass per plant in g (minimum 0).", "minimum": 0},
      domains=["yield-components", "biomass"], locator="Key descriptors for lentil, descriptor 6.1.2, printed p.2. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, stage="maturity", anatomy="whole plant",
      co="`CO_339:0000200` BYPL_Meas_gplnt (trait CO_339:0000009 Biological yield per plant, g/plant) — candidate exact pending review; per-area variant CO_339:0000201 is a different variable"),
 dict(slug="height-of-lowest-pod-2010", label="Height of lowest pod (lentil, key descriptors 2010)",
      trait_def="Average height above ground of the lowest pod on unlodged plants at harvest.",
      method_def="Estimate average height of the lowest pod above ground on unlodged plants at harvest (descriptor 6.2.2).",
      procedure="At harvest on unlodged plants, estimate the average height above ground of the lowest pod (cm).",
      sampling="unlodged plants at harvest (basis per study)", assumptions=["Source method is an estimate on unlodged plants — record plant basis and instrument per study."],
      scale_type="continuous", unit="cm", domain={"description": "Height of lowest pod above ground in cm (minimum 0).", "minimum": 0},
      domains=["morphology", "harvestability"], locator="Key descriptors for lentil, descriptor 6.2.2, printed p.3. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, stage="harvest", anatomy="pod",
      co="`CO_339:0000225` HghtPod_Est_cm (trait CO_339:0000078 Height of the lowest pod; cm numerical) — candidate; confirm unlodged-plant condition in CO method"),
 dict(slug="pod-shedding-2010", label="Pod shedding (lentil, key descriptors 2010)",
      trait_def="Pod shedding scored after or during harvesting, one week after maturity.",
      method_def="Score pod shedding one week after maturity (descriptor 6.2.3; source states 0, 3, 5, 7).",
      procedure="One week after maturity (after or during harvesting), score pod shedding as none, low, medium or high (states 0, 3, 5, 7).",
      sampling="whole stand one week after maturity", assumptions=["Source header says 'scale 1-9' but lists states 0, 3, 5, 7 — encode listed states verbatim."],
      scale_type="ordinal", domain={"description": "Source states: 0 none; 3 low; 5 medium; 7 high.", "allowed_values": [0, 3, 5, 7]},
      domains=["harvestability"], locator="Key descriptors for lentil, descriptor 6.2.3, printed p.3. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, stage="one week after maturity", anatomy="pod",
      co="`CO_339:0000243` PodShg_Est_0to7 (trait CO_339:0000132 Pod shedding) — candidate; compare CO state meanings/timing"),
 dict(slug="pod-dehiscence-2010", label="Pod dehiscence (lentil, key descriptors 2010)",
      trait_def="Pod dehiscence scored one week after maturity.",
      method_def="Score pod dehiscence one week after maturity (descriptor 6.2.4; source states 0, 3, 5, 7).",
      procedure="One week after maturity, score pod dehiscence as none, low, medium or high (states 0, 3, 5, 7).",
      sampling="whole stand one week after maturity", assumptions=["Distinct from pod shedding (seed/pod drop) — do not merge. Source header 'scale 1-9' vs listed states 0,3,5,7: encode listed states."],
      scale_type="ordinal", domain={"description": "Source states: 0 none; 3 low; 5 medium; 7 high.", "allowed_values": [0, 3, 5, 7]},
      domains=["harvestability"], locator="Key descriptors for lentil, descriptor 6.2.4, printed p.3. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, stage="one week after maturity", anatomy="pod",
      co="`CO_339:0000241` PodDhsce_Est_1to7 (trait CO_339:0000126 Pod dehiscence) — candidate related; verify CO timing/state alignment"),
 dict(slug="pods-per-plant-2010", label="Pods per plant (lentil, key descriptors 2010)",
      trait_def="Average number of pods per plant, recorded from randomly selected plants at physiological maturity.",
      method_def="Count pods on randomly selected plants at physiological maturity and average (descriptor 6.2.X).",
      procedure="At physiological maturity, count pods on randomly selected plants and average.",
      sampling="randomly selected plants at physiological maturity (count per study)", assumptions=["Random-selection procedure per study must be declared (source prescribes random selection, not the method)."],
      scale_type="continuous", unit="pods per plant", domain={"description": "Mean pods per plant (minimum 0).", "minimum": 0},
      domains=["yield-components"], locator="Key descriptors for lentil, descriptor 6.2.X, printed p.3. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, stage="physiological maturity", anatomy="pod",
      co="`CO_339:0000231` NbPodpPlnt_Calc_Pod (trait CO_339:0000096 Number of pods per plant; numerical) — candidate exact pending review"),
 dict(slug="seed-yield-per-plant-2010", label="Seed yield per plant (lentil, key descriptors 2010)",
      trait_def="Seed yield per plant in g/plant after drying.",
      method_def="Record seed mass after drying per plant (descriptor 6.3.1).",
      procedure="Dry harvested seed and record seed yield per plant (g/plant).",
      sampling="individual plants (count per study)", assumptions=["Drying protocol, moisture basis and plant count not prescribed in source — declare per study; do not assume a moisture %.", "Distinct from biological yield per plant (whole dried plant) and yield per area."],
      scale_type="continuous", unit="g per plant", domain={"description": "Seed yield per plant in g (minimum 0).", "minimum": 0},
      domains=["yield-components"], locator="Key descriptors for lentil, descriptor 6.3.1, printed p.3. PDF sha256 92ade69357cbc79d8a5f283532b6a8e32db907bbdaca620096e0.", source=1, anatomy="seed",
      co="`CO_339:0000255` SYPL_Meas_g (trait CO_339:0000165 Seed yield per plant; g) — candidate; per-area variant CO_339:0000256 is different"),
],
"mungbean": [
 dict(slug="hypocotyl-anthocyanin-dus2007", label="Hypocotyl anthocyanin colouration (mungbean, DUS SG/08/2007)",
      trait_def="Presence of anthocyanin colouration on the hypocotyl at cotyledons-unfolded stage.",
      method_def="Assess hypocotyl anthocyanin absent/present when cotyledons are unfolded (DUS characteristic 1, VS).",
      procedure="At cotyledons-unfolded stage, visually assess individual seedlings for hypocotyl anthocyanin colouration (absent vs present).",
      sampling="individual seedlings (VS); sample count per DUS test design", assumptions=["DUS grouping characteristic (*); stage is cotyledons unfolded per source."],
      scale_type="nominal", domain={"description": "DUS states: 1 absent; 9 present.", "allowed_values": [1, 9]},
      domains=["morphology", "seedling"], locator="India DUS green gram SG/08/2007, characteristic 1, Table of characteristics printed p.4 (stage: cotyledons unfolded, VS). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="cotyledons unfolded", anatomy="hypocotyl",
      co="`CO_346:0000150` HypocCol_E_1to5 (trait CO_346:0000147 Hypocotyl colour; 1-5 nominal) — candidate related; CO grades colour intensity (1-5) vs DUS binary absent/present — do not merge without grade mapping"),
 dict(slug="plant-determinacy-dus2007", label="Plant habit: determinacy (mungbean, DUS SG/08/2007)",
      trait_def="Determinate vs indeterminate plant habit at 50% flowering (distinct from DUS characteristic 3 growth-habit posture).",
      method_def="Classify habit as determinate/indeterminate at 50% flowering (DUS characteristic 4, VG).",
      procedure="At 50% flowering, classify plant habit as determinate (note 1) or indeterminate (note 3) by group visual assessment.",
      sampling="whole plot at 50% flowering (VG)", assumptions=["Distinct variable from packed growth-habit (characteristic 3 posture erect/semi-erect/spreading) — do not merge determinacy with posture."],
      scale_type="nominal", domain={"description": "DUS states: 1 determinate; 3 indeterminate.", "allowed_values": [1, 3]},
      domains=["morphology"], locator="India DUS green gram SG/08/2007, characteristic 4, Table of characteristics printed p.4 (stage: 50% flowering, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="50% flowering", anatomy="whole plant",
      co="no candidate found in local CO_346 index by name/entity search for determinacy (2026-12-14)"),
 dict(slug="stem-colour-dus2007", label="Stem colour (mungbean, DUS SG/08/2007)",
      trait_def="Stem colour at 50% flowering: green, green with purple splashes, or purple.",
      method_def="Classify stem colour at 50% flowering (DUS characteristic 5, VG).",
      procedure="At 50% flowering, classify stem colour as green, green with purple splashes, or purple (group visual assessment).",
      sampling="whole plot at 50% flowering (VG)", assumptions=["Colour assessment per DUS; RHS chart use must be declared per study if used."],
      scale_type="nominal", domain={"description": "DUS states: 1 green; 2 green with purple splashes; 3 purple.", "allowed_values": [1, 2, 3]},
      domains=["morphology"], locator="India DUS green gram SG/08/2007, characteristic 5, Table of characteristics printed p.4 (stage: 50% flowering, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="50% flowering", anatomy="stem",
      co="no candidate found in local CO_346 index by name/entity search (2026-12-14)"),
 dict(slug="stem-pubescence-dus2007", label="Stem pubescence (mungbean, DUS SG/08/2007)",
      trait_def="Presence or absence of stem pubescence at 50% flowering.",
      method_def="Assess stem pubescence absent/present at 50% flowering (DUS characteristic 6, VG).",
      procedure="At 50% flowering, visually assess stem pubescence (absent vs present).",
      sampling="whole plot at 50% flowering (VG)", assumptions=["Distinct from leaf pubescence variables in CO_346 — do not merge organs."],
      scale_type="nominal", domain={"description": "DUS states: 1 absent; 9 present.", "allowed_values": [1, 9]},
      domains=["morphology"], locator="India DUS green gram SG/08/2007, characteristic 6, Table of characteristics printed p.4 (stage: 50% flowering, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="50% flowering", anatomy="stem",
      co="`CO_346:0000163/0000164` are LEAF pubescence (trait CO_346:0000005) and `CO_346:0000200/0000201` POD pubescence — different organs; no stem-pubescence candidate asserted"),
 dict(slug="leaf-shape-terminal-dus2007", label="Terminal leaflet shape (mungbean, DUS SG/08/2007)",
      trait_def="Shape of the terminal leaflet: deltoid, ovate, lanceolate or cuneate.",
      method_def="Classify terminal leaflet shape at 50% flowering (DUS characteristic 8, VG).",
      procedure="At 50% flowering, classify terminal leaflet shape as deltoid, ovate, lanceolate or cuneate.",
      sampling="terminal leaflets at 50% flowering (VG)", assumptions=["Leaf position details per DUS Explanation if used — declare per study."],
      scale_type="nominal", domain={"description": "DUS states: 1 deltoid; 2 ovate; 3 lanceolate; 4 cuneate.", "allowed_values": [1, 2, 3, 4]},
      domains=["morphology"], locator="India DUS green gram SG/08/2007, characteristic 8, Table of characteristics printed p.4 (stage: 50% flowering, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="50% flowering", anatomy="leaf (terminal leaflet)",
      co="no candidate found in local CO_346 index by name/entity search (2026-12-14)"),
 dict(slug="leaf-size-5th-node-dus2007", label="Leaf size at 5th node from base (mungbean, DUS SG/08/2007)",
      trait_def="Grouped leaf size (small/medium/large) of the leaf at the 5th node from the base at 50% flowering.",
      method_def="Measure/assess leaf size at the 5th node from the base at 50% flowering and assign DUS group small/medium/large (characteristic 12, MS).",
      procedure="At 50% flowering, measure leaves at the 5th node from the base (MS) and assign the grouped size state (3 small, 5 medium, 7 large).",
      sampling="individual plants measured (MS); leaf at 5th node from base", assumptions=["Grouped DUS ordinal — underlying cm measurement not stated as primary in Key pack convention; record measured size alongside group if taken."],
      scale_type="ordinal", domain={"description": "DUS states: 3 small; 5 medium; 7 large.", "allowed_values": [3, 5, 7]},
      domains=["morphology"], locator="India DUS green gram SG/08/2007, characteristic 12, Table of characteristics printed p.5 (stage: 50% flowering, MS). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="50% flowering", anatomy="leaf",
      co="no candidate found in local CO_346 index by name/entity search (2026-12-14)"),
 dict(slug="pod-position-dus2007", label="Pod position (mungbean, DUS SG/08/2007)",
      trait_def="Position of fully developed green pods relative to canopy: above, intermediate, or not visible.",
      method_def="Assess pod position on fully developed green pods (DUS characteristic 16, VG).",
      procedure="On fully developed green pods, visually assess position as above canopy, intermediate, or not visible.",
      sampling="fully developed green pods (VG)", assumptions=["Distinct from CO first-pod node position (count) — do not merge."],
      scale_type="nominal", domain={"description": "DUS states: 1 above canopy; 2 intermediate; 3 not visible.", "allowed_values": [1, 2, 3]},
      domains=["morphology"], locator="India DUS green gram SG/08/2007, characteristic 16, Table of characteristics printed p.5 (stage: fully developed green pods, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="fully developed green pods", anatomy="pod",
      co="`CO_346:0000138` FPodPos_Ct_nodPos is first pod *node position* count (trait CO_346:0000135) — different measurand; no position-class candidate asserted"),
 dict(slug="pod-colour-mature-dus2007", label="Mature pod colour (mungbean, DUS SG/08/2007)",
      trait_def="Colour of the mature pod: brown or black.",
      method_def="Classify mature pod colour at harvest maturity (DUS characteristic 18, VG).",
      procedure="At harvest maturity, classify mature pod colour as brown or black.",
      sampling="mature pods at harvest maturity (VG)", assumptions=["Distinct from immature/premature pod colour (DUS characteristic 14, green-based) — not packed here."],
      scale_type="nominal", domain={"description": "DUS states: 1 brown; 2 black.", "allowed_values": [1, 2]},
      domains=["morphology", "quality"], locator="India DUS green gram SG/08/2007, characteristic 18, Table of characteristics printed p.6 (stage: harvest maturity, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="harvest maturity", anatomy="pod",
      co="no candidate found in local CO_346 index by name/entity search (2026-12-14)"),
 dict(slug="pod-curvature-mature-dus2007", label="Mature pod curvature (mungbean, DUS SG/08/2007)",
      trait_def="Curvature of the mature pod: straight or curved.",
      method_def="Classify mature pod curvature at harvest maturity (DUS characteristic 19, VG).",
      procedure="At harvest maturity, classify mature pod curvature as straight or curved.",
      sampling="mature pods at harvest maturity (VG)", assumptions=["Binary DUS states as printed (notes 1 and 3)."],
      scale_type="nominal", domain={"description": "DUS states: 1 straight; 3 curved.", "allowed_values": [1, 3]},
      domains=["morphology"], locator="India DUS green gram SG/08/2007, characteristic 19, Table of characteristics printed p.6 (stage: harvest maturity, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, stage="harvest maturity", anatomy="pod",
      co="`CO_346:0000193` PodCurv_E_1to2 (trait CO_346:0000190 Pod curvature; ordinal 1-3 scale name) — candidate related; verify CO state count vs DUS binary"),
 dict(slug="seed-colour-dus2007", label="Seed colour (mungbean, DUS SG/08/2007)",
      trait_def="Mature seed colour: yellow, green, mottled or black.",
      method_def="Classify mature seed colour (DUS characteristic 21, VG).",
      procedure="On mature seeds, classify seed colour as yellow, green, mottled or black.",
      sampling="mature seeds (VG)", assumptions=["Colour-group assessment per DUS; record basis (group observation) per study."],
      scale_type="nominal", domain={"description": "DUS states: 1 yellow; 2 green; 3 mottled; 4 black.", "allowed_values": [1, 2, 3, 4]},
      domains=["seed", "quality"], locator="India DUS green gram SG/08/2007, characteristic 21, Table of characteristics printed p.6 (stage: mature seeds, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, anatomy="seed",
      co="`CO_346:0000208` SdCoatCol_E_1to7 (trait CO_346:0000205 Seed colour; 1-7 nominal) — candidate related; CO 7-state scale vs DUS 4 states must be compared state-by-state"),
 dict(slug="seed-lustre-dus2007", label="Seed lustre (mungbean, DUS SG/08/2007)",
      trait_def="Seed surface lustre: shiny or dull (source heading spelled 'Lusture').",
      method_def="Classify mature seed lustre as shiny/dull (DUS characteristic 22, VG).",
      procedure="On mature seeds, classify lustre as shiny or dull.",
      sampling="mature seeds (VG)", assumptions=["Source spelling 'Lusture' retained in locator; standard term 'lustre' used in label."],
      scale_type="nominal", domain={"description": "DUS states: 1 shiny; 2 dull.", "allowed_values": [1, 2]},
      domains=["seed", "quality"], locator="India DUS green gram SG/08/2007, characteristic 22, Table of characteristics printed p.6 (stage: mature seeds, VG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, anatomy="seed",
      co="`CO_346:0000219` SdLust_E_1to2 (trait CO_346:0000216 Seed lustre; nominal) — candidate; confirm state alignment"),
 dict(slug="seed-size-100seed-dus2007", label="Seed size, 100-seed weight grouped (mungbean, DUS SG/08/2007)",
      trait_def="Grouped 100-seed weight class (small/medium/large) on mature seeds — DUS ordinal grouping, not a continuous weight.",
      method_def="Weigh 100 mature seeds (MG) and assign DUS group small (<3 g), medium (3-5 g) or large (>5 g) (characteristic 24).",
      procedure="Weigh 100 mature seeds and assign the grouped state; record the measured gram weight alongside the group.",
      sampling="100 mature seeds (MG)", assumptions=["Grouped DUS scale — do not convert groups to continuous grams; moisture basis not stated in DUS table — declare per study.", "Distinct from a continuous 100-seed-weight variable."],
      scale_type="ordinal", domain={"description": "DUS states (100-seed weight): 3 small (<3 g); 5 medium (3-5 g); 7 large (>5 g).", "allowed_values": [3, 5, 7]},
      domains=["seed", "yield-components"], locator="India DUS green gram SG/08/2007, characteristic 24, Table of characteristics printed p.6 (stage: mature seeds, MG). PDF sha256 d34c1d9a72fa64bc7daa15fcbd795.", source=1, anatomy="seed",
      co="no candidate found in local CO_346 index by name/entity search for '<3g/3-5g/>5g' grouping (2026-12-14); candidate seed-shape variable CO_346:0000226 is a different concept"),
],
"faba-bean": [
 dict(slug="branching-basal-nodes-2010", label="Branching from basal nodes (faba bean, key descriptors)",
      trait_def="Mean number of branches per plant from basal nodes, taken from five representative plants in late flowering.",
      method_def="Count branches per plant on five representative plants at late flowering and average to the nearest whole number per plant (descriptor 4.1.4).",
      procedure="At late flowering, count basal-node branches on five representative plants and average (per-plant counts to nearest whole number).",
      sampling="5 representative plants at late flowering", assumptions=["'Representative' selection procedure per study must be declared."],
      scale_type="continuous", unit="branches per plant", domain={"description": "Mean basal branches per plant (minimum 0).", "minimum": 0},
      domains=["morphology"], locator="Key descriptors for faba bean, descriptor 4.1.4, printed p.1 (1985-based numbering). PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, stage="late flowering", anatomy="whole plant (basal nodes)",
      co="`CO_365:0000278` PBrnchN_Ct_brnch (trait CO_365:0000040 Branch number per plant; numerical) — candidate; confirm basal-node/late-flowering sampling in CO method (branch length CO_365:0000190 is different)"),
 dict(slug="days-to-pod-maturity-2010", label="Days to pod maturity (faba bean, key descriptors)",
      trait_def="Number of days from sowing until 90% of pods have dried (dryland origin clause as for flowering).",
      method_def="Count days from sowing (or first sufficient rain/irrigation in dry soils) until 90% of pods dried (descriptor 4.2.2).",
      procedure="Count days from sowing — or from first sufficient rain/irrigation in dryland plantings per descriptor 4.2.1 clause — until 90% of pods have dried.",
      sampling="plot plants (90% threshold)", assumptions=["Origin (sowing vs first sufficient rain/irrigation) must be declared per study; do not pool origins."],
      scale_type="integer", unit="days", domain={"description": "Days to 90% dried pods (minimum 0).", "minimum": 0},
      domains=["phenology"], locator="Key descriptors for faba bean, descriptor 4.2.2 (see 4.2.1 origin clause), printed p.2. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, stage="90% pods dried", anatomy="pod",
      co="`CO_365:0000204` Mat_dtFirstPd_day (trait CO_365:0000007 Pod maturity time; day duration) and date variant CO_365:0000198 — candidates related; confirm 90%-dried criterion and origin in CO method (date variables are a different scale kind)"),
 dict(slug="flower-ground-colour-2010", label="Flower ground colour (faba bean, key descriptors)",
      trait_def="Ground colour of the standard petal (flag).",
      method_def="Classify standard-petal ground colour into source states 1-7 (plus 99 other/mixed) (descriptor 4.2.3).",
      procedure="Classify the ground colour of the standard petal (flag) as white, violet, dark brown, light brown, pink, red or yellow; record mixed/other under 99.",
      sampling="flowers (count per study)", assumptions=["Flower sample size/stage not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 violet; 3 dark brown; 4 light brown; 5 pink; 6 red; 7 yellow; 99 other (mixed, specify).", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 99]},
      domains=["morphology"], locator="Key descriptors for faba bean, descriptor 4.2.3, printed p.2. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, anatomy="flower (standard petal)",
      co="no standard-petal colour candidate found in local CO_365 index by name search (2026-12-14); wing-petal candidate below is a different organ"),
 dict(slug="wing-petal-colour-2010", label="Wing petal colour (faba bean, key descriptors)",
      trait_def="Wing petal colour: uniformly white, uniformly coloured, or spotted.",
      method_def="Classify wing petal colour into source states 1-3 (plus 99 other/mixed) (descriptor 4.2.5).",
      procedure="Classify wing petal colour as uniformly white, uniformly coloured, or spotted; record other/mixed under 99.",
      sampling="flowers (count per study)", assumptions=["Flower sample size/stage not prescribed — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 uniformly white; 2 uniformly coloured; 3 spotted; 99 other (mixed, specify).", "allowed_values": [1, 2, 3, 99]},
      domains=["morphology"], locator="Key descriptors for faba bean, descriptor 4.2.5, printed p.2. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, anatomy="flower (wing petal)",
      co="`CO_365:0000312` WPetalCol_E_Cat (trait CO_365:0000081 Wing petal colour; nominal) — candidate; confirm CO state list vs key 1/2/3/99"),
 dict(slug="pod-angle-maturity-2010", label="Pod angle/attitude at maturity (faba bean, key descriptors)",
      trait_def="Pod angle/attitude at maturity: erect, horizontal or pendent.",
      method_def="Classify pod attitude at maturity into source states 1-3 (plus 99 other/mixed) (descriptor 4.2.6).",
      procedure="At maturity, classify pod angle/attitude as erect, horizontal or pendent; record other/mixed under 99.",
      sampling="mature pods (count per study)", assumptions=["Pod sample size not prescribed — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 erect; 2 horizontal; 3 pendent; 99 other (mixed, specify).", "allowed_values": [1, 2, 3, 99]},
      domains=["morphology"], locator="Key descriptors for faba bean, descriptor 4.2.6, printed p.2. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, stage="maturity", anatomy="pod",
      co="`CO_365:0000296` PdAngle_E_Cat (trait CO_365:0000074 Pod angle; nominal) — candidate; confirm maturity stage in CO method"),
 dict(slug="seeds-per-pod-2010", label="Seeds per pod (faba bean, key descriptors)",
      trait_def="Mean number of seeds per dry pod.",
      method_def="Count seeds in five dry pods and average (descriptor 4.3.2).",
      procedure="Count seeds in five dry pods and report the mean.",
      sampling="5 dry pods", assumptions=["Pod selection beyond 'dry pods' not prescribed — declare per study."],
      scale_type="continuous", unit="seeds per pod", domain={"description": "Mean seeds per dry pod (minimum 0).", "minimum": 0},
      domains=["yield-components"], locator="Key descriptors for faba bean, descriptor 4.3.2, printed p.2. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, anatomy="pod/seed",
      co="no candidate found in local CO_365 index by name/entity search (2026-12-14)"),
 dict(slug="seed-testa-ground-colour-2010", label="Ground colour of testa (faba bean, key descriptors)",
      trait_def="Ground colour of the testa (seed coat), observed immediately after harvest (within one month).",
      method_def="Classify testa ground colour into source states 1-10 (plus 99 other/mixed) within one month after harvest (descriptor 4.3.4).",
      procedure="Within one month after harvest, classify testa ground colour (black, dark brown, light brown, light green, dark green, red, violet, yellow, white, grey; other/mixed = 99).",
      sampling="seeds within one month after harvest (count per study)", assumptions=["Post-harvest timing condition is source-prescribed — record harvest date/seed age."],
      scale_type="nominal", domain={"description": "Source states: 1 black; 2 dark brown; 3 light brown; 4 light green; 5 dark green; 6 red; 7 violet; 8 yellow; 9 white; 10 grey; 99 other (mixed, specify).", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 99]},
      domains=["seed", "quality"], locator="Key descriptors for faba bean, descriptor 4.3.4, printed p.3. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, stage="within one month after harvest", anatomy="seed",
      co="`CO_365:0000302` STCol_E_Cat (trait CO_365:0000077 Seed testa ground colour; nominal) — candidate; confirm CO state list and seed-age condition"),
 dict(slug="seed-shape-2010", label="Seed shape (faba bean, key descriptors)",
      trait_def="Seed shape: flattened, angular or round.",
      method_def="Classify seed shape into source states 1-3 (plus 99 other/mixed) (descriptor 4.3.6).",
      procedure="Classify seed shape as flattened, angular or round; record other/mixed under 99.",
      sampling="mature seeds (count per study)", assumptions=["Seed sample size not prescribed — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 flattened; 2 angular; 3 round; 99 other (mixed, specify).", "allowed_values": [1, 2, 3, 99]},
      domains=["seed", "quality"], locator="Key descriptors for faba bean, descriptor 4.3.6, printed p.3. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, anatomy="seed",
      co="`CO_365:0000300` SSh_E_Cat (trait CO_365:0000076 Seed shape; nominal) — candidate; confirm CO states"),
 dict(slug="lodging-resistance-2010", label="Resistance to lodging (faba bean, key descriptors)",
      trait_def="Resistance to lodging scored low/medium/high (states 3, 5, 7 as labelled in source).",
      method_def="Score lodging resistance into source states 3 (low), 5 (medium), 7 (high) (descriptor 6.1.5).",
      procedure="Score resistance to lodging as low, medium or high resistance using source states 3, 5, 7.",
      sampling="whole stand (timing per study)", assumptions=["Observation timing/method not prescribed in key booklet — declare per study. Direction is RESISTANCE (7 = high resistance), opposite to incidence scoring — do not merge with incidence variables."],
      scale_type="ordinal", domain={"description": "Source states: 3 low (resistance); 5 medium; 7 high.", "allowed_values": [3, 5, 7]},
      domains=["harvestability", "morphology"], locator="Key descriptors for faba bean, descriptor 6.1.5, printed p.3. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, anatomy="whole plant",
      co="`CO_365:0000274` LodgRes_E_1to9 (trait CO_365:0000024 Lodging resistance) — candidate related; CO incidence variables CO_365:0000264/0000272 are the opposite direction and must not be merged"),
 dict(slug="pods-per-node-2010", label="Pods per node (faba bean, key descriptors)",
      trait_def="Mean number of pods on the second pod-bearing node.",
      method_def="Count pods on the second pod-bearing node of five plants and average (descriptor 6.2.3).",
      procedure="Count pods on the second pod-bearing node of five plants and report the mean.",
      sampling="second pod-bearing node of 5 plants", assumptions=["Node identification per source ('second pod-bearing node') — record counting rule per study."],
      scale_type="continuous", unit="pods per node", domain={"description": "Mean pods on second pod-bearing node (minimum 0).", "minimum": 0},
      domains=["yield-components"], locator="Key descriptors for faba bean, descriptor 6.2.3, printed p.3. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, anatomy="pod/node",
      co="no candidate found in local CO_365 index by name/entity search (2026-12-14)"),
 dict(slug="pod-shattering-2010", label="Pod shattering (faba bean, key descriptors)",
      trait_def="Pod shattering type: non-shattering (wrinkled-pod type) vs shattering.",
      method_def="Classify pod shattering into source states 0 (non-shattering, wrinkled-pod type) or 1 (shattering) (descriptor 6.2.5).",
      procedure="Classify pod shattering type as non-shattering (wrinkled-pod type, 0) or shattering (1).",
      sampling="mature pods/plants (count per study)", assumptions=["Observation timing not prescribed in key booklet — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 0 non-shattering (wrinkled-pod type); 1 shattering.", "allowed_values": [0, 1]},
      domains=["harvestability"], locator="Key descriptors for faba bean, descriptor 6.2.5, printed p.3. PDF sha256 bd7ee83783328fcc6b9d60ec310ab.", source=1, stage="maturity", anatomy="pod",
      co="`CO_365:0000130` PdShatt_E_0to1 (trait CO_365:0000011 Pod shattering; ordinal 0-1) — candidate; seed-shattering CO_365:0000132 is a different organ/process"),
],
"bambara-groundnut": [
 dict(slug="terminal-leaflet-shape-2000", label="Terminal leaflet shape (bambara groundnut, descriptors 2000)",
      trait_def="Shape of the terminal leaflet recorded 10 weeks after planting.",
      method_def="Classify terminal leaflet shape at 10 weeks after planting (descriptor 7.1.2).",
      procedure="At 10 weeks after planting, classify terminal leaflet shape as round, oval, lanceolate or elliptic (record other under 99 in Notes).",
      sampling="terminal leaflets at 10 weeks after planting", assumptions=["Leaflet position beyond 'terminal' not prescribed — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 round; 2 oval; 3 lanceolate; 4 elliptic; 99 other (specify in Notes).", "allowed_values": [1, 2, 3, 4, 99]},
      domains=["morphology"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.1.2 (recorded 10 weeks after planting), printed p.26. PDF sha256 711190de7ae139de.", source=1, stage="10 weeks after planting", anatomy="leaflet",
      co="`CO_366:0000055` TLfltSh_E_1to5 (trait CO_366:0000052 Terminal leaflet shape; nominal) — candidate; CO includes a 5th state vs key 1-4+99 — compare"),
 dict(slug="terminal-leaflet-colour-2000", label="Colour of fully expanded terminal leaflet (bambara groundnut, 2000)",
      trait_def="Colour of the fully expanded terminal leaflet recorded 10 weeks after planting.",
      method_def="Classify fully expanded terminal leaflet colour at 10 weeks after planting (descriptor 7.1.3).",
      procedure="At 10 weeks after planting, classify fully expanded terminal leaflet colour as green, red or purple (other = 99 in Notes).",
      sampling="fully expanded terminal leaflets at 10 weeks", assumptions=["Leaf position per source ('fully expanded terminal leaflet') — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 green; 2 red; 3 purple; 99 other (specify in Notes).", "allowed_values": [1, 2, 3, 99]},
      domains=["morphology"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.1.3, printed p.26. PDF sha256 711190de7ae139de.", source=1, stage="10 weeks after planting", anatomy="leaflet",
      co="`CO_366:0000047` TLfltCol_E_1to4 (trait CO_366:0000044 Terminal leaflet colour; nominal) — candidate; verify 99 handling"),
 dict(slug="stem-hairiness-2000", label="Stem hairiness (bambara groundnut, descriptors 2000)",
      trait_def="Stem hairiness recorded after harvest: absent, sparse or dense.",
      method_def="Score stem hairiness after harvest (descriptor 7.1.4; states 0, 3, 7).",
      procedure="After harvest, score stem hairiness as absent (0), sparse (3) or dense (7).",
      sampling="stems after harvest", assumptions=["Density assessment basis per study (source gives states only)."],
      scale_type="ordinal", domain={"description": "Source states: 0 absent; 3 sparse; 7 dense.", "allowed_values": [0, 3, 7]},
      domains=["morphology"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.1.4 (recorded after harvest), printed p.26. PDF sha256 711190de7ae139de.", source=1, stage="after harvest", anatomy="stem",
      co="`CO_366:0000031` StmHair_E_0to9 (trait CO_366:0000028 Stem hairiness; ordinal density) — candidate related; CO 0-9 density grades vs key 0/3/7 states must be mapped by reviewer, not assumed"),
 dict(slug="days-to-first-flowering-2000", label="Days from sowing to first flowering (bambara groundnut, 2000)",
      trait_def="Number of days from sowing to first flowering.",
      method_def="Count days from sowing to first flowering (descriptor 7.2.1).",
      procedure="Count days from sowing until first flowering is observed.",
      sampling="plot plants (first-flowering event)", assumptions=["Observation frequency and first-flowering criterion detail must be declared per study (source gives descriptor heading only). Distinct event from 50% flowering (already packed)."],
      scale_type="integer", unit="days", domain={"description": "Days from sowing to first flowering (minimum 0).", "minimum": 0},
      domains=["phenology"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.2.1, printed p.27. PDF sha256 711190de7ae139de.", source=1, stage="first flowering", anatomy="flower",
      co="no days-to-first-flowering candidate asserted from CO_366 date/duration flowering-time variables (different events: first/50% dates) — verify in index before any claim"),
 dict(slug="pod-shape-2000", label="Pod shape (bambara groundnut, descriptors 2000)",
      trait_def="Shape of the one-seeded pod, recorded within two months after harvest.",
      method_def="Classify one-seeded pod shape into source states 1-4 (plus 99) within two months after harvest (descriptor 7.3.1).",
      procedure="Within two months after harvest, classify one-seeded pod shape (without point; ending in a point round on other side; ending in a point with nook on other side; ending in two points each side; other = 99).",
      sampling="one-seeded pods within two months after harvest", assumptions=["Post-harvest window is source-prescribed — record harvest date."],
      scale_type="nominal", domain={"description": "Source states: 1 without point; 2 ending in a point, round on the other side; 3 ending in a point, with nook on the other side; 4 ending in two points on each side; 99 other.", "allowed_values": [1, 2, 3, 4, 99]},
      domains=["morphology", "quality"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.3.1, printed p.27. PDF sha256 711190de7ae139de.", source=1, stage="within two months after harvest", anatomy="pod",
      co="`CO_366:0000059` PSh_E_1to5 (trait CO_366:0000056 Pod shape; nominal) — candidate; confirm one-seeded-pod basis and 99 handling"),
 dict(slug="pod-colour-2000", label="Pod colour (bambara groundnut, descriptors 2000)",
      trait_def="Pod colour recorded within two months after harvest.",
      method_def="Classify pod colour into source states 1-5 (plus 99) within two months after harvest (descriptor 7.3.2).",
      procedure="Within two months after harvest, classify pod colour as yellowish-brown, brown, reddish-brown, purple or black (other = 99).",
      sampling="pods within two months after harvest", assumptions=["Post-harvest window source-prescribed — record harvest date."],
      scale_type="nominal", domain={"description": "Source states: 1 yellowish-brown; 2 brown; 3 reddish-brown; 4 purple; 5 black; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 99]},
      domains=["quality"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.3.2, printed p.28. PDF sha256 711190de7ae139de.", source=1, stage="within two months after harvest", anatomy="pod",
      co="`CO_366:0000063` PCol_E_1to6 (trait CO_366:0000060 Pod colour; nominal) — candidate; compare state lists"),
 dict(slug="pod-texture-2000", label="Pod texture (bambara groundnut, descriptors 2000)",
      trait_def="Pod texture from smooth to much folded, recorded within two months after harvest.",
      method_def="Classify pod texture into source states 1-4 within two months after harvest (descriptor 7.3.3).",
      procedure="Within two months after harvest, classify pod texture as smooth, little grooved, much grooved, or much folded.",
      sampling="pods within two months after harvest", assumptions=["Post-harvest window source-prescribed."],
      scale_type="nominal", domain={"description": "Source states: 1 smooth; 2 little grooves; 3 much grooved; 4 much folded.", "allowed_values": [1, 2, 3, 4]},
      domains=["quality"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.3.3, printed p.28. PDF sha256 711190de7ae139de.", source=1, stage="within two months after harvest", anatomy="pod",
      co="`CO_366:0000051` Ptext_E_1to4 (trait CO_366:0000048 Pod texture; nominal) — candidate exact pending review"),
 dict(slug="seed-shape-2000", label="Seed shape (bambara groundnut, descriptors 2000)",
      trait_def="Shape of seeds from one-seeded pods, recorded within two months after harvest.",
      method_def="Classify seed shape (round/oval) on seeds of one-seeded pods within two months after harvest (descriptor 7.4.1).",
      procedure="Within two months after harvest, classify seed shape from one-seeded pods as round or oval (other = 99).",
      sampling="seeds of one-seeded pods within two months after harvest", assumptions=["Post-harvest window and one-seeded-pod basis are source-prescribed."],
      scale_type="nominal", domain={"description": "Source states: 1 round; 2 oval; 99 other.", "allowed_values": [1, 2, 99]},
      domains=["seed", "quality"], locator="Descriptors for bambara groundnut (2000), characterization descriptor 7.4.1, printed p.28. PDF sha256 711190de7ae139de.", source=1, stage="within two months after harvest", anatomy="seed",
      co="`CO_366:0000043` SdSh_E_1to3 (trait CO_366:0000040 Seed shape; nominal) — candidate; CO 3-state vs key round/oval+99 — compare"),
 dict(slug="seed-testa-pure-colour-2000", label="Seed testa pure colour, no eye pattern (bambara groundnut, 2000)",
      trait_def="Testa colour for seeds with pure colour and no eye pattern around the hilum (descriptor subgroup 7.4.2.1), recorded within two months after harvest.",
      method_def="Classify pure testa colour (no eye pattern) into source states 1-8 (plus 99) within two months (descriptor 7.4.2.1; Munsell codes given in source).",
      procedure="Within two months after harvest, for seeds with pure testa colour and no eye pattern, classify colour as cream, grey, light red, dark red, light brownish red, dark brown, dark purple or black (other = 99).",
      sampling="seeds within two months after harvest, pure-colour/no-eye subgroup", assumptions=["Eye-pattern (7.4.2.2) and mixed-colour (7.4.2.3) subgroups are separate descriptors — recorded as deferred candidates, not merged into this variable.", "Munsell colour codes are listed in the source per state; record chart/code used per study if applied."],
      scale_type="nominal", domain={"description": "Source states (7.4.2.1): 1 cream; 2 grey; 3 light red; 4 dark red; 5 light brownish red; 6 dark brown; 7 dark purple; 8 black; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 99]},
      domains=["seed", "quality"], locator="Descriptors for bambara groundnut (2000), characterization descriptors 7.4.2/7.4.2.1, printed pp.28-29. PDF sha256 711190de7ae139de.", source=1, stage="within two months after harvest", anatomy="seed",
      co="`CO_366:0000308` SdCol_E_1to9 (trait CO_366:0000305 Seed colour; nominal) — candidate related only; CO single colour variable cannot represent the three source subgroups (pure / pure+eye / mixed) without a reviewed mapping"),
 dict(slug="plant-spread-2000", label="Plant spread (bambara groundnut, descriptors 2000)",
      trait_def="Plant spread in cm: widest length between two opposite points, average of five plants at 10 weeks after planting.",
      method_def="Measure widest spread between two opposite points at 10 weeks after planting on five plants and average (descriptor 8.1.7).",
      procedure="At 10 weeks after planting, measure the widest length between two opposite points per plant (cm) on five plants and average.",
      sampling="5 plants at 10 weeks after planting", assumptions=["Instrument not named in source — declare measuring device per study."],
      scale_type="continuous", unit="cm", domain={"description": "Plant spread in cm (minimum 0).", "minimum": 0},
      domains=["morphology"], locator="Descriptors for bambara groundnut (2000), evaluation descriptor 8.1.7 (10 weeks after planting, average of five plants), printed p.32. PDF sha256 711190de7ae139de.", source=1, stage="10 weeks after planting", anatomy="whole plant",
      co="`CO_366:0000160` PlntSpread_M_cm (trait CO_366:0000158 Plant spread; cm numerical) — candidate exact pending review"),
 dict(slug="nodulation-capacity-2000", label="Nodulation capacity (bambara groundnut, descriptors 2000)",
      trait_def="Nodulation capacity scored none/few/abundant at 10 weeks after planting, average of five healthy plants.",
      method_def="Assess nodulation capacity at 10 weeks after planting on five healthy plants (descriptor 8.1.9; states 0, 3, 7).",
      procedure="At 10 weeks after planting, assess nodulation capacity on five healthy plants as none (0), few nodules (3) or abundant nodules (7); record the basis (per-plant score vs plant average) per study.",
      sampling="5 healthy plants at 10 weeks after planting", assumptions=["Source wording 'average capacity' with categorical states — record whether score is per-plant modal or averaged class. Root excavation method per study."],
      scale_type="ordinal", domain={"description": "Source states: 0 none; 3 few nodules; 7 abundant nodules.", "allowed_values": [0, 3, 7]},
      domains=["roots", "nutrient"], locator="Descriptors for bambara groundnut (2000), evaluation descriptor 8.1.9 (10 weeks after planting, five healthy plants), printed p.32. PDF sha256 711190de7ae139de.", source=1, stage="10 weeks after planting", anatomy="roots (nodules)",
      co="`CO_366:0000035` NoduCap_E_0to9 (trait CO_366:0000032 Nodulation capacity; ordinal) — candidate related; CO 0-9 grades vs key 0/3/7 states need reviewer grade mapping"),
 dict(slug="pods-per-plant-2000", label="Pods per plant (bambara groundnut, descriptors 2000)",
      trait_def="Average number of pods per plant (average of 10 plants).",
      method_def="Count pods per plant on 10 plants and average (descriptor 8.2.5).",
      procedure="Count pods per plant on 10 plants and report the average.",
      sampling="10 plants", assumptions=["Harvest-stage timing for pod counts must be declared per study (descriptor gives plant count only)."],
      scale_type="continuous", unit="pods per plant", domain={"description": "Mean pods per plant (minimum 0).", "minimum": 0},
      domains=["yield-components"], locator="Descriptors for bambara groundnut (2000), evaluation descriptor 8.2.5 (average number of 10 plants), printed p.33. PDF sha256 711190de7ae139de.", source=1, anatomy="pod",
      co="no candidate found in local CO_366 index by name/entity search (2026-12-14)"),
],
"common-bean": [
 dict(slug="use-category-2009", label="Use category (common bean, key descriptors 2009)",
      trait_def="Use category of the accession: dry beans, snap beans, green shelled beans, or popping beans.",
      method_def="Classify accession use category into source states 1-4 (descriptor 4.1.X).",
      procedure="Classify the accession's use category as dry beans (1), snap beans (2), green shelled beans (3) or popping beans (4).",
      sampling="accession-level classification", assumptions=["Use category is an accession attribute in the source list; record basis (breeding/use intent) per study."],
      scale_type="nominal", domain={"description": "Source states: 1 dry beans; 2 snap beans; 3 green shelled beans; 4 popping beans.", "allowed_values": [1, 2, 3, 4]},
      domains=["quality"], locator="Key descriptors for bean genetic resources (2009), descriptor 4.1.X, printed p.1. PDF sha256 b0c9461ad52558bd.", source=1, anatomy="seed/pod (accession use)",
      co="no candidate found in local CO_335 workbook or snapshot-master-e489b43 index by name/entity search (2026-12-14)"),
 dict(slug="flower-standard-colour-2009", label="Colour of flower standard (common bean, key descriptors 2009)",
      trait_def="Colour of the flower standard (banner) in freshly opened flowers.",
      method_def="Classify standard (banner) colour in freshly opened flowers into source states 1-9 (plus 99) (descriptor 4.2.4).",
      procedure="In freshly opened flowers, classify standard (banner) colour (white, green, lilac, white with lilac edge, white with red stripes, dark lilac with purple outer edge, dark lilac with purplish spots, carmine red, purple; other = 99).",
      sampling="freshly opened flowers (count per study)", assumptions=["Source warns flower colours change rapidly after opening — observe freshly opened flowers only, record timing."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 green; 3 lilac; 4 white with lilac edge; 5 white with red stripes; 6 dark lilac with purple outer edge; 7 dark lilac with purplish spots; 8 carmine red; 9 purple; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9, 99]},
      domains=["morphology"], locator="Key descriptors for bean (2009), descriptor 4.2.4, printed p.2. PDF sha256 b0c9461ad52558bd.", source=1, stage="freshly opened flowers", anatomy="flower (standard)",
      co="`CO_335:0000554` SC (trait CO_335:0000999 Flower standard color; CIAT scale) and generic CO_335:0000024 — candidates; confirm CIAT state list vs key 1-9+99"),
 dict(slug="flower-wings-colour-2009", label="Colour of flower wings (common bean, key descriptors 2009)",
      trait_def="Colour of the flower wings in freshly opened flowers.",
      method_def="Classify wing colour in freshly opened flowers into source states 1-8 (plus 99) (descriptor 4.2.5).",
      procedure="In freshly opened flowers, classify wing colour (white, green, lilac, white with carmine stripes, strongly veined red to dark lilac, plain red to dark lilac, lilac with dark lilac veins, purple; other = 99).",
      sampling="freshly opened flowers (count per study)", assumptions=["Observe freshly opened flowers only (source colour-change warning applies)."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 green; 3 lilac; 4 white with carmine stripes; 5 strongly veined in red to dark lilac; 6 plain red to dark lilac; 7 lilac with dark lilac veins; 8 purple; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 99]},
      domains=["morphology"], locator="Key descriptors for bean (2009), descriptor 4.2.5, printed p.2. PDF sha256 b0c9461ad52558bd.", source=1, stage="freshly opened flowers", anatomy="flower (wings)",
      co="`CO_335:0000551` WC (trait CO_335:0001000 Flower wings color; CIAT scale) — candidate; confirm state alignment"),
 dict(slug="pod-colour-immature-2009", label="Pod colour, immature (common bean, key descriptors 2009)",
      trait_def="Colour of the fully expanded immature pod.",
      method_def="Classify fully expanded immature pod colour into source states 1-11 (plus 99) (descriptor 4.2.6).",
      procedure="On fully expanded immature pods, classify pod colour (dark purple, carmine red, purple/carmine/pale-red stripe on green, dark pink, normal green, shiny green, dull green to silver grey, golden/deep yellow, pale yellow to white; other = 99).",
      sampling="fully expanded immature pods (count per study)", assumptions=["Pod stage is source-prescribed (fully expanded immature) — record stage per study."],
      scale_type="nominal", domain={"description": "Source states: 1 dark purple; 2 carmine red; 3 purple stripe on green; 4 carmine stripe on green; 5 pale red stripe on green; 6 dark pink (rose); 7 normal green; 8 shiny green; 9 dull green to silver grey; 10 golden or deep yellow; 11 pale yellow to white; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 99]},
      domains=["morphology", "quality"], locator="Key descriptors for bean (2009), descriptor 4.2.6, printed p.2. PDF sha256 b0c9461ad52558bd.", source=1, stage="fully expanded immature pod", anatomy="pod",
      co="no candidate found in local CO_335 workbook/snapshot index by name/entity search (2026-12-14)"),
 dict(slug="seed-coat-pattern-2009", label="Seed coat pattern (common bean, key descriptors 2009)",
      trait_def="Pattern of the seed coat: absent, mottled, striped, speckled, spotted or blotched.",
      method_def="Classify seed coat pattern into source states 0-5 (plus 99) (descriptor 4.3.1).",
      procedure="Classify seed coat pattern as absent (0), mottled (1), striped (2), speckled (3), spotted (4) or blotched (5); other = 99.",
      sampling="mature seeds (count per study)", assumptions=["For mixed material, source instructs separating variants — record basis per study."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 mottled; 2 striped; 3 speckled; 4 spotted; 5 blotched; 99 other.", "allowed_values": [0, 1, 2, 3, 4, 5, 99]},
      domains=["seed", "quality"], locator="Key descriptors for bean (2009), descriptor 4.3.1, printed p.3. PDF sha256 b0c9461ad52558bd.", source=1, anatomy="seed",
      co="no candidate found in local CO_335 workbook/snapshot index by name/entity search (2026-12-14)"),
 dict(slug="seed-coat-colour-2009", label="Seed coat colour (common bean, key descriptors 2009)",
      trait_def="Main seed coat colour (secondary/tertiary colours recorded with the same codes where present).",
      method_def="Classify main seed coat colour into source states 1-8 (plus 99) (descriptor 4.3.2).",
      procedure="Classify the main seed coat colour; where seed has more than one colour, also record secondary and tertiary colours using the same codes.",
      sampling="mature seeds (count per study)", assumptions=["Multi-colour recording (primary/secondary/tertiary) is source-prescribed — a single-code reduction is a different variable."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 cream; 3 yellow; 4 brown; 5 pink; 6 red; 7 purple; 8 black; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 99]},
      domains=["seed", "quality"], locator="Key descriptors for bean (2009), descriptor 4.3.2, printed p.3. PDF sha256 b0c9461ad52558bd.", source=1, anatomy="seed",
      co="no candidate found in local CO_335 workbook/snapshot index by name/entity search (2026-12-14)"),
 dict(slug="seed-brilliance-2009", label="Brilliance of seed (common bean, key descriptors 2009)",
      trait_def="Seed brilliance: dull, medium or shiny (states 3, 5, 7).",
      method_def="Classify seed brilliance into source states 3 (dull), 5 (medium), 7 (shiny) (descriptor 4.3.4).",
      procedure="Classify seed brilliance as dull (3), medium (5) or shiny (7).",
      sampling="mature seeds (count per study)", assumptions=["Visual lustre assessment basis per study."],
      scale_type="ordinal", domain={"description": "Source states: 3 dull; 5 medium; 7 shiny.", "allowed_values": [3, 5, 7]},
      domains=["seed", "quality"], locator="Key descriptors for bean (2009), descriptor 4.3.4, printed p.3. PDF sha256 b0c9461ad52558bd.", source=1, anatomy="seed",
      co="`CO_335:0000058` SDBR (trait CO_335:0001014 Seed brilliance; CIAT scale) — candidate; confirm state alignment (dull/medium/shiny)"),
 dict(slug="seed-shape-2009", label="Seed shape (common bean, key descriptors 2009)",
      trait_def="Seed shape from seeds taken from the middle of the pod: round, oval, cuboid, kidney shaped or markedly truncate.",
      method_def="Classify seed shape (middle-of-pod seeds) into source states 1-5 (descriptor 4.3.5).",
      procedure="From seeds taken from the middle of the pod, classify shape as round, oval, cuboid, kidney shaped or markedly truncate.",
      sampling="seeds from middle of pod (count per study)", assumptions=["Middle-of-pod seed position is source-prescribed — record sampling position."],
      scale_type="nominal", domain={"description": "Source states: 1 round; 2 oval; 3 cuboid; 4 kidney shaped; 5 markedly truncate.", "allowed_values": [1, 2, 3, 4, 5]},
      domains=["seed", "quality"], locator="Key descriptors for bean (2009), descriptor 4.3.5, printed p.3. PDF sha256 b0c9461ad52558bd.", source=1, anatomy="seed",
      co="`CO_335:0000557` SS (trait CO_335:0001020 Seed shape; CIAT scale) — candidate; confirm middle-of-pod basis and states"),
],
}

DROPPED = {
 "cowpea": "Seed protein content % (key 6.3.7) — heading only, no method/scale in booklet: documented gap, not encoded. Drought (7.3) and CPMV (8.4.9) reactions listed without scales: gaps. DUS grouped pod length (char.13) and DUS 3-state growth habit (char.4) duplicate packed key-descriptor concepts at coarser grouping: not duplicated. Vegetable/fodder cowpea DUS sections excluded (pack scope is grain cowpea key descriptors generally; sesquipedalis separation already flagged unresolved in pack report).",
 "lentil": "Harvest index % (6.1.X) — heading only in key booklet, no formula/states: documented gap (contrast cassava HI resolved via companion manual in PACK-HARDEN-002; no lentil companion retrieved this wave). Pods per peduncle maximum (6.2.1) — deferred candidate (maximum-of-10 statistic; cap discipline, CO candidate CO_339:0000233 noted). Frost/drought/rust/blight/wilt reactions listed without scales: gaps.",
 "mungbean": "Leaf colour (char.9), flower petal colour (char.13), pod pubescence (char.15), seed shape (char.23) — encodable DUS candidates deferred by cap discipline (16-trait ceiling); CO_346:0000226 seed shape noted. SG/08/2007 edition may since be amended (pack report flag) — expansion uses the pack's pinned 2007 edition only.",
 "faba-bean": "100-seed weight (4.3.3) — definition text blank in key booklet (pack report already records this): not encoded, gap retained. Flowers per node (6.2.X) — heading only: gap. Abiotic/biotic reaction listings without scales: gaps.",
 "bambara-groundnut": "Seed colour/pattern subgroups 7.4.2.2 (pure+eye, 12 composite states) and 7.4.2.3 (mixed, 19 states) — deferred candidates (composite state sets need reviewer-verified encoding; pure-colour subgroup 7.4.2.1 encoded). Photoperiodic reaction type (7.1.5), banner length (7.2.3), pod length/width (8.2.1/8.2.2), yield g/m2 (8.2.8), quality %DW (8.3.x) — deferred by cap discipline. Abiotic/biotic susceptibility lists (ch.9-10, 1-9 scale with printed typo duplicating '7') — not encoded this wave; scale text as printed is internally inconsistent for grade 9 in ch.10 and needs primary-text re-inspection before any encoding.",
 "common-bean": "Phaseolin type (6.3.X) — letter types (e.g. T/C/S) assigned by gel typing per Toro et al. 2007 cited in source; key booklet does not enumerate the state set and method is specialised lab electrophoresis: deferred candidate, not encoded with invented states. Drought/bruchid/anthracnose/blight/BCMV reactions listed without scales: gaps.",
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
    seq = max(int(r["id"].split("-")[-1]) for r in existing)
    taxon = man.get("taxon_scientific_name")
    namespace = existing[0]["namespace"]
    concepts = CONCEPTS[pack]
    before_traits = sum(1 for r in existing if r["kind"] == "trait")
    before_domains = sorted({d for r in existing if r["kind"] == "trait" for d in (r["details"].get("trait_domains") or [])})
    new_files, added = [], []
    for c in concepts:
        src = srcs[c["source"] - 1]
        ids = {}
        files = {}
        for kind in ["trait", "method", "scale", "variable"]:
            seq += 1
            # record id prefix: source first segment with last digit 0->1 (c3400000 -> c3400001)
            seg = src["id"].split("-")[0]
            pfx = seg[:-1] + "1"
            ids[kind] = (seq, f"{pfx}-0000-4000-8000-{seq:012d}")
            files[kind] = base / "records" / f"{seq:02d}-{c['slug']}-{kind}.json"
            if files[kind].exists():
                raise SystemExit(f"refusing to overwrite {files[kind]}")
        def rec(kind, label, definition, details):
            s = {"schema_version": "0.1.0", "id": ids[kind][1], "version": 1, "kind": kind,
                 "namespace": namespace, "local_code": f"{c['slug']}-{kind}", "label": label,
                 "definition": definition, "status": "candidate", "origin": "bijmantra",
                 "evidence_class": "verified-primary", "source_ids": [src["id"]],
                 "provenance": {"created_by_type": "agent", "created_by": CREATED_BY, "accessed_date": DATE,
                                "evidence_locator": c["locator"],
                                "source_release": src.get("release", "")},
                 "scope": {"taxon": taxon, **({"stage": c["stage"]} if c.get("stage") else {}), **({"anatomy": c["anatomy"]} if c.get("anatomy") else {})},
                 "details": details}
            return s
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
                {"trait_ref": {"id": ids["trait"][1], "version": 1},
                 "method_ref": {"id": ids["method"][1], "version": 1},
                 "scale_ref": {"id": ids["scale"][1], "version": 1},
                 "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}),
        ]
        for kind, obj in zip(["trait", "method", "scale", "variable"], objs):
            dump(files[kind], obj)
            new_files.append(f"records/{files[kind].name}")
        added.append({"trait": c["slug"], "label": c["label"], "locator": c["locator"],
                      "source_id": src["id"], "co_candidate": c.get("co"), "domains": c["domains"]})
    append_manifest(base, man, new_files)
    # report update
    rep = load(base / "report.json")
    rep["records_candidate"] = len(man["record_files"])
    cov = list(rep.get("coverage_domains") or [])
    for c in concepts:
        for d in c["domains"]:
            if d not in cov:
                cov.append(d)
    rep["coverage_domains"] = cov
    rep["validation"]["notes"] = (rep["validation"].get("notes", "") + f" PACK-EXPAND-001 ({DATE}) added {len(concepts)} candidate traits from pack sources (v1 records unchanged); see reports/pack-expansion-001/.").strip()
    dump(base / "report.json", rep)
    # crosswalk appendix (additive)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", "## PACK-EXPAND-001 candidate additions (2026-12-14)", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    # expansion baseline register (merge per-crop)
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-001", "crops": {}}
    reg["crops"][pack] = {"before_traits": before_traits, "before_domains": before_domains,
                          "after_traits": before_traits + len(concepts),
                          "after_domains": sorted({*before_domains, *[d for c in concepts for d in c["domains"]]}),
                          "added": added, "dropped_or_deferred": DROPPED.get(pack, "")}
    dump(reg_p, reg)
    # crop report section (append)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    if not rep_p.is_file():
        rep_p.write_text("# PACK-EXPAND-001 crop expansion report\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review.\n", encoding="utf-8")
    sec = [f"\n## {pack} (+{len(concepts)} traits: {before_traits} → {before_traits + len(concepts)})", ""]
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
