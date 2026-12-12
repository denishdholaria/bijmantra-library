#!/usr/bin/env python3
"""Wave 2 Batches F/G: deep-review the 48 name-token candidates.

For each candidate in the 8 pack-crop candidate-reconciliation.json files,
pull CO trait/method/scale/stage evidence from the workbook and pack
trait/variable/method/scale evidence from the crop pack, then propose a
classification with explicit reason codes. Original candidate fields are
preserved; a `deep_review` object is added. Nothing is approved.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys
from collections import Counter

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
EXT = PHENO / "external-sources"
RES = PHENO.parent / "resources"
sys.path.insert(0, str(HERE))
import ingest_co  # noqa: E402
from scientific_exclusions import incompatibility_reason  # noqa: E402

PACKS = {"CO_320": "rice", "CO_324": "sorghum", "CO_327": "pearl-millet", "CO_336": "soybean",
         "CO_337": "groundnut", "CO_338": "chickpea", "CO_341": "pigeonpea", "CO_348": "indian-mustard"}
SLUGS = {"CO_320": "rice-co320", "CO_324": "sorghum-co324", "CO_327": "pearl-millet-co327",
         "CO_336": "soybean-co336", "CO_337": "groundnut-co337", "CO_338": "chickpea-co338",
         "CO_341": "pigeonpea-co341", "CO_348": "brassica-co348"}
STOP = {"plant", "days", "day", "time", "number", "content", "scale", "trait", "with", "from", "the", "and", "for",
        "date", "emergence", "period"}


def toks(text):
    return {t for t in re.findall(r"[a-z0-9]+", str(text).lower()) if len(t) >= 4 and t not in STOP}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def workbook_by_trait(code):
    rows, _, _ = ingest_co.workbook_rows(RES / f"{code}.xlsx")
    header = list(rows[0])
    while header and not header[-1].strip():
        header.pop()
    recs = [dict(zip(header, r[:len(header)])) for r in rows[1:]]
    by_trait = {}
    for r in recs:
        tid = (r.get("Trait ID") or "").strip()
        if tid and tid not in by_trait:
            by_trait[tid] = r
    return by_trait, recs


def pack_evidence(slug, local_code):
    packdir = PHENO / "crops" / slug / "0.1.0/records"
    records = {}
    for p in sorted(packdir.glob("*.json")):
        d = load(p)
        records.setdefault(d["local_code"], []).append(d)
        records[(d["id"], d["version"])] = d
    trait = next((d for d in records.get(local_code, []) if d["kind"] == "trait"), None)
    if trait is None:
        return {"found": False}
    var = next((d for ds in records.values() if isinstance(ds, list)
                for d in ds if d["kind"] == "variable" and d["details"].get("trait_ref", {}).get("id") == trait["id"]), None)
    out = {"found": True, "trait_definition": trait["definition"], "scope": trait.get("scope", {})}
    if var:
        m = records.get((var["details"]["method_ref"]["id"], var["details"]["method_ref"]["version"]))
        s = records.get((var["details"]["scale_ref"]["id"], var["details"]["scale_ref"]["version"]))
        out["variable_label"] = var["label"]
        if m:
            out["method"] = {"label": m["label"], "procedure": (m["details"].get("procedure") or "")[:300],
                             "sampling_unit": m["details"].get("sampling_unit")}
        if s:
            out["scale"] = {"label": s["label"], "scale_type": s["details"].get("scale_type"),
                            "unit": s["details"].get("unit"),
                            "value_domain": s["details"].get("value_domain")}
    return out


SCALE_COMPAT = {("integer", "numerical"), ("continuous", "numerical"), ("numerical", "numerical"),
                ("ordinal", "ordinal"), ("nominal", "nominal"), ("ordinal", "nominal"), ("nominal", "ordinal")}


def classify(code, cand, co_row, pack):
    reasons, missing = [], []
    reason = incompatibility_reason(SLUGS[code], cand["pack_trait"]["local_code"],
                                    cand["co_trait"]["trait_id"])
    if reason is not None:
        return "explicitly_incompatible", [reason, "Different scientific measurands; matching tokens do not justify a mapping."], []
    if code == "CO_348":
        return "taxonomic_mismatch", ["CO_348 Brassica/napus vs pack Brassica juncea (safeguard preserved)"], []
    co_scale_class = (co_row.get("Scale class") or "").strip().lower()
    pack_scale = (pack.get("scale") or {}).get("scale_type", "")
    co_scale_name = (co_row.get("Scale name") or "").lower()
    if "date" in co_scale_name and pack_scale in ("integer", "continuous"):
        return "measurement_context_mismatch", ["CO output is a calendar date; pack output is elapsed days"], []
    if pack_scale and co_scale_class and (pack_scale, co_scale_class) not in SCALE_COMPAT:
        return "scale_mismatch", [f"pack scale {pack_scale} vs CO scale class {co_scale_class}"], []
    co_def = co_row.get("Trait description") or ""
    pack_def = pack.get("trait_definition", "")
    if not co_def.strip():
        missing.append("CO trait description blank")
    if not pack_def.strip():
        missing.append("pack trait definition blank")
    if not (pack.get("method") or {}).get("procedure"):
        missing.append("pack method procedure absent")
    if not (co_row.get("Method description") or "").strip():
        missing.append("CO method description blank")
    jac = 0.0
    a, b = toks(co_def), toks(pack_def)
    if a and b:
        jac = len(a & b) / len(a | b)
    anatomy_co = toks(co_row.get("Entity", "")) | toks(cand["co_trait"]["trait_name"])
    anatomy_pk = toks((pack.get("scope") or {}).get("anatomy", "")) | toks(pack.get("trait_definition", ""))
    entity_overlap = sorted(anatomy_co & anatomy_pk - STOP)
    if jac >= 0.15 and entity_overlap and not missing:
        return "candidate_equivalent_pending_review", [
            f"definition token Jaccard {jac:.2f}", f"entity/token overlap {entity_overlap[:3]}",
            "scale classes compatible"], missing
    if jac >= 0.05 or entity_overlap:
        return "related_concept", [f"partial overlap (Jaccard {jac:.2f}, tokens {entity_overlap[:3]})"], missing
    return "insufficient_evidence", [f"low definition overlap (Jaccard {jac:.2f})"], missing


def main():
    summary = {}
    for code, slug in PACKS.items():
        pkg = EXT / SLUGS[code]
        doc = load(pkg / "candidate-reconciliation.json")
        by_trait, _ = workbook_by_trait(code)
        counts = Counter()
        for cand in doc["candidates"]:
            co_row = by_trait.get(cand["co_trait"]["trait_id"], {})
            pack = pack_evidence(slug, cand["pack_trait"]["local_code"])
            verdict, reasons, missing = classify(code, cand, co_row, pack)
            cand["deep_review"] = {
                "verdict_proposal": verdict, "reasons": reasons, "missing_evidence": missing,
                "co_evidence": {"trait_class": co_row.get("Trait class", ""),
                                "entity": co_row.get("Entity", ""), "attribute": co_row.get("Attribute", ""),
                                "growth_stage": co_row.get("Growth stage", ""),
                                "method_name": co_row.get("Method name", ""),
                                "method_description_present": bool((co_row.get("Method description") or "").strip()),
                                "scale_name": co_row.get("Scale name", ""),
                                "scale_class": co_row.get("Scale class", "")},
                "pack_evidence": pack,
                "reviewer_questions": ["Confirm organ/entity and growth-stage equivalence from original sources",
                                       "Confirm method/sampling denominator compatibility",
                                       "Confirm scale class and unit semantics"] + (["Cross-taxon ruling required"] if code == "CO_348" else []),
            }
            counts[verdict] += 1
        doc["phase"] = "D-reconciliation-candidates + Wave2 deep_review (Batch F/G)"
        (pkg / "candidate-reconciliation.json").write_text(
            json.dumps(doc, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        summary[code] = dict(counts)
        print(code, dict(counts))
    out = Path(__file__).resolve().parents[2] / "reports/multi-crop-ontology-quality-wave2/DEEP-RECONCILIATION-SUMMARY.json"
    out.write_text(json.dumps({"mission": "wave2-F/G", "by_code": summary,
                               "total_candidates": sum(sum(c.values()) for c in summary.values()),
                               "reviewed_equivalent_count": 0}, indent=2) + "\n", encoding="utf-8")
    print("summary written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
