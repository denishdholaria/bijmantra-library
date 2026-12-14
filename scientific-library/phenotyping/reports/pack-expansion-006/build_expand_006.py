#!/usr/bin/env python3
"""PACK-EXPAND-006 expansion generator (Specialized wave: sugar-kelp).

Usage: python3 build_expand_006.py --crop sugar-kelp

Adds candidate trait->method->scale->variable sets to the sugar-kelp pack,
continuing its ID sequence (next suffix 17). Existing v1 records are never
modified. Manifest, record locks, pack report and ONTOLOGY-CROSSWALK.md
are updated additively.

Source: Sugar Kelp Trait Dictionary CO_360 TD upstream HEAD
(sugar-kelp_TD.csv, main branch), re-fetched 2026-12-14 — SHA-256
bf4ccc240dbe87fef98c181796fac913de27aba55d306e22ff97ca4af376bbb2 MATCHES
the pack locator exactly (29091 bytes, unchanged since 2026-12-12
retrieval). Per roadmap ('growth-stage variants need care; current-method
variants only') and the pack's own unresolved note, Obsolete TD variables
(FW_6M, DMC_6M, BL_3M/6M, BW_3M/6M, SL_3M/6M, M_E_0to1_OBSOLETE,
MGC_M_mg_OBSOLETE) are excluded by design; exactly one current
(Harvest-stage) variable per trait concept is encoded and duplicate-method
variants (e.g. blade width at 10 cm vs widest — packed at widest; subplot
blade count vs plot blade count — packed at plot) are deferred, never
pooled. The TD is the source itself, so crosswalk entries cite the source
variable rows (identity noted, Wave-4/5 TD precedent). TD text
inconsistencies found during inspection (sporophyte-weight plot text
'3 5cm plots'; subplot '1cm subsample') are flagged in assumptions.
No scales are invented.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-14"
CREATED_BY = "PACK-EXPAND-006 specialized (sugar-kelp) expansion (agent)"
SK_SHA = "bf4ccc240dbe87fef98c181796fac913de27aba55d306e22ff97ca4af376bbb2"
SK_URL = "https://raw.githubusercontent.com/Planteome/CO_360-sugar-kelp-traits/main/sugar-kelp_TD.csv (upstream HEAD, retrieved 2026-12-12; re-fetched 2026-12-14 MATCH)"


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


def LOC(vid, vname, tid, tname, mid, mname, sid, sname):
    return (f"Sugar Kelp Trait Dictionary (CO_360 TD, upstream HEAD; {SK_URL}), "
            f"variable {vid} {vname} (trait {tid} {tname}; method {mid} {mname}; scale {sid} {sname}). "
            f"File sha256 {SK_SHA}.")


CONCEPTS = [
 C("stipe-length-td", "Stipe length (sugar kelp, CO_360 TD)",
   "Directly measured stipe length at harvest (CO_360:0000249 SL_M_cm).",
   "Direct measurement of stipe length (CO_360:0000249, method CO_360:0000197).",
   "Directly measure stipe length (cm) at harvest per TD method.",
   "stipes at harvest (direct measurement basis per TD)", ["Current Harvest-stage variable only — obsolete 3-month/6-month stipe-length variants (CO_360:0000027/0000031) excluded by pack design; do not pool growth-stage variants."],
   "continuous", {"description": "Stipe length in cm by direct measurement at harvest (minimum 0).", "minimum": 0}, ["morphology"],
   LOC("CO_360:0000249", "SL_M_cm", "CO_360:0000024", "Stipe length", "CO_360:0000197", "Stipe length - Measurement", "CO_360:0000010", "cm"), stage="Harvest", anatomy="stipe", unit="cm",
   co="source variable itself: CO_360:0000249 SL_M_cm (identity noted; obsolete 3M/6M variants CO_360:0000027/0000031 excluded)"),
 C("stipe-diameter-td", "Stipe diameter (sugar kelp, CO_360 TD)",
   "Directly measured stipe diameter at harvest in mm (CO_360:0000250).",
   "Direct measurement of stipe diameter (CO_360:0000250, method CO_360:0000205).",
   "Directly measure stipe diameter in mm at harvest.",
   "stipes at harvest (direct measurement basis)", ["Measurement position/instrument beyond TD text must be declared per study."],
   "continuous", {"description": "Stipe diameter in mm by direct measurement (minimum 0).", "minimum": 0}, ["morphology"],
   LOC("CO_360:0000250", "SD_M_mm", "CO_360:0000223", "Stipe diameter", "CO_360:0000205", "Stipe diameter - Measurement", "CO_360:0000184", "mm"), stage="Harvest", anatomy="stipe", unit="mm",
   co="source variable itself: CO_360:0000250 SD_M_mm (identity noted)"),
 C("stipe-composition-td", "Stipe composition, hollow/solid (sugar kelp, CO_360 TD)",
   "Stipe composition: hollow (any hollow portion) or solid (completely solid), TD nominal states 0/1 (CO_360:0000251).",
   "Assess stipe composition as hollow or solid (CO_360:0000251, method CO_360:0000206).",
   "Assess stipe composition: hollow if any hollow portion present (0), solid if completely solid (1).",
   "stipes at harvest (assessment basis per TD)", ["Binary composition rule as TD method text ('either hollow if there is any hollow portion, or solid if completely solid') — encode verbatim codes 0/1."],
   "nominal", ORD([0, 1], "TD categories: 0 hollow; 1 solid (stipe composition nominal scale, limits 0-1)."), ["morphology"],
   LOC("CO_360:0000251", "SCO_M_sc", "CO_360:0000224", "Stipe composition", "CO_360:0000206", "Stipe composition - Measurement", "CO_360:0000185", "stipe composition"), stage="Harvest", anatomy="stipe",
   co="source variable itself: CO_360:0000251 SCO_M_sc (identity noted)"),
 C("sporophyte-wet-weight-td", "Sporophyte wet weight (sugar kelp, CO_360 TD)",
   "Wet weight of a single sporophyte in g by direct measurement (CO_360:0000237).",
   "Direct measurement of wet weight of sporophyte (randomly sampled blades or all blades within small plots per TD method text) (CO_360:0000237).",
   "Directly weigh sporophytes wet in g at harvest (sampling basis per TD method).",
   "sporophytes at harvest (random samples / plot individuals per TD method)", ["TD method text plot-size wording ('3 5cm plots' as printed, hyphen/spacing garbled) must be declared exactly per study — do not guess a plot size.", "Wet-weight variant only — dry-weight variant CO_360:0000238 deferred; do not pool fresh/dry weights.", "Trait text says weight of a single sporophyte while method text also covers all blades within plots — record denominator (single vs plot aggregate) per study."],
   "continuous", {"description": "Sporophyte wet weight in g by direct measurement (minimum 0).", "minimum": 0}, ["yield-components"],
   LOC("CO_360:0000237", "SPW_WM_g", "CO_360:0000220", "Sporophyte weight", "CO_360:0000202", "Wet weight of sporophyte - Measurement", "CO_360:0000002", "g"), stage="Harvest", anatomy="sporophyte (whole plant)", unit="g",
   co="source variable itself: CO_360:0000237 SPW_WM_g (identity noted)"),
 C("stipe-weight-td", "Stipe weight (sugar kelp, CO_360 TD)",
   "Directly measured stipe weight in g at harvest (CO_360:0000239).",
   "Direct measurement of stipe weight (CO_360:0000239, method CO_360:0000204).",
   "Directly weigh stipes in g at harvest.",
   "stipes at harvest (direct measurement basis)", ["Fresh/dry basis beyond TD method text must be declared per study (TD method does not state drying for this variable)."],
   "continuous", {"description": "Stipe weight in g by direct measurement (minimum 0).", "minimum": 0}, ["yield-components"],
   LOC("CO_360:0000239", "SW_M_g", "CO_360:0000221", "Stipe weight", "CO_360:0000204", "Stipe weight - Measurement", "CO_360:0000002", "g"), stage="Harvest", anatomy="stipe", unit="g",
   co="source variable itself: CO_360:0000239 SW_M_g (identity noted)"),
 C("plot-wet-weight-td", "Plot wet weight (sugar kelp, CO_360 TD)",
   "Wet weight of all individuals in the entire plot in kg (CO_360:0000274).",
   "Direct measurement of wet weight of the entire plot (CO_360:0000274, method CO_360:0000269).",
   "Harvest entire plot and weigh wet in kg.",
   "entire plot at harvest", ["Wet-weight variant only — dry plot weight CO_360:0000291 deferred; do not pool.", "Plot size/area basis must be declared per study (TD scale kg as printed)."],
   "continuous", {"description": "Whole-plot wet weight in kg (minimum 0).", "minimum": 0}, ["yield-components"],
   LOC("CO_360:0000274", "PTW_WM_kg", "CO_360:0000272", "Plot weight", "CO_360:0000269", "Wet weight of plot - Measurement", "CO_360:0000268", "kg"), stage="Harvest", anatomy="plot (whole-plant yield)", unit="kg",
   co="source variable itself: CO_360:0000274 PTW_WM_kg (identity noted)"),
 C("subplot-wet-weight-td", "Subplot wet weight (sugar kelp, CO_360 TD)",
   "Wet weight of all individuals in a single subplot in g (CO_360:0000275; TD trait text '1cm subsample' as printed).",
   "Direct measurement of wet weight of a subplot subsample (CO_360:0000275, method CO_360:0000270).",
   "Harvest a single subplot subsample and weigh wet in g per TD method.",
   "single subplot subsample at harvest", ["TD texts as printed say '1cm subsample' (trait and method) — likely garbled unit in TD; record actual subsample dimensions per study and do not silently 'correct' to metres.", "Wet variant only — dry subplot weight CO_360:0000276 and combined-subplot weights deferred."],
   "continuous", {"description": "Subplot wet weight in g (minimum 0); subsample dimensions per study (TD '1cm' text flagged).", "minimum": 0}, ["yield-components"],
   LOC("CO_360:0000275", "SPTW_WM_g", "CO_360:0000273", "Subplot weight", "CO_360:0000270", "Wet weight of subplot - Measurement", "CO_360:0000002", "g"), stage="Harvest", anatomy="subplot (yield subsample)", unit="g",
   co="source variable itself: CO_360:0000275 SPTW_WM_g (identity noted)"),
 C("tissue-percent-dry-weight-td", "Tissue sample percent dry weight (sugar kelp, CO_360 TD)",
   "Percent dry weight of a tissue sample computed from its wet/dry tissue masses (CO_360:0000258, TD computation method).",
   "Compute percent dry weight of tissue sample (CO_360:0000258, method CO_360:0000213 Computation).",
   "Weigh tissue sample wet and dry (TD tissue-sample weight variables) and compute dry weight as percent of wet weight; record both masses used.",
   "tissue samples at harvest (wet/dry weighing basis per TD tissue variables)", ["Computation variable as in TD (no derivation record in TD-pack precedent) — record wet/dry input masses per study; TD row gives no explicit formula field, percent definition is dry/wet*100 by trait name.", "Input tissue weight variants (wet CO_360:0000255, towel-dried CO_360:0000256, dry CO_360:0000257) deferred as separate variables; do not substitute towel-dried for wet without labelling."],
   "continuous", {"description": "Tissue-sample percent dry weight in % (TD limits 0-100), computed dry/wet*100 basis to be recorded.", "minimum": 0, "maximum": 100}, ["quality"],
   LOC("CO_360:0000258", "TSPWD_C_%", "CO_360:0000229", "Percent dry weight of tissue sample", "CO_360:0000213", "Percent dry weight of tissue sample - Computation", "CO_360:0000186", "%"), stage="Harvest", anatomy="tissue sample", unit="%",
   co="source variable itself: CO_360:0000258 TSPWD_C_% (identity noted)"),
 C("moisture-content-td", "Moisture content (sugar kelp, CO_360 TD)",
   "Moisture content in percent measured by external feed laboratory named in TD method (New Jersey Feed Labs as printed) (CO_360:0000296).",
   "Determine moisture content (external laboratory per TD method text) (CO_360:0000296, method CO_360:0000294).",
   "Submit tissue samples for moisture-content determination (%) per TD external-lab method; record laboratory/protocol per study.",
   "tissue samples at harvest (external lab assay)", ["TD method text names a specific external laboratory ('Done by New Jersey Feed Labs') — paraphrased as external laboratory; record actual laboratory/method version per study, do not assume current identity.", "Moisture % here complements (does not duplicate) tissue percent-dry-weight computation (packed separately) — record basis for each."],
   "continuous", {"description": "Moisture content in % by external laboratory assay (TD limits 0-100).", "minimum": 0, "maximum": 100}, ["quality"],
   LOC("CO_360:0000296", "MC_M_%", "CO_360:0000295", "Moisture content", "CO_360:0000294", "Moisture content - Measurement", "CO_360:0000186", "%"), stage="Harvest", anatomy="tissue", unit="%",
   co="source variable itself: CO_360:0000296 MC_M_% (identity noted)"),
 C("growth-rate-td", "Growth rate (sugar kelp, CO_360 TD)",
   "Growth rate in cm/day computed at harvest (CO_360:0000035; TD computation method gives no formula field).",
   "Compute growth rate (cm/day) at harvest per TD computation method (CO_360:0000035, method CO_360:0000033).",
   "Compute harvest growth rate in cm/day per TD method; record length measurements and day-count basis used.",
   "plants at harvest (computation inputs per study)", ["TD row contains no Formula — the exact numerator/denominator (which length, which days) MUST be declared per study; do not invent a formula (e.g. length/age) as TD-specified.", "Computation variable — retain input lengths/dates alongside."],
   "continuous", {"description": "Growth rate in cm/day by TD computation at harvest (minimum 0); formula inputs per study (TD row has no formula field).", "minimum": 0}, ["phenology"],
   LOC("CO_360:0000035", "GR_Comp_cmd", "CO_360:0000032", "Growth rate", "CO_360:0000033", "Growth rate - Computation", "CO_360:0000034", "cm/day"), stage="Harvest", anatomy="whole plant", unit="cm/day",
   co="source variable itself: CO_360:0000035 GR_Comp_cmd (identity noted)"),
 C("maturity-percent-td", "Maturity percent at harvest (sugar kelp, CO_360 TD)",
   "Visually estimated percent maturity at harvest in % (current variable CO_360:0000235; obsolete nominal variant excluded).",
   "Visually estimate percent maturity at harvest (CO_360:0000235, method CO_360:0000198 Maturity estimation).",
   "Visually estimate maturity percent at harvest and record % value.",
   "plants/plot at harvest (visual estimation basis)", ["Current %-scale variant only — obsolete nominal maturity variable CO_360:0000039 excluded by pack design; do not pool nominal/% scales.", "Visual estimation basis/criteria beyond TD text must be declared per study."],
   "continuous", {"description": "Visually estimated maturity at harvest in % (TD limits 0-100).", "minimum": 0, "maximum": 100}, ["phenology"],
   LOC("CO_360:0000235", "M_E_0to1", "CO_360:0000036", "Maturity", "CO_360:0000198", "Maturity - Estimation", "CO_360:0000186", "%"), stage="Harvest", anatomy="whole plant", unit="%",
   co="source variable itself: CO_360:0000235 M_E_0to1 (identity noted; obsolete CO_360:0000039 excluded)"),
 C("sori-presence-td", "Presence of sori (sugar kelp, CO_360 TD)",
   "Presence or absence of sori scored 0 absent / 1 present (CO_360:0000253).",
   "Measure/assess presence or absence of sori (CO_360:0000253, method CO_360:0000208).",
   "Assess sori presence on sampled plants/blades: absent (0) or present (1).",
   "plants/blades at harvest (presence basis per TD)", ["Binary 0/1 as TD categories — encode verbatim.", "Sori AREA estimation (CO_360:0000254, sq cm) deferred — presence here must not be converted to area."],
   "nominal", ORD([0, 1], "TD categories: 0 absent; 1 present (0-1 absence/presence scale)."), ["morphology", "reproductive"],
   LOC("CO_360:0000253", "SOP_M_pa", "CO_360:0000226", "Presence of sori", "CO_360:0000208", "Presence of sori - Measurement", "CO_360:0000038", "0-1 Absence/Presence"), stage="Harvest", anatomy="sori (reproductive structures)",
   co="source variable itself: CO_360:0000253 SOP_M_pa (identity noted)"),
]

DROPPED = (
 "Obsolete TD variables excluded by design (pack unresolved + roadmap 'current-method variants only'): "
 "FW_6M_g_OBSOLETE, DMC_6M_g_OBSOLETE, BL_3M/6M_OBSOLETE, BW_3M/6M_OBSOLETE, SL_3M/6M_OBSOLETE, "
 "M_E_0to1_OBSOLETE (nominal maturity), MGC_M_mg_OBSOLETE (duplicate Mg). "
 "Deferred current variants (one-per-concept discipline, never pooled): blade width at 10 cm "
 "(CO_360:0000242; packed trait uses widest-point CO_360:0000245), subplot blade count "
 "(CO_360:0000293; packed trait uses plot count CO_360:0000292), sporophyte dry weight (0000238), "
 "tissue wet/towel-dried/dry weights as standalone variables (0000255-0000257; inputs to packed "
 "percent-dry-weight computation), subplot dry + combined subplot weights (0000276/0000285/0000286), "
 "dry plot weight (0000291), sampled subplot count (0000287), plot length (0000279), "
 "sori area (0000254), fouling presence/area (0000259/0000260), bryozoan/herbivore/white-patch "
 "presence (0000261-0000263), bullations presence without area (0000252, deferred with sori area set). "
 "Chemistry/mineral TD block deferred en bloc (carbohydrate/fiber, protein, lipid, ash %; CHN "
 "C/H/N mg; ~25 mineral contents Li..I mg at Harvest) — lab-assay traits for a future chemistry "
 "wave with assay-protocol review, not encoded here. Fresh weight (FW) and dry matter content (DMC) "
 "exist only as obsolete 6-month variables in this TD — no current-method variable encoded; "
 "plot/subplot wet+dry weights packed here cover yield mass instead."
)


def main():
    pack = "sugar-kelp"
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    srcs = [load(base / rel) for rel in man["source_files"]]
    existing = [load(base / rel) for rel in man["record_files"]]
    seq = max(int(r["id"].split("-")[-1]) for r in existing)
    taxon = man.get("taxon_scientific_name")
    namespace = existing[0]["namespace"]
    concepts = CONCEPTS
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
    rep["validation"]["notes"] = (rep["validation"].get("notes", "") + f" PACK-EXPAND-006 ({DATE}) added {len(concepts)} candidate traits from pack sources (v1 records unchanged); see reports/pack-expansion-006/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-006 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. The pack source is the CO_360 TD itself, so entries cite the source variable rows (identity noted, following Wave-4/5 TD precedent); no external mapping or equivalence is claimed. Obsolete TD variables remain excluded by design.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = {"mission": "PACK-EXPAND-006", "start_commit": "697c2788d380d7d4f15904ed8661a716baf5bc5f",
           "worktree_note": "Executed in isolated detached worktree at origin/main because the shared session worktree was occupied by the concurrent GSS-012 branch (research/gss-012-regulatory-currentness, PR #66); commits pushed as HEAD:main from the isolated worktree. The GSS branch/worktree was not modified.",
           "crops": {pack: {"before_traits": before_traits, "before_domains": before_domains,
                          "before_records": before_files,
                          "after_traits": before_traits + len(concepts),
                          "after_domains": sorted(set(before_domains) | {d for c in concepts for d in c["domains"]}),
                          "after_records": len(man["record_files"]),
                          "added": added, "dropped_or_deferred": DROPPED}}}
    dump(reg_p, reg)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    rep_p.write_text("# PACK-EXPAND-006 crop expansion report\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review.\n", encoding="utf-8")
    sec = [f"\n## sugar-kelp (+{len(concepts)} traits: {before_traits} → {before_traits + len(concepts)})", ""]
    for c in concepts:
        sec.append(f"- **{c['label']}** — `{c['slug']}` · locator: {c['locator']} · domains: {', '.join(c['domains'])}")
    sec += ["", f"Dropped/deferred: {DROPPED}", ""]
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
