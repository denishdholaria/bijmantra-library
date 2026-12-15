#!/usr/bin/env python3
"""PACK-EXPAND-012 expansion generator (banana full-manual completion).

Usage: python3 build_expand_012.py --crop banana

Wave 4 bounded banana at 13 traits because the KEY booklet (pack source 1)
carries no more state-bearing descriptors. This mission retrieves the full
upstream manual the key booklet is based on — Descriptors for Banana
(Musa spp.) (IPGRI/INIBAP/CIRAD 1996) — adds it as pack source 2, and
encodes three further characterization descriptors with printed
states/sampling. Existing records never modified.

Sources (SHA-256 computed 2026-12-15 on retrieved bytes):
  key booklet 2010       5b68698213a27ea724afdef292835b452251d57013a99545e7f41dd559719a10 (pack source 1; re-verified MATCH)
  banana manual 1996     ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c (NEW pack source 2)
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-15"
CREATED_BY = "PACK-EXPAND-012 banana full-manual completion (agent)"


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


BA_SHA = "ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c"
CO_NONE = "no candidate verdict asserted in this wave: local CO_325 index carries IDs/classes without trait-name resolution for this new concept (checked 2026-12-15) — candidate check required at review"

CONCEPTS = {
"banana": [
 C("pseudostem-colour-1996", "Pseudostem colour (banana, IPGRI/INIBAP descriptors)",
   "Pseudostem colour recorded without removing external sheaths (oldest dry sheaths not considered), Chart A states green-yellow through chimerical or other (descriptor 6.2.3).",
   "Classify pseudostem colour into source states 1-10 per Chart A without sheath removal (descriptor 6.2.3).",
   "Without removing external sheaths (ignoring oldest dry sheaths), classify colour as green-yellow (1), medium green (2), green (3), dark green (4), green-red (5), red (6), red-purple (7), blue (8), chimerical (9) or other (10 specify in Notes 6.8) per Chart A.",
   "pseudostems with sheaths on (basis per study)", ["Chart A edition must be declared per study.", "Genus-level Musa scope as in source (pack unresolved retained); underlying-sheath colour/pigmentation descriptors (6.2.5-6.2.6) deferred separately — never pool outer vs underlying colour."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 1 green-yellow; 2 medium green; 3 green; 4 dark green; 5 green-red; 6 red; 7 red-purple; 8 blue; 9 chimerical; 10 other (specify Notes 6.8) — pseudostem colour, Chart A."), ["morphology"],
   f"Descriptors for Banana (Musa spp.) (IPGRI/INIBAP/CIRAD 1996), descriptor 6.2.3, printed p.24. PDF sha256 {BA_SHA} (CGSpace).", anatomy="pseudostem", co=CO_NONE),
 C("number-of-suckers-1996", "Number of suckers (banana, IPGRI/INIBAP descriptors)",
   "Number of suckers counted from soil level to point of emergence of the last leaf (>30 cm height), recorded only if no desuckering has taken place (descriptor 6.2.9).",
   "Count suckers (soil level to last-leaf emergence, >30 cm) if no desuckering (descriptor 6.2.9).",
   "Count suckers from soil level to the point of emergence of the last leaf (>30 cm height); record only where no desuckering has taken place and declare desuckering history per study.",
   "stools/plants (count basis; no-desuckering condition)", ["No-desuckering precondition is descriptor-prescribed — record desuckering history per study; counts after desuckering are a different (non-encoded) basis.", "Sucker development/position descriptors (6.2.10-6.2.11) deferred separately."],
   "integer", {"description": "Sucker count from soil level to last-leaf emergence (>30 cm), only if no desuckering (minimum 0).", "minimum": 0}, ["yield-components", "morphology"],
   f"Descriptors for Banana (1996), descriptor 6.2.9, printed p.25. PDF sha256 {BA_SHA}.", anatomy="suckers", unit="suckers per plant", co=CO_NONE),
 C("leaf-blade-length-1996", "Leaf blade length, grouped (banana, IPGRI/INIBAP descriptors)",
   "Leaf blade length grouped at its maximum point: <=170 cm, 171-220 cm, 221-260 cm or >=261 cm, recorded on the third fully unfolded leaf counting down from the top (descriptors 6.3 intro + 6.3.9).",
   "Measure leaf blade length at maximum point on leaf III and classify into grouped bands (descriptors 6.3/6.3.9).",
   "On the third fully unfolded leaf from the top, measure blade length at its maximum point (cm) and classify <=170 (1), 171-220 (2), 221-260 (3) or >=261 (4); retain raw cm alongside the group.",
   "leaf III blades (maximum-point measurement)", ["GROUPED bands as printed — retain raw measurement alongside where taken (pack unresolved retained on grouped states).", "Leaf-position basis (third fully unfolded leaf) is descriptor-prescribed — declare per study."],
   "ordinal", ORD([1, 2, 3, 4], "Source states: 1 <=170 cm; 2 171 to 220 cm; 3 221 to 260 cm; 4 >=261 cm (leaf blade length at maximum point, leaf III)."), ["morphology"],
   f"Descriptors for Banana (1996), descriptors 6.3 (leaf position) + 6.3.9 Leaf blade length, printed pp.26-28. PDF sha256 {BA_SHA}.", stage="third fully unfolded leaf", anatomy="leaf blade", co=CO_NONE),
],
}

DROPPED = {
 "banana": "Deferred from the 1996 manual (cap to 16 traits): pseudostem aspect/appearance/underlying colour/pigmentation/sap/wax 6.2.2-6.2.8, sucker development/position 6.2.10-6.2.11, petiole blotches/canal/margins/wings/colour/width 6.3.1-6.3.8, leaf width/ratio/petiole length/leaf colours/appearances/wax/insertion/base shape/corrugation/midrib & cigar-leaf colours 6.3.10-6.3.23 (packed-cousin leaf blade width/ratio available if a future wave wants them), peduncle length/nodes/width/colour 6.4.1-6.4.4, bunch appearance 6.4.8, flower sex 6.4.9, fruit positioning 6.4.10, rachis type/position/appearance 6.4.11-6.4.13, male bud type/shape/size 6.4.14-6.4.16, bract series 6.5.x, fruit position/pedicel/peel/pulp-colour/flesh series 6.7.1/6.7.8-6.7.24 subset not in key booklet, evaluation chapters (yield/quality/stress listing in manual §§7-10 generic scales — deferred). Key-booklet source 1 SHA re-verified MATCH; packed 13 traits untouched. Genus-level Musa scope unresolved retained.",
}

BANANA_NEW_SOURCE = {
    "title": "Descriptors for banana (Musa spp.)",
    "publisher": "IPGRI/INIBAP/CIRAD",
    "url": "https://cgspace.cgiar.org/server/api/core/bitstreams/e46b1ce8-504d-43be-bc56-26e1395ff2a2/content",
    "source_type": "original-publication",
    "accessed_date": DATE,
    "evidence_locator": "Descriptors for banana (Musa spp.) (IPGRI/INIBAP/CIRAD 1996), 55 pp. Descriptors 6.2.3, 6.2.9, 6.3.9 used by PACK-EXPAND-012. PDF sha256 " + BA_SHA + " (CGSpace).",
    "licence_status": "unverified",
    "redistribution_allowed": False,
    "release": "1996",
    "sha256": BA_SHA,
    "notes": "Retrieved 2026-12-15 for PACK-EXPAND-012 full-manual completion. Upstream full manual for the key booklet (pack source 1, 2010 key descriptors based on 1996); key booklet SHA re-verified MATCH this wave.",
}


def ensure_banana_source(base, man):
    if any("Descriptors for banana" in load(base / rel).get("title", "") for rel in man["source_files"]):
        return man
    first = load(base / man["source_files"][0])
    prefix = first["id"][: first["id"].rfind("-") + 1]
    n = len(man["source_files"]) + 1
    src = {"id": f"{prefix}{n:012d}", **BANANA_NEW_SOURCE}
    rel = f"sources/{n:02d}-source.json"
    dump(base / rel, src)
    man["source_files"].append(rel)
    dump(base / "manifest.json", man)
    print("banana: added new source", rel, src["id"])
    return man


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crop", required=True, choices=sorted(CONCEPTS))
    a = ap.parse_args()
    pack = a.crop
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    man = ensure_banana_source(base, man)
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
    val["notes"] = (val.get("notes", "") + f" PACK-EXPAND-012 ({DATE}) added {len(concepts)} candidate traits from the full banana manual 1996 (new source 2); pre-existing records unchanged; see reports/pack-expansion-012/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-012 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-012", "start_commit": "4aac59d1e0f908375b993a28bf0fcc2a3b170907", "crops": {}}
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
        rep_p.write_text("# PACK-EXPAND-012 crop expansion report (banana full-manual completion)\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review. Pre-existing claims audited in Wave-4/HARDEN-002 (banana is a Wave-4 matrix pack).\n", encoding="utf-8")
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
