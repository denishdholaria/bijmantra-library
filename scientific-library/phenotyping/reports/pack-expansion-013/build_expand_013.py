#!/usr/bin/env python3
"""PACK-EXPAND-013 expansion generator (cassava Fukuda completion).

Usage: python3 build_expand_013.py --crop cassava

Wave 2 bounded cassava at 10 distinct trait slugs because the Fukuda et al.
2010 descriptor book (pack source 2, CGSpace 10568/88053) could not be
re-fetched then (Limited Access). The identical PDF (SHA-256 matches pack
locators exactly) is now openly retrievable via the CassavaBase copy;
this mission reads it directly and encodes six further descriptors.
CGSpace itself still lists the item Limited Access with no accessible
bitstream bundles — retrieval route is recorded in every locator.
Existing records never modified; no new source added (source 2 exists).

Source SHA-256 computed 2026-12-15 on retrieved bytes:
  cassava key booklet   f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759 (pack source 1; re-verified MATCH)
  Fukuda et al. 2010     314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1 (pack source 2, via CassavaBase open copy)
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-15"
CREATED_BY = "PACK-EXPAND-013 cassava Fukuda completion (agent)"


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


BA_SHA = "314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1"
CO_NONE = "no candidate verdict asserted in this wave: local CO_334 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review"

CONCEPTS = {
"cassava": [
 C("petiole-color-fukuda2010", "Petiole colour (cassava, Fukuda descriptors)",
   "Petiole colour scored on a mid-height leaf, most frequent occurrence, intermediate states allowed: yellowish-green, green, reddish-green, greenish-red, red or purple (descriptor 5, six months after planting).",
   "Classify petiole colour of mid-height leaf into source states 1,2,3,5,7,9 (descriptor 5).",
   "On a leaf taken from mid-height position, record most frequent petiole colour (yellowish-green 1, green 2, reddish-green 3, greenish-red 5, red 7, purple 9; intermediates allowed as printed).",
   "mid-height leaves at six months after planting (most-frequent basis)", ["Scoring stage (six months) and leaf position are descriptor-prescribed — declare per study.", "Intermediate states explicitly allowed by descriptor — record exact state used."],
   "ordinal", ORD([1, 2, 3, 5, 7, 9], "Source states: 1 yellowish-green; 2 green; 3 reddish-green; 5 greenish-red; 7 red; 9 purple (petiole colour, intermediates allowed)."), ["morphology"],
   f"Fukuda et al. (2010, IITA) Selected morphological and agronomic descriptors for the characterization of cassava, descriptor 5 Petiole color, printed p.2 (CGSpace 10568/88053 Limited Access; identical PDF via CassavaBase open copy). PDF sha256 {BA_SHA}.", anatomy="petiole", co=CO_NONE),
 C("central-leaflet-shape-fukuda2010", "Shape of central leaflet (cassava, Fukuda descriptors)",
   "Shape of central leaflet of a mid-height leaf, most frequent occurrence: ovoid through linear-hostatilobalate (descriptor 4, six months, Fig. shapes 1-10).",
   "Classify central leaflet shape into source states 1-10 (descriptor 4).",
   "On a mid-height leaf, record most frequent central-leaflet shape (ovoid 1, elliptic-lanceolate 2, obovate-lanceolate 3, oblong-lanceolate 4, lanceolate 5, straight or linear 6, pandurate 7, linear-piramidal 8 [sic], linear-pandurate 9, linear-hostatilobalate 10 [sic]) per descriptor figure.",
   "mid-height leaves at six months after planting (most-frequent basis)", ["Figure-based states as printed including source spellings for states 8/10 retained verbatim — flag for reviewer, do not silently correct.", "Leaf-lobe number/length/width/ratio descriptors (7-10) deferred separately."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 1 ovoid; 2 elliptic-lanceolate; 3 obovate-lanceolate; 4 oblong-lanceolate; 5 lanceolate; 6 straight or linear; 7 pandurate; 8 linear-piramidal (as printed); 9 linear-pandurate; 10 linear-hostatilobalate (as printed)."), ["morphology"],
   f"Fukuda et al. (2010) descriptor 4 Shape of central leaflet, printed p.2 (CassavaBase open copy; CGSpace Limited Access). PDF sha256 {BA_SHA}.", anatomy="central leaflet", co=CO_NONE),
 C("stem-growth-habit-fukuda2010", "Growth habit of stem (cassava, Fukuda descriptors)",
   "Stem growth habit scored straight or zig-zag (descriptor 22, nine months after planting section).",
   "Classify stem growth habit into source states 1-2 (descriptor 22).",
   "At nine-month scoring, classify stem growth habit as straight (1) or zig-zag (2).",
   "stems at nine months after planting (basis per study)", ["Scoring stage is descriptor-prescribed (nine-month section) — declare per study.", "Distinct from packed plant-height/branching-height traits (descriptors 28-29)."],
   "nominal", ORD([1, 2], "Source states: 1 straight; 2 zig-zag (stem growth habit)."), ["morphology"],
   f"Fukuda et al. (2010) descriptor 22 Growth habit of stem, printed p.6 (CassavaBase open copy). PDF sha256 {BA_SHA}.", stage="nine months after planting", anatomy="stem", co=CO_NONE),
 C("storage-roots-per-plant-fukuda2010", "Number of storage roots per plant, grouped (cassava, Fukuda descriptors)",
   "Number of storage roots per plant grouped few-to-none (3 or less), some (4-6) or many (more than 6), recorded from each of three plants at harvest (descriptor 34).",
   "Count storage roots on three plants and classify into grouped states (descriptor 34).",
   "At harvest, count storage roots on each of three plants; classify grouped as few to none (1, <=3), some (2, 4-6) or many (3, >6); retain raw counts alongside groups.",
   "3 plants at harvest (grouped count basis)", ["GROUPED bands as printed with raw-count retention instruction — commercial-roots count (descriptor 35, >20 cm length criterion) is a separate deferred concept, never pooled."],
   "ordinal", ORD([1, 2, 3], "Source states as printed: 1 few to none (3 or less); 2 some (4-6); 3 many (more than 6) — storage roots per plant, recorded from each of three plants."), ["yield-components", "root-crop"],
   f"Fukuda et al. (2010) descriptor 34 Number of storage roots/plant, printed p.8 (CassavaBase open copy). PDF sha256 {BA_SHA}.", stage="harvest", anatomy="storage roots", co=CO_NONE),
 C("root-shape-fukuda2010", "Root shape (cassava, Fukuda descriptors)",
   "Storage root shape by most frequent occurrence: conical, conical-cylindrical, cylindrical or irregular (descriptor 38, harvest measurement).",
   "Classify root shape into source states 1-4 (descriptor 38).",
   "At harvest measurement, record most frequent root shape as conical (1), conical-cylindrical (2), cylindrical (3) or irregular (4).",
   "storage roots at harvest (most-frequent basis per study)", ["Most-frequent-occurrence rule is descriptor-prescribed — record sampling per study."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 conical; 2 conical-cylindrical; 3 cylindrical; 4 irregular (root shape)."), ["root-crop", "morphology"],
   f"Fukuda et al. (2010) descriptor 38 Root shape, printed p.9 (CassavaBase open copy). PDF sha256 {BA_SHA}.", stage="harvest measurement", anatomy="storage root", co=CO_NONE),
 C("postharvest-deterioration-fukuda2010", "Postharvest deterioration score (cassava, Fukuda annex protocol)",
   "Mean postharvest deterioration score: five commercially sized roots (>=18 cm) per clone, ends trimmed 1 cm (distal end film-covered), stored ambient 7 days, seven 2-cm transversal slices scored 1-10 by % cut surface discolored (1 = 10% to 10 = 100%), mean of seven slices per root (descriptor 50 annex methodology, printed p.16).",
   "Score deterioration 1-10 per slice after 7-day ambient storage; record mean of seven slices (annex protocol).",
   "Select 5 roots/clone >=18 cm; cut ~1 cm off proximal/distal ends, cover distal end with cling film, store ambient; after 7 days make seven 2-cm transversal slices from proximal end, score each 1-10 (= % cut surface discolored / 10), and average the seven slices per root.",
   "5 roots per clone; 7 slices per root after 7 days ambient storage", ["Physiological + microbial deterioration combined as printed — ambient conditions/storage duration are protocol-prescribed, declare actuals per study.", "Encode mean slice score (continuous 1-10); per-slice scores retained in raw records per study. Postharvest domain was uncovered in pack."],
   "continuous", {"description": "Mean postharvest deterioration score (1-10) over seven 2-cm slices after 7 days ambient storage, 5 roots per clone (slice score = % cut surface discolored / 10).", "minimum": 1, "maximum": 10}, ["postharvest"],
   f"Fukuda et al. (2010) descriptor 50 Postharvest deterioration + annex Methodology, printed p.16 (CassavaBase open copy). PDF sha256 {BA_SHA}.", stage="7 days after harvest (ambient storage)", anatomy="storage root (deterioration)", unit="score 1-10", co=CO_NONE),
],
}

DROPPED = {
 "cassava": "Deferred Fukuda descriptors (cap to 16 distinct slugs): apical leaf colour/pubescence 1-2 (3-month), leaf colour 6, lobe number/length/width/ratio/margins 7-11, petiole length 12, leaf-vein colour 13, petiole orientation 14, flowering 15, pollen 16, stem cortex/epidermis/exterior colours 18-20, foliar-scar prominence/distance 17/21, end-branch colour 23, stipule length/margin 24-25, fruit 26, seed 27, branching levels/habit/angle 30-32, plant shape 33, commercial roots >20 cm 35 (separate from packed storage-roots group), root peduncle extent 36, root constrictions 37, external/pulp/cortex colours 39-41, cortex peeling 42, epidermis texture 43, root taste 44 (raw-root tasting — deferred on safety/consent grounds, not encoded), cortex thickness 45 (calipers, cap-deferred), cyanogenic potential Annex V picric-acid assay (lab/chemical protocol, deferred). Retrieval route disclosed in every locator: CGSpace 10568/88053 remains Limited Access (no accessible bitstreams, verified 2026-12-16); identical PDF (SHA MATCH with pack locators) via CassavaBase open copy.",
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
    val["notes"] = (val.get("notes", "") + f" PACK-EXPAND-013 ({DATE}) added {len(concepts)} candidate traits from Fukuda et al. 2010 (pack source 2, CassavaBase open copy); pre-existing records unchanged; see reports/pack-expansion-013/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-013 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-013", "start_commit": "38153b6b1757af4f9bb68ab20fd8336aa8e65f85", "crops": {}}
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
        rep_p.write_text("# PACK-EXPAND-013 crop expansion report (cassava Fukuda completion)\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review. Pre-existing claims audited in Wave-4/HARDEN-002 + PACK-HARDEN-002 Batch G/M (cassava HI chain).\n", encoding="utf-8")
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
