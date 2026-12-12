#!/usr/bin/env python3
"""Wave 3 Batch D: reviewed-evidence matrix for all 48 candidate pairs.

Joins packet evidence + deep_review + exclusion rationale + safeguard
assessment + dossier recommendation (where present). Exclusion rationales are
spot-verified mechanically: quarantined pairs must show disjoint measurand
tokens or a safeguard veto. Output: REVIEWED-EVIDENCE-MATRIX.json (deterministic).
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
W3 = PHENO / "reports/multi-crop-ontology-quality-wave3"
sys.path.insert(0, str(HERE))
import semantic_safeguards as ss  # noqa: E402


def main():
    dossiers = {}
    idx_file = W3 / "DOSSIER-INDEX.json"
    if idx_file.is_file():
        dossiers = {d["packet_id"]: d["recommendation"] for d in json.loads(idx_file.read_text(encoding="utf-8"))["dossiers"]}
    packets = []
    for f in sorted((W3 / "packets").glob("*.json")):
        p = json.loads(f.read_text(encoding="utf-8"))
        sg = ss.assess(p)
        excl = p["scientific_evidence"]["exclusion"]
        entry = {
            "packet_id": p["packet_id"],
            "local_trait": p["identification"]["local_trait"],
            "source_trait": p["identification"]["source_trait"],
            "verdict_before_wave3": p["proposed_disposition"],
            "quarantined_negative_control": excl["quarantined"],
            "exclusion_rationale": excl["rationale"],
            "safeguard": sg,
            "dossier_recommendation": dossiers.get(p["packet_id"]),
            "evidence_completeness": {"co_variable_count": len(p["scientific_evidence"].get("co_variables", [])),
                                      "pack_chain_found": bool((p["scientific_evidence"].get("pack_chain") or {}).get("found")),
                                      "missing_evidence": p["comparability_assessment"].get("missing_evidence", [])},
        }
        packets.append(entry)
    quarantined_without_support = [e["packet_id"] for e in packets
                                   if e["quarantined_negative_control"] and not e["safeguard"]["veto"]
                                   and "disease" not in str(e["safeguard"]["signals"]).lower()
                                   and not e["safeguard"]["signals"]]
    out = {"mission": "wave3-batch-D", "pairs": len(packets),
           "quarantined_without_any_safeguard_signal": quarantined_without_support,
           "candidate_equiv_safeguard_vetoes": [e["packet_id"] for e in packets
                                                if e["verdict_before_wave3"] == "candidate_equivalent_pending_review"
                                                and e["safeguard"]["veto"]],
           "rows": packets}
    (W3 / "REVIEWED-EVIDENCE-MATRIX.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"matrix: {len(packets)} pairs; quarantined w/o safeguard signal: {len(quarantined_without_support)}; "
          f"candidate-equiv vetoes: {out['candidate_equiv_safeguard_vetoes']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
