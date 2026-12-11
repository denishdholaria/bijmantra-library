#!/usr/bin/env python3
"""Missions 038-041 — domain evidence profiles (phenology, yield/mass,
pathology-stress-nutrition, taxonomy). Profiles cite exact records resolved
through the M035 index; attributes distinguish source wording from agent
inference. No original record is modified. Verdicts feed M042.
"""
from __future__ import annotations

def M(crop, code, version=1):
    return {"crop": crop, "local_code": code, "version": version}

# Each case: members + explicit pair verdicts. Verdict vocabulary aligns with M042.
CASES = [
 # ---- M038 phenology ----
 dict(id="038-P1", mission="038", title="Wheat GS55 heading vs GS61 anthesis",
      members=[M("wheat", "heading-gs55-variable"), M("wheat", "anthesis-gs61-variable")],
      attrs={"event": "heading (GS55) vs first anthesis (GS61) — distinct developmental events"},
      pairs={("heading-gs55-variable", "anthesis-gs61-variable"): "different_endpoint"}),
 dict(id="038-P2", mission="038", title="Maize anthesis vs silking",
      members=[M("maize", "anthesis-50-variable"), M("maize", "silking-50-variable")],
      attrs={"event": "pollen-shed anthesis vs silk emergence; ASI is derived difference, not a primary event"},
      pairs={("anthesis-50-variable", "silking-50-variable"): "different_endpoint"}),
 dict(id="038-P3", mission="038", title="Pearl millet stigma emergence vs pollen shedding",
      members=[M("pearl-millet", "first-stigma-emergence"), M("pearl-millet", "onset-of-pollen-shedding")],
      attrs={"event": "female stigma emergence vs male pollen-shed onset in protogynous crop"},
      pairs={("first-stigma-emergence", "onset-of-pollen-shedding"): "different_endpoint"}),
 dict(id="038-P4", mission="038", title="Finger millet ear emergence vs main-ear maturity",
      members=[M("finger-millet", "fifty-percent-main-ear-emergence-variable"), M("finger-millet", "days-to-main-ear-maturity")],
      attrs={"event": "ear emergence on main tillers vs days to main-ear maturity"},
      pairs={("fifty-percent-main-ear-emergence-variable", "days-to-main-ear-maturity"): "different_endpoint"}),
 dict(id="038-P5", mission="038", title="Cotton %plants first open boll vs %bolls opened",
      members=[M("cotton", "half-plants-first-open-boll"), M("cotton", "open-bolls-sampled-section")],
      attrs={"denominator": "plants reaching first open boll vs bolls opened in sampled section — plant-level vs organ-level percentages"},
      pairs={("half-plants-first-open-boll", "open-bolls-sampled-section"): "different_endpoint"}),
 dict(id="038-P6", mission="038", title="Soybean R1 flowering criterion",
      members=[M("soybean", "days-to-flowering-r1-1984-variable")],
      attrs={"event": "planting to 50% of plants with at least one open flower (R1); UPOV 10% criterion is a different threshold (not encoded)"},
      pairs={}, reviewer_needed="soybean phenology reviewer to confirm R1-stage locking"),
 dict(id="038-P7", mission="038", title="Millet flowering time-origins differ",
      members=[M("foxtail-millet", "days-to-fifty-percent-flowering-2023-variable"),
               M("little-millet", "days-to-fifty-percent-flowering-2021-variable"),
               M("kodo-millet", "days-to-flowering-1983-variable"),
               M("proso-millet", "days-to-flowering-1985-variable"),
               M("barnyard-millet", "days-to-flowering-1983-variable")],
      attrs={"time_origin": "foxtail2023=sowing; kodo/barnyard/proso=sowing OR first rain; little2021=day-zero unstated; foxtail growth-habit stage wording 'flowering/heading' preserved uninterpreted"},
      pairs={("days-to-fifty-percent-flowering-2023-variable", "days-to-flowering-1983-variable"): "incompatible_scale",
             ("days-to-fifty-percent-flowering-2021-variable", "days-to-flowering-1985-variable"): "unknown"}),
 # ---- M039 yield & mass ----
 dict(id="039-Y1", mission="039", title="Yield denominators: area vs plant bases",
      members=[M("pearl-millet", "grain-yield-per-area"), M("finger-millet", "grain-yield-five-plant-mean"),
               M("sorghum", "grain-yield-per-plant-ten-2021")],
      attrs={"denominator": "per-area vs five-plant mean vs per-plant (ten plants) — no conversion without plant density"},
      pairs={("grain-yield-per-area", "grain-yield-five-plant-mean"): "incompatible_scale",
             ("grain-yield-per-area", "grain-yield-per-plant-ten-2021"): "incompatible_scale",
             ("grain-yield-five-plant-mean", "grain-yield-per-plant-ten-2021"): "incompatible_scale"}),
 dict(id="039-Y2", mission="039", title="Cotton lint yield vs seed yield",
      members=[M("cotton", "lint-yield"), M("cotton", "seed-yield")],
      attrs={"endpoint": "lint output vs seed-cotton output are different products"},
      pairs={("lint-yield", "seed-yield"): "different_endpoint"}),
 dict(id="039-Y3", mission="039", title="Groundnut cohort vs whole-structure accounting",
      members=[M("groundnut", "tagged-flower-to-peg-2022-variable"), M("groundnut", "whole-structure-peg-to-pod-2013-variable")],
      attrs={"denominator": "tagged flower/peg cohort vs whole-structure accounting"},
      pairs={("tagged-flower-to-peg-2022-variable", "whole-structure-peg-to-pod-2013-variable"): "different_endpoint"}),
 dict(id="039-M1", mission="039", title="100-seed vs 1000-seed mass at 12% moisture",
      members=[M("sorghum", "hundred-seed-mass-twelve-percent"), M("pearl-millet", "thousand-seed-weight-twelve-percent")],
      attrs={"transform_spec": "directional x10 (100->1000 seeds) ONLY if 12% moisture basis and assay match originals; never auto-applied"},
      pairs={("hundred-seed-mass-twelve-percent", "thousand-seed-weight-twelve-percent"): "conditionally_comparable_unapproved"}),
 dict(id="039-M2", mission="039", title="Soybean 13-15% moisture vs millet 12% mass",
      members=[M("soybean", "hundred-seed-weight-1984-variable"), M("sorghum", "hundred-seed-mass-twelve-percent")],
      attrs={"moisture_basis": "13-15% (soybean 1984) vs 12% (sorghum) — different declared bases"},
      pairs={("hundred-seed-weight-1984-variable", "hundred-seed-mass-twelve-percent"): "incompatible_scale"}),
 dict(id="039-M3", mission="039", title="Little millet 100-seed weight moisture unstated",
      members=[M("little-millet", "hundred-seed-weight-2021-variable")],
      attrs={"moisture_basis": "not stated in Vetriventhan et al. 2021 application — conversion blocked"},
      pairs={}, reviewer_needed="confirm moisture basis from IBPGR 1985 item text"),
 dict(id="039-M4", mission="039", title="Sesame dehiscence category vs seed-loss percentage",
      members=[M("sesame", "capsule-dehiscence-2004-variable")],
      attrs={"scale": "ripening dehiscence phenotype class (1/2/3), NOT a mechanically measured loss %"},
      pairs={}, reviewer_needed="any loss-% claim needs separate denominator/threshing evidence"),
 # ---- M040 disease / stress / nutrition ----
 dict(id="040-D1", mission="040", title="Finger millet blast 2012 vs 2013",
      members=[M("finger-millet", "neck-blast-lesion-class-2012-variable", 1),
               M("finger-millet", "neck-blast-lesion-class-2012-variable", 2),
               M("finger-millet", "finger-blast-visual-florets-2013-variable", 1)],
      attrs={"scale": "2012 ordinal lesion class (v1/v2 preserved) vs 2013 floret visual %; 2012 denominator unresolved (M019 R1)"},
      pairs={("neck-blast-lesion-class-2012-variable", "finger-blast-visual-florets-2013-variable"): "incompatible_scale"},
      reviewer_needed="plant pathologist: 2012 full Methods (stage + denominator)"),
 dict(id="040-D2", mission="040", title="Rice leaf blast vs wheat Cobb rust",
      members=[M("rice", "leaf-blast"), M("wheat", "rust-severity-cobb-variable")],
      attrs={"pathogen_organ": "different pathogens/organs; ordinal SES-type vs Cobb percent scales"},
      pairs={("leaf-blast", "rust-severity-cobb-variable"): "different_endpoint"}),
 dict(id="040-S1", mission="040", title="Drought injury vs recovery vs stay-green vs canopy temperature",
      members=[M("rice", "variable-drought-rolling"), M("rice", "variable-drought-recovery"),
               M("sorghum", "postflowering-green-leaf-area-duration"), M("wheat", "canopy-temperature-variable")],
      attrs={"endpoint": "injury score, recovery score, green-area duration and temperature proxy are distinct endpoints"},
      pairs={("variable-drought-rolling", "variable-drought-recovery"): "different_endpoint",
             ("postflowering-green-leaf-area-duration", "canopy-temperature-variable"): "different_endpoint",
             ("variable-drought-rolling", "postflowering-green-leaf-area-duration"): "different_endpoint"}),
 dict(id="040-N1", mission="040", title="Iron concentration vs bioaccessibility proxy",
      members=[M("finger-millet", "grain-iron-concentration", 1), M("finger-millet", "mineral-bioaccessibility", 1)],
      attrs={"endpoint": "concentration != phytate ratio != in-vitro bioaccessibility proxy != human absorption (M019 R2)"},
      pairs={("grain-iron-concentration", "mineral-bioaccessibility"): "different_endpoint"},
      reviewer_needed="analytical/nutrition scientist + full 2012 dialysis method"),
 dict(id="040-N2", mission="040", title="Grain Fe: FM concentration vs pearl XRF",
      members=[M("finger-millet", "grain-iron-concentration", 1), M("pearl-millet", "grain-iron-by-xray-fluorescence-variable")],
      attrs={"conditions": "comparable only if dry-weight basis and assay calibration/QC in originals agree"},
      pairs={("grain-iron-concentration", "grain-iron-by-xray-fluorescence-variable"): "conditionally_comparable_unapproved"}),
 # ---- M041 taxonomy (pack-level; tested via index packs) ----
 dict(id="041-T1", mission="041", title="Barnyard genus scope (IBPGR 1983, four taxa)",
      members=[M("barnyard-millet", "days-to-flowering-1983-variable")],
      attrs={"taxon_scope": "Echinochloa spp. sensu IBPGR 1983 (E. colona/crus-galli/frumentacea/utilis) — genus-level only; species transfer requires reviewer-evidenced applicability"},
      pairs={}, reviewer_needed="Echinochloa taxonomist ruling on species packs"),
 dict(id="041-T2", mission="041", title="Indian mustard is B. juncea only",
      members=[M("indian-mustard", "flowering-time-band-juncea-variable")],
      attrs={"taxon_scope": "Brassica juncea bands only; B. carinata/rapa/napus have separate guidelines and different bands — no juncea record may be read as napus/carinata"},
      pairs={}, reviewer_needed="Brassica specialist to commission separate species packs if wanted"),
 dict(id="041-T3", mission="041", title="Foxtail scoped to Setaria italica",
      members=[M("foxtail-millet", "days-to-fifty-percent-flowering-2023-variable")],
      attrs={"taxon_scope": "2023 list also covers S. pumila; records scoped to S. italica only; no S. viridis transfer"},
      pairs={}, reviewer_needed="millet reviewer to confirm italica-only scoping"),
 dict(id="041-T4", mission="041", title="Little vs proso Panicum despite shared 1985 manual",
      members=[M("little-millet", "days-to-fifty-percent-flowering-2021-variable"),
               M("proso-millet", "days-to-flowering-1985-variable")],
      attrs={"taxon_scope": "P. sumatrense (2021 application) vs P. miliaceum (1985 list) — shared manual does not imply shared measurements"},
      pairs={("days-to-fifty-percent-flowering-2021-variable", "days-to-flowering-1985-variable"): "unknown"}),
]

def resolve_case(index, case):
    """Resolve every member to a real indexed record (fail if any missing)."""
    from index import find_by_code
    out = []
    for m in case["members"]:
        e = find_by_code(index, m["crop"], m["local_code"], m["version"])
        out.append({**m, "id": e["id"], "kind": e["kind"], "label": e["label"],
                    "evidence_locator": e["evidence_locator"], "taxon": e["taxon"]})
    return {"id": case["id"], "mission": case["mission"], "title": case["title"],
            "attrs": case.get("attrs", {}), "reviewer_needed": case.get("reviewer_needed"),
            "members": out,
            "pairs": [{"a": a, "b": b, "verdict": v} for (a, b), v in case.get("pairs", {}).items()]}

def resolve_all(index):
    return [resolve_case(index, c) for c in CASES]

def pair_verdict(a_code, b_code):
    """Explicit profile verdict for a local-code pair, else None (unknown)."""
    for c in CASES:
        for (x, y), v in c.get("pairs", {}).items():
            if {x, y} == {a_code, b_code}:
                return v
    return None

def taxon_scopes(index):
    return [{"crop": p["crop"], "pack_id": p["pack_id"], "taxon": p["taxon"], "status": p["status"]}
            for p in index["packs"]]
