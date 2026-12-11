#!/usr/bin/env python3
"""Mission 044 — end-to-end readiness demonstration.

Answers the four required researcher questions using ONLY the implemented
tools (index M035, evidence M036, quality M037, semantics M038-041,
comparability M042, catalogue M043). Separate dashboard measures — never
collapsed into a single 'approved' score. Prints + writes reports/.
Run: python scientific-library/phenotyping/knowledge-operations/demonstrations/run_questions.py
"""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import index as idx, evidence as ev, quality as ql, comparability as comp, semantics as sem  # noqa: E402

def _vars(index, crop, text=None):
    return [e for e in idx.search(index, crop=crop, kind="variable", text=text)]

def _brief(e):
    return {"id": e["id"], "version": e["version"], "local_code": e["local_code"], "label": e["label"],
            "evidence_locator": e["evidence_locator"], "source_ids": e["source_ids"]}

def answer_questions(index):
    q1 = {"question": "Flowering variables/methods in wheat and maize; why heading/anthesis/silking must not be pooled?",
          "wheat_variables": [_brief(e) for e in _vars(index, "wheat") if "heading" in e["local_code"] or "anthesis" in e["local_code"]],
          "maize_variables": [_brief(e) for e in _vars(index, "maize") if "anthesis" in e["local_code"] or "silking" in e["local_code"]],
          "comparisons": [
              comp.compare(index, "wheat:heading-gs55-variable:1", "wheat:anthesis-gs61-variable:1"),
              comp.compare(index, "maize:anthesis-50-variable:1", "maize:silking-50-variable:1")],
          "answer": "GS55 heading, GS61 anthesis, maize anthesis and silking are distinct developmental events; the engine returns different_endpoint for both pairs. Wheat corpus uses heading/anthesis terminology (no 'flowering' label)."}
    fm_blast = [e for e in _vars(index, "finger-millet") if "blast" in e["local_code"]]
    q2 = {"question": "Finger-millet blast measurements; 2012 vs 2013 differences; open expert decisions?",
          "blast_variables": [_brief(e) for e in fm_blast],
          "comparison_2012_vs_2013": comp.compare(index, "finger-millet:neck-blast-lesion-class-2012-variable:2",
                                                  "finger-millet:finger-blast-visual-florets-2013-variable:1"),
          "versions_preserved": sorted({e["local_code"] for e in fm_blast}),
          "open_decisions": ["plant pathologist: 2012 full Methods — maturity stage placement (physiological maturity vs dough) and finger-blast denominator (M019 R1)",
                             "2012 v1 and v2 both preserved; neither rewritten"]}
    yield_vars = []
    for crop in ("pearl-millet", "finger-millet", "sorghum", "cotton", "soybean", "little-millet"):
        yield_vars += [{"crop": crop, **_brief(e)} for e in _vars(index, crop) if "yield" in e["local_code"] or "seed" in e["local_code"] and "weight" in e["local_code"]]
    q3 = {"question": "Yield/seed-mass measures that look similar but cannot be compared without denominator/moisture evidence?",
          "measures_found": yield_vars,
          "comparisons": [
              comp.compare(index, "pearl-millet:grain-yield-per-area:1", "finger-millet:grain-yield-five-plant-mean:1"),
              comp.compare(index, "soybean:hundred-seed-weight-1984-variable:1", "sorghum:hundred-seed-mass-twelve-percent:1"),
              comp.compare(index, "cotton:lint-yield:1", "cotton:seed-yield:1")],
          "answer": "Per-area vs per-plant denominators are incompatible without plant density; soybean 13-15% vs millet 12% moisture bases differ; lint vs seed yield are different products."}
    q4 = {"question": "Soybean / Indian mustard methods, taxon/edition scope, unresolved source rights?",
          "soybean_variables": [_brief(e) for e in _vars(index, "soybean")],
          "mustard_variables": [_brief(e) for e in _vars(index, "indian-mustard")],
          "taxon_scopes": {s["crop"]: s["taxon"] for s in sem.taxon_scopes(index) if s["crop"] in ("soybean", "indian-mustard")},
          "rights": {}}
    for crop in ("soybean", "indian-mustard"):
        rows = []
        for e in _vars(index, crop):
            for s in ev.resolve_sources(index, e):
                rows.append({"record": e["local_code"], "source_id": s["id"], "rights_state": s.get("rights_state")})
        q4["rights"][crop] = rows
    q4["answer"] = "Soybean: IBPGR 1984, Glycine max (R1-locked flowering). Mustard: Brassica juncea ONLY (PPV&FRA DUS bands; carinata/rapa/napus separate). All source rights_state=unverified."
    return [q1, q2, q3, q4]

def dashboard(index):
    rep = ql.assess_all(index)
    inv = ev.source_inventory(index)
    complete = sum(1 for p in rep["profiles"] if p.get("completeness_ratio") == 1.0)
    return {
      "technical_integrity": {"packs_discovered": index["counts"]["packs"], "records_indexed": index["counts"]["records"],
                              "sources_indexed": index["counts"]["sources"], "fingerprint": index["fingerprint"],
                              "validator": "run separately (see READINESS.md evidence); index build fails on duplicate/broken refs"},
      "evidentiary_completeness": {"variables_assessed": rep["variables_assessed"], "fully_present_variables": complete,
                                   "field_states": rep["field_states"],
                                   "mean_completeness_by_crop": {k: v["mean_completeness"] for k, v in rep["by_crop"].items()}},
      "reviewer_status": {"reviewed_equivalent_count": 0, "scientific_approvals": 0,
                          "note": "no signed human decisions on file; agent audits (M027/M032) are not peer review"},
      "rights_status": {"permission_evidenced": inv["by_rights_state"].get("permission_evidenced", 0),
                        "unverified": inv["by_rights_state"].get("unverified", 0),
                        "total_sources": inv["total_sources"], "note": "projection only; steward decisions required per item"},
      "integrated_score": None,
      "integrated_score_note": " deliberately none — measures are reported separately and must not be collapsed into an approval score"}

def main():
    index = idx.build_index()
    answers = answer_questions(index)
    dash = dashboard(index)
    out = Path(__file__).resolve().parents[1] / "reports"
    out.mkdir(parents=True, exist_ok=True)
    (out / "answers-044.json").write_text(json.dumps({"answers": answers}, indent=1, sort_keys=True) + "\n")
    (out / "readiness-dashboard.json").write_text(json.dumps(dash, indent=1, sort_keys=True) + "\n")
    for i, a in enumerate(answers, 1):
        print(f"Q{i}: {a['question']}")
        if "answer" in a: print(f"  -> {a['answer']}")
        for key in ("comparisons", "comparison_2012_vs_2013"):
            for c in a.get(key, []) if isinstance(a.get(key, []), list) else [a.get(key)]:
                if c: print(f"  verdict {c['a']['local_code']} vs {c['b']['local_code']}: {c['verdict']}")
    print(f"records={dash['technical_integrity']['records_indexed']} vars_assessed={dash['evidentiary_completeness']['variables_assessed']} "
          f"complete={dash['evidentiary_completeness']['fully_present_variables']} reviewed_equiv=0 rights_unverified={dash['rights_status']['unverified']}")
    print(f"wrote {out}/answers-044.json and readiness-dashboard.json")
    return 0

if __name__ == "__main__":
    sys.exit(main())
