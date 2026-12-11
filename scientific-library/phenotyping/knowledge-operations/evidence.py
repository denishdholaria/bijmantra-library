#!/usr/bin/env python3
"""Mission 036 — end-to-end evidence & rights traceability (read-only resolver).

Joins each record to its pack-qualified source metadata. rights_state is an
EXTERNAL diagnostic projection only — canonical source metadata is never
mutated. `permission_evidenced` requires licence_evidence text; even then it
is a projection requiring human authorization (count is reported, and is 0
on current data). Internet availability never implies permission.
"""
from __future__ import annotations

def rights_state(source):
    """Conservative projection: unverified | permission_evidenced | restricted | unresolved."""
    if source.get("licence_status") == "restricted":
        return "restricted"
    if source.get("licence_status") == "verified" and source.get("licence_evidence"):
        return "permission_evidenced"  # projection only; human authorization still required
    if source.get("licence_status") == "verified":
        return "unverified"  # verified flag without scoped evidence is not permission here
    return "unverified"

def resolve_sources(index, entry):
    """Pack-qualified source resolution for one indexed record."""
    by_pack = {(s["pack_id"], s["id"]): s for s in index["sources"]}
    out = []
    for sid in entry["source_ids"]:
        s = by_pack.get((entry["pack_id"], sid))
        if s is None:
            out.append({"id": sid, "resolved": False, "defect": "source_id not found in same pack"})
        else:
            out.append({"id": sid, "resolved": True, "title": s["title"], "publisher": s["publisher"],
                        "release": s["release"], "url": s["url"], "locator": s["evidence_locator"],
                        "source_type": s["source_type"], "licence_status": s["licence_status"],
                        "redistribution_allowed": s["redistribution_allowed"],
                        "rights_state": rights_state(s),
                        "rights_note": "projection only — canonical metadata unchanged; human rights decision required"})
    return out

def trace(index, record_id, version):
    from index import find  # sibling module (same dir on sys.path when run as script/tests)
    e = find(index, record_id, version)
    return {"record": e, "sources": resolve_sources(index, e),
            "provenance_locator": e["evidence_locator"], "source_release": e["source_release"],
            "candidate_warning": e["candidate_warning"]}

def source_inventory(index):
    """Contemporary inventory + reconciliation vs Mission 019's 112-source snapshot."""
    rows = []
    for s in index["sources"]:
        defects = []
        if not s.get("evidence_locator"): defects.append("EMPTY_EVIDENCE_LOCATOR")
        if s.get("licence_status") == "verified" and not s.get("redistribution_allowed"):
            defects.append("LICENCE_CONTRADICTION_CANDIDATE")  # flagged, never auto-resolved
        rows.append({**{k: s.get(k) for k in ("id", "crop", "pack_id", "title", "publisher", "release", "licence_status", "redistribution_allowed")},
                     "rights_state": rights_state(s), "defects": defects})
    # global duplicate source ids (same literal in multiple packs)?
    seen, dups = {}, []
    for s in index["sources"]:
        if s["id"] in seen and seen[s["id"]] != s["pack_id"]: dups.append(s["id"])
        seen[s["id"]] = s["pack_id"]
    from collections import Counter
    return {"total_sources": len(rows),
            "by_rights_state": dict(Counter(r["rights_state"] for r in rows)),
            "by_licence_status": dict(Counter(str(r["licence_status"]) for r in rows)),
            "global_duplicate_source_ids_across_packs": sorted(set(dups)),
            "m019_snapshot_sources": 112,
            "delta_vs_m019": len(rows) - 112,
            "new_source_rows_note": "delta = sources added by M022-M026/M029-M031 packs (2+2+1+1+1+1+1+1=10)",
            "rows": rows}

def reviewer_action_rows(index):
    """Item-specific (not generic) rights actions: one row per unverified source, grouped by pack."""
    inv = source_inventory(index)
    actions = []
    for r in inv["rows"]:
        if r["rights_state"] != "permission_evidenced":
            actions.append({"source_id": r["id"], "pack_id": r["pack_id"], "crop": r["crop"],
                            "action": "rights steward: record grant/link-only/quarantine per item (M019 workflow)",
                            "current_state": r["rights_state"]})
    return actions
