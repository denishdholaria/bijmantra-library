#!/usr/bin/env python3
"""Consolidated artifacts for multi-crop CO ingestion (deterministic, stdlib only).

Modes:
  --inventory     SOURCE-INVENTORY.json (all resources/ files incl. guidelines)
  --matrix        COVERAGE-MATRIX.json (per-ontology package/pack coverage)
  --reconcile     per-package candidate-reconciliation.json (name-token candidates
                  for reviewer queue; NEVER exact equivalence) for packages
                  without a hand-written reconciliation (existing 321/322/358 kept)
Upstream observations are read from the Mission 048 WORKBOOK-REGISTRY.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
EXT = PHENO / "external-sources"
RESOURCES = PHENO.parent / "resources"
REGISTRY = EXT / "crop-ontology-workbooks/WORKBOOK-REGISTRY.json"

# code -> package slug (dir suffix after crop slug is -co<code>)
SLUGS = {
    "CO_320": "rice", "CO_321": "wheat", "CO_322": "maize", "CO_323": "barley",
    "CO_324": "sorghum", "CO_325": "banana", "CO_326": "coconut", "CO_327": "pearl-millet",
    "CO_330": "potato", "CO_331": "sweetpotato", "CO_333": "sugar-beet", "CO_334": "cassava",
    "CO_335": "common-bean", "CO_336": "soybean", "CO_337": "groundnut", "CO_338": "chickpea",
    "CO_339": "lentil", "CO_340": "cowpea", "CO_341": "pigeonpea", "CO_343": "yam",
    "CO_345": "brachiaria", "CO_346": "mungbean", "CO_347": "castorbean", "CO_348": "brassica",
    "CO_350": "oat", "CO_356": "vitis", "CO_357": "woody-plant", "CO_358": "cotton",
    "CO_359": "sunflower", "CO_360": "sugar-kelp", "CO_365": "faba-bean",
    "CO_366": "bambara-groundnut", "CO_367": "quinoa", "CO_369": "sainfoin",
    "CO_370": "apple", "CO_371": "blueberry", "CO_372": "strawberry", "CO_374": "red-clover",
}
EXISTING_HAND_RECONCILED = {"CO_321", "CO_322", "CO_358"}
PACK_FOR_CODE = {  # code -> pack dir under crops/
    "CO_320": "rice", "CO_324": "sorghum", "CO_327": "pearl-millet", "CO_336": "soybean",
    "CO_337": "groundnut", "CO_338": "chickpea", "CO_341": "pigeonpea", "CO_348": "indian-mustard",
    "CO_340": "cowpea", "CO_339": "lentil", "CO_365": "faba-bean", "CO_335": "common-bean",
    "CO_323": "barley", "CO_346": "mungbean", "CO_350": "oat",
    "CO_366": "bambara-groundnut", "CO_331": "sweetpotato",
    "CO_330": "potato", "CO_343": "yam", "CO_334": "cassava",
    "CO_325": "banana", "CO_356": "grape", "CO_370": "apple", "CO_372": "strawberry",
    "CO_371": "blueberry", "CO_347": "castor", "CO_345": "brachiaria", "CO_367": "quinoa",
    "CO_359": "sunflower", "CO_374": "red-clover", "CO_326": "coconut", "CO_333": "sugar-beet",
    "CO_360": "sugar-kelp", "CO_369": "sainfoin", "CO_357": "woody-plant",
}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(obj, path):
    Path(path).write_text(json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def pkg_dir(code):
    return EXT / f"{SLUGS[code]}-co{code[3:]}"


def registry():
    return {e["code"]: e for e in load(REGISTRY)["entries"]}


def inventory():
    reg = registry()
    files = []
    for p in sorted(RESOURCES.iterdir()):
        if not p.is_file():
            continue
        entry = {"filename": p.name, "path": f"scientific-library/resources/{p.name}",
                 "sha256": sha(p), "bytes": p.stat().st_size}
        if p.name.startswith("CO_") and p.suffix == ".xlsx":
            code = p.stem
            r = reg.get(code, {})
            entry.update({"kind": "crop-ontology-workbook", "ontology_id": code,
                          "crops": r.get("crops", {}), "variables": r.get("variables", 0),
                          "worksheet": r.get("worksheet")})
        elif p.suffix == ".pdf":
            entry.update({"kind": "crop-ontology-guidelines", "executed": False})
        elif p.suffix == ".xlsm":
            entry.update({"kind": "trait-dictionary-template", "executed": False,
                          "note": "macros NOT executed per mission restrictions"})
        else:
            entry.update({"kind": "other"})
        files.append(entry)
    return {"mission": "multi-crop-ontology-ingestion", "phase": "A-inventory",
            "source_dir": "scientific-library/resources/", "files": len(files),
            "workbooks": sum(1 for f in files if f["kind"] == "crop-ontology-workbook"),
            "supporting_files": [f["filename"] for f in files if f["kind"] != "crop-ontology-workbook"],
            "entries": files}


def matrix():
    reg = registry()
    rows = []
    for code in sorted(SLUGS):
        r = reg.get(code, {})
        pd = pkg_dir(code)
        man = pd / "manifest.json"
        pack_slug = PACK_FOR_CODE.get(code)
        rows.append({
            "code": code, "crop_slug": SLUGS[code], "crops_in_workbook": r.get("crops", {}),
            "package_dir": f"scientific-library/phenotyping/external-sources/{pd.name}",
            "package_present": man.is_file(),
            "bijmantra_pack": f"crops/{pack_slug}/0.1.0" if pack_slug else None,
            "variables": r.get("variables", 0), "status_buckets": r.get("status_buckets", {}),
            "empty_worksheet": bool(r.get("empty_worksheet")),
            "id_anomalies": r.get("id_pattern_anomaly_count", 0),
            "upstream_repo": (r.get("upstream_observed") or {}).get("github_repo"),
            "upstream_latest_release": (r.get("upstream_observed") or {}).get("latest_release_tag"),
            "hand_reconciled": code in EXISTING_HAND_RECONCILED,
            "readiness": ("empty_defective" if r.get("empty_worksheet") else
                          "packaged" if man.is_file() else "pending_ingestion"),
        })
    return {"mission": "multi-crop-ontology-ingestion", "ontologies": len(rows), "rows": rows,
            "counts": {"packaged": sum(1 for x in rows if x["readiness"] == "packaged"),
                       "pending": sum(1 for x in rows if x["readiness"] == "pending_ingestion"),
                       "empty_defective": sum(1 for x in rows if x["readiness"] == "empty_defective"),
                       "with_bijmantra_pack": sum(1 for x in rows if x["bijmantra_pack"])}}


STOP = {"plant", "days", "day", "time", "number", "content", "scale", "trait", "with", "from", "the", "and", "for"}


def tokens(text):
    return {t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) >= 4 and t not in STOP}


def pack_traits(pack_slug):
    out = []
    packdir = PHENO / "crops" / pack_slug / "0.1.0/records"
    seen = set()
    for p in sorted(packdir.glob("*.json")):
        d = load(p)
        if d.get("kind") == "trait" and (d["local_code"], d["version"]) not in seen:
            seen.add((d["local_code"], d["version"]))
            out.append({"local_code": d["local_code"], "version": d["version"], "label": d["label"]})
    return out


def reconcile(code, reg_entry):
    pd = pkg_dir(code)
    base = {"mission": "multi-crop-ontology-ingestion", "phase": "D-reconciliation-candidates",
            "status": "name-token candidates for reviewer queue only -- NOT exact equivalence",
            "reviewed_equivalent_count": 0, "co_code": code,
            "co_workbook_sha256": reg_entry.get("sha256")}
    pack_slug = PACK_FOR_CODE.get(code)
    if reg_entry.get("empty_worksheet"):
        base.update({"candidates": [], "verdict_basis": "empty_worksheet_no_content_to_reconcile"})
        return base
    if not pack_slug:
        base.update({"candidates": [], "verdict_basis": "no_supported_counterpart (no BijMantra crop pack for this crop)"})
        return base
    sys.path.insert(0, str(HERE))
    import ingest_co
    rows, _, _ = ingest_co.workbook_rows(RESOURCES / f"{code}.xlsx")
    header = list(rows[0])
    while header and not header[-1].strip():
        header.pop()
    recs_all = [dict(zip(header, r[:len(header)])) for r in rows[1:]]
    co_traits = {}
    for r in recs_all:
        tid = (r.get("Trait ID") or "").strip()
        if not tid:
            continue
        if tid not in co_traits:
            co_traits[tid] = {"trait_id": tid, "trait_name": (r.get("Trait name") or "").strip(),
                              "variable_ids": []}
        vid = (r.get("Variable ID") or "").strip()
        if vid and vid not in co_traits[tid]["variable_ids"]:
            co_traits[tid]["variable_ids"].append(vid)
    candidates = []
    for pt in pack_traits(pack_slug):
        ptoks = tokens(pt["label"] + " " + pt["local_code"])
        best, best_score = None, set()
        for ct in co_traits.values():
            score = ptoks & tokens(ct["trait_name"])
            if len(score) > len(best_score):
                best, best_score = ct, score
        if best and (len(best_score) >= 2 or any(len(t) >= 7 for t in best_score)):
            candidates.append({"pack_trait": pt, "co_trait": {"trait_id": best["trait_id"],
                               "trait_name": best["trait_name"],
                               "variable_id_count": len(best["variable_ids"]),
                               "variable_ids_sample": best["variable_ids"][:3]},
                               "matched_tokens": sorted(best_score),
                               "verdict": "label_similarity_only",
                               "note": "Heuristic name-token candidate; reviewer must compare method/scale/stage before any stronger claim."})
    base.update({"pack": pack_slug, "pack_traits_considered": len(pack_traits(pack_slug)),
                 "co_traits_considered": len(co_traits), "candidates": candidates,
                 "verdict_basis": "token-candidate generation; all relationships remain candidates"})
    if code == "CO_348":
        # Species differ: preserve comparison leads, but never present them
        # as same-taxon ontology mappings solely because labels overlap.
        base["taxon_warning"] = "CO_348 crops are Brassica/Brassica napus; pack is Brassica juncea (indian-mustard) -- candidates are cross-taxon review items only"
        base["taxon_compatibility"] = "cross_taxon_review_required"
        base["exact_mapping_eligible"] = False
        for candidate in candidates:
            candidate["candidate_scope"] = "cross_taxon_review_only"
            candidate["exact_mapping_eligible"] = False
    return base


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", action="store_true")
    ap.add_argument("--matrix", action="store_true")
    ap.add_argument("--reconcile", action="store_true")
    ap.add_argument("--codes", help="comma list for reconcile subset")
    a = ap.parse_args()
    if a.inventory:
        dump(inventory(), HERE / "SOURCE-INVENTORY.json"); print("inventory written")
    if a.matrix:
        dump(matrix(), HERE / "COVERAGE-MATRIX.json"); print("matrix written")
    if a.reconcile:
        reg = registry()
        codes = [c.strip() for c in a.codes.split(",")] if a.codes else sorted(SLUGS)
        for code in codes:
            if code in EXISTING_HAND_RECONCILED:
                print(code, "skipped (hand reconciliation preserved)")
                continue
            dump(reconcile(code, reg[code]), pkg_dir(code) / "candidate-reconciliation.json")
            print(code, "reconciled")
    return 0


if __name__ == "__main__":
    sys.exit(main())
