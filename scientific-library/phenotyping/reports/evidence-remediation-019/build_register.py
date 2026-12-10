#!/usr/bin/env python3
"""Mission 019: build machine-readable disposition register.

Consolidates (a) Mission 014 SCIENTIFIC-RISK-REGISTER rows, (b) Mission 016
INDEPENDENT-REVIEW-REGISTER rows, (c) Mission 016 SOURCE-RIGHTS rows, and
(d) computed per-source licence/redistribution flags across all 10 packs.
Dispositions use plan vocab only. No record/source content is altered.
Output: ISSUE-REGISTER.json (next to this script). Exit 0 always (register
records OPEN items; completeness is checked by assertions on counts).
"""
import json, pathlib
from collections import Counter

HERE = pathlib.Path(__file__).parent
REPO = HERE.parents[3]
CROPS = REPO / "scientific-library/phenotyping/crops"

# (a) Mission 014 risks -> classified dispositions. ids are FM file stems where known.
risks = [
 dict(priority="P0", crop="finger-millet", affected="records 029-032 (neck-blast-lesion-class-2012, v1+v2), 057",
      classification="scientific_semantics", disposition="undetermined",
      note="2012 abstract places blast at physiological maturity vs earlier dough-stage interpretation; 2012 full Methods unavailable. Preserve both versions; pathologist must inspect original."),
 dict(priority="P0", crop="finger-millet", affected="records 051 (2012) vs 058-061 (2013)",
      classification="scientific_semantics", disposition="undetermined",
      note="2012 finger-blast denominator/method unverified vs 2013 floret-based all-tillers measure. Keep distinct; do not equate."),
 dict(priority="P0", crop="finger-millet", affected="records 049 (mineral bioaccessibility), 046-047 (Fe/Zn, phytate ratio)",
      classification="scientific_semantics", disposition="undetermined",
      note="Concentration, phytate-mineral ratio, in-vitro bioaccessibility and human absorption are distinct endpoints; full 2012 dialysis method needed."),
 dict(priority="P1", crop="cotton", affected="open-boll event + boll-opening ratio records",
      classification="scientific_semantics", disposition="undetermined",
      note="% plants with first open boll != % of bolls opened. Denominator/threshold/time/sample unit need breeder review."),
 dict(priority="P1", crop="rice", affected="blast/blight ordinal scales, seed quality records",
      classification="source_locator", disposition="link_only",
      note="Source/edition-specific rubrics; IRRI SES table reproduction unresolved (see rights rows). Retain context."),
 dict(priority="P1", crop="chickpea+pigeonpea", affected="flowering/maturity/type/pod/seed records",
      classification="scientific_semantics", disposition="undetermined",
      note="Different time origins, maturity thresholds (e.g. pigeonpea 75%), codebooks, sampling units, moisture bases."),
 dict(priority="P1", crop="groundnut", affected="fruiting/harvest records",
      classification="scientific_semantics", disposition="undetermined",
      note="Cohort flower/peg vs whole-plant denominators; pod-vs-kernel output distinct."),
 dict(priority="P1", crop="sorghum", affected="stay-green records",
      classification="scientific_semantics", disposition="undetermined",
      note="Score, green area, senescence and spectral proxies are not one variable."),
 dict(priority="P1", crop="pearl-millet", affected="phenology/disease/mineral records",
      classification="scientific_semantics", disposition="undetermined",
      note="Stigma vs anther event; panicle vs whole-plant index; Fe/Zn assay comparability."),
 dict(priority="P1", crop="wheat+maize", affected="GS55/59/61; maize tassel/silk records",
      classification="scientific_semantics", disposition="undetermined",
      note="Distinct developmental events; confirm population, stage, day-zero per source."),
 dict(priority="P0", crop="all-ten-packs", affected="487 records / 112 sources",
      classification="validation_integrity", disposition="undetermined",
      note="No independent PR approvals exist; structural PASS != biological accuracy or rights. All items BLOCKED_HUMAN_REVIEW."),
]
# (b) Mission 016 review register states (17 rows condensed verbatim states)
review_rows = [
 ("foundation-architecture","principal architecture/science","not_requested"),
 ("foundation-ontology-ids","scientific terminology curator","not_requested"),
 ("all-item-rights","source-rights steward","blocked_missing_evidence"),
 ("wheat","wheat phenologist","not_requested"), ("maize","maize reproductive biologist","not_requested"),
 ("cotton","cotton breeder/fibre scientist","not_requested"), ("rice","rice pathologist/phenologist","not_requested"),
 ("chickpea","pulse breeder","not_requested"), ("pigeonpea","pulse breeder/pathologist","not_requested"),
 ("groundnut","groundnut agronomist","not_requested"), ("sorghum","sorghum stress physiologist","not_requested"),
 ("pearl-millet","millet breeder/pathologist/analyst","not_requested"),
 ("finger-millet-pathology","plant pathologist","blocked_missing_evidence"),
 ("finger-millet-morphology-nutrition","morphologist/phenologist + nutrient analyst","not_requested"),
 ("foundation-wave1-merge-metadata","repository maintainer","not_requested"),
 ("staging-authorization","repository owner","not_requested"),
 ("publication-release","publication steward","not_requested"),
]
# (c) Mission 016 rights rows -> plan disposition vocab (conservative mapping)
rights = [
 dict(source="Crop Ontology (CC BY 4.0 via maintainer/Zenodo)", disposition="permission_verified_for_this_use",
      caveat="Only for licenced ontology content with attribution/release/exception check per term; not blanket for candidate reproductions."),
 dict(source="UPOV online content (terms 2024-03-12)", disposition="permission_verified_for_this_use",
      caveat="Conditional: UPOV-authored content only; third-party images/graphics excluded; per-guideline mapping still required."),
 dict(source="IRRI SES 2014 (5th ed.) library entry", disposition="link_only",
      caveat="Bibliographic entry grants no scoring-table reproduction; real tables unresolved."),
 dict(source="CottonGen", disposition="undetermined",
      caveat="Access/citation guidance only; no blanket redistribution licence observed."),
 dict(source="Alliance Bioversity/CIAT materials (CC BY-NC 4.0 default)", disposition="undetermined",
      caveat="NonCommercial default + third-party exceptions; document-specific licence required."),
 dict(source="Bioversity descriptor catalogues", disposition="independently_authored_summary",
      caveat="Where no substantial protected text copied; tables/plates/numeric expression unresolved."),
 dict(source="Finger-millet 2012/2013 publications + Indian DUS guideline", disposition="undetermined",
      caveat="Derived codebooks/exact text need publisher/legal-status review."),
 dict(source="Scientific figures/diagrams (general)", disposition="quarantine_recommended",
      caveat="Do not copy/republish without holder grant; cite/link only."),
 dict(source="Foundation synthetic fixtures", disposition="independently_authored_summary",
      caveat="Authored synthetic; keep non-authoritative labels."),
]
# (d) computed source flags
per_source, lic, red, ev = [], Counter(), Counter(), Counter()
for mpath in sorted(CROPS.glob("*/*/manifest.json")):
    m = json.loads(mpath.read_text()); pack = mpath.parent.parent.name
    smap = {}
    for f in m["source_files"]:
        s = json.loads((mpath.parent / f).read_text()); smap[s["id"]] = s
        lic[s.get("licence_status")] += 1; red[str(s.get("redistribution_allowed"))] += 1
        per_source.append(dict(pack=pack, source_id=s["id"], title=s.get("title"),
                               licence_status=s.get("licence_status"),
                               redistribution_allowed=s.get("redistribution_allowed"),
                               disposition="undetermined"))
    for f in m["record_files"]:
        r = json.loads((mpath.parent / f).read_text()); ev[r.get("evidence_class")] += 1

register = {
 "mission": "019", "base_commit": "8259a47ceeddcd8b79dc4f41644a4c960d8be255",
 "status": "BLOCKED_HUMAN_REVIEW",
 "note": "Candidate disposition queue only. No rights flipped, no record edited, no approval claimed. All 112 sources remain licence_status=unverified/redistribution_allowed=false until a rights steward acts.",
 "scientific_risks": risks,
 "review_requests": [dict(subject=s, role=r, state=st, disposition="undetermined") for s, r, st in review_rows],
 "rights_matrix": rights,
 "source_flags_summary": {"licence_status": dict(lic), "redistribution_allowed": dict(red),
                          "evidence_class_records": dict(ev), "sources_total": len(per_source)},
 "per_source": per_source,
 "counts": {"risks": len(risks), "review_requests": len(review_rows), "rights_rows": len(rights), "sources": len(per_source)},
}
assert register["counts"] == {"risks": 11, "review_requests": 17, "rights_rows": 9, "sources": 112}
out = HERE / "ISSUE-REGISTER.json"; out.write_text(json.dumps(register, indent=1, sort_keys=True) + "\n")
print(f"WROTE {out} counts={register['counts']} lic={dict(lic)}")
