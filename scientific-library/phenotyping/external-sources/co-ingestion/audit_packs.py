#!/usr/bin/env python3
"""Wave 4 Batch A: audit all 27 new minimum packs (432 records) + inventory of 45.

Rule-based, transparent checks (not scientific approval). Writes to
reports/pack-hardening-wave4/: PACK-INVENTORY.json, RECORD-QUALITY-MATRIX.json.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
CROPS = PHENO / "crops"
OUT = PHENO / "reports/pack-hardening-wave4"
NEW27 = ["cowpea", "lentil", "mungbean", "faba-bean", "bambara-groundnut", "common-bean",
         "barley", "oat", "sweetpotato", "potato", "yam", "cassava", "apple", "blueberry",
         "strawberry", "banana", "grape", "brachiaria", "sainfoin", "castor", "sunflower",
         "sugar-beet", "sugar-kelp", "quinoa", "red-clover", "coconut", "woody-plant"]
TIMING = re.compile(r"\b(days?|weeks?|stage|maturity|flowering|harvest|after|at)\b", re.I)
SAMPLING_NUM = re.compile(r"\b(\d+|ten|five|two|three|10|5)\b", re.I)


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def protocol_assessment(method):
    d = method.get("details") or {}
    proc = d.get("procedure", "")
    text = proc + " " + (method.get("definition") or "")
    return {
        "sampling_unit_stated": bool(d.get("sampling_unit")),
        "procedure_length": len(proc),
        "timing_mentioned": bool(TIMING.search(text)),
        "sample_size_mentioned": bool(SAMPLING_NUM.search(text)),
        "instrument_mentioned": bool(re.search(r"calliper|caliper|ruler|tape|scale|weigh|measure|clinometer|ribbon|penetrometer|image|visual", text, re.I)),
        "assumptions_declared": bool(d.get("assumptions")),
    }


def main():
    inventory, matrix = [], []
    for pack_dir in sorted(CROPS.iterdir()):
        if not pack_dir.is_dir():
            continue
        man_p = pack_dir / "0.1.0/manifest.json"
        if not man_p.is_file():
            continue
        man = load(man_p)
        sources = {}
        for rel in man["source_files"]:
            s = load(pack_dir / "0.1.0" / rel)
            sources[s["id"]] = s
        records = [load(pack_dir / "0.1.0" / rel) for rel in man["record_files"]]
        is_new = pack_dir.name in NEW27
        inventory.append({"pack": pack_dir.name, "crop": man["crop"], "taxon": man.get("taxon_scientific_name"),
                          "records": len(records), "sources": len(sources),
                          "kinds": {k: sum(1 for r in records if r["kind"] == k) for k in
                                    ("trait", "method", "scale", "variable", "protocol", "derivation")},
                          "new_wave3_minimum_pack": is_new, "status": man["status"]})
        if not is_new:
            continue
        by_id = {(r["id"], r["version"]): r for r in records}
        for r in records:
            issues, flags = [], []
            prov = r.get("provenance") or {}
            loc = prov.get("evidence_locator", "")
            if len(loc) < 20:
                issues.append("weak_evidence_locator")
            if not prov.get("source_release"):
                flags.append("no_source_release")
            src_ok = all(sid in sources for sid in r.get("source_ids", []))
            if not src_ok:
                issues.append("unresolved_source_id")
            if not (r.get("scope") or {}).get("taxon"):
                issues.append("missing_taxon_scope")
            pa = None
            if r["kind"] == "method":
                pa = protocol_assessment(r)
                if pa["procedure_length"] < 80:
                    flags.append("brief_procedure")
                if not pa["sample_size_mentioned"]:
                    flags.append("no_sample_size_in_procedure")
                if not pa["instrument_mentioned"]:
                    flags.append("no_instrument_named")
            if r["kind"] == "scale":
                d = r["details"]
                if d.get("scale_type") in ("integer", "continuous") and not d.get("unit"):
                    issues.append("numeric_scale_without_unit")
                if d.get("scale_type") in ("ordinal", "nominal") and not (d.get("value_domain") or {}).get("allowed_values"):
                    issues.append("categorical_without_allowed_values")
            if r["kind"] == "variable":
                for f in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"].get(f) or {}
                    if (ref.get("id"), ref.get("version")) not in by_id:
                        issues.append(f"unresolved_{f}")
            evidence_class = ("verified_primary" if src_ok and len(loc) >= 40 else
                              "source_partially_verified" if src_ok else "evidence_incomplete")
            matrix.append({"pack": pack_dir.name, "record_id": r["id"], "version": r["version"],
                           "kind": r["kind"], "local_code": r["local_code"], "label": r["label"],
                           "source_ids": r.get("source_ids", []), "evidence_locator": loc,
                           "evidence_classification": evidence_class, "issues": issues, "flags": flags,
                           "protocol_assessment": pa,
                           "audit_result": "pass_with_flags" if flags and not issues else
                                           "fail" if issues else "pass"})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "PACK-INVENTORY.json").write_text(json.dumps(
        {"mission": "PACK-HARDEN-001 (Wave 4)", "packs": len(inventory), "new27_records": len(matrix),
         "inventory": inventory}, indent=2) + "\n", encoding="utf-8")
    (OUT / "RECORD-QUALITY-MATRIX.json").write_text(json.dumps(
        {"mission": "PACK-HARDEN-001 (Wave 4)", "records_audited": len(matrix), "rows": matrix}, indent=2) + "\n", encoding="utf-8")
    from collections import Counter
    print("packs", len(inventory), "new27 records", len(matrix))
    print("audit results", Counter(r["audit_result"] for r in matrix))
    print("evidence classes", Counter(r["evidence_classification"] for r in matrix))
    print("issues", Counter(i for r in matrix for i in r["issues"]))
    print("flags", Counter(f for r in matrix for f in r["flags"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
