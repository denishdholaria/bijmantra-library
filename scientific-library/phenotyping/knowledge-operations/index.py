#!/usr/bin/env python3
"""Mission 035 — deterministic read-only candidate knowledge index.

Discovers crop packs through manifests, resolves every enumerated record and
source by exact (id, version) identity, and answers search queries. Derived
in memory / on demand; no redundant copy of source records is committed.
Stdlib only. Read-only over crops/.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path

TOOL_VERSION = "knowledge-operations-0.1.0"

class IndexError_(ValueError):
    pass

def repo_root():
    return Path(__file__).resolve().parents[3]

def crops_dir(root=None):
    return (root or repo_root()) / "scientific-library/phenotyping/crops"

def _load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))

def source_fingerprint(root=None):
    """SHA-256 over sorted relpath+bytes of every manifest-enumerated file.

    Detects a stale index: recompute and compare with the fingerprint stored
    in a built index; any byte change in enumerated files flips it."""
    h = hashlib.sha256()
    crops = crops_dir(root)
    for mpath in sorted(crops.glob("*/*/manifest.json")):
        m = _load(mpath)
        for rel in [str(mpath)] + [str(mpath.parent / f) for f in m.get("record_files", [])] + \
                   [str(mpath.parent / f) for f in m.get("source_files", [])]:
            p = Path(rel)
            h.update(str(p.relative_to(crops)).encode())
            h.update(p.read_bytes())
    return h.hexdigest()

def build_index(root=None):
    root = root or repo_root()
    crops = crops_dir(root)
    entries, sources, packs = [], [], []
    seen = {}
    for mpath in sorted(crops.glob("*/*/manifest.json")):
        m = _load(mpath)
        slug = mpath.parent.parent.name
        pack_sources = {}
        for f in m.get("source_files", []):
            s = _load(mpath.parent / f)
            key = s["id"]
            rec = {"id": s["id"], "crop": slug, "pack_id": m["pack_id"], "file": f,
                   "title": s.get("title"), "publisher": s.get("publisher"),
                   "release": s.get("release"), "url": s.get("url"),
                   "evidence_locator": s.get("evidence_locator"),
                   "source_type": s.get("source_type"),
                   "licence_status": s.get("licence_status"),
                   "redistribution_allowed": s.get("redistribution_allowed"),
                   "licence_evidence": s.get("licence_evidence"),
                   "notes": s.get("notes")}
            pack_sources[key] = rec; sources.append(rec)
        for f in m.get("record_files", []):
            r = _load(mpath.parent / f)
            key = (r["id"], r["version"])
            if key in seen:
                raise IndexError_(f"duplicate record identity {key}: {seen[key]} and {mpath.parent / f}")
            seen[key] = str(mpath.parent / f)
            for sid in r.get("source_ids", []) or []:
                if sid not in pack_sources:
                    raise IndexError_(f"{mpath.parent / f}: unresolved source_id {sid} in pack {m['pack_id']}")
            det = r.get("details", {})
            refs = {}
            for field in ("trait_ref", "method_ref", "scale_ref", "variable_ref"):
                if field in det:
                    refs[field] = {"id": det[field]["id"], "version": det[field]["version"]}
            entries.append({
                "crop": slug, "pack_id": m["pack_id"], "pack_version": m.get("version"),
                "id": r["id"], "version": r["version"], "kind": r["kind"],
                "namespace": r.get("namespace"), "local_code": r.get("local_code"),
                "label": r.get("label"), "definition": r.get("definition"),
                "status": r.get("status"), "taxon": (r.get("scope") or {}).get("taxon"),
                "scope": r.get("scope") or {},
                "source_ids": list(r.get("source_ids", []) or []),
                "file": str((mpath.parent / f).relative_to(root)),
                "evidence_locator": (r.get("provenance") or {}).get("evidence_locator"),
                "source_release": (r.get("provenance") or {}).get("source_release"),
                "evidence_class": r.get("evidence_class"),
                "predecessor": r.get("predecessor"), "superseded_by": r.get("superseded_by"),
                "refs": refs, "details": r.get("details") or {},
                "candidate_warning": "CANDIDATE research record — not an approved scientific standard.",
            })
        packs.append({"crop": slug, "pack_id": m["pack_id"], "version": m.get("version"),
                      "taxon": m.get("taxon_scientific_name"), "status": m.get("status"),
                      "records": len(m.get("record_files", [])), "sources": len(m.get("source_files", []))})
    by_key = {(e["id"], e["version"]): e for e in entries}
    for e in entries:  # broken variable refs must fail loudly
        for field, ref in e["refs"].items():
            if (ref["id"], ref["version"]) not in by_key:
                raise IndexError_(f"{e['file']}: broken {field} -> {ref}")
    return {"tool_version": TOOL_VERSION, "fingerprint": source_fingerprint(root),
            "base": "discovered-from-manifests (not hardcoded)",
            "packs": sorted(packs, key=lambda p: p["crop"]),
            "counts": {"packs": len(packs), "records": len(entries), "sources": len(sources)},
            "records": entries, "sources": sources,
            "_by_key": by_key}

def find(index, record_id, version):
    e = index["_by_key"].get((record_id, int(version)))
    if e is None:
        raise IndexError_(f"no record ({record_id}, {version}) in index")
    return e

def find_by_code(index, crop, local_code, version=1):
    hits = [e for e in index["records"] if e["crop"] == crop and e["local_code"] == local_code and e["version"] == int(version)]
    if len(hits) != 1:
        raise IndexError_(f"expected exactly 1 record {crop}/{local_code}:v{version}, found {len(hits)}")
    return hits[0]

def public(index):
    return {k: v for k, v in index.items() if not k.startswith("_")}

def search(index, text=None, crop=None, kind=None):
    out = []
    for e in index["records"]:
        if crop and e["crop"] != crop: continue
        if kind and e["kind"] != kind: continue
        if text:
            hay = " ".join(str(e.get(f) or "") for f in ("label", "local_code", "definition")).lower()
            if text.lower() not in hay: continue
        out.append(e)
    return sorted(out, key=lambda e: (e["crop"], e["kind"], e["local_code"], e["version"]))
