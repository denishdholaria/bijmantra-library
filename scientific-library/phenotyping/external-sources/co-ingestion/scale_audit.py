#!/usr/bin/env python3
"""Wave 2 Batch I: cross-crop measurement-scale audit (read-only, stdlib).

Scans every workbook's distinct scales for: class distribution, numeric scales
without limits, percent scales on 0-1 vs 0-100 domains, inverted limits, and
same-trait-name scales with conflicting classes (the CO358 fibre-maturity
pattern). Emits SCALE-AUDIT.json. Nothing is converted or rewritten.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
from collections import Counter, defaultdict

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ingest_co  # noqa: E402

RES = HERE.parents[2] / "resources"
OUT = HERE.parents[1] / "reports/multi-crop-ontology-quality-wave2/SCALE-AUDIT.json"


def num(v):
    try:
        return float(str(v).strip())
    except Exception:
        return None


def main():
    per_code = {}
    suspicious = []
    for wb in sorted(RES.glob("CO_*.xlsx")):
        code = wb.stem
        rows, _, _ = ingest_co.workbook_rows(wb)
        if not rows:
            per_code[code] = {"empty": True}
            continue
        header = list(rows[0])
        while header and not header[-1].strip():
            header.pop()
        recs = [dict(zip(header, r[:len(header)])) for r in rows[1:]]
        scales = {}
        trait_scales = defaultdict(set)
        for r in recs:
            sid = (r.get("Scale ID") or "").strip()
            if sid and sid not in scales:
                scales[sid] = {"scale_id": sid, "name": (r.get("Scale name") or "").strip(),
                               "class": (r.get("Scale class") or "").strip(),
                               "lower": num(r.get("Lower limit")), "upper": num(r.get("Upper limit"))}
            tname = (r.get("Trait name") or "").strip()
            mname = (r.get("Method name") or "").strip()
            if tname and sid:
                # Same trait+method with >1 scale class = true conflict (fibre-maturity pattern);
                # same trait across different methods is legitimate multiplicity.
                trait_scales[(tname, mname)].add(((r.get("Scale class") or "").strip(), sid))
        classes = Counter(s["class"] for s in scales.values())
        pct_0_1 = [s for s in scales.values() if "%" in s["name"] and s["lower"] == 0 and s["upper"] == 1]
        pct_0_100 = [s for s in scales.values() if "%" in s["name"] and s["lower"] == 0 and s["upper"] == 100]
        inverted = [s for s in scales.values() if s["lower"] is not None and s["upper"] is not None and s["lower"] > s["upper"]]
        numeric_no_limits = [s for s in scales.values()
                             if s["class"].lower().startswith("numerical") and s["lower"] is None and s["upper"] is None]
        conflicts = {" | ".join(t): sorted(v) for t, v in trait_scales.items()
                     if len({c for c, _ in v}) > 1}
        per_code[code] = {"scales": len(scales), "classes": dict(classes),
                          "percent_0_1": len(pct_0_1), "percent_0_100": len(pct_0_100),
                          "inverted_limits": [s["scale_id"] for s in inverted],
                          "numeric_without_limits": len(numeric_no_limits),
                          "trait_scale_class_conflicts": {k: v for k, v in list(conflicts.items())[:10]},
                          "trait_scale_class_conflict_count": len(conflicts)}
        for t in conflicts:
            suspicious.append({"code": code, "kind": "trait_multiple_scale_classes", "trait_name": t,
                               "severity": "medium",
                               "detail": conflicts[t],
                               "note": "multi-scale family: variables under one trait+method span scale classes; select by variable ID, never by trait name alone"})
        for s in inverted:
            suspicious.append({"code": code, "kind": "inverted_limits", "scale_id": s["scale_id"],
                               "severity": "high", "detail": [s["lower"], s["upper"]]})
        if pct_0_1 and pct_0_100:
            suspicious.append({"code": code, "kind": "percent_both_0_1_and_0_100", "severity": "medium",
                               "detail": {"n_0_1": len(pct_0_1), "n_0_100": len(pct_0_100)}})
    out = {"mission": "wave2-batch-I", "method": "distinct-scale scan of supplied workbooks (read-only)",
           "conversion_policy": "no automatic 0-1<->0-100 or unit conversion; equal numbers != equal measurements",
           "per_code": per_code, "suspicious": suspicious,
           "totals": {"suspicious_entries": len(suspicious),
                      "trait_scale_conflicts": sum(1 for s in suspicious if s["kind"] == "trait_multiple_scale_classes"),
                      "inverted_limits": sum(1 for s in suspicious if s["kind"] == "inverted_limits"),
                      "percent_both_domains": sum(1 for s in suspicious if s["kind"] == "percent_both_0_1_and_0_100")}}
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(out["totals"], indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
