#!/usr/bin/env python3
"""Mission 043 — read-only candidate catalogue export (deterministic).

Exports citation/link-only metadata: exact (id,version), pack/crop/taxon,
kind, independently-authored record definitions, source citation metadata
(title/publisher/release/url/locator), rights projection, provenance and
candidate caveats. Never includes source full text/figures/tables (none are
held), never promotes status, never invents Crop Ontology identifiers.
Path-traversal-safe filters: crop must be a discovered slug.
"""
from __future__ import annotations
import evidence as ev

FORMAT = "bijmantra-candidate-catalogue-0.1.0"

def export_catalogue(index, crop=None, kind=None, taxon_contains=None):
    slugs = {p["crop"] for p in index["packs"]}
    if crop is not None and crop not in slugs:
        raise ValueError(f"UNKNOWN_CROP: {crop!r} not a discovered crop slug (path traversal rejected)")
    entries = []
    for e in index["records"]:
        if crop and e["crop"] != crop: continue
        if kind and e["kind"] != kind: continue
        if taxon_contains and taxon_contains.lower() not in str(e["taxon"]).lower(): continue
        srcs = []
        for s in ev.resolve_sources(index, e):
            if s["resolved"]:
                srcs.append({"id": s["id"], "title": s["title"], "publisher": s["publisher"],
                             "release": s["release"], "url": s["url"], "locator": s["locator"],
                             "rights_state": s["rights_state"]})
        entries.append({
            "id": e["id"], "version": e["version"], "kind": e["kind"], "crop": e["crop"],
            "pack_id": e["pack_id"], "pack_version": e["pack_version"],
            "namespace": e["namespace"], "local_code": e["local_code"], "label": e["label"],
            "definition": e["definition"], "status": e["status"],
            "taxon_scope": e["taxon"], "scope": e["scope"],
            "source_links": srcs, "provenance_locator": e["evidence_locator"],
            "source_release": e["source_release"], "evidence_class": e["evidence_class"],
            "refs": e["refs"],
            "predecessor": e["predecessor"], "superseded_by": e["superseded_by"],
            "formal_external_identifier": None,
            "caveats": [e["candidate_warning"],
                        "Rights state is an unverified projection; see source_links. No redistribution permission implied.",
                        "Proposed future terminology-catalogue mapping only; not published vocabulary."],
        })
    entries.sort(key=lambda x: (x["crop"], x["kind"], x["local_code"], x["version"]))
    return {"format": FORMAT, "status": "candidate",
            "warning": "CANDIDATE catalogue export — research records only; not approved standards; no production ingestion.",
            "tool_version": index["tool_version"], "input_fingerprint": index["fingerprint"],
            "filters": {"crop": crop, "kind": kind, "taxon_contains": taxon_contains},
            "counts": {"entries": len(entries), "packs": len({e['pack_id'] for e in entries})},
            "entries": entries}

# Proposed (not implemented) mapping to a future terminology catalogue:
FUTURE_MAPPING = {
    "id+version": "stable candidate identity -> catalogue concept revision (requires curator review before promotion)",
    "crop+taxon_scope": "scope facets; genus-level scopes must stay genus-labelled",
    "kind": "trait/method/scale/variable/protocol distinctions preserved; never flattened to labels",
    "source_links": "citation metadata only; rights_state carried verbatim, unverified stays unverified",
    "status": "candidate in export; promotion requires governed human decision outside this repository scope",
}
