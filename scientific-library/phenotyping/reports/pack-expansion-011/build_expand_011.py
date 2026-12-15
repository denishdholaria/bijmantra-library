#!/usr/bin/env python3
"""PACK-EXPAND-011 expansion generator (barley full-manual completion).

Usage: python3 build_expand_011.py --crop barley

Wave 3 bounded barley at 9 traits because the KEY booklet (pack source 1)
contains no more state-bearing descriptors. This mission retrieves the
full upstream manual the key booklet is based on — IPGRI Descriptors for
Barley (1994), CGSpace 10568/73325 family — adds it as pack source 2, and
encodes seven further characterization descriptors with their printed
states/sampling. Existing records never modified.

Sources (SHA-256 computed 2026-12-15 on retrieved bytes):
  key booklet 2009/2010  ff632a9cafda895eb7d71ca0e7c10323a2af7300ec5b0ba9366291ad2c0ab8ee (pack source 1; re-verified MATCH)
  barley manual 1994     c921fa2d25e4d1be3f98d8afd4aff40b1e6530427ba89619b7cfc24d68fa9b65 (NEW pack source 2, scanned; page-image read)
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-15"
CREATED_BY = "PACK-EXPAND-011 barley full-manual completion (agent)"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha_bytes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def C(slug, label, trait_def, method_def, procedure, sampling, assumptions, scale_type, domain, domains, locator, source=2, stage=None, anatomy=None, unit=None, co=None):
    return dict(slug=slug, label=label, trait_def=trait_def, method_def=method_def, procedure=procedure,
                sampling=sampling, assumptions=assumptions, scale_type=scale_type, domain=domain,
                domains=domains, locator=locator, source=source, stage=stage, anatomy=anatomy, unit=unit, co=co)


def ORD(vals, desc):
    return {"description": desc, "allowed_values": vals}


BA_SHA = "c921fa2d25e4d1be3f98d8afd4aff40b1e6530427ba89619b7cfc24d68fa9b65"
CO_NONE = "no candidate verdict asserted in this wave: local CO_323 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review"

CONCEPTS = {
"barley": [
 C("growth-habit-1994", "Growth habit (barley, IPGRI descriptors)",
   "Growth habit scored prostrate/intermediate/erect (descriptor 7.1.2, Fig. 3), subject to environmental factors as printed.",
   "Score growth habit into source states 3,5,7 per Fig. 3 (descriptor 7.1.2).",
   "Score habit as prostrate (3), intermediate (5) or erect (7) per Fig. 3; record environmental context per study.",
   "plants (figure basis per study)", ["Manual warns trait is subject to environmental factors — declare environment per study.", "Distinct from packed growth-class/seasonality (7.1.1). Scanned manual read via page images."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 prostrate; 5 intermediate; 7 erect (growth habit, Fig. 3)."), ["morphology"],
   f"IPGRI Descriptors for Barley (Hordeum vulgare L.) (1994), descriptor 7.1.2 + Fig. 3, printed p.29 (scanned PDF read via page images). PDF sha256 {BA_SHA}.", anatomy="whole plant (habit)", co=CO_NONE),
 C("days-to-flowering-1994", "Days to flowering (barley, IPGRI descriptors)",
   "Days from sowing to when 50% of plants have started flowering; in dryland areas when planting in dry soils, counted from the first day of rainfall or irrigation sufficient for germination (descriptor 7.2.2). Resolves the pack unresolved item that heading time was absent from the key booklet.",
   "Count days to 50% flowering started (descriptor 7.2.2, dryland origin rule as printed).",
   "Count days from sowing (dryland: from first sufficient rain/irrigation for germination, as printed) until 50% of plants have started flowering; declare origin per study.",
   "plot plants (50% threshold), single sowing", ["Origin (sowing vs first sufficient rain/irrigation) MUST be declared per study — source-prescribed alternative origins, never pooled.", "Temperature-photoperiod interaction caveat as printed. This manual descriptor supersedes the Wave-3 recorded gap (heading time absent from key booklet)."],
   "integer", {"description": "Days from sowing (or first sufficient rain/irrigation in dryland planting) to 50% plants started flowering (minimum 0).", "minimum": 0}, ["phenology"],
   f"IPGRI Descriptors for Barley (1994), descriptor 7.2.2 Days to flowering, printed p.30 (page-image reading). PDF sha256 {BA_SHA}.", stage="50% plants started flowering", anatomy="whole plant", unit="days", co=CO_NONE),
 C("spike-density-1994", "Spike density (barley, IPGRI descriptors)",
   "Spike density subjectively observed as lax/intermediate/dense (descriptor 7.2.4, Fig. 4, states 3/5/7).",
   "Score spike density into source states 3,5,7 per Fig. 4 (descriptor 7.2.4).",
   "Score spike density as lax (3), intermediate (5) or dense (7) per Fig. 4 (manual states this is a subjective observation).",
   "spikes (figure/subjective basis per study)", ["Subjective scoring as printed — record observer/basis per study."],
   "ordinal", ORD([3, 5, 7], "Source states: 3 lax; 5 intermediate; 7 dense (spike density, Fig. 4)."), ["morphology"],
   f"IPGRI Descriptors for Barley (1994), descriptor 7.2.4 + Fig. 4, printed p.31 (page-image reading). PDF sha256 {BA_SHA}.", anatomy="spike", co=CO_NONE),
 C("spikelet-groups-per-spike-1994", "Number of spikelet groups per spike (barley, IPGRI descriptors)",
   "Number of spikelet groups (triplets) per spike, average of five typical spikes selected from a growing accession (descriptor 7.2.5; trait subject to fertility and photoperiod factors as printed).",
   "Average spikelet-group count over five typical spikes (descriptor 7.2.5).",
   "From a growing accession, select five typical spikes and average their spikelet-group (triplet) counts.",
   "5 typical spikes from a growing accession (mean basis)", ["Five-typical-spike sampling is descriptor-prescribed — 'typical' selection per study must be declared.", "Fertility/photoperiod dependence caveat as printed. Distinct from packed row-number concept (7.2.3 lateral floret fertility classes)."],
   "continuous", {"description": "Mean spikelet groups (triplets) per spike over five typical spikes (minimum 0).", "minimum": 0}, ["yield-components", "reproductive"],
   f"IPGRI Descriptors for Barley (1994), descriptor 7.2.5, printed p.31 (page-image reading). PDF sha256 {BA_SHA}.", anatomy="spike (spikelet groups)", unit="groups per spike", co=CO_NONE),
 C("glume-colour-1994", "Glume colour (barley, IPGRI descriptors)",
   "Glume colour: white, yellow, brown or black (descriptor 7.2.9).",
   "Classify glume colour into source states 1-4 (descriptor 7.2.9).",
   "Classify glume colour as white (1), yellow (2), brown (3) or black (4).",
   "glumes (basis per study)", ["Morphology only — glume-and-glume-awn length descriptor (7.2.8, Fig. 7) deferred separately."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 white; 2 yellow; 3 brown; 4 black (glume colour)."), ["morphology", "quality"],
   f"IPGRI Descriptors for Barley (1994), descriptor 7.2.9, printed p.33 (page-image reading). PDF sha256 {BA_SHA}.", anatomy="glume", co=CO_NONE),
 C("kernel-plumpness-1994", "Kernel plumpness % (barley, IPGRI descriptors)",
   "Percentage of kernels remaining on a 2.38 mm slotted screen (descriptor 7.3.2).",
   "Record % kernels retained on 2.38 mm slotted screen (descriptor 7.3.2).",
   "Screen a kernel sample on a 2.38 mm slotted screen and record percentage remaining (sample size per study declared).",
   "kernel samples (2.38 mm screen basis per study)", ["Screen aperture is descriptor-prescribed — declare sample size/counting rule per study (descriptor gives % and aperture only)."],
   "continuous", {"description": "Percentage of kernels remaining on 2.38 mm slotted screen (0-100).", "minimum": 0, "maximum": 100}, ["seed", "quality"],
   f"IPGRI Descriptors for Barley (1994), descriptor 7.3.2 Kernel plumpness, printed p.36 (page-image reading). PDF sha256 {BA_SHA}.", anatomy="kernel", unit="%", co=CO_NONE),
 C("thousand-kernel-weight-1994", "1000-kernel weight (barley, IPGRI descriptors)",
   "1000-kernel weight in g, converted from weighing a lot of 250 kernels or more (descriptor 7.3.6).",
   "Weigh >=250 kernels and convert to 1000-kernel weight in g (descriptor 7.3.6).",
   "Weigh a lot of 250 kernels or more and convert the mass to 1000-kernel weight (g); record lot size/count per study.",
   "kernel lots of >=250 kernels (converted to 1000-kernel basis)", ["Environment-dependent trait caveat as printed — declare environment per study.", "Moisture basis not stated in descriptor — declare per study, never assume."],
   "continuous", {"description": "1000-kernel weight in g converted from weighing >=250 kernels (minimum 0); moisture basis per study.", "minimum": 0}, ["seed", "yield-components"],
   f"IPGRI Descriptors for Barley (1994), descriptor 7.3.6 1000-kernel weight, printed p.37 (page-image reading). PDF sha256 {BA_SHA}.", anatomy="kernel", unit="g", co=CO_NONE),
],
}

DROPPED = {
 "barley": "Deferred from the 1994 manual: stem pigmentation immature 7.1.4, auricle pigmentation 7.1.5 (very subject to environmental factors as printed), photoperiod sensitivity 7.2.1, glume and glume awn length classes 7.2.8 (Fig. 7, encodable, cap-deferred), lemma type 7.2.10 (Fig. 8), awn colour on fresh seeds 7.2.11, grain (pericarp) colour 7.3.4, protein content 8.1.1 and lysine/protein ratio 8.1.2 (lab assays; protein basis conversion factor N x 6.25 or N x 5.6 must be indicated — deferred lab decision), specific gravity/test weight 8.1.3 (grouped by population sigma classes light/medium/heavy — reference population undefined in manual, deferred rather than encoded ambiguously). Chapters 9 (abiotic) and 10 (biotic) list stresses/organisms under a generic 1-9 susceptibility scale with mostly heading-only entries (e.g. 9.1.1 reproductive susceptibility 'measured as reduction in seed set' with no temperature/duration protocol) — recorded gaps under the Phase C rule, not encoded. Key-booklet source 1 re-verified SHA MATCH this wave; packed 9 traits untouched.",
}

BARLEY_NEW_SOURCE = {
    "title": "Descriptors for barley (Hordeum vulgare L.)",
    "publisher": "IPGRI",
    "url": "https://cgspace.cgiar.org/server/api/core/bitstreams/606e9449-6bd9-4d69-b82b-d8225e028aec/content",
    "source_type": "original-publication",
    "accessed_date": DATE,
    "evidence_locator": "IPGRI Descriptors for Barley (1994), 46 pp. Characterization descriptors 7.1.2, 7.2.2, 7.2.4, 7.2.5, 7.2.9, 7.3.2, 7.3.6 used by PACK-EXPAND-011. PDF sha256 " + BA_SHA + " (CGSpace, scanned; read via page images).",
    "licence_status": "unverified",
    "redistribution_allowed": False,
    "release": "1994",
    "sha256": BA_SHA,
    "notes": "Retrieved 2026-12-15 for PACK-EXPAND-011 full-manual completion. Upstream full manual for the key booklet (pack source 1, based on IPGRI 1994 numbering); key booklet SHA re-verified MATCH this wave.",
}


def ensure_barley_source(base, man):
    if any("Descriptors for barley" in load(base / rel).get("title", "") for rel in man["source_files"]):
        return man
    first = load(base / man["source_files"][0])
    prefix = first["id"][: first["id"].rfind("-") + 1]
    n = len(man["source_files"]) + 1
    src = {"id": f"{prefix}{n:012d}", **BARLEY_NEW_SOURCE}
    rel = f"sources/{n:02d}-source.json"
    dump(base / rel, src)
    man["source_files"].append(rel)
    dump(base / "manifest.json", man)
    print("barley: added new source", rel, src["id"])
    return man


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crop", required=True, choices=sorted(CONCEPTS))
    a = ap.parse_args()
    pack = a.crop
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    man = ensure_barley_source(base, man)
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
    # Resolve the Wave-3 unresolved item: heading time IS in the full manual (7.2.2).
    rep["unresolved"] = [u for u in (rep.get("unresolved") or [])
                         if "Heading-time descriptor is not in the key booklet" not in u]
    val = rep.setdefault("validation", {})
    val["notes"] = (val.get("notes", "") + f" PACK-EXPAND-011 ({DATE}) added {len(concepts)} candidate traits from the full IPGRI barley manual 1994 (new source 2; heading-time unresolved item resolved by descriptor 7.2.2); pre-existing records unchanged; see reports/pack-expansion-011/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-011 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-011", "start_commit": "7d5441f445e87fdc48d6d82b6989120c241ae886", "crops": {}}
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
        rep_p.write_text("# PACK-EXPAND-011 crop expansion report (barley full-manual completion)\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review. Pre-existing claims audited in Wave-4/HARDEN-002 (barley is a Wave-4 matrix pack).\n", encoding="utf-8")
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
