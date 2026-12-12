#!/usr/bin/env python3
"""Wave 3 Batch I: review-readiness classification for all 48 candidates.

Statuses (mutually exclusive, independently_approved is NEVER emitted by agents):
  ready_for_reviewer      dossier complete + verdict in {candidate_equiv, related} + no safeguard veto
  evidence_complete       dossier present but verdict is a mismatch class (packet complete, dispute documented)
  scientifically_disputed scale/taxonomic/incompatible verdicts (sources conflict by design)
  evidence_incomplete     missing evidence recorded or no dossier and verdict weak
Rights review flag is true for every candidate (per-snapshot steward review pending globally).
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
W3 = PHENO / "reports/multi-crop-ontology-quality-wave3"


def main():
    matrix = json.loads((W3 / "REVIEWED-EVIDENCE-MATRIX.json").read_text(encoding="utf-8"))["rows"]
    dossiers = {d["packet_id"]: d["recommendation"] for d in json.loads((W3 / "DOSSIER-INDEX.json").read_text(encoding="utf-8"))["dossiers"]}
    rows = []
    for r in matrix:
        verdict = r["verdict_before_wave3"]
        has_dossier = r["packet_id"] in dossiers
        rec = dossiers.get(r["packet_id"], "")
        if rec.startswith("related_concept"):
            verdict = "related_concept"
        elif rec.startswith("candidate_equivalent_pending_review"):
            verdict = "candidate_equivalent_pending_review"
        veto = r["safeguard"]["veto"]
        if verdict in ("scale_mismatch", "taxonomic_mismatch", "explicitly_incompatible"):
            status = "scientifically_disputed"
        elif has_dossier and verdict in ("candidate_equivalent_pending_review", "related_concept") and not veto:
            status = "ready_for_reviewer"
        elif has_dossier:
            status = "evidence_complete"
        elif r["evidence_completeness"]["missing_evidence"] or verdict == "insufficient_evidence":
            status = "evidence_incomplete"
        elif verdict in ("candidate_equivalent_pending_review", "related_concept") and not veto:
            status = "evidence_complete"
        else:
            status = "evidence_incomplete"
        rows.append({"packet_id": r["packet_id"], "verdict_proposal": verdict,
                     "verdict_before_wave3": r["verdict_before_wave3"], "dossier_recommendation": rec or None,
                     "readiness": status, "has_dossier": has_dossier, "safeguard_veto": veto,
                     "rights_review_required": True,
                     "reviewer_expertise": ("crop scientist (trait domain) + ontology reviewer"
                                            if verdict != "taxonomic_mismatch" else
                                            "crop scientist + taxonomist (cross-taxon ruling)"),
                     "additional_retrieval_needed": bool(r["evidence_completeness"]["missing_evidence"]),
                     "independently_approved": False})
    from collections import Counter
    counts = Counter(r["readiness"] for r in rows)
    assert not any(r["independently_approved"] for r in rows)
    out = {"mission": "wave3-batch-I", "counts": dict(counts), "rows": rows,
           "note": "readiness != approval; no row can be independently_approved by this generator"}
    (W3 / "REVIEW-READINESS.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    queue = ["# Reviewer queue (Wave 3 Batch I)", "",
             f"Counts: {dict(counts)} · independently approved: **0**", "",
             "## Ready for reviewer (packet complete, decision pending)"]
    for r in rows:
        if r["readiness"] == "ready_for_reviewer":
            queue.append(f"- `{r['packet_id']}` ({r['verdict_proposal']})")
    queue += ["", "## Scientifically disputed (mismatch classes — no reviewer time needed unless challenging the evidence)",
              "## Evidence incomplete (retrieval/deepening needed first)"]
    for r in rows:
        if r["readiness"] == "evidence_incomplete":
            queue.append(f"- `{r['packet_id']}` ({r['verdict_proposal']})")
    (W3 / "REVIEWER-QUEUE.md").write_text("\n".join(queue) + "\n", encoding="utf-8")
    print(dict(counts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
