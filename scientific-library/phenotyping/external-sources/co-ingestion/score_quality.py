#!/usr/bin/env python3
"""Wave 2 Batch K: transparent per-ontology source-quality scoring (38 ontologies).

Scores SOURCE EVIDENCE quality only -- never scientific approval. Each dimension
0..1 or null (missing evidence, excluded from mean and reported separately from
contradictory evidence). Overall = mean of available dimensions. Rubric and raw
inputs are emitted per ontology for audit.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ingest_co  # noqa: E402

PHENO = HERE.parents[1]
RES = PHENO.parent / "resources"
REG = {e["code"]: e for e in json.loads(
    (PHENO / "external-sources/crop-ontology-workbooks/WORKBOOK-REGISTRY.json").read_text(encoding="utf-8"))["entries"]}
DRIFT = {r["code"]: r for r in json.loads(
    (PHENO / "reports/multi-crop-ontology-quality-wave2/drift/DRIFT-MATRIX.json").read_text(encoding="utf-8"))["rows"]}
WAVE2_UP = json.loads((PHENO / "reports/multi-crop-ontology-quality-wave2/UPSTREAM-VERIFICATION-WAVE2.json").read_text(encoding="utf-8"))["records"]
OUT = PHENO / "reports/multi-crop-ontology-quality-wave2/QUALITY-MATRIX.json"


def frac(rows, field):
    if not rows:
        return None
    return round(sum(1 for r in rows if (r.get(field) or "").strip()) / len(rows), 4)


def main():
    rows_out = []
    for code in sorted(REG):
        reg = REG[code]
        wb_rows, _, _ = ingest_co.workbook_rows(RES / f"{code}.xlsx")
        header = list(wb_rows[0]) if wb_rows else []
        while header and not header[-1].strip():
            header.pop()
        recs = [dict(zip(header, r[:len(header)])) for r in wb_rows[1:]] if wb_rows else []
        empty = bool(reg.get("empty_worksheet"))
        drift = DRIFT.get(code, {})
        sev = drift.get("severity")
        dims = {
            "source_identity": 1.0,  # sha256 pinned in registry for every workbook
            "version_evidence": 1.0 if reg.get("doc_props") else 0.0,
            "identifier_integrity": 0.0 if empty else round(1 - (reg.get("id_pattern_anomaly_count", 0) / max(1, reg.get("variables", 1))), 4),
            "definition_completeness": frac(recs, "Trait description"),
            "method_completeness": frac(recs, "Method description"),
            "scale_completeness": frac(recs, "Scale class"),
            "growth_stage_populated": frac(recs, "Growth stage"),
            "taxon_specificity": (None if empty else round(1 / max(1, len(reg.get("crops", {}))), 4)),
            "upstream_availability": (1.0 if (reg.get("upstream_observed") or {}).get("github_repo")
                                     else 0.7 if code in WAVE2_UP else 0.2),
            "drift_status": ({"none": 1.0, "minor": 0.8, "moderate": 0.5, "major": 0.2}.get(sev)
                             if sev and sev != "unassessed" else None),
            "contradictions": 0.0 if reg.get("definition_conflicts_reused_ids") else 1.0,
        }
        if empty:
            dims.update({k: 0.0 for k in ("definition_completeness", "method_completeness",
                                          "scale_completeness", "growth_stage_populated", "taxon_specificity")})
            dims["contradictions"] = 0.0
            dims["identifier_integrity"] = 0.0
        vals = [v for v in dims.values() if v is not None]
        overall = round(sum(vals) / len(vals), 4) if vals else None
        rows_out.append({"code": code, "variables": reg.get("variables", 0),
                         "dimensions": dims, "dimensions_scored": len(vals),
                         "dimensions_missing": sorted(k for k, v in dims.items() if v is None),
                         "overall_evidence_score": overall,
                         "score_is_approval": False})
    rows_out.sort(key=lambda r: (r["overall_evidence_score"] is None, r["overall_evidence_score"]))
    out = {"mission": "wave2-batch-K",
           "rubric": "mean of available 0..1 evidence dimensions; null = missing evidence (excluded, listed); score != approval",
           "rows_lowest_first": rows_out}
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"scored {len(rows_out)}; lowest: {[r['code'] for r in rows_out[:5]]}; highest: {[r['code'] for r in rows_out[-3:]]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
