#!/usr/bin/env python3
"""PACK-HARDEN-002 Batch M: evidence-supported versioned improvements.

1. Barley source URL correction (wrong handle -> 10568/73325; SHA matches locator).
2. Sainfoin canopy-height + leaflet-length method v2 candidates (TD protocol steps
   explicitly prescribed; v1 brief procedures omitted ruler/endpoints/averaging).
3. Cassava harvest-index v2 chain + new aboveground-biomass variable set + derivation
   record, resolving component (4) via Fukuda et al. 2010 Annex III.

All v1 records untouched. New records appended to manifests and record locks.
Run: python3 build_batch_m.py  (idempotent: refuses to overwrite existing files)
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-12"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def append_manifest(pack, record_files=(), source_files=()):
    man_p = PHENO / "crops" / pack / "0.1.0/manifest.json"
    man = load(man_p)
    for rel in record_files:
        if rel not in man["record_files"]:
            man["record_files"].append(rel)
    for rel in source_files:
        if rel not in man["source_files"]:
            man["source_files"].append(rel)
    dump(man_p, man)
    locks_p = PHENO / "crops" / pack / "0.1.0/record-locks.sha256.json"
    locks = load(locks_p)
    for rel in record_files:
        locks["files"][rel] = sha(PHENO / "crops" / pack / "0.1.0" / rel)
    dump(locks_p, locks)


def write_record(pack, rel, rec):
    p = PHENO / "crops" / pack / "0.1.0" / rel
    if p.exists():
        raise SystemExit(f"refusing to overwrite {p}")
    p.parent.mkdir(parents=True, exist_ok=True)
    dump(p, rec)
    return rel


def v2_of(pack, rel_v1, updates, new_rel):
    base = load(PHENO / "crops" / pack / "0.1.0" / rel_v1)
    rec = dict(base)
    rec["version"] = 2
    rec["predecessor"] = {"id": base["id"], "version": 1}
    for k, v in updates.items():
        if k == "details_merge":
            rec["details"] = {**base["details"], **v}
        else:
            rec[k] = v
    return write_record(pack, new_rel, rec)


def main():
    # ---- 1. Barley source correction (non-destructive; source files are not locked) ----
    bsrc_p = PHENO / "crops/barley/0.1.0/sources/01-source.json"
    bsrc = load(bsrc_p)
    assert bsrc["url"] == "https://hdl.handle.net/10568/73338"
    bsrc["url"] = "https://hdl.handle.net/10568/73325"
    bsrc["notes"] = (bsrc["notes"] + " PACK-HARDEN-002 correction: recorded handle 10568/73338 resolved "
                     "(2026-12-12) to an unrelated 2016 ILRI paper; correct publication handle is "
                     "10568/73325, whose bitstream SHA-256 equals the locator SHA above.")
    dump(bsrc_p, bsrc)

    # ---- 2. Sainfoin method v2 candidates ----
    sain_files = []
    sain_files.append(v2_of("sainfoin", "records/02-canopy-height-td-method.json", {
        "definition": "Measure canopy height (cm) with a metric ruler/tape: origin at the soil surface at the plant base, vertical distance to the growing apex (or average apex height where apices lie below the tallest points in non-erect habit); repeat as necessary and average for the plot/group; record single-plant vs plot-average basis.",
        "provenance": {"created_by_type": "agent", "created_by": "PACK-HARDEN-002 Batch M (TD protocol enrichment)",
                       "accessed_date": DATE,
                       "evidence_locator": "CO_369 TD v1.2 variable CO_369:0000001, method CO_369:0002050 (metric ruler/tape; soil-surface origin; apex endpoint; repeat and average). TD sha256 bc054085b54c2225a76aa5c2c664cb73e0eb2436113f6a4e156271bad0f0114a.",
                       "source_release": "v1.2 (2025-05-29)"},
        "details_merge": {
            "procedure": "Place ruler/tape origin at soil surface at plant base; record vertical distance to growing apex (average apex height if apices lower than tallest points); repeat for as many plants as necessary and average for plot/group; record basis (single plant / plot average).",
            "instruments": ["metric ruler/tape measure"],
            "assumptions": ["Sampling count and plot-vs-single-plant basis must be recorded (TD: 'repeat for as many plants as necessary').", "Image-based variants, if any, are separate variables — do not pool."]},
    }, "records/02-canopy-height-td-method-v2.json"))
    sain_files.append(v2_of("sainfoin", "records/06-leaflet-length-td-method.json", {
        "definition": "Average leaflet length (mm) over 5 leaflets per compound leaf (2 from either side plus terminal leaflet), measured with a metric ruler/tape from proximal base to distal margin along the central axis; compound-leaf selection per declared sampling protocol.",
        "provenance": {"created_by_type": "agent", "created_by": "PACK-HARDEN-002 Batch M (TD protocol enrichment)",
                       "accessed_date": DATE,
                       "evidence_locator": "CO_369 TD v1.2 variable CO_369:0000023, method CO_369:0002022 (metric ruler/tape; 5 leaflets per compound leaf; proximal-to-distal along central axis; average). Image variant CO_369:0000024 separate.",
                       "source_release": "v1.2 (2025-05-29)"},
        "details_merge": {
            "procedure": "Select a compound leaf per sampling protocol; measure 5 leaflets (2 either side + terminal) from proximal base to distal margin along central axis with metric ruler/tape; record the average length (mm).",
            "instruments": ["metric ruler or tape measure"],
            "assumptions": ["Which leaf/position was sampled must be recorded per study.", "Image-prediction variant (CO_369:0000024) is a different method — do not pool ruler and image values unlabelled."]},
    }, "records/06-leaflet-length-td-method-v2.json"))
    append_manifest("sainfoin", record_files=sain_files)

    # ---- 3. Cassava: Fukuda source + HI v2 chain + aboveground set + derivation ----
    cass_dir = PHENO / "crops/cassava/0.1.0"
    fukuda_id = "c3340000-0000-4000-8000-000000000002"
    key_id = "c3340000-0000-4000-8000-000000000001"
    if not (cass_dir / "sources/02-source.json").exists():
        dump(cass_dir / "sources/02-source.json", {
            "id": fukuda_id,
            "title": "Selected morphological and agronomic descriptors for the characterization of cassava",
            "publisher": "International Institute of Tropical Agriculture (IITA)",
            "url": "https://hdl.handle.net/10568/88053",
            "source_type": "institutional-manual",
            "accessed_date": DATE,
            "evidence_locator": "Descriptor 48 (printed p.10) and Annex III Harvest index (printed p.13): HI defined as proportion of fresh root weight in biomass; at harvest uproot 4-6 plants/clone, separately weigh roots and aboveground biomass (stems, branches, leaves), HI = roots/(roots+aboveground). PDF sha256 314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1 (retrieved 2026-12-12). Adapted from EMBRAPA-CNPMF Doc. 78 (1998).",
            "licence_status": "unverified",
            "redistribution_allowed": False,
            "release": "2010 (IITA)",
            "notes": "Access depth: full_original read directly (Annex III). Paraphrases only; no tables reproduced. Added by PACK-HARDEN-002 Batch G/M to resolve key-booklet component (4)."})
    loc_hi = ("Key descriptors for cassava (Bioversity/CIAT), Evaluation section printed formula: "
              "Fresh storage root weight (5)/total plant weight (4 + 5); component (4) undefined there. "
              "Component semantics resolved by Fukuda et al. (2010, IITA) descriptor 48 p.10 + Annex III p.13: "
              "(5)=fresh storage roots, (4)=fresh aboveground biomass (stems, branches, leaves); PDF sha256 "
              "314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1.")
    prov_hi = {"created_by_type": "agent", "created_by": "PACK-HARDEN-002 Batch M (cassava HI v2)",
               "accessed_date": DATE, "evidence_locator": loc_hi,
               "source_release": "2010 key descriptors (formula) + Fukuda et al. 2010 Annex III (components)"}
    cass_files = []
    cass_files.append(v2_of("cassava", "records/09-harvest-index-2010-trait.json", {
        "definition": "Harvest index (cassava): fresh storage root weight per plant (key-booklet component 5) divided by total fresh plant weight, where total = (5) + fresh aboveground biomass (stems, branches, leaves; component 4) — component semantics per Fukuda et al. 2010 Annex III.",
        "source_ids": [key_id, fukuda_id], "provenance": prov_hi,
    }, "records/09-harvest-index-2010-trait-v2.json"))
    cass_files.append(v2_of("cassava", "records/10-harvest-index-2010-method.json", {
        "definition": "At harvest, separately weigh fresh storage roots and fresh aboveground biomass (stems, branches, leaves) per plant (kg); compute HI per the derivation record. Fukuda sampling: 4-6 plants/clone (distinct from the key booklet's 10-plant convention for the fresh-root-weight descriptor — record which was used).",
        "source_ids": [key_id, fukuda_id], "provenance": prov_hi,
        "details_merge": {
            "procedure": "Uproot sampled plants at harvest; separately weigh fresh storage roots (component 5) and fresh aboveground biomass (stems+branches+leaves, component 4) per plant in kg; compute HI = root_wt/(root_wt+above_wt) per derivation; record plant count, component definitions as applied, and clone aggregation choice (mean of per-plant HI vs ratio of summed weights — must be declared, not pooled unlabelled).",
            "sampling_unit": "plant (4-6 plants/clone per Fukuda descriptor 48)",
            "instruments": ["weighing scale (kg) — apparatus per study; not prescribed by source"],
            "assumptions": ["Both weights are FRESH weights; dry weights must not be substituted.",
                            "Clone/entry aggregation (mean of per-plant HI vs ratio of summed weights) is a study-level choice that MUST be recorded; the two are not interchangeable.",
                            "Key-booklet fresh-root-weight descriptor uses 10 plants; Fukuda HI uses 4-6 plants/clone. Record sampling convention used."]},
    }, "records/10-harvest-index-2010-method-v2.json"))
    cass_files.append(v2_of("cassava", "records/11-harvest-index-2010-scale.json", {
        "definition": "Harvest index ratio: fresh storage root weight / (fresh storage roots + fresh aboveground biomass); dimensionless ratio (0-1 for non-negative fresh weights).",
        "source_ids": [key_id, fukuda_id], "provenance": prov_hi,
        "details_merge": {"value_domain": {"description": "HI ratio as defined in v2 trait: fresh roots / (fresh roots + fresh aboveground biomass); dimensionless.", "minimum": 0}},
    }, "records/11-harvest-index-2010-scale-v2.json"))
    cass_files.append(v2_of("cassava", "records/12-harvest-index-2010-variable.json", {
        "definition": "Cassava harvest index variable (v2): per-plant fresh-weight ratio defined in harvest-index-2010-trait v2, measured by harvest-index-2010-method v2, computed by harvest-index-2010-derivation.",
        "source_ids": [key_id, fukuda_id], "provenance": prov_hi,
        "details_merge": {"trait_ref": {"id": "c3340001-0000-4000-8000-000000000009", "version": 2},
                          "method_ref": {"id": "c3340001-0000-4000-8000-000000000010", "version": 2},
                          "scale_ref": {"id": "c3340001-0000-4000-8000-000000000011", "version": 2}},
    }, "records/12-harvest-index-2010-variable-v2.json"))

    def base_rec(num, kind, code, label, definition, details, anatomy="whole plant"):
        return {"schema_version": "0.1.0", "id": f"c3340001-0000-4000-8000-{num:012d}", "version": 1,
                "kind": kind, "namespace": "bm-cassava-wave3", "local_code": code, "label": label,
                "definition": definition, "status": "candidate", "origin": "bijmantra",
                "evidence_class": "verified-primary", "source_ids": [fukuda_id],
                "provenance": prov_hi, "scope": {"taxon": "Manihot esculenta Crantz", "anatomy": anatomy},
                "details": details}
    cass_files.append(write_record("cassava", "records/17-aboveground-fresh-biomass-per-plant-trait.json",
        base_rec(17, "trait", "aboveground-fresh-biomass-per-plant-trait",
                 "Aboveground fresh biomass per plant (cassava, Fukuda 2010 Annex III)",
                 "Fresh weight of aboveground biomass per plant at harvest: stems, branches and leaves (component 4 of the key-booklet harvest-index denominator, semantics per Fukuda et al. 2010 Annex III).",
                 {"trait_domains": ["yield-components"], "research_purposes": ["source-specific fingerprinting and experimental phenotyping"], "documentation_level": "D2"})))
    cass_files.append(write_record("cassava", "records/18-aboveground-fresh-biomass-per-plant-method.json",
        base_rec(18, "method", "aboveground-fresh-biomass-per-plant-method",
                 "Aboveground fresh biomass per plant (cassava) — method",
                 "At harvest, separately weigh the fresh aboveground biomass (stems, branches, leaves) of each sampled plant in kg.",
                 {"procedure": "Uproot sampled plant at harvest; separate stems, branches and leaves from storage roots; weigh fresh aboveground biomass per plant (kg).",
                  "sampling_unit": "plant (4-6 plants/clone per Fukuda descriptor 48)",
                  "instruments": ["weighing scale (kg) — apparatus per study; not prescribed by source"],
                  "assumptions": ["Fresh weight only; do not substitute dry weight.", "Roots and aboveground parts must be weighed separately (Fukuda Annex III step 2)."]}, anatomy="aboveground biomass")))
    cass_files.append(write_record("cassava", "records/19-aboveground-fresh-biomass-per-plant-scale.json",
        base_rec(19, "scale", "aboveground-fresh-biomass-per-plant-scale",
                 "Aboveground fresh biomass per plant (cassava) — scale",
                 "Fresh aboveground biomass per plant in kg (minimum 0).",
                 {"scale_type": "continuous", "value_domain": {"description": "Fresh aboveground biomass per plant in kg (minimum 0).", "minimum": 0}, "unit": "kg"}, anatomy="aboveground biomass")))
    cass_files.append(write_record("cassava", "records/20-aboveground-fresh-biomass-per-plant-variable.json",
        base_rec(20, "variable", "aboveground-fresh-biomass-per-plant-variable",
                 "Aboveground fresh biomass per plant (cassava) — variable",
                 "Input variable for harvest-index derivation: per-plant fresh aboveground biomass (kg).",
                 {"trait_ref": {"id": "c3340001-0000-4000-8000-000000000017", "version": 1},
                  "method_ref": {"id": "c3340001-0000-4000-8000-000000000018", "version": 1},
                  "scale_ref": {"id": "c3340001-0000-4000-8000-000000000019", "version": 1},
                  "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}, anatomy="aboveground biomass")))
    cass_files.append(write_record("cassava", "records/21-harvest-index-2010-derivation.json",
        {"schema_version": "0.1.0", "id": "c3340001-0000-4000-8000-000000000021", "version": 1,
         "kind": "derivation", "namespace": "bm-cassava-wave3", "local_code": "harvest-index-2010-derivation",
         "label": "Cassava harvest index derivation (fresh-weight ratio)",
         "definition": "HI = fresh storage root weight / (fresh storage root weight + fresh aboveground biomass), per plant. Component (5)=fresh storage roots; component (4)=fresh aboveground biomass (stems, branches, leaves) per Fukuda et al. 2010 Annex III, resolving the key-booklet formula.",
         "status": "candidate", "origin": "bijmantra", "evidence_class": "verified-primary",
         "source_ids": [key_id, fukuda_id], "provenance": prov_hi,
         "scope": {"taxon": "Manihot esculenta Crantz", "anatomy": "whole plant/storage root"},
         "details": {"output_variable_ref": {"id": "c3340001-0000-4000-8000-000000000012", "version": 2},
                     "expression_language": "bijmantra-arithmetic-v1",
                     "formula": "root_wt / (root_wt + above_wt)",
                     "input_refs": [{"symbol": "root_wt", "variable_ref": {"id": "c3340001-0000-4000-8000-000000000008", "version": 1}},
                                    {"symbol": "above_wt", "variable_ref": {"id": "c3340001-0000-4000-8000-000000000020", "version": 1}}],
                     "zero_policy": "not-computable", "missing_policy": "not-computable",
                     "notes": "Observation unit is the individual plant; both inputs fresh kg. Zero denominator (both weights zero) or either input missing -> not computable, never imputed or zero-filled. Dry weights must not be substituted. Clone/entry aggregation (mean of per-plant HI vs ratio of summed weights) is a study-level choice that MUST be recorded and declared; aggregations must not be pooled unlabelled. Positive check: root 6 kg, above 4 kg -> 0.6."}}))
    append_manifest("cassava", record_files=cass_files, source_files=["sources/02-source.json"])

    # cassava report: mark HI unresolved item resolved-by-v2 (additive note, history kept in v1 records)
    rep_p = cass_dir / "report.json"
    rep = load(rep_p)
    rep["unresolved"] = ["Harvest-index component (4) resolved in PACK-HARDEN-002 v2 chain (Fukuda et al. 2010 Annex III: fresh aboveground biomass = stems+branches+leaves); v1 records retained, derivation is candidate pending independent review."
                         if ("Harvest-index printed formula" in u) else u for u in rep["unresolved"]]
    dump(rep_p, rep)
    # pack reports must match manifest record counts (crop_packs validation)
    for _pack in ("cassava", "sainfoin"):
        _base = PHENO / "crops" / _pack / "0.1.0"
        _rep = load(_base / "report.json")
        _rep["records_candidate"] = len(load(_base / "manifest.json")["record_files"])
        dump(_base / "report.json", _rep)
    print("batch M done:", sain_files + cass_files)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
