#!/usr/bin/env python3
"""Mission 020 builder: resolve every cited local_code to a real record,
emit CROSSWALK.json. Fails (exit 1) if any cited code is absent — no
invented endpoints. Read-only over crops; writes only CROSSWALK.json here."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).parent; REPO = HERE.parents[3]
CROPS = REPO / "scientific-library/phenotyping/crops"

index = {}  # (crop, local_code) -> {id,version,file,kind,label}
for mpath in sorted(CROPS.glob("*/*/manifest.json")):
    m = json.loads(mpath.read_text()); crop = mpath.parent.parent.name
    for f in m["record_files"]:
        r = json.loads((mpath.parent / f).read_text())
        index[(crop, r["local_code"])] = dict(id=r["id"], version=r["version"], file=f,
                                              kind=r["kind"], label=r["label"],
                                              scope=r.get("scope"), namespace=r["namespace"])

def ref(crop, code):
    k = (crop, code)
    if k not in index: print(f"MISSING CITATION {k}"); sys.exit(1)
    v = index[k]; return dict(crop=crop, local_code=code, id=v["id"], version=v["version"], label=v["label"])

# Curated relationships. relation vocab per plan §Mission020 step 2.
R = [
 ("wheat","heading-gs55-trait","wheat","anthesis-gs61-trait","different_biological_endpoint","GS55 heading != GS61 first anthesis (same crop, distinct events)."),
 ("maize","anthesis-50-trait","maize","silking-50-trait","different_biological_endpoint","Pollen-shed vs silk emergence; ASI is a derived difference, not a primary event."),
 ("pearl-millet","first-stigma-emergence","pearl-millet","onset-of-pollen-shedding","different_biological_endpoint","Protogynous stigma emergence != pollen shedding onset."),
 ("finger-millet","fifty-percent-main-ear-emergence","pearl-millet","female-flowering-fifty-percent","same_label_only","Ear emergence on main tillers (FM) vs female flowering (pearl): different organs/events despite '50%' + flowering semantics."),
 ("chickpea","dus07-flowering-threshold-trait","pigeonpea","half-flowering-days-1993-trait","same_label_only","Cross-crop flowering labels; time origin/threshold/sampling not shown equivalent."),
 ("pigeonpea","half-flowering-days-1993-trait","pigeonpea","dus07-half-flowering-trait","method_comparable_with_conditions","Same crop, different source editions; comparable only if threshold, day-zero and eligible-unit conditions in each original agree — verify before pooling."),
 ("cotton","half-plants-first-open-boll","cotton","open-bolls-sampled-section","different_biological_endpoint","% of plants with first open boll != proportion of bolls opened in a plot section (Mission 019 R4)."),
 ("pigeonpea","maturity-75-days-1993-trait","wheat","maturity-gs87-trait","different_biological_endpoint","75%-maturity criterion (pigeonpea, days) vs GS87 (wheat stage): different constructs."),
 ("finger-millet","days-to-main-ear-maturity","finger-millet","fifty-percent-main-ear-emergence","different_biological_endpoint","Main-ear maturity != ear emergence, same crop."),
 ("cotton","plant-height","rice","plant-height","method_comparable_with_conditions","Same label; comparable only with per-source stage/endpoint/unit from originals — cross-crop pooling not asserted."),
 ("finger-millet","plant-height-dough-ear-tip","sorghum","main-stalk-height-at-flowering","method_comparable_with_conditions","Endpoint (ear tip at dough) and stage differ; conditions must be carried, values not directly pooled."),
 ("sorghum","plant-height-physmaturity-2021","maize","plant-height-trait","same_label_only","Height at physiological maturity vs maize plant-height trait: stage/endpoint unspecified equivalence."),
 ("pearl-millet","grain-yield-per-area","finger-millet","grain-yield-five-plant-mean","incompatible_scale","Per-area denominator != five-plant mean; no conversion without plant density."),
 ("cotton","lint-yield","cotton","seed-yield","different_biological_endpoint","Lint vs seed cotton yield are different outputs."),
 ("sorghum","hundred-seed-mass-twelve-percent","pearl-millet","thousand-seed-weight-twelve-percent","method_comparable_with_conditions","Both mass at 12% moisture; rescale x10 only if moisture basis and assay match originals."),
 ("maize","grain-moisture-trait","sorghum","hundred-seed-mass-twelve-percent","same_label_only","Moisture content vs mass-at-12% are different variables sharing a number."),
 ("finger-millet","neck-blast-lesion-class-2012","finger-millet","finger-blast-floret-severity-2013","incompatible_scale","2012 ordinal lesion class vs 2013 floret-severity percent: scales/denominators differ (Mission 019 R1)."),
 ("rice","leaf-blast","wheat","rust-severity-cobb-trait","different_biological_endpoint","Different pathogens/organs; ordinal SES-type vs Cobb percent scales not transferable."),
 ("finger-millet","grain-iron-concentration","pearl-millet","grain-iron-by-xray-fluorescence","method_comparable_with_conditions","Comparable only if both dry-weight basis and assay calibration/QC in originals agree; XRF named for pearl record."),
 ("finger-millet","mineral-bioaccessibility","finger-millet","grain-iron-concentration","different_biological_endpoint","In-vitro bioaccessibility proxy != concentration != human absorption (Mission 019 R2)."),
 ("rice","drought-injury","wheat","canopy-temperature-trait","different_biological_endpoint","Injury score vs canopy temperature proxy: different endpoints."),
 ("sorghum","postflowering-green-leaf-area-duration","rice","drought-recovery","different_biological_endpoint","Stay-green duration vs drought recovery score are not one variable."),
]

# duplicate local_code in FM (v1/v2 share code): ref() uses last-seen; both versions noted in inventory counts.
out = {
 "mission": "020", "base_commit": "8259a47ceeddcd8b79dc4f41644a4c960d8be255",
 "status": "CANDIDATE_READY",
 "warning": "Proposed candidate crosswalk only. No Crop Ontology IDs assigned, no original records altered, no equivalence asserted beyond stated conditions. Records themselves state comparability=insufficient evidence where applicable.",
 "vocabulary": ["same_construct_candidate","method_comparable_with_conditions","same_label_only","different_biological_endpoint","incompatible_scale","not_assessed"],
 "relationships": [dict(a=ref(a1,a2), b=ref(b1,b2), relation=rel, conditions=cond) for a1,a2,b1,b2,rel,cond in R],
 "explicit_non_equivalences": [
   "Wheat GS55 != GS59 != GS61; maize anthesis != silking; pearl stigma != pollen onset",
   "Cotton %plants-first-open-boll != %bolls-open (Mission 019 R4)",
   "Rice/FM ordinal disease classes != percent severity scales; pathogen-specific",
   "FM 2012 neck-blast ordinal != 2012 finger % (denominator unresolved) != 2013 floret %",
   "Concentration != phytate ratio != bioaccessibility proxy != absorption",
   "Per-area yield != per-plant/five-plant yield; lint yield != seed yield",
   "Stay-green/green-area-duration != drought injury/recovery != canopy temperature",
   "Groundnut cohort flower/peg accounting (tagged-flower-to-peg-2022) != whole-plant denominators",
 ],
 "not_assessed_families": ["temperature-response thresholds (no shared protocol asserted)",
   "mineral assays beyond Fe concentration pair above","panicle/ear architecture descriptors (crop-specific organs; labels only)"],
 "counts": {"relationships": len(R),
            "by_relation": {r: sum(1 for x in R if x[4]==r) for r in sorted(set(x[4] for x in R))},
            "records_indexed": len(index)},
}
assert out["counts"]["relationships"] == 22
(HERE/"CROSSWALK.json").write_text(json.dumps(out, indent=1, sort_keys=True)+"\n")
print(f"WROTE CROSSWALK.json relationships=22 indexed={len(index)} by_relation={out['counts']['by_relation']}")
