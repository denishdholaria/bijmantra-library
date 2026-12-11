#!/usr/bin/env python3
"""Mission 037 — measurement specification completeness (type-aware, read-only).

Every variable record gets a profile joining its trait/method/scale. Fields
are present_with_evidence | missing | ambiguous | not_applicable |
requires_expert_review with an explicit reason and record pointer. Nothing
is invented; an undocumented record is never called validated.
"""
from __future__ import annotations
import re
from collections import Counter, defaultdict

PRESENT, MISSING, AMBIG, NA, REVIEW = ("present_with_evidence", "missing", "ambiguous",
                                       "not_applicable", "requires_expert_review")

def _text(*parts):
    return " ".join(str(p or "") for p in parts).lower()

def _has(pattern, text):
    return re.search(pattern, text) is not None

def assess_variable(index, var):
    by = index["_by_key"]
    def get(refname):
        ref = var["refs"].get(refname)
        return by.get((ref["id"], ref["version"])) if ref else None
    trait, method, scale = get("trait_ref"), get("method_ref"), get("scale_ref")
    if not (trait and method and scale):
        return {"variable": var["id"], "version": var["version"], "crop": var["crop"],
                "local_code": var["local_code"], "excluded": "UNRESOLVED_REFS", "fields": {}}
    md, sd = method.get("details") or {}, scale.get("details") or {}
    vd = sd.get("value_domain") or {}
    mtext = _text(method.get("definition"), md.get("procedure"), var.get("definition"))
    stype = sd.get("scale_type"); unit = (sd.get("unit") or "")
    is_ratio = bool(re.search(r"percent|ratio|proportion|fraction|share|concentration|content|yield", _text(var["label"], scale["label"], unit)))
    is_visual = _has(r"visual|recorded|classified|scored|assessed|observed|counted", mtext) and not _has(r"weigh|measur\w+ (with|in|using)|instrument|meter|balance|sensor|assay|analyser|analyzer|spectro|chromat", mtext)
    f = {}
    f["biological_endpoint"] = (PRESENT, "trait label/definition present") if trait.get("definition") else (MISSING, "trait definition absent")
    anatomy = (trait.get("scope") or {}).get("anatomy") or (var.get("scope") or {}).get("anatomy")
    f["organ_tissue"] = (PRESENT, f"scope.anatomy={anatomy}") if anatomy else (MISSING, "no anatomy in trait/variable scope")
    stage = (trait.get("scope") or {}).get("stage") or (var.get("scope") or {}).get("stage") or (method.get("scope") or {}).get("stage")
    f["developmental_stage"] = (PRESENT, f"scope.stage={stage}") if stage else (
        (REVIEW, "stage mentioned in text only; expert must confirm") if _has(r"flower|matur|heading|anthesis|emerg|dough|senesc|harvest|powdery|stage", mtext) else (NA, "no stage asserted in source text"))
    f["time_origin"] = (PRESENT, "explicit origin in method text") if _has(r"from (sowing|planting|emergence)|days from|day zero|after (sowing|planting|emergence)|sowing \(or", mtext) else (
        (MISSING, "timing measurement without stated day-zero") if _has(r"days to|duration|date when|days from", mtext) else (NA, "not a timing measurement"))
    f["sampling_unit"] = (PRESENT, f"method sampling_unit={md.get('sampling_unit')}") if md.get("sampling_unit") else (MISSING, "method has no sampling_unit")
    sample_rule = _has(r"\b(five|5|ten|10|twenty|20|thirty|30|random|representative|bulked|plot basis|per (plot|plant|area|hectare))\b", mtext)
    f["sampling_population_replication"] = (PRESENT, "sampling rule stated in method text") if sample_rule else (MISSING, "no plant/plot/sample-size rule stated")
    if is_ratio or "%" in unit or "percent" in unit:
        denom = _has(r"denominator|eligible|per (plant|plot|area|hectare|panicle|ear|axil)|of plants|of (the )?(bolls|florets|spikelets)|population", mtext)
        f["numerator_denominator"] = (PRESENT, "denominator/population stated in text") if denom else (REVIEW, "ratio-type variable but denominator not explicit in record text")
    else:
        f["numerator_denominator"] = (NA, "not a ratio/percentage construct by type")
    f["unit"] = (PRESENT, f"scale unit={unit}") if unit else (
        (NA, "categorical scale carries codes instead of a unit") if stype in ("nominal", "ordinal", "boolean") else (MISSING, "continuous/integer scale without unit"))
    if stype in ("nominal", "ordinal", "boolean"):
        f["allowed_values_rubric"] = (PRESENT, "value_domain present") if vd.get("allowed_values") else (MISSING, "categorical scale without allowed_values")
    else:
        f["allowed_values_rubric"] = (NA, "continuous/integer scale; bounds instead of codes") if vd.get("minimum") is not None or vd.get("maximum") is not None else (MISSING, "no bounds or domain stated")
    f["instrument"] = (NA, "visual/observational method by type") if is_visual else (
        (PRESENT, "instrument/measurement procedure stated") if _has(r"weigh|measur|length|width|height|mass|weight|count|record", mtext) else (MISSING, "no instrument or measurement procedure stated"))
    env = (var.get("scope") or {}).get("environment") or (method.get("scope") or {}).get("environment")
    f["environment_conditions"] = (PRESENT, f"scope.environment={env}") if env else (NA, "no environment asserted in source records")
    f["exclusion_missingness_rules"] = (PRESENT, "exclusion/censoring stated") if _has(r"exclud|missing|censor|contaminat|not recorded|when .* absent", mtext) else (MISSING, "no exclusion/missingness rule stated")
    f["source_edition"] = (PRESENT, f"source_release={var.get('source_release')}") if var.get("source_release") else (MISSING, "no source_release")
    f["source_locator"] = (PRESENT, "evidence_locator present") if var.get("evidence_locator") else (MISSING, "empty evidence_locator")
    applicable = {k: v for k, v in f.items() if v[0] != NA}
    n_present = sum(1 for s, _ in applicable.values() if s == PRESENT)
    return {"variable": var["id"], "version": var["version"], "crop": var["crop"],
            "local_code": var["local_code"], "label": var["label"],
            "trait": trait["local_code"], "method": method["local_code"], "scale": scale["local_code"],
            "fields": {k: {"state": s, "reason": r} for k, (s, r) in f.items()},
            "applicable_fields": len(applicable), "present_fields": n_present,
            "missing_fields": [k for k, (s, _) in f.items() if s == MISSING],
            "review_fields": [k for k, (s, _) in f.items() if s in (REVIEW, AMBIG)],
            "completeness_ratio": round(n_present / len(applicable), 4) if applicable else None}

def assess_all(index):
    profiles = [assess_variable(index, e) for e in index["records"] if e["kind"] == "variable"]
    by_crop = defaultdict(list)
    for p in profiles: by_crop[p["crop"]].append(p)
    crop_summary = {}
    for crop, ps in sorted(by_crop.items()):
        ratios = [p["completeness_ratio"] for p in ps if p.get("completeness_ratio") is not None]
        crop_summary[crop] = {"variables": len(ps),
                              "mean_completeness": round(sum(ratios) / len(ratios), 4) if ratios else None,
                              "unresolved_refs": sum(1 for p in ps if p.get("excluded"))}
    ranked = sorted([p for p in profiles if p.get("completeness_ratio") is not None],
                    key=lambda p: (p["completeness_ratio"], p["crop"], p["local_code"]))
    state_counts = Counter()
    for p in profiles:
        for fld in p.get("fields", {}).values(): state_counts[fld["state"]] += 1
    return {"tool": "mission037-quality-0.1.0", "variables_assessed": len(profiles),
            "field_states": dict(state_counts), "by_crop": crop_summary,
            "ranked_lowest_first": ranked, "profiles": profiles}
