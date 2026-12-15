#!/usr/bin/env python3
"""PACK-EXPAND-008 claim-level audit register for the nine deep packs.

Roadmap governance (PACK-EXPAND-001 §6): a claim-level audit (PACK-HARDEN-002
style) applies to the older packs before/within Phase B deepening, so new
additions do not duplicate unaudited existing definitions. This register
grades every pre-existing TRAIT record in the nine deep packs on locator
specificity + in-locator ambiguity flags, and carries each pack's recorded
unresolved items verbatim. It is a locator/basis audit from pack records
themselves; it does not re-inspect every original source (sources re-fetched
for new traits are SHA-verified separately in VALIDATION-REPORT.md).

Run BEFORE any PACK-EXPAND-008 expansion edits (reads live pack state).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACKS = ["rice", "sorghum", "pearl-millet", "groundnut", "pigeonpea",
         "wheat", "maize", "cotton", "finger-millet"]
AMBIGUITY_PHRASES = ["not independently verified", "not inspected", "abstract",
                     "unversioned", "unverified", "transcription",
                     "live catalogue", "restricted", "assumed", "unfrozen"]
LOCATOR_RE = re.compile(r"(descriptor|characteristic|char\.|printed|pp\.|p\.)", re.I)


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def main():
    rows = []
    packs = {}
    for pack in PACKS:
        base = PHENO / "crops" / pack / "0.1.0"
        man = load(base / "manifest.json")
        rep = load(base / "report.json")
        srcs = {}
        for rel in man["source_files"]:
            s = load(base / rel)
            srcs[s["id"]] = s.get("title", "")
        traits = []
        for rel in man["record_files"]:
            r = load(base / rel)
            if r["kind"] != "trait":
                continue
            loc = r.get("provenance", {}).get("evidence_locator", "") or ""
            complete = bool(LOCATOR_RE.search(loc) and re.search(r"\d", loc))
            flags = [p for p in AMBIGUITY_PHRASES if p in loc.lower()]
            if flags:
                status = "partially_supported_ambiguity_flagged"
            elif complete:
                status = "supported_locator_complete"
            else:
                status = "partially_supported_locator_partial"
            row = {
                "pack": pack,
                "record_id": r["id"],
                "version": r["version"],
                "local_code": r["local_code"],
                "label": r.get("label", ""),
                "source_ids": r.get("source_ids", []),
                "source_titles": [srcs.get(s, "") for s in r.get("source_ids", [])],
                "evidence_locator": loc,
                "audit_status": status,
                "ambiguity_flags_in_locator": flags,
            }
            rows.append(row)
            traits.append(row)
        # version-duplicate groups (same local_code, multiple versions)
        from collections import Counter
        dup = {k: v for k, v in Counter(t["local_code"] for t in traits).items() if v > 1}
        packs[pack] = {
            "trait_records": len(traits),
            "distinct_trait_slugs": len({t["local_code"].removesuffix("-trait") for t in traits}),
            "status_counts": dict(Counter(t["audit_status"] for t in traits)),
            "version_duplicate_local_codes": dup,
            "unresolved_from_pack_report": rep.get("unresolved") or [],
        }
    out = {
        "mission": "PACK-EXPAND-008",
        "scope": "Claim-level locator/basis audit of pre-existing trait records in the nine Phase B deep packs, run before expansion additions.",
        "method": ("supported_locator_complete = locator names a descriptor/characteristic/page with a number and carries no ambiguity phrase; "
                   "partially_supported_locator_partial = locator lacks descriptor/characteristic/page numbering; "
                   "partially_supported_ambiguity_flagged = locator itself flags transcription/abstract/unverified/restricted basis. "
                   "Pack unresolved items are carried verbatim; no grade claims re-inspection of every original."),
        "packs": packs,
        "rows": rows,
    }
    p = HERE / "CLAIM-AUDIT-008.json"
    p.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", p, "rows", len(rows))
    for pack, v in packs.items():
        print(pack, v["trait_records"], "traits;", v["status_counts"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
