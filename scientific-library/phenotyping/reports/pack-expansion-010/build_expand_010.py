#!/usr/bin/env python3
"""PACK-EXPAND-010 expansion generator (Phase C-2: remaining inspected
screening protocols — nutrient/cold stress, stem-borer/head-bug columns,
spreader-row field basis, within-spike tipping severity).

Usage: python3 build_expand_010.py --crop <pack>

Phase C rule: only concepts with an inspected primary protocol (scale +
sampling + conditions) are encoded; everything else is a recorded gap in
DROPPED. Sources are pack sources already SHA-verified in Waves 8-9
(recomputed 2026-12-15 from retained downloads; see VALIDATION-REPORT):
  rice SES 2013        1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002
  sorghum insects 1992 b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585
  pigeonpea dis. 1981  f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312
  wheat CIMMYT guide   c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9
Groundnut GRD incidence (Equation 1 in Frontiers 2022) is image-rendered
only and could not be text-verified — deferred as a gap, not encoded.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-15"
CREATED_BY = "PACK-EXPAND-010 Phase C-2 advanced screening expansion (agent)"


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
PP_SHA = "f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312"
WH_SHA = "c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9"

CO_NONE = "no candidate verdict asserted in this wave: local CO index carries IDs/classes (and packed-trait reconciliation names) without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review"

CONCEPTS = {
# ---------------- rice (SES 2013 source 1) ----------------
"rice": [
 C("phosphorus-deficiency-ses", "Phosphorus deficiency, relative tillers (rice, SES)",
   "Phosphorus deficiency scored by relative tillering (SES PDef scale 1-9: 80-100% down to 0-19%) at growth stages 2-5, with greenhouse (0.5 ppm vs 10 ppm P culture) and field (25 kg P/ha check) relative-tiller equations as printed.",
   "Score P deficiency by relative tillers at stages 2-5 (SES PDef scale + equations).",
   "At growth stages 2-5 compute relative tillers % — greenhouse: tillers at 0.5 ppm P / tillers at 10 ppm P x100 (and no-P vs 25 kgP/ha field variant as printed) — and score 1 (80-100%) to 9 (0-19%) per SES bands; retain raw % alongside.",
   "tillers at growth stages 2-5 (relative % basis vs P-sufficient check)", ["Relative measure requires its paired P-sufficient check exactly as printed (0.5 vs 10 ppm greenhouse; field equation with 25 kgP/ha) — declare both arms per study; never pool greenhouse with field relatives.", "Nutrient-deficiency screening basis, distinct from packed salt-injury/drought traits."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states (relative tillers %): 1 80-100%; 3 60-79%; 5 40-59%; 7 20-39%; 9 0-19% (SES PDef scale, stages 2-5)."), ["abiotic-stress", "physiology"],
   f"IRRI SES fifth edition (2013), trait 73 Phosphorus Deficiency (PDef) scale + equations, printed p.34. PDF sha256 {RI_SHA}.", stage="growth stages 2-5", anatomy="tillers (relative, P deficiency)", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("zinc-deficiency-ses", "Zinc deficiency score (rice, SES)",
   "Zinc deficiency scored 1-9 (with state 2) at growth stages 2-4 from growth/tillering reduction and leaf discoloration progression (SES trait 73 ZDef).",
   "Score Zn deficiency at stages 2-4 into source states 1,2,3,5,7,9 (SES ZDef).",
   "At growth stages 2-4, score from 1 (near normal, healthy) through 9 (growth ceases, most/all plants dead or dying) per SES state definitions as printed.",
   "plants at growth stages 2-4 (basis per study)", ["Grouped-state wording as printed (states 2 and 4-6/8 bands in SES text recorded in scale description) — encode printed state set exactly.", "Single-nutrient deficiency basis; declare soil/culture Zn context per study."],
   "ordinal", ORD([1, 2, 3, 5, 7, 9], "Source states as printed: 1 growth/tillering nearly normal, healthy; 2 near normal, basal leaves slightly discolored; 3 slight stunting, tillering decreased, some basal leaves brown/yellow; 5 severe retardation, about half leaves brown/yellow; 7 growth ceases, most leaves brown/yellow; 9 almost all plants dead/dying (SES ZDef, stages 2-4)."), ["abiotic-stress", "physiology"],
   f"IRRI SES fifth edition, Zinc Deficiency (ZDef) scale, printed p.35. PDF sha256 {RI_SHA}.", stage="growth stages 2-4", anatomy="whole plant (Zn deficiency)", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("alkali-injury-ses", "Alkali injury (rice, SES, problem soils)",
   "Alkali injury scored 1-9 at growth stages 3-4 against resistant/susceptible checks, alkali-specific symptom wording (leaf discoloration) from the shared Alk/Sal scale (SES traits 70-71).",
   "Score alkali injury into source states 1,3,5,7,9 at stages 3-4 (SES traits 70-71, alkali variants).",
   "At stages 3-4, score alkali injury 1 (near normal) to 9 (almost all dead/dying) using alkali symptom states, with resistant/susceptible checks as printed.",
   "field/greenhouse plots at growth stages 3-4 vs standard checks", ["SES prints ONE shared Alk/Sal scale; this record encodes the ALKALI symptom variants only — salt variants packed in Wave 8 (salt-injury-ses) are a separate concept; never pool salt and alkali scores.", "Field heterogeneity/replication caveat as printed — declare per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states (alkali variants): 1 growth/tillering nearly normal; 3 near normal, some tillering reduction, some leaves discolored; 5 growth/tillering reduced, most leaves discolored, few elongating; 7 growth completely ceases, most leaves dry, some plants dying; 9 almost all plants dead or dying."), ["abiotic-stress"],
   f"IRRI SES fifth edition, traits 70-71 Alkali/Salt Injury (Alk alkali variants), printed p.34. PDF sha256 {RI_SHA}.", stage="growth stages 3-4", anatomy="whole plant", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("cold-tolerance-vegetative-ses", "Cold tolerance, vegetative scale (rice, SES)",
   "Vegetative-stage cold tolerance scored 1-9 (grouped 1-3/4-6/7-9) under 17-18°C±1 exposure (SES Cold Tolerance vegetative scale; distinct temperature/scale from packed seedling 10°C±1 concept).",
   "Score vegetative cold damage (grouped 1-9) at 17-18°C±1 (SES vegetative scale).",
   "Expose vegetative-stage plants at 17-18°C±1 (duration per study declared) and score 1-3 all leaves normal color (tolerant), 4-6 pale green (moderately tolerant) or 7-9 yellowing with stunted growth (sensitive); retain exact score alongside group.",
   "vegetative-stage plants at 17-18°C±1 (exposure per study)", ["VEGETATIVE scale only — seedling (10°C±1, packed Wave 9) and reproductive/booting (17-18°C±1 with fertility criteria, packed below as separate concept) never pooled across stage/temperature."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (grouped as printed): 1-3 all leaves normal color (tolerant); 4-6 pale green leaves (moderately tolerant); 7-9 yellowing of leaves and stunted growth (sensitive) — vegetative scale at 17-18°C±1."), ["abiotic-stress", "physiology"],
   f"IRRI SES fifth edition, Cold Tolerance (Ctol) vegetative scale (Temp 17-18°C±1), printed p.35, trait 75. PDF sha256 {RI_SHA}.", stage="vegetative (17-18°C±1 exposure)", anatomy="leaves/whole plant", co=CO_NONE.replace("CO index", "CO_320 index")),
 C("cold-tolerance-reproductive-ses", "Cold tolerance at booting, reproductive scale (rice, SES)",
   "Reproductive/booting cold tolerance scored 1-9 (grouped) at 17-18°C±1 by heading behaviour and spikelet fertility outcome: normal growth/>70% fertility (tolerant) through reduced height, delayed heading, high sterility <10% fertility (sensitive) (SES reproductive scale).",
   "Score booting cold tolerance (grouped 1-9) at 17-18°C±1 (SES reproductive scale).",
   "Expose at booting to 17-18°C±1 (duration per study declared); score 1-3 normal growth with spikelet fertility >70%, 4-6 heading delay with 11-69% fertility, or 7-9 reduced height/delayed heading/high sterility (<10% fertility); retain exact score and measured fertility % alongside.",
   "booting plants at 17-18°C±1 (fertility % recorded alongside group)", ["REPRODUCTIVE scale only — fertility % here is a cold-exposure OUTCOME under the booting protocol, distinct from packed non-stress spikelet-fertility scale (SES trait 9); never pool.", "Grouped states as printed — retain exact scores/fertility measurements."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (grouped as printed): 1-3 normal growth, spikelet fertility >70% (tolerant); 4-6 heading delay, spikelet fertility 11-69% (moderately tolerant); 7-9 reduced plant height, delayed heading, high sterility (<10%) (sensitive) — reproductive/booting scale at 17-18°C±1."), ["abiotic-stress", "physiology"],
   f"IRRI SES fifth edition, Cold Tolerance (Ctol) reproductive/booting scale (Temp 17-18°C±1), printed p.36. PDF sha256 {RI_SHA}.", stage="booting/reproductive (17-18°C±1 exposure)", anatomy="panicle/spikelet fertility (cold outcome)", co=CO_NONE.replace("CO index", "CO_320 index")),
],
# ---------------- sorghum (insects 1992 source 2) ----------------
"sorghum": [
 C("stem-borer-deadhearts-1992", "Spotted stem borer deadhearts % rating (sorghum screening manual)",
   "Deadhearts from spotted stem borer (Chilo partellus) scored 1-9 on the % deadheart column of Table 3, recorded 3 weeks after artificial infestation (15-20-day plants, 5-7 larvae/whorl) and at 4 and 6 weeks after emergence under natural infestation, with total/symptomatic plant counts (manual Evaluation).",
   "Score deadhearts 1-9 by % (Table 3 deadheart column) per manual timings.",
   "Record total plants and borer-deadheart plants 3 weeks after artificial infestation (or 4 and 6 weeks after emergence naturally); classify % deadhearts into Table 3 bands 1 (<10%) to 9 (>80%) and retain raw % alongside.",
   "plants (artificial 3-wk / natural 4+6-wk timings as printed)", ["Deadheart column ONLY — leaf-feeding (packed Wave 9) and chaffy/broken panicle (packed below) are separate Table 3 columns/stages, never pooled.", "Shoot-fly deadheart interference caveat in manual — declare screening conditions per study."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (Table 3 deadhearts): 1 <10%; 2 10-20%; 3 21-30%; 4 31-40%; 5 41-50%; 6 51-60%; 7 61-70%; 8 71-80%; 9 >80% deadhearts/chaffy-broken panicles column."), ["disease"],
   f"Techniques to Screen Sorghums for Resistance to Insect Pests (ICRISAT manual, 1992), Deadhearts evaluation + Table 3, printed pp.19-20. PDF sha256 {SG_SHA}.", source=2, stage="3 wk after artificial infestation / 4+6 wk natural", anatomy="growing point (deadheart)", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("stem-borer-chaffy-panicles-1992", "Spotted stem borer chaffy/broken panicles rating (sorghum manual)",
   "Chaffy and broken panicles from stem borer scored 1-9 (percent column, Table 3) at crop harvest, recording numbers of partial and complete chaffy panicles and broken panicles with grain mass (manual Evaluation).",
   "Score chaffy/broken panicles 1-9 at harvest (Table 3 percent column).",
   "At crop harvest, count partial/complete chaffy and broken panicles and score 1-9 by Table 3 % bands (same band set as deadheart column), recording grain mass observations as printed.",
   "panicles at harvest (basis per study)", ["Harvest-stage panicle-outcome basis ONLY — never pool with leaf-feeding (Wave 9) or deadheart (above) scores from the same Table 3."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states (Table 3 chaffy/broken panicles %): 1 <10%; 2 10-20%; 3 21-30%; 4 31-40%; 5 41-50%; 6 51-60%; 7 61-70%; 8 71-80%; 9 >80%."), ["disease"],
   f"Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Chaffy Panicles evaluation + Table 3, printed pp.19-20. PDF sha256 {SG_SHA}.", source=2, stage="crop harvest", anatomy="panicle (chaffy/broken)", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("head-bug-grain-damage-1992", "Head bug grain damage rating 1-9 (sorghum manual)",
   "Head-bug (mirid) grain damage rated 1-9 at maturity from grain feeding punctures through shriveling/tanning and visibility outside glumes (manual Grain Damage Rating, Plate 23).",
   "Rate head-bug grain damage 1-9 at maturity (manual scale).",
   "At maturity, rate grain damage 1 (all grains fully developed, few feeding punctures) through 9 (most grains highly shriveled, slightly visible outside glumes) per manual state definitions (Plate 23); note damage is generally higher inside the panicle as printed.",
   "panicles/grain at maturity (visual rating basis per study)", ["Visual grain-damage basis ONLY — head-bug counts (packed below) are a separate exposure measure, never pooled with damage rating.", "Mirid species (Calocoris/Eurystylus complex) and infestation method (headcage/infester row, 10 pairs/panicle half-anthesis optimum as printed) must be declared per study."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states: 1 all grains fully developed with a few feeding punctures; 2 fully developed with feeding punctures; 3 slight tanning/browning; 4 most grains with punctures, few slight shriveling; 5 slight shriveling and browning; 6 >50% shriveling, brown/tanned; 7 most grain highly shriveled, dark coloration; 8 highly shriveled, slightly visible outside glumes; 9 most grains highly shriveled, slightly visible outside glumes (Plate 23)."), ["disease"],
   f"Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Grain Damage Rating + Plate 23, printed pp.41-42. PDF sha256 {SG_SHA}.", source=2, stage="maturity", anatomy="grain (head-bug damage)", co=CO_NONE.replace("CO index", "CO_324 index")),
 C("head-bug-counts-1992", "Head bug counts per panicle (sorghum manual)",
   "Head bugs counted per panicle: five panicles tagged at random at half-anthesis per genotype, sampled 20 days after flowering/infestation in ethyl-acetate/benzene swab bag, total adults + nymphs counted (manual Head Bug Counts).",
   "Count head bugs (adults+nymphs) per tagged panicle at 20 days (manual protocol).",
   "Tag 5 random panicles/genotype at half-anthesis; 20 days after flowering/infestation sample each panicle in a bag with cotton swab soaked in 2 ml ethyl acetate or benzene and count total adults and nymphs.",
   "5 tagged panicles per genotype at 20 days after flowering/infestation", ["Exposure/count basis ONLY — grain damage rating (packed above) is the outcome measure; counts depend on infestation method/stage as printed (half-anthesis optimum, headcage 10 pairs) — declare per study.", "Chemical swab agents as printed in manual (historical protocol) — record actuals per study safety rules."],
   "integer", {"description": "Head bugs (adults+nymphs) per panicle, 20 days after flowering/infestation, 5 tagged panicles (minimum 0).", "minimum": 0}, ["disease"],
   f"Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Head Bug Counts, printed p.41. PDF sha256 {SG_SHA}.", source=2, stage="20 days after flowering/infestation", anatomy="panicle (mirid bugs)", unit="bugs per panicle", co=CO_NONE.replace("CO index", "CO_324 index")),
],
# ---------------- pigeonpea (diseases 1981 source 6, scanned) ----------------
"pigeonpea": [
 C("sterility-mosaic-spreader-reaction-1981", "Sterility mosaic reaction, spreader-row field screening (pigeonpea)",
   "Sterility mosaic reaction under field spreader-row screening (susceptible infector rows planted >=4 months ahead at 10-20 m spacing or infector hedge across/upwind, mite-inoculated at 10-15 days by leaf stapling, test rows between spreaders, indicator susceptible rows every ~10 test rows expected ~100% infection within a month; incidence recorded twice at 30-45 days and maturity), rated on bulletin Table 1 mosaic column.",
   "Rate sterility mosaic 1,3,5,7,9 under spreader-row field screening (Table 1 mosaic column).",
   "Establish spreader/infector rows per bulletin steps (timing/spacing/hedge, leaf-stapling inoculation of 10-15-day spreader seedlings, pruning, no insecticide on infector rows); plant test material between spreaders at normal time with susceptible indicator rows frequent; record incidence at seedling stage (30-45 days after planting) and again at maturity; rate final reaction 1,3,5,7,9 per Table 1 mosaic states.",
   "field test rows between infector rows (indicator-row validation ~100% infection)", ["Field spreader-row basis ONLY — leaf-stapling pot/seedling basis packed in Wave 9 (sterility-mosaic-reaction-1981) is a different transmission setting; never pool the two ratings.", "Rating scale applies to 20-50-plant test lines as printed; interpretation 1 resistant to 9 susceptible as printed. Scanned source read via page images."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states (Table 1 sterility mosaic): 1 no symptoms on any plant; 3 symptoms on 10% or fewer plants; 5 ring spot symptoms on most plants but disappearing with age, no sterility; 7 mild mosaic symptoms on most plants causing partial sterility; 9 severe mosaic on most plants, almost complete sterility."), ["disease"],
   f"Pigeonpea Diseases: Resistance-Screening Techniques (ICRISAT IB 9, 1981), Sterility Mosaic Spreader Rows + Table 1, printed pp.13-14 (scanned PDF read via page images). PDF sha256 {PP_SHA}.", source=6, stage="seedling (30-45 d) + maturity observations", anatomy="leaf/whole plant (mosaic + sterility)", co=CO_NONE.replace("CO index", "CO_341 index")),
],
# ---------------- wheat (CIMMYT guide source 1, Ch.20) ----------------
"wheat": [
 C("spike-tipping-severity-2012", "Spike tipping severity within spike (wheat field guide)",
   "Proportion of each affected spike showing tipping (premature senescence of the upper spike) scored 0-10 in 10% increments using the Fig. 20.2 guide, around mid grain-filling for stress effects or within a few days of an exceptional event, repeated after 7-10 days (Guide Ch. 20 scoring ii; 10 plants/culms per plot, aim 30 per treatment).",
   "Score within-spike tipping severity 0-10 (10% increments) per Guide Fig. 20.2.",
   "For tipped spikes, rate proportion of each spike affected 0 (0%) to 10 (100%) in 10% increments per Fig. 20.2 guide (examples: drought 40% = 4; frost 10% = 1 as printed); time observations around mid grain-filling or within days of event, repeat after 7-10 days, record DAE/stage/cause and calibrate observers.",
   "affected spikes (10 plants/culms per plot sampling; severity per spike)", ["Within-spike severity ONLY — proportion-of-spikes incidence (packed Wave 9, spike-tipping-proportion-2012) is the companion sub-score; never pool incidence with severity.", "Subjective guide-based scoring with observer calibration as printed — record observer(s) per study."],
   "ordinal", ORD([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 0 (0%) to 10 (100%) in increments of 10% — proportion of each spike affected by tipping (Ch. 20 scoring ii, Fig. 20.2 scale 0/2/4/6/8/10 illustrated)."), ["physiology"],
   f"Physiological Breeding II: A Field Guide to Wheat Phenotyping (CIMMYT, 2012), Chapter 20 Spike tipping scoring ii + Fig. 20.2, printed p.114. PDF sha256 {WH_SHA}.", source=1, stage="around mid grain-filling / post-event + 7-10 d", anatomy="spike (tipping severity)", co=CO_NONE.replace("CO index", "CO_321 index")),
],
}

DROPPED = {
 "rice": "Phase C-2 deferred: iron toxicity scale (SES trait 72, inspected — deferred to keep nutrient pair focused on P/Zn + alkali/cold completions), heat tolerance spikelet-fertility scale (overlaps packed spikelet-fertility basis), panicle blast severity formula, virus/MLO and sheath/grain/stem-rot sets, remaining insect set (BPH/WBPH/delphacid/leaffolder/gall midge/etc.), whiteheads stem-borer scale, rodent/bird injury. Alkali packed here completes the Alk/Sal split started with salt in Wave 8 (shared scale, symptom variants only, never pooled).",
 "sorghum": "Deferred: head-bug grain hardness 1-5, floaters % (1000-grain NaNO3 density 1.31), germination % and grain-yield-loss % criteria in manual damage-evaluation section (in-depth-study measures; yield-loss paired infested/noninfested basis not encoded this wave), Eurystylus-specific variant protocols (same headcage family — species must be declared; not duplicated as separate traits), midge/stem-borer trap and rearing methods (exposure production, not traits).",
 "pigeonpea": "Deferred: multiple-disease-resistance combined screening (printed p.13 composite procedure — no single scale, not encoded as one trait), rating scale for >50-plant lines (bulletin states scale differs but does not print it here — gap recorded, not invented). Spreader-row basis now encoded separately from leaf-stapling basis (Wave 9) with never-pool flags.",
 "wheat": "Deferred: vegetative-damage proportion/severity pair (Ch. 20 generic damage recording with cause — no single crop-specific scale beyond guides), lodging angle-class-only and LS-formula-only variants (companion records within packed lodging-proportion concept, Eq. 20.1 inconsistency flagged there), disease scoring Fig. 20.5 (adapted Cobb image; packed rust trait covers).",
 "groundnut": "No Wave-10 additions: GRD incidence % (Frontiers 2022 Equation 1) is image-rendered in the publisher HTML and its formula/numerator could not be text-verified in this wave — deferred as a recorded gap rather than encoding an unverified incidence definition. Severity 1-5 packed in Wave 9 stands. HTP proxy models remain methods context, not traits.",
}

EXPECTED_SHA = {
    "rice": [RI_SHA],
    "sorghum": [SG_SHA],
    "pigeonpea": [PP_SHA],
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
    val["notes"] = (val.get("notes", "") + f" PACK-EXPAND-010 ({DATE}) added {len(concepts)} Phase C-2 candidate traits from inspected protocols (pre-existing records unchanged); see reports/pack-expansion-010/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-010 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-010", "start_commit": "a8b4979196d73602a81d10a5cb37a0cfc8e9ed8a", "crops": {}}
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
        rep_p.write_text("# PACK-EXPAND-010 crop expansion report (Phase C-2)\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. Phase C rule: every concept has an inspected primary protocol (scale + sampling + conditions). All new records are candidates pending independent review. Pre-existing claims audited in reports/pack-expansion-008/CLAIM-AUDIT-008.json (Wave-8 additions marked PACK-EXPAND-008, Wave-9 marked PACK-EXPAND-009).\n", encoding="utf-8")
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
