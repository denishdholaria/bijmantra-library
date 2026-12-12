#!/usr/bin/env python3
"""Wave 2 Batch J: evidence-ranked review queue for the 48 deep-reviewed candidates.

Ranking features (explainable, no approval semantics):
  verdict_bonus      candidate_equivalent_pending_review > related > others
  lexical_idf        token overlap weighted by inverse document frequency over
                     CO trait names (generic tokens like date/emergence down-weighted)
  scale_compatible   from deep_review verdict (not scale/taxonomic mismatch)
  entity_overlap     pack anatomy/definition token overlap with CO entity
All 48 candidates are preserved (set-equality asserted by tests); only order/priority changes.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import re
from collections import Counter

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
EXT = PHENO / "external-sources"
OUT = PHENO / "reports/multi-crop-ontology-quality-wave2/RANKED-REVIEW-QUEUE.json"
SLUGS = ["rice-co320", "sorghum-co324", "pearl-millet-co327", "groundnut-co337",
         "soybean-co336", "chickpea-co338", "pigeonpea-co341", "brassica-co348"]
VERDICT_BONUS = {"candidate_equivalent_pending_review": 3.0, "related_concept": 1.5,
                 "insufficient_evidence": 0.0, "scale_mismatch": -1.0,
                 "measurement_context_mismatch": -1.0, "taxonomic_mismatch": -2.0,
                 "explicitly_incompatible": -3.0}


def toks(text):
    return {t for t in re.findall(r"[a-z0-9]+", str(text).lower()) if len(t) >= 4}


def main():
    docs = {}
    df = Counter()
    all_cands = []
    for slug in SLUGS:
        doc = json.loads((EXT / slug / "candidate-reconciliation.json").read_text(encoding="utf-8"))
        docs[slug] = doc
        for c in doc["candidates"]:
            all_cands.append((slug, c))
            for t in toks(c["co_trait"]["trait_name"]):
                df[t] += 1
    n = max(1, len(all_cands))
    rows = []
    for slug, c in all_cands:
        dr = c["deep_review"]
        ptoks = toks(c["pack_trait"]["label"] + " " + c["pack_trait"]["local_code"])
        ctoks = toks(c["co_trait"]["trait_name"])
        overlap = ptoks & ctoks
        idf_score = sum(math.log(1 + n / (1 + df[t])) for t in overlap)
        verdict = dr["verdict_proposal"]
        features = {"verdict_bonus": VERDICT_BONUS.get(verdict, 0.0),
                    "lexical_idf_overlap": round(idf_score, 3),
                    "matched_tokens": sorted(overlap),
                    "scale_compatible": verdict not in ("scale_mismatch", "measurement_context_mismatch", "taxonomic_mismatch", "explicitly_incompatible"),
                    "entity_tokens": sorted(toks((dr.get("co_evidence") or {}).get("entity", "")) &
                                            toks((dr.get("pack_evidence") or {}).get("trait_definition", "")))}
        score = features["verdict_bonus"] + features["lexical_idf_overlap"] + (0.5 if features["entity_tokens"] else 0.0)
        # A high lexical score must never override a hard semantic incompatibility.
        hard_veto = verdict in ("explicitly_incompatible", "taxonomic_mismatch")
        tier = ("P3" if hard_veto else "P1" if score >= 8.0 else "P2" if score >= 4.0 else "P3")
        features["hard_scientific_veto"] = hard_veto
        rows.append({"crop_package": slug, "pack_trait": c["pack_trait"]["local_code"],
                     "co_trait": c["co_trait"]["trait_id"] + " " + c["co_trait"]["trait_name"],
                     "verdict_proposal": verdict, "priority_tier": tier,
                     "score": round(score, 3), "features": features})
    rows.sort(key=lambda r: (-r["score"], r["crop_package"], r["pack_trait"]))
    out = {"mission": "wave2-batch-J", "candidates_ranked": len(rows),
           "candidate_set_preserved": len(rows) == 48,
           "algorithm": "verdict_bonus + IDF-weighted lexical overlap + entity-token bonus; tiers P1>=8 P2>=4 else P3",
           "limitations": ["lexical features cannot establish semantic equivalence",
                           "generic tokens (date/emergence/yield) are IDF-down-weighted but not eliminated",
                           "verdict_proposal inherits Batch F/G heuristic limits"],
           "queue": rows}
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ranked {len(rows)}; P1={sum(1 for r in rows if r['priority_tier']=='P1')} P2={sum(1 for r in rows if r['priority_tier']=='P2')} P3={sum(1 for r in rows if r['priority_tier']=='P3')}")
    for r in rows[:5]:
        print(r["priority_tier"], r["score"], r["crop_package"], r["pack_trait"], "->", r["co_trait"][:60])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
