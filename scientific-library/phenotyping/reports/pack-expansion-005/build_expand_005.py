#!/usr/bin/env python3
"""PACK-EXPAND-005 expansion generator (Forage & industrial wave).

Usage: python3 build_expand_005.py --crop brachiaria|sainfoin|castor|sunflower|sugar-beet|red-clover

Adds candidate trait->method->scale->variable sets to ONE existing pack,
continuing its ID sequence (sainfoin already carries two method-v2 records
at IDs 2/6 from earlier hardening — new IDs continue from max suffix 16).
Existing records are never modified. Manifest, record locks, pack report
(records_candidate + coverage_domains + appended validation note) and
ONTOLOGY-CROSSWALK.md (candidate appendix) are updated additively.

Concepts were extracted by direct inspection of each pack's already
SHA-verified primary source, re-fetched 2026-12-14 (PACK-HARDEN-002
SOURCE-FETCH-002.json; SHAs recomputed and MATCH):
  brachiaria 125985077f7cfb77ce6c661e673d34008d924d9c1230be17aa76dec596566f61 (CO_345 TD v1.0)
  sainfoin   bc054085b54c2225a76aa5c2c664cb73e0eb2436113f6a4e156271bad0f0114a (CO_369 TD v1.2)
  castor     a0f9d4eb27fb04cd3e7c6ec05524fe469db78e73114302a72df5e03982e96885 (CO_347 TD v1.0)
  sunflower  f6983cf2f2818e092d7f2951704fc01f04696cdb9a8b3c2a30ac371754f4571f (UPOV TG/81/7)
  sugar-beet ab4bbbd520972cac62c58b2a54ed5191a1946f5bfda5aa1efd3f77113efa6043 (CPVO-TP/Sugarbeet/1)
  red-clover 11ec8413530d39c1e664045e023b9cade8b0a23c91fefa6cb49b26459053aabb (UPOV TG/5/8)
TD packs (brachiaria/sainfoin/castor): the CO TD is the source itself, so
crosswalk entries cite the source variable rows (identity noted, following
the blueberry/woody-plant Wave-4 precedent). Duplicate-method TD variants
of packed or selected traits (e.g. NIR vs chemical, FW vs DW, per-plot vs
per-plant) are documented as deferred, never silently pooled.
No scales are invented; TD text inconsistencies found during inspection
(brachiaria PBm DW method text mentions fresh weight; castor seed-length
method text says 'width'; castor spineness category 4 printed with code 3)
are flagged in the affected records' assumptions.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-14"
CREATED_BY = "PACK-EXPAND-005 forage & industrial expansion (agent)"

BR_SHA = "125985077f7cfb77ce6c661e673d34008d924d9c1230be17aa76dec596566f61"
SA_SHA = "bc054085b54c2225a76aa5c2c664cb73e0eb2436113f6a4e156271bad0f0114a"
CA_SHA = "a0f9d4eb27fb04cd3e7c6ec05524fe469db78e73114302a72df5e03982e96885"
SU_SHA = "f6983cf2f2818e092d7f2951704fc01f04696cdb9a8b3c2a30ac371754f4571f"
SB_SHA = "ab4bbbd520972cac62c58b2a54ed5191a1946f5bfda5aa1efd3f77113efa6043"
RC_SHA = "11ec8413530d39c1e664045e023b9cade8b0a23c91fefa6cb49b26459053aabb"
BR_TAG = "CO_345 TD v1.0 (tag commit 175a6ec892f9029d691454ec7d1eaf2c2932fd85)"
CA_TAG = "CO_347 TD v1.0 (tag commit 4bd874c010922f3a47fae3d7b68377e0ab57e073)"
SA_TAG = "CO_369 TD v1.2 (tag commit 67c476d9157a639f5d04c8033643f0b8971963e6)"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha_bytes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def C(slug, label, trait_def, method_def, procedure, sampling, assumptions, scale_type, domain, domains, locator, stage=None, anatomy=None, unit=None, co=None):
    return dict(slug=slug, label=label, trait_def=trait_def, method_def=method_def, procedure=procedure,
                sampling=sampling, assumptions=assumptions, scale_type=scale_type, domain=domain,
                domains=domains, locator=locator, stage=stage, anatomy=anatomy, unit=unit, co=co)


def ORD(vals, desc):
    return {"description": desc, "allowed_values": vals}


def PCT(desc):
    return {"description": desc, "minimum": 0, "maximum": 100}


CONCEPTS = {
# ---------------- brachiaria (CO_345 TD v1.0 is the source) ----------------
"brachiaria": [
 C("adf-chemical-td", "Acid detergent fiber content, chemical (brachiaria, CO_345 TD v1.0)",
   "Acid detergent fiber (ADF) content of aboveground biomass in percent by chemical analysis (CO_345:0000156).",
   "Measure ADF content by standard chemical analysis for biomass quality fractions (CO_345:0000156, method CO_345:0000071).",
   "Follow standard chemical analysis for quality determination on biomass fractions and record ADF percent.",
   "aboveground biomass samples (assay basis per TD method context)",
   ["Chemical-analysis variant only — NIR spectroscopy variant CO_345:0000157 is a different variable/method (deferred); do not pool.", "Assay protocol detail beyond TD method text ('standard chemical analysis') must be declared per study.", "Source is CO_345 TD itself (identity noted in crosswalk)."],
   "continuous", PCT("Acid detergent fiber content in % by chemical analysis (TD scale limits 0-100)."), ["quality"],
   f"{BR_TAG}, variable CO_345:0000156 BmADF_M_pct (trait CO_345:0000001; method CO_345:0000071 Chemical Analysis; scale CO_345:0000119 %). File sha256 {BR_SHA}.", unit="%", anatomy="aboveground biomass",
   co="source variable itself: CO_345:0000156 BmADF_M_pct (identity noted)"),
 C("crude-protein-chemical-td", "Crude protein content, chemical (brachiaria, CO_345 TD v1.0)",
   "Crude protein content of aboveground biomass in percent by chemical analysis (CO_345:0000158).",
   "Measure crude protein by standard chemical analysis (CO_345:0000158, method CO_345:0000071).",
   "Follow standard chemical analysis for biomass quality fractions and record crude protein percent.",
   "aboveground biomass samples (assay basis per TD method context)",
   ["Chemical variant only — NIR variant CO_345:0000159 deferred; do not pool.", "Assay detail beyond TD text must be declared per study."],
   "continuous", PCT("Crude protein content in % by chemical analysis (TD scale limits 0-100)."), ["quality"],
   f"{BR_TAG}, variable CO_345:0000158 BmCP_M_pct (trait CO_345:0000016; method CO_345:0000071; scale %). File sha256 {BR_SHA}.", unit="%", anatomy="aboveground biomass",
   co="source variable itself: CO_345:0000158 BmCP_M_pct (identity noted)"),
 C("ndf-chemical-td", "Neutral detergent fiber content, chemical (brachiaria, CO_345 TD v1.0)",
   "Neutral detergent fiber (NDF) content of aboveground biomass in percent by chemical analysis (CO_345:0000164).",
   "Measure NDF by standard chemical analysis (CO_345:0000164, method CO_345:0000071).",
   "Follow standard chemical analysis for biomass quality fractions and record NDF percent.",
   "aboveground biomass samples (assay basis per TD method context)",
   ["Chemical variant only — NIR variant CO_345:0000165 deferred; do not pool."],
   "continuous", PCT("Neutral detergent fiber content in % by chemical analysis (TD scale limits 0-100)."), ["quality"],
   f"{BR_TAG}, variable CO_345:0000164 BmNDF_M_pct (trait CO_345:0000029; method CO_345:0000071; scale %). File sha256 {BR_SHA}.", unit="%", anatomy="aboveground biomass",
   co="source variable itself: CO_345:0000164 BmNDF_M_pct (identity noted)"),
 C("plant-biomass-dw-td", "Plant biomass dry weight (brachiaria, CO_345 TD v1.0)",
   "Aboveground plant biomass (leaves and stems) dry weight in g/plant (CO_345:0000204).",
   "Cut plants and record dry weight per plant (CO_345:0000204, method CO_345:0000086 PBm Dry weight).",
   "Cut plants, dry and weigh aboveground biomass (leaves+stems) per plant in g.",
   "individual plants (cutting/drying basis per TD context)",
   ["TD method description as printed says 'weigh to register fresh weight' for this DW variable — inconsistency flagged: this record encodes the DW variable (CO_345:0000204); record actual fresh/dry handling per study and do not pool FW/DW.", "Fresh-weight variant CO_345:0000205 and image-index variant CO_345:0000213 are different variables (deferred)."],
   "continuous", {"description": "Aboveground plant biomass dry weight in g/plant (minimum 0).", "minimum": 0}, ["yield-components", "biomass"],
   f"{BR_TAG}, variable CO_345:0000204 PBm_DW_gPlnt (trait CO_345:0000032 Plant biomass; method CO_345:0000086; scale g/plant). File sha256 {BR_SHA}.", unit="g/plant", anatomy="aboveground biomass (leaves and stems)",
   co="source variable itself: CO_345:0000204 PBm_DW_gPlnt (identity noted; TD method-text FW/DW inconsistency flagged in record)"),
 C("shoot-biomass-dw-td", "Shoot biomass dry weight (brachiaria, CO_345 TD v1.0)",
   "Dry weight of shoots in g/plant (CO_345:0000209).",
   "Record shoot dry weight (CO_345:0000209, method CO_345:0000110 Shoot biomass DW).",
   "Cut shoots, dry and record shoot dry weight per plant in g.",
   "shoots per plant (cutting/drying basis per TD context)",
   ["DW variant only — fresh-weight variant CO_345:0000210 deferred; do not pool. Distinct from whole-plant biomass DW (packed separately)."],
   "continuous", {"description": "Shoot biomass dry weight in g/plant (minimum 0).", "minimum": 0}, ["yield-components", "biomass"],
   f"{BR_TAG}, variable CO_345:0000209 ShootBm_DW_gPlnt (trait CO_345:0000056 Shoot biomass; method CO_345:0000110; scale g/plant). File sha256 {BR_SHA}.", unit="g/plant", anatomy="shoot biomass",
   co="source variable itself: CO_345:0000209 ShootBm_DW_gPlnt (identity noted)"),
 C("root-biomass-dw-td", "Root biomass dry weight (brachiaria, CO_345 TD v1.0)",
   "Dry weight of roots in g/plant (CO_345:0000206).",
   "Record root dry weight (CO_345:0000206, method CO_345:0000102 Root biomass DW).",
   "Recover roots, dry and record root dry weight per plant in g.",
   "roots per plant (recovery/washing basis per TD context)",
   ["Root recovery/washing losses are method-sensitive — declare extraction protocol per study.", "Roots domain (belowground) — distinct from aboveground biomass variables."],
   "continuous", {"description": "Root biomass dry weight in g/plant (minimum 0).", "minimum": 0}, ["roots", "biomass"],
   f"{BR_TAG}, variable CO_345:0000206 RBm_M_gPlnt (trait CO_345:0000049 Root biomass; method CO_345:0000102; scale g/plant). File sha256 {BR_SHA}.", unit="g/plant", anatomy="roots",
   co="source variable itself: CO_345:0000206 RBm_M_gPlnt (identity noted)"),
 C("green-leaf-area-td", "Green leaf area (brachiaria, CO_345 TD v1.0)",
   "Green leaf area in cm2/plant quantified with an area meter (Licor-3100 in TD method text) (CO_345:0000195).",
   "Quantify green leaf area using an area meter (TD names Licor-3100) (CO_345:0000195, method CO_345:0000068).",
   "Measure green leaf area per plant with an area meter and record cm2/plant.",
   "green leaves per plant (area-meter basis)", ["Instrument named in TD method text (Licor-3100 example) — paraphrased as area meter; record actual instrument per study."],
   "continuous", {"description": "Green leaf area in cm2/plant (minimum 0).", "minimum": 0}, ["morphology"],
   f"{BR_TAG}, variable CO_345:0000195 GLA_M_cm2Plnt (trait CO_345:0000021 Green leaf area; method CO_345:0000068 Area Meter; scale cm2/plant). File sha256 {BR_SHA}.", unit="cm2/plant", anatomy="green leaves",
   co="source variable itself: CO_345:0000195 GLA_M_cm2Plnt (identity noted)"),
 C("plant-groundcover-image-td", "Plant groundcover by drone image analysis (brachiaria, CO_345 TD v1.0)",
   "Projected plant groundcover from drone image analysis, non-destructive, in cm2/plant TD scale (CO_345:0000196).",
   "Determine plant ground cover non-destructively by analysis of drone-captured images (CO_345:0000196, method CO_345:0000088 PGC Image analysis).",
   "Capture drone images and derive projected groundcover per TD image-analysis method; record cm2/plant TD scale value with flight/imaging basis.",
   "plant canopy projected on ground (drone image basis)", ["TD scale unit is cm2/plant as printed for this image-derived projected-area variable — record imaging basis (altitude/date) per study; do not reinterpret as % cover.", "Image-analysis estimation — distinct from destructive leaf-area measurement (packed separately)."],
   "continuous", {"description": "Plant groundcover/projected area in cm2/plant by drone image analysis (minimum 0), TD scale as printed.", "minimum": 0}, ["morphology"],
   f"{BR_TAG}, variable CO_345:0000196 PGC_Img_cmPlnt (trait CO_345:0000035 Plant groundcover; method CO_345:0000088; scale cm2/plant). File sha256 {BR_SHA}.", unit="cm2/plant", anatomy="plant canopy (projected)",
   co="source variable itself: CO_345:0000196 PGC_Img_cmPlnt (identity noted)"),
 C("plant-diameter-td", "Plant diameter (brachiaria, CO_345 TD v1.0)",
   "Plant diameter in cm as the average of widest and narrowest crown points (CO_345:0000191).",
   "Measure plant diameter at widest and narrowest crown points and average (CO_345:0000191, method CO_345:0000093).",
   "Measure crown diameter at widest and narrowest points in cm and record the average.",
   "plant crowns (widest+narrowest average)", ["Two-point average rule is TD-prescribed — record points per study."],
   "continuous", {"description": "Plant diameter in cm (mean of widest and narrowest crown diameters; minimum 0).", "minimum": 0}, ["morphology"],
   f"{BR_TAG}, variable CO_345:0000191 PDia_M_cm (trait CO_345:0000034 Plant diameter; method CO_345:0000093; scale cm). File sha256 {BR_SHA}.", unit="cm", anatomy="plant crown",
   co="source variable itself: CO_345:0000191 PDia_M_cm (identity noted)"),
 C("root-length-td", "Root length (brachiaria, CO_345 TD v1.0)",
   "Root length in cm/plant by root scanning and WinRhizo image analysis (CO_345:0000194).",
   "Measure root length by root scanning/image analysis with WinRhizo software (CO_345:0000194, method CO_345:0000103).",
   "Scan recovered roots with image analysis (WinRhizo per TD method) and record total root length cm/plant.",
   "recovered roots per plant (scanning basis)", ["Instrument/software named in TD method (WinRhizo) — record actual system per study.", "Distinct from root biomass DW (packed separately) and root length density (deferred)."],
   "continuous", {"description": "Root length in cm/plant by scanning/image analysis (minimum 0).", "minimum": 0}, ["roots"],
   f"{BR_TAG}, variable CO_345:0000194 RL_M_cmPlnt (trait CO_345:0000050 Root length; method CO_345:0000103; scale cm/plant). File sha256 {BR_SHA}.", unit="cm/plant", anatomy="roots",
   co="source variable itself: CO_345:0000194 RL_M_cmPlnt (identity noted)"),
 C("seed-gross-yield-td", "Seed gross yield (brachiaria, CO_345 TD v1.0)",
   "Weight of total harvested seed in g/plant (gross yield) (CO_345:0000207).",
   "Record weight of harvested seed per plant (CO_345:0000207, method CO_345:0000107 Seed gross yield).",
   "Harvest and weigh total (gross) seed per plant in g.",
   "harvested seed per plant", ["Gross yield here — net yield variant CO_345:0000208 (cleaned/pure seed basis in TD naming) deferred; do not pool gross/net.", "Harvest unit (plant vs area scaling in TD trait text 'per unit area or plant') — this variable's scale is g/plant as printed; record basis per study."],
   "continuous", {"description": "Seed gross yield in g/plant (minimum 0).", "minimum": 0}, ["yield-components"],
   f"{BR_TAG}, variable CO_345:0000207 SdGY_M_gplant (trait CO_345:0000053 Seed gross yield; method CO_345:0000107; scale g/plant). File sha256 {BR_SHA}.", unit="g/plant", anatomy="seed yield",
   co="source variable itself: CO_345:0000207 SdGY_M_gplant (identity noted)"),
 C("chlorophyll-cci-td", "Chlorophyll content CCI (brachiaria, CO_345 TD v1.0)",
   "Leaf chlorophyll content (chlorophyll a+b in green tissue) by handheld chlorophyll meter in CCI units (CO_345:0000188).",
   "Measure chlorophyll content non-destructively with a handheld portable optical meter (TD example Minolta SPAD-502) (CO_345:0000188, method CO_345:0000078).",
   "Measure leaf/green-tissue chlorophyll with handheld meter (light transmittance) and record CCI value.",
   "green leaves/tissue (handheld meter basis)", ["CCI index units as TD scale (limits 0-99.9 in TD row) — encoded minimum 0 without asserting TD upper limit as biological bound; record instrument per study.", "Index measurement — not extracted chlorophyll concentration."],
   "continuous", {"description": "Chlorophyll content in CCI units by handheld meter (minimum 0).", "minimum": 0}, ["physiology"],
   f"{BR_TAG}, variable CO_345:0000188 LChl_M_CCI (trait CO_345:0000014 Chlorophyll content incl. a+b; method CO_345:0000078 Handheld Chlorophyll meter; scale CCI). File sha256 {BR_SHA}.", unit="CCI", anatomy="leaf (green tissue)",
   co="source variable itself: CO_345:0000188 LChl_M_CCI (identity noted)"),
],
# ---------------- sainfoin (CO_369 TD v1.2 is the source) ------------------
"sainfoin": [
 C("compound-leaf-length-td", "Compound leaf length (sainfoin, CO_369 TD v1.2)",
   "Total compound-leaf length in mm from petiole base to terminal leaflet tip on a laid-out mature fully-expanded leaf (CO_369:0000002).",
   "Measure compound-leaf length with ruler/tape from petiole base to distal terminal leaflet on a mature fully-expanded leaf (CO_369:0000002).",
   "Lay out a mature fully-expanded compound leaf flat and measure from proximal petiole end to distal terminal-leaflet end in mm.",
   "mature fully-expanded compound leaves (selection per TD protocol)", ["Leaf-selection/averaging beyond TD protocol steps must be declared per study.", "Distinct from packed leaflet length (single leaflets) — whole compound leaf vs leaflet."],
   "continuous", {"description": "Compound leaf length in mm (minimum 0), base of petiole to terminal tip.", "minimum": 0}, ["morphology"],
   f"{SA_TAG}, variable CO_369:0000002 CLL_CLLmsr_mm (trait CO_369:0001002; method CO_369:0002003; scale mm). File sha256 {SA_SHA}.", unit="mm", anatomy="compound leaf",
   co="source variable itself: CO_369:0000002 CLL_CLLmsr_mm (identity noted; v1 pack crosswalk 'none-found' reflected the empty supplied workbook — see PACK-HARDEN-002 correction)"),
 C("compound-leaf-area-td", "Compound leaf area (sainfoin, CO_369 TD v1.2)",
   "Total projected area of a single compound leaf (or mean of sampled leaves) in mm2 by image contour analysis (CO_369:0000106).",
   "Calculate projected leaf area from seed/leaf image contours (CO_369:0000106, method CO_369:0002042 Object projected area measurement).",
   "Image a compound leaf, segment object contour and export projected area in mm2 per TD image protocol.",
   "single compound leaves / sampled leaves mean (image basis)", ["Image-analysis protocol (contour area) is TD-prescribed — record imaging system per study; ruler-based area estimates would be a different method.", "Projected area — not SLA (packed v1? SLA is woody trait; sainfoin compound leaf SLA CO_369:0000109 deferred)."],
   "continuous", {"description": "Compound leaf projected area in mm2 (minimum 0), image contour basis.", "minimum": 0}, ["morphology"],
   f"{SA_TAG}, variable CO_369:0000106 CLA_PAmsr_mm2 (trait CO_369:0001086; method CO_369:0002042; scale mm2). File sha256 {SA_SHA}.", unit="mm2", anatomy="compound leaf",
   co="source variable itself: CO_369:0000106 CLA_PAmsr_mm2 (identity noted)"),
 C("leaflet-width-td", "Leaflet width, ruler (sainfoin, CO_369 TD v1.2)",
   "Average leaflet width in mm at widest point, ruler-measured on 5 leaflets of a compound leaf (CO_369:0000027).",
   "Measure average leaflet width with ruler/tape on 5 leaflets per compound leaf (2 each side + terminal) at widest point (CO_369:0000027).",
   "Select compound leaf per protocol; measure width (orthogonal to main axis, widest point) of 5 leaflets with ruler and average in mm.",
   "5 leaflets per compound leaf (2+2+terminal), ruler", ["Ruler-measured variant only — image-prediction variant CO_369:0000028 deferred; do not pool.", "Matches packed leaflet-length sampling structure (same 5-leaflet rule in TD) — record compound-leaf selection per study."],
   "continuous", {"description": "Average leaflet width in mm at widest point (minimum 0), ruler basis.", "minimum": 0}, ["morphology"],
   f"{SA_TAG}, variable CO_369:0000027 LfW_LfWmsr_mm (trait CO_369:0001025; method CO_369:0002025; scale mm). File sha256 {SA_SHA}.", unit="mm", anatomy="leaflet",
   co="source variable itself: CO_369:0000027 LfW_LfWmsr_mm (identity noted)"),
 C("leaflet-number-td", "Leaflet number per compound leaf (sainfoin, CO_369 TD v1.2)",
   "Total leaflets counted normalised per compound leaf (n/CL) (CO_369:0000101).",
   "Count total leaflets and normalise by number of compound leaves sampled (CO_369:0000101, method CO_369:0002086, formula Leaflet(n)/compound leaf(n)).",
   "Sample compound leaves, count total leaflets, divide by compound-leaf count and record leaflets per compound leaf.",
   "sampled compound leaves (counting basis per TD protocol)", ["Computation formula is TD-prescribed — record numerator/denominator counts per study.", "Per-compound-leaf mean here — single-leaf raw counts would be a different variable."],
   "continuous", {"description": "Leaflets per compound leaf (total leaflets / compound leaves sampled; minimum 0).", "minimum": 0}, ["morphology"],
   f"{SA_TAG}, variable CO_369:0000101 LfN_LfCLcmp_n/CL (trait CO_369:0001084; method CO_369:0002086 + Formula; scale n/CL). File sha256 {SA_SHA}.", unit="leaflets per compound leaf", anatomy="compound leaf (leaflets)",
   co="source variable itself: CO_369:0000101 LfN_LfCLcmp_n/CL (identity noted)"),
 C("inflorescence-number-td", "Inflorescence number (sainfoin, CO_369 TD v1.2)",
   "Total number of inflorescences observed or sampled, as integer count (CO_369:0000020).",
   "Collect inflorescences per sampling protocol and count total as integer (CO_369:0000020, method CO_369:0002018).",
   "Collect/sample inflorescences per protocol and record total count (integer).",
   "inflorescences (count basis per TD protocol)", ["Denominator (per plant/plot/area) must be declared per study — TD variable is a total count; do not silently convert to density.", "Growth stage F2 in TD row — record stage per study."],
   "integer", {"description": "Inflorescence count as integer (minimum 0); denominator per study.", "minimum": 0}, ["reproductive", "yield-components"],
   f"{SA_TAG}, variable CO_369:0000020 InfN_InfNcnt_n (trait CO_369:0001019; method CO_369:0002018; scale n). File sha256 {SA_SHA}.", unit="inflorescences (count)", anatomy="inflorescence",
   co="source variable itself: CO_369:0000020 InfN_InfNcnt_n (identity noted)"),
 C("raceme-length-td", "Raceme length (sainfoin, CO_369 TD v1.2)",
   "Raceme length in cm from proximal flower/flower-scar to distal end when laid out (CO_369:0000061).",
   "Measure raceme length end-to-end (proximal flower/scar to distal end) in cm (CO_369:0000061, method CO_369:0002053).",
   "Lay out raceme, start at most proximal flower or scar, measure to distal end in cm.",
   "single racemes (mean of several per TD trait text where applicable)", ["Endpoints are TD-prescribed — record per study.", "Distinct from inflorescence number (packed separately)."],
   "continuous", {"description": "Raceme length in cm, proximal flower/scar to distal end (minimum 0).", "minimum": 0}, ["morphology", "reproductive"],
   f"{SA_TAG}, variable CO_369:0000061 RaL_RaLmsr_cm (trait CO_369:0001054; method CO_369:0002053; scale cm). File sha256 {SA_SHA}.", unit="cm", anatomy="raceme",
   co="source variable itself: CO_369:0000061 RaL_RaLmsr_cm (identity noted)"),
 C("forage-crude-protein-td", "Forage crude protein content (sainfoin, CO_369 TD v1.2)",
   "Total crude protein content of forage in g/kg by macro-Kjeldahl determination (CO_369:0000010; TD spelling 'macro-khedjal').",
   "Determine crude protein by macro-Kjeldahl method (CO_369:0000010, method CO_369:0002004).",
   "Determine forage crude protein (g/kg) by the TD macro-Kjeldahl protocol (external protocol document referenced in TD).",
   "forage samples (assay basis per TD protocol)", ["Unit is g/kg as TD scale — do not convert to % without labelling conversion.", " external protocol URL in TD row is part of TD method reference — record protocol version per study."],
   "continuous", {"description": "Forage crude protein in g/kg by macro-Kjeldahl (minimum 0).", "minimum": 0}, ["quality"],
   f"{SA_TAG}, variable CO_369:0000010 FoCPC_CPCmsr_g/kg (trait CO_369:0001009; method CO_369:0002004; scale g/kg). File sha256 {SA_SHA}.", unit="g/kg", anatomy="forage",
   co="source variable itself: CO_369:0000010 FoCPC_CPCmsr_g/kg (identity noted)"),
 C("forage-adf-td", "Forage ADF content (sainfoin, CO_369 TD v1.2)",
   "Acid detergent fiber content of forage in g/kg by acid-detergent solution method (CO_369:0000007).",
   "Measure ADF with acid detergent solution per TD protocol/formula (CO_369:0000007, method CO_369:0002001).",
   "Determine ADF (g/kg) by acid detergent fiber method per TD protocol; record crucible/sample masses per TD formula where used.",
   "forage samples (assay basis per TD protocol)", ["Unit g/kg as TD scale — do not pool with % ADF variables without conversion labelling.", "TD formula in row (crucible masses/sample) — record calculation basis per study."],
   "continuous", {"description": "Forage ADF content in g/kg by acid detergent method (minimum 0).", "minimum": 0}, ["quality"],
   f"{SA_TAG}, variable CO_369:0000007 FoADFC_ADFmsr_g/kg (trait CO_369:0001006; method CO_369:0002001 + Formula; scale g/kg). File sha256 {SA_SHA}.", unit="g/kg", anatomy="forage",
   co="source variable itself: CO_369:0000007 FoADFC_ADFmsr_g/kg (identity noted)"),
 C("forage-dry-mass-td", "Forage dry mass (sainfoin, CO_369 TD v1.2)",
   "Total dry mass of harvested forage after drying to constant weight in kg (CO_369:0000011).",
   "Harvest forage (hand or harvester) and record dry mass after drying to constant weight (CO_369:0000011, method CO_369:0002014).",
   "Harvest forage material, dry to constant weight and weigh in kg.",
   "harvested forage material (harvest/drying basis per TD protocol)", ["Dry mass total here — distinct from packed forage dry-matter PERCENT computation (ratio variable) and from subsample masses (TD dependent variables); retain fresh/dry masses (pack unresolved).", "Area/plot denominator per study must be declared (TD scale is kg as printed)."],
   "continuous", {"description": "Forage dry mass in kg after drying to constant weight (minimum 0).", "minimum": 0}, ["yield-components"],
   f"{SA_TAG}, variable CO_369:0000011 FoDM_FoMmsr_kg (trait CO_369:0001010; method CO_369:0002014; scale kg). File sha256 {SA_SHA}.", unit="kg", anatomy="forage (dry mass)",
   co="source variable itself: CO_369:0000011 FoDM_FoMmsr_kg (identity noted)"),
 C("stem-number-per-plant-td", "Stem number per plant (sainfoin, CO_369 TD v1.2)",
   "Number of stems per plant computed from total stems over sampled plants (CO_369:0000097).",
   "Separate and count stems per plant, total over sampled plants, express per plant (CO_369:0000097, method CO_369:0002081).",
   "For each sampled plant separate and count stems one by one; record stems per plant.",
   "individual plants (stems counted per plant)", ["Per-plant computed variant here — generic count variant CO_369:0000098 deferred; do not pool denominators.", "Plant sampling basis per TD protocol must be declared."],
   "continuous", {"description": "Stems per plant (total stems / plants sampled; minimum 0).", "minimum": 0}, ["morphology"],
   f"{SA_TAG}, variable CO_369:0000097 StN_StNPlcmp_n/Pl (trait CO_369:0001082; method CO_369:0002081; scale n/Pl). File sha256 {SA_SHA}.", unit="stems per plant", anatomy="stem",
   co="source variable itself: CO_369:0000097 StN_StNPlcmp_n/Pl (identity noted)"),
 C("seed-1000k-weight-td", "Seed 1000-seed weight, measured (sainfoin, CO_369 TD v1.2)",
   "Mass in g of 1000 seeds at 15% moisture content, measured directly (CO_369:0000065).",
   "Clean seed sample and record total mass of 1000 seeds (CO_369:0000065, method CO_369:0002062 Seed mass measurement).",
   "Sample 1000 cleaned fruits/seeds per TD protocol (cleaner/dehuller, digital scale), weigh in g; record moisture basis (TD trait at 15%).",
   "1000-seed sample (cleaned)", ["Measured-mass variant only — computed-from-ratio variant CO_369:0000138 and moisture variants deferred; record moisture content used (TD trait definition 15%).", "Seed vs fruit terminology follows TD row (1000 fruit sampled, cleaned) — record cleaning basis per study."],
   "continuous", {"description": "Measured 1000-seed weight in g at TD 15% moisture basis (minimum 0).", "minimum": 0}, ["quality", "seed"],
   f"{SA_TAG}, variable CO_369:0000065 Sd1KK_SdMmsr_g (trait CO_369:0001056 Seed 1000K weight; method CO_369:0002062; scale g). File sha256 {SA_SHA}.", unit="g", anatomy="seed",
   co="source variable itself: CO_369:0000065 Sd1KK_SdMmsr_g (identity noted)"),
 C("leaflet-spad-td", "Leaflet SPAD index (sainfoin, CO_369 TD v1.2)",
   "Average SPAD reading of leaflets on a compound leaf (5 leaflets, SPAD meter) as index (CO_369:0000025).",
   "Take SPAD readings on 5 leaflets of a compound leaf with SPAD meter and average (CO_369:0000025, method CO_369:0002024).",
   "Select compound leaf per protocol, take SPAD readings on 5 leaflets with SPAD meter, record average index.",
   "5 leaflets per compound leaf (SPAD meter)", ["Index units (TD scale 'index') — not extracted chlorophyll concentration; record meter per study.", "5-leaflet sampling follows TD protocol text."],
   "continuous", {"description": "Average leaflet SPAD index over 5 leaflets (minimum 0), SPAD-meter basis.", "minimum": 0}, ["physiology"],
   f"{SA_TAG}, variable CO_369:0000025 LfSPAD_CLSPADmsr_idx (trait CO_369:0001023 Leaflet SPAD; method CO_369:0002024; scale index). File sha256 {SA_SHA}.", unit="SPAD index", anatomy="leaflet",
   co="source variable itself: CO_369:0000025 LfSPAD_CLSPADmsr_idx (identity noted)"),
],
# ---------------- castor (CO_347 TD v1.0 is the source) --------------------
"castor": [
 C("capsule-yield-td", "Capsule yield (castor, CO_347 TD v1.0)",
   "Harvested capsule weight in g/plant (CO_347:0000039).",
   "Record harvested capsule weight per sampling unit (plant basis for this variable's g/plant scale) (CO_347:0000039).",
   "Harvest capsules and weigh per plant in g.",
   "plants (harvested capsules per plant)", ["TD method text allows plot/plant/branch/raceme units generically — this record is the g/plant variable only; record unit per study and do not pool units.", "Distinct from seed yield (packed separately, fresh-weight basis per TD)."],
   "continuous", {"description": "Capsule yield in g/plant (minimum 0).", "minimum": 0}, ["yield-components"],
   f"{CA_TAG}, variable CO_347:0000039 CY_M_gplnt (trait CO_347:0000037 Capsule yield; method CO_347:0000038; scale g/plant). File sha256 {CA_SHA}.", unit="g/plant", anatomy="capsules (yield)",
   co="source variable itself: CO_347:0000039 CY_M_gplnt (identity noted)"),
 C("primary-raceme-capsule-number-td", "Primary raceme capsule number (castor, CO_347 TD v1.0)",
   "Number of capsules on primary raceme (count) (CO_347:0000043).",
   "Count capsules in sampling unit (primary raceme for this variable) (CO_347:0000043, method CO_347:0000041).",
   "Count capsules on the primary raceme.",
   "primary racemes (count basis per TD)", ["TD generic counting text (plot/plant/branch/raceme) narrowed by this variable's primary-raceme trait — record raceme identity per study."],
   "integer", {"description": "Capsule count on primary raceme (minimum 0).", "minimum": 0}, ["yield-components"],
   f"{CA_TAG}, variable CO_347:0000043 PRCN_Ct_capsule (trait CO_347:0000040; method CO_347:0000041; scale capsule). File sha256 {CA_SHA}.", unit="capsules per primary raceme", anatomy="primary raceme (capsules)",
   co="source variable itself: CO_347:0000043 PRCN_Ct_capsule (identity noted)"),
 C("productive-raceme-number-td", "Productive raceme number (castor, CO_347 TD v1.0)",
   "Number of productive racemes per plant (CO_347:0000062).",
   "Count productive racemes per plant (CO_347:0000062, method CO_347:0000061).",
   "Count productive racemes and record racemes/plant.",
   "individual plants (raceme count)", ["Productive-raceme definition follows TD trait — record criteria per study; distinct from total raceme number (CO_347:0000066, deferred) and secondary/tertiary counts."],
   "integer", {"description": "Productive racemes per plant (minimum 0).", "minimum": 0}, ["yield-components"],
   f"{CA_TAG}, variable CO_347:0000062 PRN_Ct_racplnt (trait CO_347:0000060; method CO_347:0000061; scale racemes/plant). File sha256 {CA_SHA}.", unit="racemes per plant", anatomy="racemes",
   co="source variable itself: CO_347:0000062 PRN_Ct_racplnt (identity noted)"),
 C("thousand-seed-dry-weight-td", "Thousand seed dry weight (castor, CO_347 TD v1.0)",
   "Dry weight of 1000 seeds in g (CO_347:0000074).",
   "Count and weigh 1000 seeds (dry basis per trait) (CO_347:0000074, method CO_347:0000005 Seed DW).",
   "Count 1000 seeds and record dry weight in g.",
   "1000-seed sample (dry weight basis)", ["Dry-weight basis per trait name — record drying/moisture handling per study; distinct from packed fresh-basis hundred-seed weight scale limits in v1 (do not pool).", "TD method text generically allows 100/200/1000 counts — this record is the 1000-seed variable only."],
   "continuous", {"description": "Thousand-seed dry weight in g (minimum 0).", "minimum": 0}, ["quality", "seed"],
   f"{CA_TAG}, variable CO_347:0000074 TSdDW_M_g (trait CO_347:0000073 Thousand seed dry weight; method CO_347:0000005; scale g). File sha256 {CA_SHA}.", unit="g", anatomy="seed",
   co="source variable itself: CO_347:0000074 TSdDW_M_g (identity noted)"),
 C("seed-yield-per-plant-td", "Seed yield per plant, fresh basis (castor, CO_347 TD v1.0)",
   "Harvested seed fresh weight in g/plant (CO_347:0000079).",
   "Record fresh weight of harvested seed per plant (CO_347:0000079, method CO_347:0000006 Seed yield FW basis).",
   "Harvest seed and record fresh weight per plant in g.",
   "individual plants (harvested seed, FW basis)", ["Fresh-weight basis as TD trait name — do not pool with dry-weight variables; per-plant variant only (kg/ha computed CO_347:0000078 and g/plot CO_347:0000080 deferred)."],
   "continuous", {"description": "Seed yield fresh weight in g/plant (minimum 0).", "minimum": 0}, ["yield-components"],
   f"{CA_TAG}, variable CO_347:0000079 SdY_M_gplant (trait CO_347:0000001 Seed yield fresh weight basis; method CO_347:0000006; scale g/plant). File sha256 {CA_SHA}.", unit="g/plant", anatomy="seed yield",
   co="source variable itself: CO_347:0000079 SdY_M_gplant (identity noted)"),
 C("leaf-area-td", "Leaf area (castor, CO_347 TD v1.0)",
   "Leaf area in cm2/plant by leaf area meter (CO_347:0000118).",
   "Measure leaf area using a leaf area meter (CO_347:0000118, method CO_347:0000116).",
   "Measure leaf area per plant with leaf area meter and record cm2/plant.",
   "leaves per plant (area-meter basis)", ["TD method text is generic ('using a leaf area meter') — record instrument/protocol per study.", "Per-plant total as TD scale (cm2/plant) — single-leaf area would be a different variable."],
   "continuous", {"description": "Leaf area in cm2/plant (minimum 0), area-meter basis.", "minimum": 0}, ["morphology"],
   f"{CA_TAG}, variable CO_347:0000118 LA_M_cm2plnt (trait CO_347:0000115 Leaf area; method CO_347:0000116; scale cm2/plant). File sha256 {CA_SHA}.", unit="cm2/plant", anatomy="leaf",
   co="source variable itself: CO_347:0000118 LA_M_cm2plnt (identity noted)"),
 C("main-stem-diameter-td", "Main stem diameter (castor, CO_347 TD v1.0)",
   "Main stem diameter in cm measured between 3rd and 5th internode (CO_347:0000148).",
   "Measure main stem diameter between 3rd and 5th internode (CO_347:0000148, method CO_347:0000147).",
   "Measure main stem diameter in cm between the 3rd and 5th internode.",
   "main stems (3rd-5th internode position)", ["Measurement position is TD-prescribed — record per study."],
   "continuous", {"description": "Main stem diameter in cm between 3rd and 5th internode (minimum 0).", "minimum": 0}, ["morphology"],
   f"{CA_TAG}, variable CO_347:0000148 MStmDia_M_cm (trait CO_347:0000146; method CO_347:0000147; scale cm). File sha256 {CA_SHA}.", unit="cm", anatomy="main stem",
   co="source variable itself: CO_347:0000148 MStmDia_M_cm (identity noted)"),
 C("leaf-lobe-number-td", "Leaf lobe number (castor, CO_347 TD v1.0)",
   "Number of leaf lobes counted per leaf (CO_347:0000134).",
   "Count leaf lobes (CO_347:0000134, method CO_347:0000132 Leaf lobe number counting).",
   "Count lobes on sampled leaves.",
   "leaves (count basis per TD)", ["Leaf selection/counting rule beyond TD counting text must be declared per study."],
   "integer", {"description": "Leaf lobe count (minimum 0).", "minimum": 0}, ["morphology"],
   f"{CA_TAG}, variable CO_347:0000134 LLobeN_Ct_lobe (trait CO_347:0000131; method CO_347:0000132; scale lobe). File sha256 {CA_SHA}.", unit="lobes per leaf", anatomy="leaf (lobes)",
   co="source variable itself: CO_347:0000134 LLobeN_Ct_lobe (identity noted)"),
 C("seed-colour-td", "Seed colour (castor, CO_347 TD v1.0)",
   "Seed colour rated white, maroon, brown, dark chocolate or black on TD 1-5 nominal scale (CO_347:0000204).",
   "Observe seed colour and rate on TD 1-5 seed-colour scale (CO_347:0000204, method CO_347:0000202).",
   "Observe seeds and assign colour state 1 white, 2 maroon, 3 brown, 4 dark chocolate or 5 black per TD categories.",
   "seeds (visual rating basis)", ["Nominal colour classes as TD categories — colour-chart/lighting basis per study must be declared."],
   "nominal", ORD([1, 2, 3, 4, 5], "TD categories: 1 white; 2 maroon; 3 brown; 4 dark chocolate; 5 black."), ["quality", "seed"],
   f"{CA_TAG}, variable CO_347:0000204 SdCol_E_1to5 (trait CO_347:0000201 Seed color; method CO_347:0000202; scale CO_347:0000203 1-5 nominal). File sha256 {CA_SHA}.", anatomy="seed",
   co="source variable itself: CO_347:0000204 SdCol_E_1to5 (identity noted)"),
 C("seed-length-td", "Seed length (castor, CO_347 TD v1.0)",
   "Seed length in mm (CO_347:0000207). TD method text as printed says 'Measure seeds width' — flagged inconsistency; this record encodes the length variable.",
   "Measure seed length in mm (CO_347:0000207, method CO_347:0000206 Seed length measurement).",
   "Measure seed length in mm per TD variable (see assumptions on TD method-text wording).",
   "seeds (measurement basis per TD)", ["TD method description for this length variable reads 'Measure seeds width and record it' as printed — apparent TD copy error flagged here; reviewer must confirm length (not width) intent from variable/trait/scale names before use. Seed width variable CO_347:0000214 is separate (deferred)."],
   "continuous", {"description": "Seed length in mm (minimum 0); TD method-text width/length inconsistency flagged in assumptions.", "minimum": 0}, ["seed", "morphology"],
   f"{CA_TAG}, variable CO_347:0000207 SdLng_M_mm (trait CO_347:0000205 Seed length; method CO_347:0000206; scale mm). File sha256 {CA_SHA}.", unit="mm", anatomy="seed",
   co="source variable itself: CO_347:0000207 SdLng_M_mm (identity noted; TD method-text inconsistency flagged)"),
 C("capsule-spineness-td", "Capsule spineness (castor, CO_347 TD v1.0)",
   "Capsule spineness rated non-spiny to extremely spiny on TD 1-9 ordinal scale (CO_347:0000107).",
   "Observe capsule spineness and rate on TD 1-9 scale (CO_347:0000107, method CO_347:0000105).",
   "Observe capsules and assign spineness state 1 (non-spiny) to 9 (extremely spiny) per TD categories.",
   "capsules (visual rating basis)", ["TD category 4 is printed with code '3=' (duplicate) in the TD file — meanings encoded by position (4 = fairly to moderately spiny); reviewer must confirm code alignment from TD scale CO_347:0000106 before use.", "Spelling 'extremly' in TD cleaned to 'extremely' in paraphrase description."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "TD categories by position: 1 non-spiny; 2 slightly spiny; 3 fairly spiny; 4 fairly to moderately spiny (TD prints code '3=' for this category — flagged); 5 moderately spiny; 6 moderately to very spiny; 7 very spiny; 8 highly spiny; 9 extremely spiny."), ["morphology"],
   f"{CA_TAG}, variable CO_347:0000107 CSpine_E_1to9 (trait CO_347:0000104 Capsule spineness; method CO_347:0000105; scale CO_347:0000106 1-9 ordinal). File sha256 {CA_SHA}.", anatomy="capsule",
   co="source variable itself: CO_347:0000107 CSpine_E_1to9 (identity noted; TD category-code typo flagged)"),
 C("seed-oil-content-td", "Seed oil content (castor, CO_347 TD v1.0)",
   "Seed oil content in percent by standard chemical method (CO_347:0000243).",
   "Determine seed oil content by standard chemical method (CO_347:0000243, method CO_347:0000242 Oil content measurement).",
   "Determine oil content percent by standard chemical method per TD; record assay basis.",
   "seed samples (assay basis per TD)", ["TD method text is generic ('standard chemical method') — assay protocol (extraction basis, moisture) must be declared per study; do not pool assay methods without labelling.", "Distinct from oil yield computed variable (CO_347:0000240, kg/ha, deferred)."],
   "continuous", PCT("Seed oil content in % by standard chemical method (minimum 0)."), ["quality"],
   f"{CA_TAG}, variable CO_347:0000243 SdOil_M_pct (trait CO_347:0000241 Seed oil content; method CO_347:0000242; scale %). File sha256 {CA_SHA}.", unit="%", anatomy="seed (oil)",
   co="source variable itself: CO_347:0000243 SdOil_M_pct (identity noted)"),
],
# ---------------- sunflower (UPOV TG/81/7) ---------------------------------
"sunflower": [
 C("plant-natural-height-inbred-upov81", "Plant natural height, inbred lines (sunflower, UPOV TG/81 char. 27)",
   "Natural height of inbred-line plants in grouped UPOV states: very short to very tall (UPOV characteristic 27, QN, inbred lines only).",
   "Assess natural height for inbred lines at stages 69-73 into grouped UPOV states 1-9 (TG characteristic 27, MS).",
   "For inbred-line varieties at stages 69-73, assign natural-height group (very short 1 to very tall 9); record measured height_basis per study where taken.",
   "inbred-line plants at stages 69-73 (MS)", ["Scope is inbred lines ONLY as printed — parallel characteristic to packed hybrid/OP height (char. 28); never pool inbred/hybrid height without variety-type labelling.", "Grouped ordinal — do not convert to cm without study measurement."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very short; 2 very short to short; 3 short; 4 short to medium; 5 medium; 6 medium to tall; 7 tall; 8 tall to very tall; 9 very tall."), ["morphology"],
   f"UPOV TG/81/7 Sunflower (2023-08-31), characteristic 27 (QN, MS, inbred lines only, stages 69-73), printed p.15. PDF sha256 {SU_SHA}.", stage="69-73", anatomy="whole plant (natural height)",
   co="no inbred-specific candidate in local CO_359 workbook (2026-12-14); generic plant-height variables already crosswalked under packed char. 28 must not be reused for char. 27 without variety-type check — none-found for inbred-specific height"),
 C("leaf-green-intensity-upov81", "Leaf green colour intensity (sunflower, UPOV TG/81 char. 2)",
   "Intensity of leaf green colour: very light to very dark (UPOV characteristic 2, QN).",
   "Assess leaf green intensity on fully developed upper-third leaves (key (a)) at stages 51-55 into UPOV states 1-5 (TG characteristic 2).",
   "On fully developed leaves of upper third (key (a)) at stages 51-55, assign green intensity (very light 1 to very dark 5).",
   "fully developed upper-third leaves (VG, key (a))", ["Key (a) leaf basis as printed; unless otherwise indicated observations on main stem (TG ch. 8.1 preamble)."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 very light; 2 light; 3 medium; 4 dark; 5 very dark."), ["morphology"],
   f"UPOV TG/81/7, characteristic 2 (QN, VG, key (a), stages 51-55), printed p.9; key (a)/preamble in Explanations 8.1 printed p.20. PDF sha256 {SU_SHA}.", stage="51-55", anatomy="leaf (green intensity)",
   co="no candidate found in local CO_359 workbook by green-colour search (2026-12-14) — none-found"),
 C("leaf-shape-upov81", "Leaf shape (sunflower, UPOV TG/81 char. 6)",
   "Leaf shape: elliptic through triangular grades to rounded (UPOV characteristic 6, PQ).",
   "Classify leaf shape on fully developed upper-third leaves (key (a)) at stages 53-55 into UPOV states 1-7 (TG characteristic 6 + Ad. 6).",
   "On upper-third fully developed leaves (key (a)), classify shape as elliptic (1) through triangular grades (2-5) to triangular-to-rounded (6) or rounded (7).",
   "fully developed upper-third leaves (VG, key (a))", ["Key (a) basis as printed.", "PQ states encode verbatim."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7], "UPOV states: 1 elliptic; 2 very narrow triangular; 3 narrow triangular; 4 medium triangular; 5 broad triangular; 6 triangular to rounded; 7 rounded."), ["morphology"],
   f"UPOV TG/81/7, characteristic 6 (PQ, VG, key (a), stages 53-55) + Ad. 6, printed p.10. PDF sha256 {SU_SHA}.", stage="53-55", anatomy="leaf",
   co="`CO_359:0000501` BldShp_E_cat (trait CO_359:0000499 Blade shape; ISU Leaf shape scale) — candidate related; ISU scale vs UPOV 1-7 states must be compared (bract shape CO_359:0000513 and leaf-shape RATIO CO_359:0000660 are different traits)"),
 C("leaf-size-upov81", "Leaf size (sunflower, UPOV TG/81 char. 10)",
   "Leaf size in grouped UPOV states: very small to very large (UPOV characteristic 10, QN) — grouped classes, not a cm measurement.",
   "Assess leaf size on fully developed upper-third leaves (key (a)) at stages 55-57 into grouped UPOV states 1-9 (TG characteristic 10).",
   "On upper-third leaves (key (a)), assign size group (very small 1 to very large 9); record measured size alongside where taken.",
   "fully developed upper-third leaves (MS/VG, key (a))", ["Grouped ordinal — do not convert to cm without study measurement."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very small; 2 very small to small; 3 small; 4 small to medium; 5 medium; 6 medium to large; 7 large; 8 large to very large; 9 very large."), ["morphology"],
   f"UPOV TG/81/7, characteristic 10 (QN, MS/VG, key (a), stages 55-57), printed p.11. PDF sha256 {SU_SHA}.", stage="55-57", anatomy="leaf",
   co="`CO_359:0000935` LfSz_E_1to9 (trait CO_359:0000030 Leaf size; IBPGR 1-9 scale) — candidate related; CO_359:0000662 ISU categorical variant is a different scale — compare before any verdict"),
 C("ray-floret-colour-upov81", "Ray floret colour (sunflower, UPOV TG/81 char. 17)",
   "Ray floret colour: yellowish white through yellow/orange grades to purple or reddish brown (UPOV characteristic 17, PQ).",
   "Classify ray floret colour at stages 63-65 into UPOV states 1-7 (TG characteristic 17 + Ad. 17).",
   "At stages 63-65, classify ray-floret colour (yellowish white 1 to reddish brown 7) per TG states.",
   "ray florets at flowering (VG)", ["PQ states encode verbatim.", "Distinct from disc-floret colour/anthocyanin chars. 18-21 (deferred)."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7], "UPOV states: 1 yellowish white; 2 light yellow; 3 medium yellow; 4 orange yellow; 5 orange; 6 purple; 7 reddish brown."), ["quality", "reproductive"],
   f"UPOV TG/81/7, characteristic 17 (PQ, VG, (+)), printed p.13; Ad. 17 in Explanations 8.2. PDF sha256 {SU_SHA}.", stage="63-65", anatomy="ray floret",
   co="no candidate found in local CO_359 workbook by ray-floret-colour search (2026-12-14; ray length/width CO variables are different traits) — none-found for colour"),
 C("plant-branching-upov81", "Plant branching presence (sunflower, UPOV TG/81 char. 29)",
   "Plant branching presence/absence (UPOV characteristic 29, QL; notes 1 absent / 9 present).",
   "Assess branching presence at stages 69-89 as absent (1) or present (9) (TG characteristic 29).",
   "At stages 69-89, visually assess plant branching (absent 1; present 9).",
   "whole plants (VG)", ["Binary QL as printed (notes 1/9) — encode verbatim, do not recode as 0/1 without mapping note.", "Branching habit/attitude conditional chars. 30-31 (only varieties with branching) deferred."],
   "nominal", ORD([1, 9], "UPOV states: 1 absent; 9 present."), ["morphology"],
   f"UPOV TG/81/7, characteristic 29 (QL, VG, stages 69-89), printed p.16. PDF sha256 {SU_SHA}.", stage="69-89", anatomy="whole plant (branching)",
   co="no presence/absence candidate asserted: CO_359 branching variables are angle/form/height/intensity/date/type and % no-branching (e.g. CO_359:0000710) — related family only, none-found for the QL binary (2026-12-14)"),
 C("stem-attitude-upov81", "Stem attitude (sunflower, UPOV TG/81 char. 32)",
   "Stem attitude: straight, slightly curved or strongly curved (UPOV characteristic 32, QN).",
   "Assess stem attitude at stages 80-89 into UPOV states 1-3 (TG characteristic 32 + Ad. 32).",
   "At stages 80-89, visually assess stem attitude as straight (1), slightly curved (2) or strongly curved (3).",
   "main stems (VG) — TG preamble: observations on main stem unless otherwise indicated", ["Three-state scale as printed — encode verbatim."],
   "ordinal", ORD([1, 2, 3], "UPOV states: 1 straight; 2 slightly curved; 3 strongly curved."), ["morphology"],
   f"UPOV TG/81/7, characteristic 32 (QN, VG, (+), stages 80-89) + Ad. 32, printed p.17. PDF sha256 {SU_SHA}.", stage="80-89", anatomy="stem",
   co="no candidate found in local CO_359 workbook by stem-attitude search (2026-12-14) — none-found"),
 C("head-attitude-upov81", "Head attitude (sunflower, UPOV TG/81 char. 33)",
   "Head attitude: horizontal through vertical to overturned (UPOV characteristic 33, QN).",
   "Assess head attitude at stages 80-89 into UPOV states 1-6 (TG characteristic 33 + Ad. 33).",
   "At stages 80-89, visually assess head attitude (horizontal 1; inclined 2; vertical 3; half-turned down 4; turned down 5; over turned 6).",
   "heads (VG)", ["State wording ('over turned') as printed in TG table."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6], "UPOV states: 1 horizontal; 2 inclined; 3 vertical; 4 half-turned down; 5 turned down; 6 over turned."), ["morphology"],
   f"UPOV TG/81/7, characteristic 33 (QN, VG, (+), stages 80-89) + Ad. 33, printed p.17. PDF sha256 {SU_SHA}.", stage="80-89", anatomy="head",
   co="no candidate found in local CO_359 workbook by head-attitude search (2026-12-14) — none-found"),
 C("seed-size-upov81", "Seed size (sunflower, UPOV TG/81 char. 36)",
   "Seed size in grouped UPOV states: very small to very large (UPOV characteristic 36, QN) — grouped classes, not a mm measurement.",
   "Assess seed size at stage 99 into grouped UPOV states 1-9 (TG characteristic 36).",
   "At stage 99 (harvested seed), assign size group (very small 1 to very large 9); record measured size alongside where taken.",
   "seeds at stage 99 (MS/VG)", ["Grouped ordinal — do not convert to mm without study measurement.", "Distinct from packed seed thickness relative to width (char. 38)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very small; 2 very small to small; 3 small; 4 small to medium; 5 medium; 6 medium to large; 7 large; 8 large to very large; 9 very large."), ["morphology", "seed"],
   f"UPOV TG/81/7, characteristic 36 (QN, MS/VG, stage 99), printed p.18. PDF sha256 {SU_SHA}.", stage="99", anatomy="seed",
   co="no candidate found in local CO_359 workbook by seed-size search (2026-12-14) — none-found"),
 C("seed-shape-upov81", "Seed shape (sunflower, UPOV TG/81 char. 37)",
   "Seed shape: elongated, narrow ovoid, broad ovoid or rounded (UPOV characteristic 37, PQ).",
   "Classify seed shape at stage 99 into UPOV states 1-4 (TG characteristic 37 + Ad. 37).",
   "At stage 99, classify seed shape as elongated (1), narrow ovoid (2), broad ovoid (3) or rounded (4).",
   "seeds at stage 99 (VG)", ["PQ states encode verbatim."],
   "nominal", ORD([1, 2, 3, 4], "UPOV states: 1 elongated; 2 narrow ovoid; 3 broad ovoid; 4 rounded."), ["morphology", "seed"],
   f"UPOV TG/81/7, characteristic 37 (PQ, VG, (+), stage 99) + Ad. 37, printed p.18. PDF sha256 {SU_SHA}.", stage="99", anatomy="seed",
   co="no candidate found in local CO_359 workbook by seed-shape search (2026-12-14) — none-found"),
 C("seed-colour-upov81", "Seed colour (sunflower, UPOV TG/81 char. 39)",
   "Seed colour: white, purple, brown/grey grades to black (UPOV characteristic 39, PQ).",
   "Classify seed colour at stage 99 into UPOV states 1-9 (TG characteristic 39 + Ad. 39).",
   "At stage 99, classify seed colour (white 1 through brown/grey grades to black 9) per TG states.",
   "seeds at stage 99 (VG)", ["PQ states encode verbatim.", "Distinct from stripe colour chars. 40-42 (deferred)."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 white; 2 purple; 3 light brown; 4 medium brown; 5 dark brown; 6 light grey; 7 medium grey; 8 dark grey; 9 black."), ["quality", "seed"],
   f"UPOV TG/81/7, characteristic 39 (PQ, VG, (+), stage 99) + Ad. 39, printed p.18. PDF sha256 {SU_SHA}.", stage="99", anatomy="seed",
   co="no seed-colour candidate asserted from CO_359:0000900 Achene colour (IBPGR scale) without state comparison — achene colour in CO_359 is related family only; no UPOV-state candidate claimed (2026-12-14)"),
 C("seedling-hypocotyl-anthocyanin-upov81", "Seedling hypocotyl anthocyanin (sunflower, UPOV TG/81 char. 1)",
   "Anthocyanin colouration of seedling hypocotyl: absent/very weak to very strong (UPOV characteristic 1, QN, stage 10).",
   "Assess seedling hypocotyl anthocyanin at stage 10 into UPOV states 1-5 (TG characteristic 1).",
   "At stage 10 (seedling), visually assess hypocotyl anthocyanin (absent or very weak 1 to very strong 5).",
   "seedlings at stage 10 (VG)", ["Early seedling organ — distinct from leaf/petiole anthocyanin CO variables (different organs)."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 absent or very weak; 2 weak; 3 medium; 4 strong; 5 very strong."), ["morphology", "seedling"],
   f"UPOV TG/81/7, characteristic 1 (QN, VG, stage 10), printed p.9. PDF sha256 {SU_SHA}.", stage="10 (seedling)", anatomy="seedling hypocotyl",
   co="no candidate found in local CO_359 workbook for hypocotyl anthocyanin (2026-12-14; achene/petiole anthocyanin variables are different organs) — none-found"),
],
# ---------------- sugar-beet (CPVO-TP/Sugarbeet/1 Partial Rev.) ------------
"sugar-beet": [
 C("germity-monogerm-pct-cpvo", "Germity: monogerm seed percentage class (sugar beet, CPVO char. 1)",
   "Germity class by monogerm-seed percentage: monogerm (>=95%), partly mono-/multigerm, or multigerm (<=15%) (CPVO characteristic 1, Ad. 1 special test).",
   "Grow 3x100 seeds under ISTA rules with Ad. 1 preparation, count monogerm seeds per 100, and assign CPVO class (char. 1, method C).",
   "Per Ad. 1: prewash/dry seeds, germinate 3x100 in pleated paper with deionised water at 20C/12h day length for 7 days, count monogerm per 100 carefully (avoid germination/twin errors), assign class note 1 (>=95% monogerm), 2 (partly, <95% and >15%), or 3 (multigerm, <=15%).",
   "3x100 submitted seeds, ISTA germination (Ad. 1 protocol)", ["Special-test (C) characteristic with full Ad. 1 germination protocol — record protocol adherence per study.", "Class boundaries are CPVO notes as printed in Ad. 1 — encode grouped classes, record counted % alongside. Distinctness = two-note difference (Ad. 1) is a DUS rule, not a trait value."],
   "ordinal", ORD([1, 2, 3], "CPVO states (Ad. 1 notes): 1 monogerm (>=95% monogerm seeds); 2 partly monogerm/partly multigerm (<95% and >15% monogerm); 3 multigerm (<=15% monogerm)."), ["seed", "quality"],
   f"CPVO-TP/Sugarbeet/1 Partial Rev. (2018), Table characteristic 1 (stage 10-11, method C) printed p.6 + Ad. 1 printed p.10. PDF sha256 {SB_SHA}.", stage="10-11 (seedling, germination test)", anatomy="seed (germity)",
   co="`CO_333:1000361` GERM (trait CO_333:0000213 Seed quality; Germity scale) — candidate related; CO_333:1000322 Multigerm seed (Grain germination trait) is a different framing — verify % basis/thresholds before any verdict"),
 C("hypocotyl-anthocyanin-pct-cpvo", "Seedling hypocotyl anthocyanin percentage class (sugar beet, CPVO char. 2)",
   "Percentage-of-seedlings class with anthocyanin-coloured hypocotyl: 0-19% to 80-100% (CPVO characteristic 2, Ad. 2 special test).",
   "Grow 3x100 seeds per Ad. 2 preparation, count seedlings with hypocotyl anthocyanin, assign CPVO % class (char. 2, method C).",
   "Per Ad. 2 (ISTA 3x100, pleated paper, 40 ml deionised water, 20C 7 days 12h), count seedlings with anthocyanin hypocotyl and assign class 1 (0-19%) to 5 (80-100%).",
   "3x100 seedlings, ISTA germination (Ad. 2 protocol)", ["Grouped % classes as printed — record counted % alongside; distinctness on % difference >40% (Ad. 2) is a DUS rule, not a trait value."],
   "ordinal", ORD([1, 2, 3, 4, 5], "CPVO states: 1 0-19%; 2 20-39%; 3 40-59%; 4 60-79%; 5 80-100% seedlings with anthocyanin hypocotyl."), ["morphology", "seedling"],
   f"CPVO-TP/Sugarbeet/1, characteristic 2 (stage 10-11, method C) printed p.6 + Ad. 2 printed p.10. PDF sha256 {SB_SHA}.", stage="10-11 (seedling)", anatomy="seedling hypocotyl",
   co="no candidate found in local CO_333 workbook by anthocyanin search (2026-12-14) — none-found"),
 C("leaf-attitude-cpvo", "Leaf attitude (sugar beet, CPVO char. 3)",
   "Leaf attitude from petiole/vertical-axis angle: erect to prostrate (CPVO characteristic 3, stages 35-39).",
   "Visually assess leaf attitude from angle of average petioles to vertical axis through root (Ad. 3) into CPVO states 1,3,5,7,9 (char. 3, VG).",
   "At stages 35-39, visually assess leaf attitude (erect 1, semi-erect 3, intermediate 5, semi-prostrate 7, prostrate 9) per Ad. 3 figure.",
   "whole plants/rosettes at stages 35-39 (VG)", ["Angle basis is Ad. 3-prescribed — record basis per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "CPVO states: 1 erect; 3 semi-erect; 5 intermediate; 7 semi-prostrate; 9 prostrate."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 3 (stages 35-39, VG) printed p.6 + Ad. 3 printed p.10. PDF sha256 {SB_SHA}.", stage="35-39 (rosette growth)", anatomy="leaf (attitude)",
   co="no candidate found in local CO_333 workbook by leaf-attitude search (2026-12-14) — none-found"),
 C("leaf-blade-green-colour-cpvo", "Leaf blade green colour (sugar beet, CPVO char. 4)",
   "Leaf blade green colour: light, medium or dark (CPVO characteristic 4, stages 35-39).",
   "Visually classify leaf-blade green colour at stages 35-39 into CPVO states 3, 5, 7 (char. 4, VG).",
   "At stages 35-39, classify blade green colour as light (3), medium (5) or dark (7).",
   "leaf blades (VG)", ["Colour-chart basis per study must be declared."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 light; 5 medium; 7 dark (green colour)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 4 (stages 35-39, VG), printed p.6. PDF sha256 {SB_SHA}.", stage="35-39 (rosette growth)", anatomy="leaf blade",
   co="`CO_333:1000257` L COL (trait CO_333:0000153 Leaf blade color) — candidate related; confirm CO scale states match CPVO light/medium/dark notes 3/5/7"),
 C("leaf-margin-undulation-cpvo", "Leaf blade margin undulation (sugar beet, CPVO char. 5)",
   "Undulation of leaf-blade margin: weak, medium or strong (CPVO characteristic 5, stages 40-45).",
   "Visually assess margin undulation at stages 40-45 into CPVO states 3, 5, 7 (char. 5, VG).",
   "At stages 40-45, assess leaf-blade margin undulation as weak (3), medium (5) or strong (7).",
   "leaf blades (VG)", ["Grouped notes as printed."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 weak; 5 medium; 7 strong (margin undulation)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 5 (stages 40-45, VG), printed p.6. PDF sha256 {SB_SHA}.", stage="40-45", anatomy="leaf blade margin",
   co="`CO_333:1000259` L UND (trait CO_333:0000162 Leaf blade undulation) — candidate related; confirm state alignment"),
 C("leaf-blade-glossiness-cpvo", "Leaf blade glossiness (sugar beet, CPVO char. 6)",
   "Leaf-blade glossiness: weak, medium or strong (CPVO characteristic 6, stages 40-45).",
   "Visually assess blade glossiness at stages 40-45 into CPVO states 3, 5, 7 (char. 6, VG).",
   "At stages 40-45, assess glossiness as weak (3), medium (5) or strong (7).",
   "leaf blades (VG)", ["Grouped notes as printed."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 weak; 5 medium; 7 strong (glossiness)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 6 (stages 40-45, VG), printed p.7. PDF sha256 {SB_SHA}.", stage="40-45", anatomy="leaf blade",
   co="`CO_333:1000258` L GLO (trait CO_333:0000154 Leaf blade glossiness) — candidate related; confirm state alignment"),
 C("leaf-blade-blistering-cpvo", "Leaf blade blistering (sugar beet, CPVO char. 7)",
   "Blistering of leaf blade: weak, medium or strong (CPVO characteristic 7, stages 40-45).",
   "Visually assess blade blistering at stages 40-45 into CPVO states 3, 5, 7 (char. 7, VG).",
   "At stages 40-45, assess blistering as weak (3), medium (5) or strong (7).",
   "leaf blades (VG)", ["Grouped notes as printed."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 weak; 5 medium; 7 strong (blistering)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 7 (stages 40-45, VG), printed p.7. PDF sha256 {SB_SHA}.", stage="40-45", anatomy="leaf blade",
   co="`CO_333:1000256` BLIST (trait CO_333:0000116 Blistering) — candidate related; confirm state alignment"),
 C("leaf-blade-width-cpvo", "Leaf blade width (sugar beet, CPVO char. 10)",
   "Leaf-blade width in grouped CPVO states: narrow, medium or broad (MS measurement of 2nd-row leaves, Ad. 9+10+12).",
   "Measure blade width (MS) at stages 40-45 on leaves from 2nd row from bottom and assign grouped state (char. 10 + Ad. 9+10+12 leaf selection).",
   "At stages 40-45, measure blade width on 2nd-row-from-bottom leaves (MS) and assign narrow (3), medium (5) or broad (7); record measurement alongside.",
   "leaf blades, 2nd row from bottom, stages 40-45 (MS; >=60 plants/parts per protocol test design)", ["Grouped CPVO notes — underlying MS measurements retained per study (pack unresolved).", "Leaf-selection rule Ad. 9+10+12 as printed."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 narrow; 5 medium; 7 broad (blade width, grouped)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 10 (stages 40-45, MS) printed p.7 + Ad. 9+10+12 printed p.11. PDF sha256 {SB_SHA}.", stage="40-45", anatomy="leaf blade",
   co="no candidate found in local CO_333 workbook by leaf-width search (2026-12-14) — none-found (CO_333:1000252 leaf blade LENGTH is packed char. 9, different dimension)"),
 C("leaf-width-length-ratio-cpvo", "Leaf blade width compared to length (sugar beet, CPVO char. 11)",
   "Leaf-blade width:length ratio in grouped CPVO states: narrow, medium or broad, calculated as width:length ratio (char. 11, Ad. 11).",
   "Calculate blade width:length ratio (Ad. 11) from MS measurements at stages 40-45 and assign grouped state (char. 11).",
   "Measure width and length (2nd-row leaves), calculate width:length ratio per Ad. 11, assign narrow (3), medium (5) or broad (7); record ratio value alongside.",
   "leaf blades, 2nd row, stages 40-45 (MS ratio)", ["Ratio calculation is Ad.-prescribed — record numerator/denominator measurements per study.", "Grouped notes — retain computed ratio per study."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 narrow; 5 medium; 7 broad (width compared to length, grouped ratio)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 11 (stages 40-45, MS) printed p.7 + Ad. 11 printed p.11. PDF sha256 {SB_SHA}.", stage="40-45", anatomy="leaf blade (width:length)",
   co="no candidate found in local CO_333 workbook by width:length-ratio search (2026-12-14) — none-found"),
 C("petiole-length-cpvo", "Petiole length (sugar beet, CPVO char. 12)",
   "Petiole length in grouped CPVO states: short, medium or long, calculated as total leaf length (incl. petiole) minus blade length (Ad. 12).",
   "Calculate petiole length as measured total leaf length minus blade length (Ad. 12) on 2nd-row leaves at stages 40-45 and assign grouped state (char. 12).",
   "Measure total leaf length including petiole and blade length on 2nd-row leaves; petiole length = total minus blade (Ad. 12); assign short (3), medium (5) or long (7); record measurements alongside.",
   "leaves, 2nd row from bottom, stages 40-45 (MS derived length)", ["Derived-length definition is Ad.-prescribed — record both input measurements per study; direct petiole measurement would be a different method.", "Grouped notes — retain cm values per study."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 short; 5 medium; 7 long (petiole length, grouped; calculated per Ad. 12)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 12 (stages 40-45, MS) printed p.7 + Ad. 9+10+12/Ad. 12 printed p.11. PDF sha256 {SB_SHA}.", stage="40-45", anatomy="petiole",
   co="`CO_333:1000243` PETLENMAX / `CO_333:1000244` PETLENMIN (trait CO_333:0000175 Petiole length; cm scales) — related only: CO max/min cm variants are continuous measurements, CPVO char. 12 is a grouped derived length — do not merge without mapping"),
 C("petiole-width-cpvo", "Petiole width (sugar beet, CPVO char. 13)",
   "Petiole width in grouped CPVO states: narrow, medium or broad, measured ca. 3 cm above petiole base (Ad. 13).",
   "Measure petiole width ca. 3 cm above base (MS) at stages 40-45 and assign grouped state (char. 13 + Ad. 13).",
   "At stages 40-45, measure petiole width ~3 cm above base and assign narrow (3), medium (5) or broad (7); record measurement alongside.",
   "petioles at ~3 cm above base, stages 40-45 (MS)", ["Measurement position is Ad.-prescribed — record per study.", "Grouped notes — retain cm values per study."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 narrow; 5 medium; 7 broad (petiole width, grouped)."), ["morphology"],
   f"CPVO-TP/Sugarbeet/1, characteristic 13 (stages 40-45, MS) printed p.8 + Ad. 13 printed p.11. PDF sha256 {SB_SHA}.", stage="40-45", anatomy="petiole",
   co="`CO_333:1000245` PETWIDMAX / `CO_333:1000246` PETWIDMIN (trait CO_333:0000176 Petiole width; cm) — related only (continuous CO variants vs grouped CPVO states; max/min basis differs from Ad. 13 position)"),
 C("root-width-cpvo", "Root width (sugar beet, CPVO char. 16)",
   "Root width in grouped CPVO states: narrow, medium or broad, measured at broadest extension parallel to top cut (Ad. 15+16).",
   "Measure root width at broadest extension parallel to top cut (MS) at stage 49 and assign grouped state (char. 16 + Ad. 15+16).",
   "At stage 49 (harvestable root size), measure root width at broadest extension parallel to top cut and assign narrow (3), medium (5) or broad (7); record measurement alongside.",
   "roots at stage 49 (MS; >=60 plants/parts test design)", ["Grouped notes — retain mm/cm measurements per study (pack unresolved).", "Distinct from root width:length ratio (char. 17, deferred)."],
   "ordinal", ORD([3, 5, 7], "CPVO states: 3 narrow; 5 medium; 7 broad (root width, grouped)."), ["morphology", "roots"],
   f"CPVO-TP/Sugarbeet/1, characteristic 16 (stage 49, MS) printed p.8 + Ad. 15+16 printed p.12. PDF sha256 {SB_SHA}.", stage="49 (harvestable root)", anatomy="root",
   co="`CO_333:1000289` RWIDT (trait CO_333:0000189 Root width; Mean scale) and beet-width variants CO_333:1000284/1000285 — related only: CO continuous/mean variants vs CPVO grouped states at broadest extension — compare measurement definitions before any verdict"),
],
# ---------------- red clover (UPOV TG/5/8) ---------------------------------
"red-clover": [
 C("plant-ploidy-upov5", "Plant ploidy (red clover, UPOV TG/5 char. 1)",
   "Plant ploidy: diploid or tetraploid (UPOV characteristic 1, QL), assessed by standard cytological methods (Ad. 1).",
   "Determine ploidy by standard cytological methods into UPOV states diploid (note 2) / tetraploid (note 4) (TG characteristic 1 + Ad. 1).",
   "Assess ploidy by standard cytological methods per Ad. 1 and record diploid (2) or tetraploid (4).",
   "plants (cytological determination, MG|C)", ["Notes 2/4 as printed (not 1/2) — encode verbatim.", "Cytological method detail beyond Ad. 1 sentence must be declared per study."],
   "nominal", ORD([2, 4], "UPOV states: 2 diploid; 4 tetraploid."), ["morphology"],
   f"UPOV TG/5/8 Red Clover (2020-12-17), characteristic 1 (QL, MG|C, (+)) + Ad. 1 (standard cytological methods), printed p.14 (Ad. 1) / Table p.8. PDF sha256 {RC_SHA}.", anatomy="whole plant (ploidy)",
   co="no candidate found in local CO_374 workbook (28 variables; ploidy search 0 hits, 2026-12-14) — none-found"),
 C("cotyledon-width-upov5", "Cotyledon width (red clover, UPOV TG/5 char. 3)",
   "Cotyledon width in grouped UPOV states: narrow to broad (UPOV characteristic 3, QN), observed 12-14 days after sowing in greenhouse with biggest cotyledon measured if unequal (Ad. 3).",
   "Measure cotyledon width 12-14 days after sowing in greenhouse (biggest cotyledon if unequal) and assign grouped state (TG characteristic 3 + Ad. 3).",
   "12-14 days after greenhouse sowing with first leaf fully developed, measure cotyledon width (biggest cotyledon if unequal) and assign narrow (1) to broad (5); record measurement alongside.",
   "cotyledons, 12-14 days after sowing in greenhouse (MS|C)", ["Ad. 3 timing/organ-selection rules are source-prescribed — record per study.", "Grouped ordinal — do not convert to mm without study measurement. Parallel to packed cotyledon length (char. 2)."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 narrow; 2 narrow to medium; 3 medium; 4 medium to broad; 5 broad."), ["morphology", "seedling"],
   f"UPOV TG/5/8, characteristic 3 (QN, MS|C, stages 11) + Ad. 3, printed p.8 / Ad. printed p.14. PDF sha256 {RC_SHA}.", stage="11 (12-14 days after sowing, greenhouse)", anatomy="cotyledon",
   co="no candidate found in local CO_374 workbook by cotyledon-width search (2026-12-14) — none-found"),
 C("petiole-hair-density-upov5", "Petiole hair density (red clover, UPOV TG/5 char. 4)",
   "Density of petiole hairs: sparse to dense (UPOV characteristic 4, QN, stages 13-19).",
   "Assess petiole hair density at stages 13-19 into UPOV states 1-5 (TG characteristic 4).",
   "At stages 13-19, visually assess petiole hair density (sparse 1 to dense 5).",
   "petioles at stages 13-19 (VG|C)", ["Grouped notes as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 sparse; 2 sparse to medium; 3 medium; 4 medium to dense; 5 dense."), ["morphology"],
   f"UPOV TG/5/8, characteristic 4 (QN, VG|C, stages 13-19), printed p.8. PDF sha256 {RC_SHA}.", stage="13-19", anatomy="petiole (hairs)",
   co="no candidate found in local CO_374 workbook by petiole-hair search (2026-12-14) — none-found"),
 C("leaf-green-intensity-no-vernalization-upov5", "Leaf green intensity without vernalization (red clover, UPOV TG/5 char. 6)",
   "Intensity of leaf green colour without vernalization: very light to very dark (UPOV characteristic 6, QN, stage 29).",
   "Assess leaf green intensity without vernalization at stage 29 into UPOV states 1-9 (TG characteristic 6).",
   "At stage 29 under no-vernalization conditions, classify leaf green intensity (very light 1 to very dark 9).",
   "leaves without vernalization at stage 29 (VG|B)", ["No-vernalization condition is part of the characteristic definition — record growing/vernalization regime per study; distinct from with-vernalization colour (char. 11, deferred)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very light; 2 very light to light; 3 light; 4 light to medium; 5 medium; 6 medium to dark; 7 dark; 8 dark to very dark; 9 very dark."), ["morphology"],
   f"UPOV TG/5/8, characteristic 6 (QN, VG|B, stage 29), printed p.9. PDF sha256 {RC_SHA}.", stage="29 (without vernalization)", anatomy="leaf",
   co="no candidate found in local CO_374 workbook by green-colour search (2026-12-14) — none-found"),
 C("plant-growth-habit-upov5", "Plant growth habit (red clover, UPOV TG/5 char. 7)",
   "Plant growth habit by outer-shoot angle to horizontal: erect to prostrate (UPOV characteristic 7, QN, stage 29).",
   "Visually estimate outer-shoot angle to horizontal axis at stage 29 into UPOV states 1-9 (TG characteristic 7 + Ad. 7).",
   "At stage 29, visually estimate angle of outer shoots to horizontal axis and assign erect (1) to prostrate (9) per Ad. 7 figure.",
   "whole plants at stage 29 (VS|A visual estimate)", ["Ad. 7 angle basis as printed — record basis per study.", "Single-plant visual (VS) vs plot (VG) method code as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 erect; 2 erect to semi-erect; 3 semi-erect; 4 semi-erect to intermediate; 5 intermediate; 6 intermediate to semi-prostrate; 7 semi-prostrate; 8 semi-prostrate to prostrate; 9 prostrate."), ["morphology"],
   f"UPOV TG/5/8, characteristic 7 (QN, VS|A, stage 29) + Ad. 7, printed p.9 (Ad. p.14). PDF sha256 {RC_SHA}.", stage="29", anatomy="whole plant (outer shoots)",
   co="no candidate found in local CO_374 workbook by growth-habit search (2026-12-14) — none-found"),
 C("flowering-tendency-no-vernalization-upov5", "Tendency to flower without vernalization (red clover, UPOV TG/5 char. 8)",
   "Tendency to flower without vernalization: very weak to very strong (UPOV characteristic 8, QN).",
   "Assess tendency to flower without vernalization into UPOV states 1-9 (TG characteristic 8).",
   "Under no-vernalization conditions, assess flowering tendency (very weak 1 to very strong 9) per TG examination.",
   "whole plants without vernalization (VG|B/VS|A)", ["No-vernalization condition is definitional — record regime/timing per study.", "Distinct from packed time of flowering (char. 15, vernalized timing)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very weak; 2 very weak to weak; 3 weak; 4 weak to medium; 5 medium; 6 medium to strong; 7 strong; 8 strong to very strong; 9 very strong."), ["phenology"],
   f"UPOV TG/5/8, characteristic 8 (QN, VG|B/VS|A, (+)), printed p.10. PDF sha256 {RC_SHA}.", anatomy="whole plant (flowering tendency)",
   co="no candidate found in local CO_374 workbook by vernalization search (2026-12-14) — none-found"),
 C("leaf-petiole-length-upov5", "Leaf petiole length (red clover, UPOV TG/5 char. 12)",
   "Leaf petiole length in grouped UPOV states: very short to very long (UPOV characteristic 12, QN), assessed on longest stem, third leaf back from growing tip (key (b)).",
   "Measure petiole length (MS) per key (b) leaf basis at stages 31-69 into grouped states 1-5 (TG characteristic 12).",
   "On longest stem, third leaf back from growing tip (key (b)), measure petiole length at stages 31-69 and assign grouped state (very short 1 to very long 5); record measurement alongside.",
   "petioles, longest stem 3rd leaf from tip (MS|A, key (b)), stages 31-69", ["Grouped ordinal — do not convert to cm without study measurement.", "Key (b) leaf basis as printed (TG 8.1)."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 very short; 2 short; 3 medium; 4 long; 5 very long."), ["morphology"],
   f"UPOV TG/5/8, characteristic 12 (QN, MS|A, key (b), stages 31-69), printed p.11; key (b) printed p.14 (8.1). PDF sha256 {RC_SHA}.", stage="31-69", anatomy="leaf petiole",
   co="no candidate found in local CO_374 workbook by petiole-length search (2026-12-14) — none-found"),
 C("middle-leaflet-length-upov5", "Middle leaflet length (red clover, UPOV TG/5 char. 13)",
   "Middle leaflet length in grouped UPOV states: very short to very long (UPOV characteristic 13, QN), key (b) leaf basis.",
   "Measure middle-leaflet length (MS) per key (b) at stages 31-69 into grouped states 1-9 (TG characteristic 13).",
   "On longest stem third leaf from tip (key (b)), measure middle leaflet length at stages 31-69 and assign group (very short 1 to very long 9); record measurement alongside.",
   "middle leaflets, longest stem 3rd leaf from tip (MS|A, key (b))", ["Grouped ordinal — retain measurements per study.", "Parallel to packed cotyledon traits (seedling) — different organ/stage."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very short; 2 very short to short; 3 short; 4 short to medium; 5 medium; 6 medium to long; 7 long; 8 long to very long; 9 very long."), ["morphology"],
   f"UPOV TG/5/8, characteristic 13 (QN, MS|A, key (b), stages 31-69), printed p.11; key (b) p.14. PDF sha256 {RC_SHA}.", stage="31-69", anatomy="middle leaflet",
   co="no candidate found in local CO_374 workbook by leaflet-length search (2026-12-14) — none-found"),
 C("middle-leaflet-width-upov5", "Middle leaflet width (red clover, UPOV TG/5 char. 14)",
   "Middle leaflet width in grouped UPOV states: very narrow to very broad (UPOV characteristic 14, QN), key (b) basis.",
   "Measure middle-leaflet width (MS) per key (b) at stages 31-69 into grouped states 1-9 (TG characteristic 14).",
   "On key (b) leaves, measure middle leaflet width and assign group (very narrow 1 to very broad 9); record measurement alongside.",
   "middle leaflets, longest stem 3rd leaf from tip (MS|A, key (b))", ["Grouped ordinal — retain measurements per study."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very narrow; 2 very narrow to narrow; 3 narrow; 4 narrow to medium; 5 medium; 6 medium to broad; 7 broad; 8 broad to very broad; 9 very broad."), ["morphology"],
   f"UPOV TG/5/8, characteristic 14 (QN, MS|A, key (b), stages 31-69), printed p.12; key (b) p.14. PDF sha256 {RC_SHA}.", stage="31-69", anatomy="middle leaflet",
   co="no candidate found in local CO_374 workbook by leaflet-width search (2026-12-14) — none-found"),
 C("stem-thickness-upov5", "Stem thickness (red clover, UPOV TG/5 char. 17)",
   "Stem thickness in grouped UPOV states: thin to thick (UPOV characteristic 17, QN), longest stem excluding side branches (key (a)).",
   "Measure stem thickness (MS) on longest stem excluding side branches (key (a)) at stages 39-69 into grouped states 1-5 (TG characteristic 17).",
   "On longest stem excl. side branches (key (a)), measure thickness at stages 39-69 and assign thin (1) to thick (5); record measurement alongside.",
   "longest stems excl. side branches (MS|A, key (a)), stages 39-69", ["Grouped ordinal — retain measurements per study.", "Key (a) stem basis as printed (TG 8.1)."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 thin; 2 thin to medium; 3 medium; 4 medium to thick; 5 thick."), ["morphology"],
   f"UPOV TG/5/8, characteristic 17 (QN, MS|A, key (a), stages 39-69), printed p.13; key (a) p.14. PDF sha256 {RC_SHA}.", stage="39-69", anatomy="stem",
   co="no candidate found in local CO_374 workbook by stem-thickness search (2026-12-14) — none-found"),
 C("stem-internode-number-upov5", "Stem internode number (red clover, UPOV TG/5 char. 18)",
   "Number of stem internodes in grouped UPOV states: very few to very many (UPOV characteristic 18, QN), longest stem basis (key (a)).",
   "Count internodes on longest stem excl. side branches (key (a)) at stages 39-69 and assign grouped state (TG characteristic 18).",
   "On longest stem (key (a)), count internodes and assign group (very few 1 to very many 9); record raw count alongside.",
   "longest stems excl. side branches (MS|A, key (a)), stages 39-69", ["Grouped classes as printed — raw count retained alongside, not replaced.", "Key (a) basis as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very few; 2 very few to few; 3 few; 4 few to medium; 5 medium; 6 medium to many; 7 many; 8 many to very many; 9 very many."), ["morphology"],
   f"UPOV TG/5/8, characteristic 18 (QN, MS|A, key (a), stages 39-69), printed p.13; key (a) p.14. PDF sha256 {RC_SHA}.", stage="39-69", anatomy="stem (internodes)",
   co="no candidate found in local CO_374 workbook by internode search (2026-12-14; CO_374:0000019 main-stem node number is a count variable, related only — different grouping/basis, not asserted)"),
 C("plant-natural-height-aftermath-upov5", "Plant natural height in aftermath (red clover, UPOV TG/5 char. 19)",
   "Natural height in aftermath (regrowth after cut): very short to very tall (UPOV characteristic 19, QN).",
   "Assess natural height in aftermath regrowth into grouped UPOV states 1-9 (TG characteristic 19).",
   "In aftermath regrowth after cutting, assign natural-height group (very short 1 to very tall 9); record measurement/cutting basis alongside.",
   "aftermath regrowth plants (MG|B/VG|B)", ["Aftermath (post-cut regrowth) basis is definitional — record cut date/regrowth interval per study; distinct from packed natural height without vernalization (char. 5).", "Grouped ordinal — do not convert to cm without study measurement."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very short; 2 very short to short; 3 short; 4 short to medium; 5 medium; 6 medium to tall; 7 tall; 8 tall to very tall; 9 very tall."), ["morphology"],
   f"UPOV TG/5/8, characteristic 19 (QN, MG|B/VG|B, (+)), printed p.13. PDF sha256 {RC_SHA}.", anatomy="whole plant (aftermath height)",
   co="no candidate found in local CO_374 workbook by aftermath search (2026-12-14) — none-found"),
],
}

DROPPED = {
 "brachiaria": "Deferred TD variants (documented, not pooled): NIR spectroscopy variants of ADF/CP/NDF/IVDMD (CO_345:0000157/159/161/163/165), IVDMD of NDF fraction (0000162/163), fresh-weight and drone-image biomass variants (0000205/0213), net seed yield (0000208), leaf width/length estimation-score variants (0000179 etc. — packed traits use measured cm variants), spittlebug antibiosis/damage/count species sets (0000151-176, 215-224), Rhizoctonia/chlorosis severity scores, drought/aluminium/waterlogging tolerance indexes, root length density, water extraction. Packed v1 traits (plant height, leaf length/width measured, IVDMD chemical) untouched. TD scope is Brachiaria/Urochloa forage grasses as labelled; species-specific interpretation per study (pack unresolved retained).",
 "sainfoin": "Deferred: image-prediction variants of leaflet length/width (CO_369:0000024/0000028), computed 1000K from seed-mass ratio (0000138), generic stem-count variant (0000098), flower colour CIELAB vector variable CO_369:0000003 (scale class Code — vector-valued, not a single numeric scale; deferred pending vector-scale handling), seed colour HSV vector variable CO_369:0000069 (same reason), forage fresh mass/subsamples, legume-fruit and seed image-morphometric trait blocks (perimeter/area/solidity/convexity etc.), chemistry analyte blocks, DTF phenology/bbch date sets. Sainfoin pre-existing method-v2 records (canopy height, leaflet length methods) untouched; new IDs continue from suffix 17. Genus/species scope note in pack report retained.",
 "castor": "Deferred TD variants/sets: tolerance estimation consumables with mismatched scale names in TD (aluminium/drought/high-temperature/salinity 1to5 variables filed under 'Seed yield FW basis' scale name — TD anomaly flagged, not encoded until scale identity is reviewer-confirmed), frost/capsule-shattering incidence, secondary/tertiary raceme sets, primary raceme length/weights, leaf lamina length/width/dry weight, leaf number/shape, main stem length/nodes/dry weight, male flower/petiole lengths, raceme compactness/shape, oil yield computed (kg/ha), ricin/ricinine lab contents, gray mold/root rot resistances, emergence/plate date variants of packed phenology traits (date variables are different scale kinds). Packed flowering/maturity TD methods allow sowing OR emergence origin — pack assumption (mandatory origin declaration) retained for new traits where applicable.",
 "sunflower": "Deferred by cap discipline: leaf blistering/serration/profile/lobes/parenchyma/vein-angle set (chars. 3,4,5,7,8,9), ray-floret attitude/length/width/density (12,14,15,16), disc-floret anthocyanin/colour/pollen (18-22), bract set (23-26), branching-conditional habit/attitude (30,31, varieties with branching only), head shape of seed side (35), seed stripes margin/between/colour (40-42). Char. 27 (inbred height) packed here WITH variety-type scoping alongside packed char. 28 (hybrid/OP) — the pair must never be pooled. Excludes ornamental varieties (TG subject clause).",
 "sugar-beet": "Deferred: root width compared to length ratio (char. 17, Ad. 17 ratio — encodable but cap-deferred; root length/width packed in v1). Protocol scope excludes commercial hybrids (CPVO subject clause) — record variety type per study. All CPVO grouped notes retained verbatim (MS measurements retained alongside per pack unresolved). CO_333 has no Planteome GitHub repo (pack unresolved retained); CO candidates above are workbook variables only.",
 "red-clover": "Deferred: leaf conspicuousness of green colour (char. 9), green intensity after vernalization (char. 11 — packed char. 6 is the without-vernalization counterpart; do not pool regimes), and any chars beyond 19 if present in TG/5/8 table tail (table as printed ends at char. 19 in excerpts read pp.8-14). CO_374 workbook is a 28-variable agronomic subset (curator/publisher unknown per pack unresolved) — all new UPOV traits none-found there except char. 18 node-count related-only note. Grouped ordinal states retained faithfully throughout.",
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
    before_traits = len({r["local_code"][:-len("-trait")] for r in existing if r["kind"] == "trait"})
    before_domains = sorted({d for r in existing if r["kind"] == "trait" for d in (r["details"].get("trait_domains") or [])})
    before_files = len(man["record_files"])
    new_files, added = [], []
    for c in concepts:
        src = srcs[0]
        ids, files = {}, {}
        for kind in ["trait", "method", "scale", "variable"]:
            seq += 1
            seg = src["id"].split("-")[0]
            pfx = seg[:-1] + "1"
            ids[kind] = f"{pfx}-0000-4000-8000-{seq:012d}"
            files[kind] = base / "records" / f"{seq:02d}-{c['slug']}-{kind}.json"
            if files[kind].exists():
                raise SystemExit(f"refusing to overwrite {files[kind]}")

        def rec(kind, label, definition, details):
            s = {"schema_version": "0.1.0", "id": ids[kind], "version": 1, "kind": kind,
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
    rep["validation"]["notes"] = (rep["validation"].get("notes", "") + f" PACK-EXPAND-005 ({DATE}) added {len(concepts)} candidate traits from pack sources (v1 records unchanged); see reports/pack-expansion-005/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-005 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-005", "start_commit": "77745f864cb3b91675adb380be2502b39bd064d8", "crops": {}}
    reg["crops"][pack] = {"before_traits": before_traits, "before_domains": before_domains,
                          "before_records": before_files,
                          "after_traits": before_traits + len(concepts),
                          "after_domains": sorted(set(before_domains) | {d for c in concepts for d in c["domains"]}),
                          "after_records": len(man["record_files"]),
                          "added": added, "dropped_or_deferred": DROPPED.get(pack, "")}
    dump(reg_p, reg)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    if not rep_p.is_file():
        rep_p.write_text("# PACK-EXPAND-005 crop expansion report\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review.\n", encoding="utf-8")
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
