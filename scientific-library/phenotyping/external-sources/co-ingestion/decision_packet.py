#!/usr/bin/env python3
"""Wave 3: scientist decision-packet generator (deterministic, stdlib only).

Builds one JSON + one Markdown packet per candidate pair from live evidence:
CO workbook rows (all variables for the trait), pack trait/variable/method/scale
records, deep_review verdict, exclusion status, drift severity. Reviewer fields
are ALWAYS empty/null -- research agents never forge independent review.
Usage: python3 decision_packet.py [--out-dir <dir>] [--codes CO_320,...]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
EXT = PHENO / "external-sources"
RES = PHENO.parent / "resources"
sys.path.insert(0, str(HERE))
import ingest_co  # noqa: E402
import deep_reconcile as dr  # noqa: E402
from scientific_exclusions import incompatibility_reason  # noqa: E402

SLUGS = {"CO_320": "rice-co320", "CO_324": "sorghum-co324", "CO_327": "pearl-millet-co327",
         "CO_337": "groundnut-co337", "CO_336": "soybean-co336", "CO_338": "chickpea-co338",
         "CO_341": "pigeonpea-co341", "CO_348": "brassica-co348"}
PACKS = {"CO_320": "rice", "CO_324": "sorghum", "CO_327": "pearl-millet", "CO_337": "groundnut",
         "CO_336": "soybean", "CO_338": "chickpea", "CO_341": "pigeonpea", "CO_348": "indian-mustard"}


def co_variables(code, trait_id):
    rows, _, _ = ingest_co.workbook_rows(RES / f"{code}.xlsx")
    header = list(rows[0])
    while header and not header[-1].strip():
        header.pop()
    out = []
    for r in rows[1:]:
        d = dict(zip(header, r[:len(header)]))
        if (d.get("Trait ID") or "").strip() == trait_id:
            out.append({k: (d.get(k) or "").strip() for k in
                        ("Variable ID", "Variable name", "Method ID", "Method name", "Method class",
                         "Scale ID", "Scale name", "Scale class", "Lower limit", "Upper limit",
                         "Growth stage", "Context of use")})
    return out


def pack_chain(slug, local_code):
    packdir = PHENO / "crops" / slug / "0.1.0/records"
    records = {}
    lists = {}
    for p in sorted(packdir.glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        records[(d["id"], d["version"])] = d
        lists.setdefault(d["local_code"], []).append(d)
    trait = next((d for d in lists.get(local_code, []) if d["kind"] == "trait"), None)
    if trait is None:
        return {"found": False}
    var = next((d for ds in lists.values() for d in ds
                if d["kind"] == "variable" and d["details"].get("trait_ref", {}).get("id") == trait["id"]), None)
    out = {"found": True, "trait": {"id": trait["id"], "version": trait["version"],
                                     "local_code": trait["local_code"], "label": trait["label"],
                                     "definition": trait["definition"], "scope": trait.get("scope", {}),
                                     "source_ids": trait.get("source_ids", [])}}
    if var:
        m = records.get((var["details"]["method_ref"]["id"], var["details"]["method_ref"]["version"]))
        s = records.get((var["details"]["scale_ref"]["id"], var["details"]["scale_ref"]["version"]))
        out["variable"] = {"id": var["id"], "version": var["version"], "label": var["label"]}
        if m:
            out["method"] = {"id": m["id"], "version": m["version"], "label": m["label"],
                             "procedure": m["details"].get("procedure", ""),
                             "sampling_unit": m["details"].get("sampling_unit")}
        if s:
            out["scale"] = {"id": s["id"], "version": s["version"], "label": s["label"],
                            "scale_type": s["details"].get("scale_type"), "unit": s["details"].get("unit"),
                            "value_domain": s["details"].get("value_domain")}
    return out


def build_packet(code, cand, drift):
    slug_pkg, pack_slug = SLUGS[code], PACKS[code]
    tid = cand["co_trait"]["trait_id"]
    exclusion = incompatibility_reason(slug_pkg, cand["pack_trait"]["local_code"], tid)
    drw = cand.get("deep_review", {})
    sha = hashlib.sha256((RES / f"{code}.xlsx").read_bytes()).hexdigest()
    return {
        "packet_id": f"{slug_pkg}__{cand['pack_trait']['local_code']}__{tid}",
        "status": "candidate_research_packet_unapproved",
        "identification": {
            "local_trait": cand["pack_trait"],
            "source_ontology": code, "source_trait": cand["co_trait"],
            "workbook_sha256": sha,
            "workbook_path": f"scientific-library/resources/{code}.xlsx",
            "upstream_drift_severity": (drift.get(code) or {}).get("severity"),
            "taxon_note": ("cross-taxon: CO_348 Brassica/napus vs pack Brassica juncea" if code == "CO_348" else None),
            "exact_mapping_eligible": False if code == "CO_348" else None,
        },
        "scientific_evidence": {
            "co_variables": co_variables(code, tid),
            "pack_chain": pack_chain(pack_slug, cand["pack_trait"]["local_code"]),
            "exclusion": {"quarantined": exclusion is not None, "rationale": exclusion},
        },
        "comparability_assessment": {
            "verdict_proposal": drw.get("verdict_proposal"),
            "reasons": drw.get("reasons", []),
            "missing_evidence": drw.get("missing_evidence", []),
            "matched_tokens_original": cand.get("matched_tokens", []),
        },
        "proposed_disposition": drw.get("verdict_proposal"),
        "reviewer_decision": {  # ALWAYS empty -- filled only by a qualified human reviewer
            "decision": None, "scientific_justification": None, "reviewer_identity": None,
            "review_date": None, "source_confirmation": None,
            "allowed_values": ["accept", "reject", "defer", "request_additional_evidence"],
        },
    }


def packet_md(p):
    i, e, c = p["identification"], p["scientific_evidence"], p["comparability_assessment"]
    lines = [f"# Decision packet — {p['packet_id']}", "",
             f"Status: **{p['status']}** · verdict proposal: `{p['proposed_disposition']}` · approvals: **none**", "",
             "## A. Identification",
             f"- Local trait: `{i['local_trait']['local_code']}` v{i['local_trait']['version']} — {i['local_trait'].get('label','')}",
             f"- Source: {i['source_ontology']} trait `{i['source_trait']['trait_id']}` — {i['source_trait']['trait_name']}",
             f"- Workbook SHA-256: `{i['workbook_sha256']}` · drift severity: {i['upstream_drift_severity']}"]
    if i.get("taxon_note"):
        lines.append(f"- Taxon note: {i['taxon_note']} (exact_mapping_eligible=false)")
    lines += ["", "## B. Scientific evidence (summary)"]
    pc = e.get("pack_chain") or {}
    if pc.get("found"):
        lines.append(f"- Pack trait definition: {pc['trait']['definition']}")
        if pc.get("method"):
            lines.append(f"- Pack method: {pc['method']['label']} — sampling unit: {pc['method'].get('sampling_unit')}")
        if pc.get("scale"):
            lines.append(f"- Pack scale: {pc['scale'].get('scale_type')} unit={pc['scale'].get('unit')}")
    lines.append(f"- CO variables for trait: {len(e.get('co_variables', []))}")
    for v in e.get("co_variables", [])[:6]:
        lines.append(f"  - `{v['Variable ID']}` {v['Variable name']} · method {v['Method ID']} · scale {v['Scale ID']} ({v['Scale class']}) stage={v['Growth stage'] or '—'}")
    if e["exclusion"]["quarantined"]:
        lines += ["", f"**QUARANTINED (negative control):** {e['exclusion']['rationale']}"]
    lines += ["", "## C. Comparability assessment",
              f"- Reasons: {'; '.join(c.get('reasons', [])) or '—'}",
              f"- Missing evidence: {'; '.join(c.get('missing_evidence', [])) or 'none recorded'}",
              "", "## D. Proposed disposition", f"`{p['proposed_disposition']}` (research proposal, not approval)", "",
              "## E. Independent reviewer decision — **EMPTY, to be completed by a qualified human reviewer**",
              "- Decision (accept/reject/defer/request_additional_evidence): ______",
              "- Scientific justification: ______", "- Reviewer identity: ______", "- Review date: ______",
              "- Source confirmation: ______", ""]
    return "\n".join(lines)


def baseline(packets_dir):
    rows = []
    for f in sorted(packets_dir.glob("*.json")):
        p = json.loads(f.read_text(encoding="utf-8"))
        rows.append({"packet_id": p["packet_id"], "local_trait": p["identification"]["local_trait"],
                     "source_trait": p["identification"]["source_trait"],
                     "source_workbook_sha256": p["identification"]["workbook_sha256"],
                     "drift_severity": p["identification"]["upstream_drift_severity"],
                     "verdict_proposal": p["proposed_disposition"],
                     "quarantined": p["scientific_evidence"]["exclusion"]["quarantined"],
                     "co_variable_count": len(p["scientific_evidence"].get("co_variables", [])),
                     "reviewer_decision": p["reviewer_decision"]})
    return {"mission": "wave3", "starting_commit": "60201b8ae62003965304fd2036a4826e943c13fb",
            "pairs": len(rows), "approved_exact": 0, "rows": rows}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", type=Path, default=PHENO / "reports/multi-crop-ontology-quality-wave3/packets")
    ap.add_argument("--baseline", action="store_true", help="also write WAVE3-BASELINE.json from packets")
    a = ap.parse_args()
    drift = {}
    dm = PHENO / "reports/multi-crop-ontology-quality-wave2/drift/DRIFT-MATRIX.json"
    if dm.is_file():
        drift = {r["code"]: r for r in json.loads(dm.read_text(encoding="utf-8"))["rows"]}
    a.out_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for code, slug_pkg in SLUGS.items():
        doc = json.loads((EXT / slug_pkg / "candidate-reconciliation.json").read_text(encoding="utf-8"))
        for cand in doc["candidates"]:
            p = build_packet(code, cand, drift)
            (a.out_dir / f"{p['packet_id']}.json").write_text(json.dumps(p, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            (a.out_dir / f"{p['packet_id']}.md").write_text(packet_md(p), encoding="utf-8")
            count += 1
    if a.baseline:
        out = a.out_dir.parent / "WAVE3-BASELINE.json"
        out.write_text(json.dumps(baseline(a.out_dir), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"baseline written: {out}")
    print(f"packets written: {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
