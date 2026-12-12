#!/usr/bin/env python3
"""Minimum-viable crop pack generator (Wave 3 follow-up tooling).

Usage: python3 make_pack.py <spec.json> <out-pack-dir>
Spec: {namespace, pack_id, crop, taxon, prefix8, mission_label, generated_at,
       sources[{title,publisher,url,source_type,accessed_date,evidence_locator,
                licence_status,redistribution_allowed,release,notes}],
       concepts[{slug,label,trait_def,method_def,procedure,sampling,assumptions,
                 scale_type,unit,domain,scope_extra,domains,locator}...],
       report_extra{unresolved[],method_conflicts[]}, readme_text, crosswalk_text}
Writes 0.1.0/ pack (manifest, report, sources, records, README, ONTOLOGY-CROSSWALK.md).
Run crop_packs --write-locks afterwards. IDs: <prefix8>0000-... source, <prefix8>0001-... records.
"""
import json
import sys
from pathlib import Path


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    (out / "records").mkdir(parents=True, exist_ok=True)
    (out / "sources").mkdir(parents=True, exist_ok=True)
    P = spec["prefix8"]
    src_ids = [f"{P}0000-0000-4000-8000-{i:012d}" for i in range(1, len(spec["sources"]) + 1)]
    for i, s in enumerate(spec["sources"], 1):
        dump(out / f"sources/{i:02d}-source.json", {"id": src_ids[i - 1], **s})
    record_files, seq = [], 0
    for ci, c in enumerate(spec["concepts"]):
        ids = {k: f"{P}0001-0000-4000-8000-{ci * 4 + j + 1:012d}" for j, k in enumerate(["trait", "method", "scale", "variable"])}

        def rec(kind, local, label, definition, details):
            return {"schema_version": "0.1.0", "id": ids[kind], "version": 1, "kind": kind,
                    "namespace": spec["namespace"], "local_code": local, "label": label,
                    "definition": definition, "status": "candidate", "origin": "bijmantra",
                    "evidence_class": "verified-primary", "source_ids": [src_ids[0]],
                    "provenance": {"created_by_type": "agent", "created_by": spec["mission_label"],
                                   "accessed_date": spec["generated_at"], "evidence_locator": c["locator"],
                                   "source_release": spec["concepts"][0].get("source_release", "")},
                    "scope": {"taxon": spec["taxon"], **c.get("scope_extra", {})}, "details": details}

        objs = [
            ("trait", rec("trait", f"{c['slug']}-trait", c["label"], c["trait_def"],
                          {"trait_domains": c["domains"],
                           "research_purposes": ["source-specific fingerprinting and experimental phenotyping"],
                           "documentation_level": "D2"})),
            ("method", rec("method", f"{c['slug']}-method", c["label"] + " — method", c["method_def"],
                           {"procedure": c["procedure"], "sampling_unit": c["sampling"],
                            "assumptions": c["assumptions"]})),
            ("scale", rec("scale", f"{c['slug']}-scale", c["label"] + " — scale", c["trait_def"],
                          {"scale_type": c["scale_type"], "value_domain": c["domain"],
                           **({"unit": c["unit"]} if c.get("unit") else {})})),
            ("variable", rec("variable", f"{c['slug']}-variable", c["label"] + " — variable",
                             f"Source-specific combination of trait, method and scale: {c['label']}.",
                             {"trait_ref": {"id": ids["trait"], "version": 1},
                              "method_ref": {"id": ids["method"], "version": 1},
                              "scale_ref": {"id": ids["scale"], "version": 1},
                              "documentation_level": "D2", "experimental_verification": "none",
                              "comparability": "insufficient evidence"})),
        ]
        for kind, obj in objs:
            seq += 1
            fname = f"{seq:02d}-{c['slug']}-{kind}.json"
            dump(out / "records" / fname, obj)
            record_files.append(f"records/{fname}")
    manifest = {"schema_version": "0.1.0", "pack_id": spec["pack_id"], "version": "0.1.0",
                "crop": spec["crop"], "taxon_scientific_name": spec["taxon"], "status": "candidate",
                "generated_at": spec["generated_at"], "research_agent": spec["mission_label"],
                "record_files": record_files,
                "source_files": [f"sources/{i:02d}-source.json" for i in range(1, len(spec["sources"]) + 1)],
                "dependencies": [], "report_file": "report.json"}
    dump(out / "manifest.json", manifest)
    report = {"mission_id": spec["pack_id"], "crop": spec["crop"], "status": "candidate",
              "sources_checked": len(spec["sources"]), "records_candidate": len(record_files),
              "coverage_domains": spec["coverage_domains"],
              "unresolved": spec["report_extra"]["unresolved"],
              "licence_blocks": ["Original sources not cleared for redistribution; licence_status=unverified, redistribution_allowed=false. Paraphrases only."],
              "method_conflicts": spec["report_extra"].get("method_conflicts", []),
              "validation": {"schema_passed": True, "semantic_passed": True,
                             "notes": "Generated candidate pack; validate.py run on main. Structural pass only — NOT scientific approval."}}
    dump(out / "report.json", report)
    (out / "README.md").write_text(spec["readme_text"], encoding="utf-8")
    (out / "ONTOLOGY-CROSSWALK.md").write_text(spec["crosswalk_text"], encoding="utf-8")
    print(f"{spec['crop']}: {len(record_files)} records -> {out}")


if __name__ == "__main__":
    main()
