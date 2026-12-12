#!/usr/bin/env python3
"""Wave 3 Batch F: deterministic semantic safeguards (explainable vetoes).

Signals evaluated per candidate from packet evidence only (no ML):
entity, taxon, dimension (scale class/output kind), disease identity,
growth stage, derived-vs-direct method class. A veto caps priority at P3
and forces verdict away from candidate-equivalent proposals in *new*
rankings; it never approves anything and never edits source records.
"""
from __future__ import annotations

import re

DISEASE_TOKENS = {"rust", "blast", "blight", "anthracnose", "smut", "mildew", "wilt", "spot",
                  "rot", "streak", "mosaic", "necrosis", "mould", "mold", "scald", "smut"}
DATE_TOKENS = {"date", "calendar"}
COUNT_TOKENS = {"number", "count", "grains", "kernels"}


def toks(text):
    return {t for t in re.findall(r"[a-z0-9]+", str(text or "").lower()) if len(t) >= 3}


def assess(packet):
    signals = []
    co_vars = packet["scientific_evidence"].get("co_variables", [])
    pc = packet["scientific_evidence"].get("pack_chain") or {}
    pack_scale = (pc.get("scale") or {}).get("scale_type", "")
    co_classes = {v.get("Scale class", "").lower() for v in co_vars}
    co_names = " ".join(v.get("Scale name", "") + " " + v.get("Variable name", "") for v in co_vars)
    pack_label = ((pc.get("trait") or {}).get("label", "") + " " +
                  (pc.get("trait") or {}).get("definition", "")).lower()
    co_trait_name = packet["identification"]["source_trait"].get("trait_name", "").lower()
    # disease identity: both sides disease-flavoured but token sets disjoint
    pack_disease = toks(pack_label) & DISEASE_TOKENS
    co_disease = toks(co_trait_name) & DISEASE_TOKENS
    if pack_disease and co_disease and not (pack_disease & co_disease):
        signals.append({"signal": "different_disease", "veto": True,
                        "detail": f"pack disease tokens {sorted(pack_disease)} vs CO {sorted(co_disease)}"})
    # date output vs elapsed-days pack scale
    if any(t in toks(co_names) for t in DATE_TOKENS) and pack_scale in ("integer", "continuous"):
        if "date" in co_trait_name or any("date" in (v.get("Scale name", "").lower()) for v in co_vars):
            signals.append({"signal": "date_vs_elapsed_days", "veto": True,
                            "detail": "CO variable output is a calendar date; pack output is elapsed days"})
    # count vs percent dimension
    pack_unit = str((pc.get("scale") or {}).get("unit") or "").lower()
    if "%" in pack_unit and any(t in toks(co_trait_name) for t in ("number", "count")) and "percent" not in co_trait_name:
        signals.append({"signal": "count_vs_percent", "veto": True,
                        "detail": "pack unit is % but CO trait is a count/number"})
    # scale class incompatibility (ordinal/nominal vs numeric)
    numeric_co = any(c.startswith("numerical") for c in co_classes)
    categorical_co = any(c in ("ordinal", "nominal", "text", "code") for c in co_classes)
    if pack_scale in ("ordinal", "nominal") and numeric_co and not categorical_co:
        signals.append({"signal": "scale_class_mismatch", "veto": True,
                        "detail": f"pack {pack_scale} vs CO numerical-only scales"})
    if pack_scale in ("integer", "continuous") and categorical_co and not numeric_co:
        signals.append({"signal": "scale_class_mismatch", "veto": True,
                        "detail": f"pack {pack_scale} vs CO categorical-only scales"})
    # mass unit (g) vs percent scale, and date-class CO scale vs non-date pack scale
    if re.search(r"(^|\s)g(\s|,|$)", pack_unit) and any("%" in v.get("Scale name", "") or "percent" in v.get("Scale name", "").lower() for v in co_vars):
        signals.append({"signal": "mass_unit_vs_percent_scale", "veto": True,
                        "detail": f"pack unit '{pack_unit}' is a mass; CO scale is a percentage"})
    if any(c == "date" for c in co_classes) and pack_scale != "date":
        signals.append({"signal": "date_output_vs_nondate_pack", "veto": True,
                        "detail": "CO scale class is Date; pack scale is not a date"})
    # derived (Computation) vs direct measurement pack method
    co_classes_method = {v.get("Method class", "").lower() for v in co_vars}
    if "computation" in co_classes_method and "calculat" in str((pc.get("method") or {}).get("procedure", "")).lower():
        signals.append({"signal": "both_derived_note", "veto": False,
                        "detail": "both sides derived/computed; formula comparison required"})
    # mass/weight vs proportion/percent dimension mismatch
    if ({"mass", "weight", "grams", "gram"} & toks(pack_label)) and ({"proportion", "percent", "percentage"} & toks(co_trait_name)):
        signals.append({"signal": "mass_vs_proportion", "veto": True,
                        "detail": "pack measurand is a mass; CO trait is a proportion/percentage"})
    # disease present on one side only, with disjoint trait labels
    if bool(pack_disease) != bool(co_disease) and not (toks(pack_label) & toks(co_trait_name)):
        signals.append({"signal": "one_sided_disease_disjoint", "veto": True,
                        "detail": "disease token present on one side only and trait labels are disjoint"})
    # entity/label disjointness (both labels specific, zero shared content tokens)
    if len(toks(pack_label)) >= 2 and len(toks(co_trait_name)) >= 2 and not (toks(pack_label) & toks(co_trait_name)):
        signals.append({"signal": "entity_label_disjoint", "veto": True,
                        "detail": "pack and CO trait labels share no content tokens"})
    veto = any(s["veto"] for s in signals)
    return {"signals": signals, "veto": veto,
            "priority_ceiling": "P3" if veto else None,
            "note": "safeguard veto caps priority; it is not a scientific approval or rejection by a human"}


