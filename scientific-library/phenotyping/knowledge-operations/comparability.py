#!/usr/bin/env python3
"""Mission 042 — cross-crop comparability safety engine (read-only, conservative).

Verdicts: different_endpoint | incompatible_scale | label_similarity_only |
conditionally_comparable_unapproved | reviewed_equivalent | unknown.
Default is `unknown`. `reviewed_equivalent` requires an auditable signed
decision (reviewer + date + evidence) supplied by a human — count is 0
unless such decisions are actually provided. The frozen Mission 020
crosswalk is ingested as-is, never rewritten as approved ontology.
"""
from __future__ import annotations
import json
from pathlib import Path
import index as idx
import semantics as sem

MAP = {"different_biological_endpoint": "different_endpoint",
       "incompatible_scale": "incompatible_scale",
       "same_label_only": "label_similarity_only",
       "method_comparable_with_conditions": "conditionally_comparable_unapproved",
       "same_construct_candidate": "conditionally_comparable_unapproved"}

def load_crosswalk(root=None):
    root = root or idx.repo_root()
    p = root / "scientific-library/phenotyping/reports/cross-crop-harmonization-020/CROSSWALK.json"
    return json.loads(p.read_text(encoding="utf-8"))

def parse_ref(index, ref):
    parts = ref.split(":")
    if len(parts) == 2 and len(parts[0]) == 36:  # <uuid>:<version>
        return idx.find(index, parts[0], int(parts[1]))
    if len(parts) == 3:  # <crop>:<local_code>:<version>
        return idx.find_by_code(index, parts[0], parts[1], int(parts[2]))
    raise idx.IndexError_(f"ambiguous/unparsable record reference {ref!r}; use '<id>:<version>' or '<crop>:<local_code>:<version>'")

def _scale_of(index, entry):
    ref = entry["refs"].get("scale_ref")
    if not ref: return None
    s = index["_by_key"].get((ref["id"], ref["version"]))
    return ((s.get("details") or {}).get("scale_type"), (s.get("details") or {}).get("unit")) if s else None

def compare(index, a_ref, b_ref, decisions=None):
    a, b = parse_ref(index, a_ref), parse_ref(index, b_ref)
    base = {"a": {"crop": a["crop"], "id": a["id"], "version": a["version"], "local_code": a["local_code"]},
            "b": {"crop": b["crop"], "id": b["id"], "version": b["version"], "local_code": b["local_code"]},
            "reviewed_equivalent_count": 0}
    if (a["id"], a["version"]) == (b["id"], b["version"]):
        return {**base, "verdict": "unknown", "reason": "self-comparison carries no equivalence evidence"}
    # 1) genuine signed human decision only
    for d in (decisions or []):
        pair = {(d.get("a_id"), d.get("a_version")), (d.get("b_id"), d.get("b_version"))}
        if pair == {(a["id"], a["version"]), (b["id"], b["version"])} and \
           d.get("reviewer") and d.get("decision_date") and d.get("evidence"):
            return {**base, "verdict": "reviewed_equivalent", "reviewed_equivalent_count": 1,
                    "decision": d, "reason": "auditable signed human decision on file"}
    # 2) frozen Mission 020 crosswalk (symmetric ingestion)
    cw = load_crosswalk()
    for r in cw["relationships"]:
        ka = (r["a"]["id"], r["a"]["version"]); kb = (r["b"]["id"], r["b"]["version"])
        if {ka, kb} == {(a["id"], a["version"]), (b["id"], b["version"])}:
            return {**base, "verdict": MAP[r["relation"]], "source": "Mission 020 crosswalk (candidate, frozen)",
                    "conditions": r.get("conditions"), "crosswalk_relation": r["relation"]}
    # 3) domain semantics profiles (M038-M041)
    v = sem.pair_verdict(a["local_code"], b["local_code"])
    if v:
        return {**base, "verdict": v, "source": "knowledge-operations semantics profiles (M038-M041)"}
    # 4) scale-type guard (both variables with scales)
    sa, sb = _scale_of(index, a), _scale_of(index, b)
    if sa and sb and ((sa[0] in ("nominal", "ordinal")) != (sb[0] in ("nominal", "ordinal"))):
        return {**base, "verdict": "incompatible_scale", "reason": f"categorical scale ({sa[0] or sb[0]}) vs continuous/integer — no reviewed transform"}
    # 5) genus-scope guard
    if "spp." in str(a["taxon"]) or "spp." in str(b["taxon"]):
        return {**base, "verdict": "unknown", "reason": "genus-level scope on at least one side; species transfer not reviewer-evidenced"}
    return {**base, "verdict": "unknown",
            "reason": "no crosswalk relation, domain profile, or signed decision — similarity of names/units/tags is not equivalence evidence"}