def synthetic_cases():
    """Regression fixtures (Wave 3 §7 list) as minimal packet-shaped dicts."""
    def pkt(pack_label, pack_def, pack_scale, co_name, co_vars, code="CO_320"):
        return {"identification": {"source_trait": {"trait_name": co_name}},
                "scientific_evidence": {"co_variables": co_vars,
                                        "pack_chain": {"trait": {"label": pack_label, "definition": pack_def},
                                                       "scale": {"scale_type": pack_scale, "unit": "%" if "percent" in pack_def else ""},
                                                       "method": {"procedure": "measure directly"}}}}
    num = [{"Scale class": "Numerical", "Scale name": "%", "Variable name": "X_pct", "Method class": "Estimation"}]
    ordv = [{"Scale class": "Ordinal", "Scale name": "1-9 score", "Variable name": "Y_1to9", "Method class": "Estimation"}]
    datev = [{"Scale class": "Date", "Scale name": "yyyymmdd", "Variable name": "Z_date", "Method class": "Estimation"}]
    return [
        ("groundnut seed mass vs sound mature %", pkt("Hundred seed mass", "mass of 100 seeds in grams", "continuous",
         "Seed sound mature proportion", num), True),
        ("groundnut spread vs bruchid damage", pkt("Plant spread", "lateral spread distance", "continuous",
         "Bruchid damage", ordv), True),
        ("sorghum soluble solids vs rust", pkt("Sweet stalk soluble solids", "soluble solids concentration", "continuous",
         "Rust incidence", num), True),
        ("soybean flowering vs anthracnose", pkt("Days to flowering R1", "days to flowering", "integer",
         "Anthracnose severity", ordv), True),
        ("harvest index vs harvest date", pkt("Harvest index", "grain biomass ratio percent", "continuous",
         "Harvest date", datev), True),
        ("rice kernel length vs protein", pkt("Grain length mm", "kernel length in mm", "continuous",
         "Protein content", num), True),
        ("count vs percent", pkt("Diseased plants percent", "percent of plants diseased", "continuous",
         "Number of diseased plants count", num), True),
        ("incidence vs severity wording", pkt("Rust incidence percent", "percent plants diseased", "continuous",
         "Rust severity score", ordv), True),
        ("elapsed days vs calendar date", pkt("Days to flowering", "elapsed days", "integer",
         "Flowering date", datev), True),
        ("ordinal pack vs numeric CO", pkt("Disease score ordinal", "ordinal disease grade", "ordinal",
         "Disease severity percent", num), True),
        ("compatible numeric pair (no veto)", pkt("Grain width mm", "width in mm percent-free continuous measure", "continuous",
         "Grain width", num), False),
    ]
