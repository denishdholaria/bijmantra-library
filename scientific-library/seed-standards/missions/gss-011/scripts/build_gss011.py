#!/usr/bin/env python3
"""GSS-011 builder: canonical India-2013 extraction for wheat, hybrid maize,
conventional cotton and hybrid cotton, plus legacy-record reconciliation.

Reproducibility aid only. Canonical JSON is the record; this script encodes
the extraction decisions (including preserved discrepancies) so the JSON can
be regenerated/audited. It does not scrape thresholds automatically: every
value below was read from the cited India transcription table cell and is
validated by scripts/validate_gss011.py against printed-text/India files.

Run from repository root:
  python3 scientific-library/seed-standards/missions/gss-011/scripts/build_gss011.py
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
OUT = ROOT / "scientific-library/seed-standards/missions/gss-011"
INDIA = ROOT / "scientific-library/seed-standards-India"
PDF = INDIA / "source/Indian_Minimum_Seed_Certification_Standards_2013.pdf"

SOURCE_ID = "IN-IMSC-2013"  # working id; GSS-008 canonical candidate unapproved
records = []
by_key = {}


def add(key, crop, taxon, production_system, seed_class, phase, measurand,
        operator, value, unit, denominator, india_file, printed_file, page,
        section, table, row, column, qualifiers=None, exceptions=None,
        discrepancy_ids=None, sample_unit=None):
    prefix = {"wheat": "WH", "hybrid_maize": "MZHYB", "cotton_conventional": "CT",
              "cotton_hybrid": "CTHYB"}[crop]
    seq = sum(1 for r in records if r["crop"] == crop) + 1
    rid = f"GSS011-IN-{prefix}-{seq:03d}"
    rec = {
        "requirement_id": rid,
        "semantic_key": key,
        "status": "candidate",
        "review_status": "candidate; independent scientific, regulatory and rights review outstanding",
        "current_legal_effect": "unverified; historical 2013 edition only (see GSS-012)",
        "jurisdiction": "IN",
        "authority_id": "CENTRAL-SEED-CERTIFICATION-BOARD-INDIA",
        "source_id": SOURCE_ID,
        "source_identity_note": "legacy ids NAT-IN-IMSC-2013-USER-PROVIDED / IM-SCS-2013 / IN-IMSC-2013; GSS-008 proposed canonical SOURCE-INDIA-CSCB-IMSC-2013 is unapproved, legacy records not rewritten",
        "document_edition": "2013",
        "crop": crop,
        "crop_scientific_name": taxon,
        "production_system": production_system,
        "seed_class": seed_class,
        "phase": phase,
        "measurand": measurand,
        "method_reference": None,
        "method_status": "not-established-from-2013-chapter; applicable method edition not verified in GSS-011",
        "operator": operator,
        "numeric_value": value,
        "unit": unit,
        "denominator_or_basis": denominator,
        "sample_unit": sample_unit or ("submitted/working seed sample" if phase == "laboratory_seed_quality" else "production field / inspected plants as indicated by factor"),
        "qualifiers": qualifiers or [],
        "exceptions": exceptions or [],
        "effective_from": None,
        "effective_to": None,
        "applicability_period_note": "2013 edition; amendment chain unassessed (GSS-012)",
        "rights_status": "restricted-evidence; redistribution not approved pending file-level rights assessment (GSS-011 containment)",
        "source_traceability": {
            "source_document": "Indian Minimum Seed Certification Standards (2013), Central Seed Certification Board, Government of India",
            "india_transcription_file": india_file,
            "printed_text_file": printed_file,
            "source_pdf_file": "scientific-library/seed-standards-India/source/Indian_Minimum_Seed_Certification_Standards_2013.pdf",
            "printed_pdf_page": page,
            "chapter_section": section,
            "table": table,
            "row_label": row,
            "column_label": column,
        },
        "discrepancy_ids": discrepancy_ids or [],
    }
    records.append(rec)
    by_key[key] = rid
    return rid


def pair(key_f, key_c, crop, taxon, prod, phase, meas, op, val_f, val_c, unit,
         denom, india, printed, page, section, table, row, qual=None, exc=None, disc=None):
    add(key_f, crop, taxon, prod, "Foundation", phase, meas, op, val_f, unit, denom,
        india, printed, page, section, table, row, "Foundation", qual, exc, disc)
    add(key_c, crop, taxon, prod, "Certified", phase, meas, op, val_c, unit, denom,
        india, printed, page, section, table, row, "Certified", qual, exc, disc)


WH_I = "scientific-library/seed-standards-India/01-cereals/wheat.md"
WH_P = "scientific-library/seed-standards-India/printed-text/01-cereals/wheat.txt"
MZ_I = "scientific-library/seed-standards-India/02-millets/maize-hybrids-sweet-corn.md"
MZ_P = "scientific-library/seed-standards-India/printed-text/02-millets/maize-hybrids-sweet-corn.txt"
CT_I = "scientific-library/seed-standards-India/05-fibre-crops/cotton.md"
CT_P = "scientific-library/seed-standards-India/printed-text/05-fibre-crops/cotton.txt"
HY_I = "scientific-library/seed-standards-India/05-fibre-crops/cotton-hybrids.md"
HY_P = "scientific-library/seed-standards-India/printed-text/05-fibre-crops/cotton-hybrids.txt"

# ---------------- Wheat (conventional), India pp.35-36 ----------------
add("WH-INSP", "wheat", "Triticum spp.", "conventional wheat", "Foundation and Certified",
    "field_inspection", "minimum_inspections", ">=", 2, "inspections",
    "inspections per seed-field cycle, between ear emergence and harvesting",
    WH_I, WH_P, 35, "III. Field Inspection", "prose", "A minimum of two inspections", "chapter requirement")
for cls, k in (("Foundation", "WH-ISO-OTHER-F"), ("Certified", "WH-ISO-OTHER-C")):
    add(k, "wheat", "Triticum spp.", "conventional wheat", cls, "field_certification",
        "field_isolation", ">=", 3, "metres", "field-edge separation (minimum distance)",
        WH_I, WH_P, 35, "IV.A.1 Isolation", "Isolation table (cols 1-3)", "Fields of other varieties", cls,
        discrepancy_ids=["D-GSS011-05"])
for cls, k in (("Foundation", "WH-ISO-NONCONF-F"), ("Certified", "WH-ISO-NONCONF-C")):
    add(k, "wheat", "Triticum spp.", "conventional wheat", cls, "field_certification",
        "field_isolation", ">=", 3, "metres", "field-edge separation (minimum distance)",
        WH_I, WH_P, 35, "IV.A.1 Isolation", "Isolation table (cols 1-3)",
        "Fields of the same variety not conforming to varietal purity requirements", cls,
        discrepancy_ids=["D-GSS011-05"])
for cls, k in (("Foundation", "WH-ISO-LSM-F"), ("Certified", "WH-ISO-LSM-C")):
    add(k, "wheat", "Triticum spp.", "conventional wheat", cls, "field_certification",
        "field_isolation_from_loose_smut_infected_fields", ">=", 150, "metres",
        "field-edge separation (minimum distance)",
        WH_I, WH_P, 35, "IV.A.1 Isolation", "Isolation table (cols 1-3)",
        "infection of Loose smut", cls,
        qualifiers=["Source fields: wheat/triticale/rye with Loose smut infection in excess of 0.10% (Foundation) / 0.50% (Certified)"])
pair("WH-OFF-F", "WH-OFF-C", "wheat", "Triticum spp.", "conventional wheat",
     "field_specific_requirements", "off_type_plants", "<=", 0.05, 0.2, "percent",
     "percent of inspected plants", WH_I, WH_P, 36, "IV.B Specific requirements",
     "Specific requirements table", "Off-types",
     qual=["Standard met at final inspection"])
pair("WH-INSEP-F", "WH-INSEP-C", "wheat", "Triticum spp.", "conventional wheat",
     "field_specific_requirements", "inseparable_other_crop_plants", "<=", 0.01, 0.05, "percent",
     "percent of inspected plants", WH_I, WH_P, 36, "IV.B Specific requirements",
     "Specific requirements table", "Inseparable other crop plants",
     qual=["Inseparable other crops: barley, oats, triticale and gram", "Standard met at final inspection"])
pair("WH-DISEASE-F", "WH-DISEASE-C", "wheat", "Triticum spp.", "conventional wheat",
     "field_specific_requirements", "seed_borne_disease_affected_plants", "<=", 0.10, 0.50, "percent",
     "percent of inspected plants", WH_I, WH_P, 36, "IV.B Specific requirements",
     "Specific requirements table", "Plants affected by seed borne disease",
     qual=["Seed-borne disease: Loose smut (Ustilago tritici)", "Standard met at any inspection between ear emergence and harvesting"])
_LAB = "laboratory_seed_quality"; _DEN = "percentage as printed in Seed Standards table; numerator/denominator per applicable test method not established in 2013 chapter"
_KG = "per kilogram as printed (/kg)"
pair("WH-PURE-F", "WH-PURE-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "pure_seed", ">=", 98.0, 98.0, "percent", _DEN, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Pure seed (minimum)")
pair("WH-INERT-F", "WH-INERT-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "inert_matter", "<=", 2.0, 2.0, "percent", _DEN, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Inert matter (maximum)")
pair("WH-OCS-F", "WH-OCS-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "other_crop_seeds", "<=", 10, 20, "count_per_kilogram", _KG, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Other crop seeds (maximum)")
pair("WH-WEED-F", "WH-WEED-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "total_weed_seeds", "<=", 10, 20, "count_per_kilogram", _KG, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Total weed seeds (maximum)")
pair("WH-OBJ-F", "WH-OBJ-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "objectionable_weed_seeds", "<=", 2, 5, "count_per_kilogram", _KG, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Objectionable weed seeds (maximum)",
     qual=["Objectionable weeds: wild morning glory (Convolvulus arvensis) and Gulli danda (Phalaris minor)"])
for cls, k in (("Foundation", "WH-NEM-F"), ("Certified", "WH-NEM-C")):
    add(k, "wheat", "Triticum spp.", "conventional wheat", cls, _LAB, "nematode_gall_infested_seeds",
        "==", None, "none-permitted-as-printed", "table entry 'None'",
        WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Ear-cockle", cls,
        qualifiers=["Seeds infested with nematode galls of Ear-cockle / Tundu complex: None"])
pair("WH-KARNAL-F", "WH-KARNAL-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "karnal_bunt_infected_seeds", "<=", 0.50, 0.25, "percent",
     "percent by number", WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "karnal bunt")
pair("WH-GERM-F", "WH-GERM-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "germination", ">=", 85, 85, "percent", _DEN, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Germination (minimum)",
     disc=["D-GSS011-04"])
pair("WH-MOIST-F", "WH-MOIST-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "moisture_content", "<=", 12.0, 12.0, "percent", _DEN, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "Moisture (maximum)")
pair("WH-VAP-F", "WH-VAP-C", "wheat", "Triticum spp.", "conventional wheat", _LAB, "moisture_content_vapour_proof_containers", "<=", 8.0, 8.0, "percent", _DEN, WH_I, WH_P, 36, "V. Seed Standards", "Seed Standards table", "For vapour-proof containers (maximum)")

# ---------------- Hybrid maize, India pp.48-52 ----------------
MZ = "hybrid_maize"
add("MZ-INSP", MZ, "Zea mays L.", "hybrid maize", "Certified", "field_inspection", "minimum_inspections", ">=", 4, "inspections",
    "inspections per hybrid seed field (1 before flowering, 3 during flowering)",
    MZ_I, MZ_P, 49, "III. Field Inspection", "prose", "A minimum of four inspections", "chapter requirement")
for key, val, row, qual in [
    ("MZ-ISO-SAME", 200, "same kernel colour and texture", ["Border-row modification may apply; see MZ-BORDER"]),
    ("MZ-ISO-DIFF", 300, "different kernel colour and texture, and teosinte", ["Border-row modification NOT permitted; isolation remains 300 m (p.51(k))"]),
    ("MZ-ISO-SAMEHYB-NONCONF", 200, "not conforming to varietal purity requirements for certification", ["Same hybrid code designation"]),
    ("MZ-ISO-COMMONMALE-CONF", 5, "common male parent and conforming to varietal purity", []),
    ("MZ-ISO-COMMONMALE-NONCONF", 200, "common male parent and not conforming to varietal purity", []),
]:
    add(key, MZ, "Zea mays L.", "hybrid maize", "Certified", "field_certification", "field_isolation",
        ">=", val, "metres", "field-edge separation (minimum distance)",
        MZ_I, MZ_P, 49, "IV.A.1 Isolation", "Isolation table (cols 1-2)", row, "Certified (single column; only Certified class recognised, p.48)",
        qualifiers=qual, discrepancy_ids=["D-GSS011-06"] if key.startswith("MZ-ISO-SAMEHYB") or key.endswith("NONCONF") else [])
add("MZ-BORDER", MZ, "Zea mays L.", "hybrid maize", "Certified", "field_certification",
    "border_row_isolation_modification", "conditional", None, "metres/inspections-table",
    "conditional table over field area (ha) x distance (m); see qualifiers",
    MZ_I, MZ_P, 50, "IV.A.1 Isolation, border rows (*)", "Border-row table pp.49-50",
    "Distances less than 200 meters may be modified by planting border rows", "conditional table",
    qualifiers=["Only where contaminant kernel colour/texture same as seed parent; border rows all around, planted same time, <=5 m from seed field, no gaps (p.50 a-j)",
                "Differential blooming alternative at p.51(l) with 5.0%/0.050% conditions",
                "NOT simplified to a single distance in GSS-011"],
    exceptions=["May not reduce 300 m isolation for different colour/texture, sweetcorn/popcorn/teosinte contaminants"],
    discrepancy_ids=["D-GSS011-06"])
for key, val, row, qual in [
    ("MZ-MALE-POLLEN-OFF", 0.50, "Offtype plants that have shed or are shedding pollen in male parent", ["Any one inspection during flowering when >=5.0% of seed-field plants have receptive silks"]),
    ("MZ-SEED-POLLEN", 1.00, "Tassels of the plants that have shed or shedding pollen in seed parent", ["Any one inspection during flowering when >=5.0% of seed-parent plants have receptive silks"]),
    ("MZ-SEED-POLLEN-CUM", 2.0, "Total of pollen shedding tassels", ["Cumulative over all three flowering inspections on different dates"]),
    ("MZ-SEED-OFF-FINAL", 0.50, "Off-types plants in seed parent at final inspection", ["Final inspection"]),
]:
    add(key, MZ, "Zea mays L.", "hybrid maize", "Certified", "field_specific_requirements",
        "pollen_shedding_or_off_type_plants", "<=", val, "percent", "percent of plants as specified in factor",
        MZ_I, MZ_P, 51, "IV.B Specific requirements", "Specific requirements table", row, "Maximum permitted (%)",
        qualifiers=qual, sample_unit="inspected plants in seed field / seed parent / male parent as specified",
        discrepancy_ids=["D-GSS011-06", "D-GSS011-13"] if key == "MZ-MALE-POLLEN-OFF" else ["D-GSS011-13"] if key.startswith("MZ-SEED") else [])
add("MZ-EAR-OFF", MZ, "Zea mays L.", "hybrid maize", "Certified", "seed_ear_inspection", "off_type_ears", "<=", 0.50, "percent",
    "percent of inspected seed ears including off-coloured kernels",
    MZ_I, MZ_P, 52, "V.A Seed ears inspected after harvest", "prose", "shall not contain in excess of 0.50% of offtype ears", "chapter requirement")
for key, meas, op, val, unit, row in [
    ("MZ-PURE", "pure_seed", ">=", 98.0, "percent", "Pure seed (minimum)"),
    ("MZ-INERT", "inert_matter", "<=", 2.0, "percent", "Inert matter (maximum)"),
    ("MZ-OCS", "other_crop_seeds", "<=", 10, "count_per_kilogram", "Other crop seeds (maximum)"),
    ("MZ-ODV", "other_distinguishable_varieties", "<=", 10, "count_per_kilogram", "Other distinguishable varieties based on kernel colour and texture (maximum)"),
    ("MZ-GERM", "germination", ">=", 90, "percent", "Germination (minimum)"),
    ("MZ-MOIST", "moisture_content", "<=", 12.0, "percent", "Moisture (maximum)"),
    ("MZ-VAP", "moisture_content_vapour_proof_containers", "<=", 8.0, "percent", "For vapour-proof containers (maximum)"),
]:
    add(key, MZ, "Zea mays L.", "hybrid maize", "Certified", _LAB, meas, op, val, unit,
        _KG if unit == "count_per_kilogram" else _DEN, MZ_I, MZ_P, 52, "V. Seed Standards", "Seed Standards table", row, "Standards (single column)")
add("MZ-WEED", MZ, "Zea mays L.", "hybrid maize", "Certified", _LAB, "weed_seeds", "==", None,
    "none-permitted-as-printed", "table entry 'None'", MZ_I, MZ_P, 52, "V. Seed Standards", "Seed Standards table", "Weed seeds (maximum)", "Standards (single column)")

# ---------------- Conventional cotton, India pp.137-138 ----------------
CT = "cotton_conventional"
add("CT-INSP", CT, "Gossypium spp.", "conventional cotton varieties", "Foundation and Certified",
    "field_inspection", "minimum_inspections", ">=", 2, "inspections",
    "inspections per seed field, approached flowering to ready for harvesting",
    CT_I, CT_P, 137, "III. Field Inspection", "prose", "A minimum of two inspections", "chapter requirement")
for cf, cc, row in [(50, 30, "Fields of other varieties of same spp."),
                    (50, 30, "Fields of the same variety not conforming to varietal purity"),
                    (5, 5, "different spp. (different ploidy levels)")]:
    tag = row.split()[1][:4].upper() if False else None
    pair(f"CT-ISO-{len(records)}-F", f"CT-ISO-{len(records)}-C", CT, "Gossypium spp.", "conventional cotton varieties",
         "field_certification", "field_isolation", ">=", cf, cc, "metres",
         "field-edge separation (minimum distance)", CT_I, CT_P, 137, "IV.A.1 Isolation",
         "Isolation table (cols 1-3)", row, disc=["D-GSS011-07"])
pair("CT-OFF-F", "CT-OFF-C", CT, "Gossypium spp.", "conventional cotton varieties",
     "field_specific_requirements", "off_type_plants", "<=", 0.10, 0.20, "percent",
     "percent of inspected plants", CT_I, CT_P, 137, "IV.B Specific requirements",
     "Specific requirements table", "Off-types", qual=["Maximum permitted at any inspection at and after flowering"],
     disc=["D-GSS011-07"])
for kf, kc, meas, op, vf, vc, unit, row in [
    ("CT-PURE-F", "CT-PURE-C", "pure_seed", ">=", 98.0, 98.0, "percent", "Pure seed (minimum)"),
    ("CT-INERT-F", "CT-INERT-C", "inert_matter", "<=", 2.0, 2.0, "percent", "Inert matter (maximum)"),
    ("CT-OCS-F", "CT-OCS-C", "other_crop_seeds", "<=", 5, 10, "count_per_kilogram", "Other crop seeds (maximum)"),
    ("CT-WEED-F", "CT-WEED-C", "weed_seeds", "<=", 5, 10, "count_per_kilogram", "Weed seeds (maximum)"),
    ("CT-GERM-F", "CT-GERM-C", "germination", ">=", 65, 65, "percent", "Germination (minimum)"),
    ("CT-MOIST-F", "CT-MOIST-C", "moisture_content", "<=", 10.0, 10.0, "percent", "Moisture (maximum)"),
    ("CT-VAP-F", "CT-VAP-C", "moisture_content_vapour_proof_containers", "<=", 6.0, 6.0, "percent", "For vapour-proof containers (maximum)"),
]:
    pair(kf, kc, CT, "Gossypium spp.", "conventional cotton varieties", _LAB, meas, op, vf, vc, unit,
         _KG if unit == "count_per_kilogram" else _DEN, CT_I, CT_P, 138, "V. Seed Standards", "Seed Standards table", row)

# ---------------- Hybrid cotton, India pp.139-142 ----------------
HY = "cotton_hybrid"
for cls, key, val, qual in [
    ("Foundation", "HY-INSP-F", 3, ["1st/2nd during flowering, 3rd at maturity prior to harvesting"]),
    ("Certified", "HY-INSP-C", 4, ["1 before flowering; 2nd/3rd during flowering; 4th at picking in female parent (not required if male-sterile line used)"]),
]:
    add(key, HY, "Gossypium spp.", "hybrid cotton", cls, "field_inspection", "minimum_inspections", ">=", val,
        "inspections", "inspections per seed field as scheduled in chapter", HY_I, HY_P, 139 if cls == "Foundation" else 140,
        "III. Field Inspection", "prose", "A minimum of", cls, qualifiers=qual)
for cf, cc, row, disc in [
    (50, 30, "Fields of other varieties of the same species including commercial hybrid", ["D-GSS011-08"]),
    (50, 30, "Fields of the same variety (code designation) not conforming", ["D-GSS011-08"]),
    (5, 5, "Fields of other varieties of different spp. (different ploidy levels)", ["D-GSS011-08"]),
]:
    pair(f"HY-ISO-{len(records)}-F", f"HY-ISO-{len(records)}-C", HY, "Gossypium spp.", "hybrid cotton",
         "field_certification", "field_isolation", ">=", cf, cc, "metres",
         "field-edge separation (minimum distance)", HY_I, HY_P, 140, "IV.A.1 Isolation",
         "Isolation table (cols 1-3)", row, disc=disc)
add("HY-ISO-BLOCKS-C", HY, "Gossypium spp.", "hybrid cotton", "Certified", "field_certification",
    "parental_block_isolation", ">=", 5, "metres", "inter-block distance (minimum distance)",
    HY_I, HY_P, 140, "IV.A.1 Isolation", "Isolation table (cols 1-3)", "Between blocks of the parental lines", "Certified",
    qualifiers=["Foundation column printed '-' (no distance specified); not extracted as Foundation requirement"])
pair("HY-OFF-F", "HY-OFF-C", HY, "Gossypium spp.", "hybrid cotton",
     "field_specific_requirements", "off_type_plants", "<=", 0.10, 0.50, "percent",
     "percent of inspected plants at/after flowering", HY_I, HY_P, 141, "IV.B Specific requirements",
     "Specific requirements table", "Off-types",
     qual=["Certified standard met separately for seed parent and pollinator"])
pair("HY-POLL-F", "HY-POLL-C", HY, "Gossypium spp.", "hybrid cotton",
     "field_specific_requirements", "pollen_shedding_plants_in_seed_parent", "<=", 0.050, 0.10, "percent",
     "percent of seed-parent plants", HY_I, HY_P, 141, "IV.B Specific requirements",
     "Specific requirements table", "Pollen shedding plants in seed parent",
     qual=["Applicable only where male-sterile line used for hybrid production"], disc=["D-GSS011-08"])
add("HY-GEN-C", HY, "Gossypium spp.", "hybrid cotton produced using emasculation", "Certified",
    "grow_out_test", "grow_out_genetic_purity", ">=", 90.0, "percent",
    "percent of plants in grow-out test (minimum population 400: 2x200 or 4x100; reject number 44/400)",
    HY_I, HY_P, 141, "V.(a)-(b) Seed Standards", "Genetic purity tables", "Genetic purity (%)", "Certified",
    qualifiers=["Grow-out only for lots produced by emasculation (V(a))",
                "Off-types other than selfed (segregants/outcrosses/other varieties) <=1.50% out of 10.0% earmarked for selfed plants (table note *)",
                "Each plant examined individually; 44/400 reject number (V(b))"],
    discrepancy_ids=["D-GSS011-02", "D-GSS011-03"])
for kf, kc, meas, op, vf, vc, unit, row, disc in [
    ("HY-PURE-F", "HY-PURE-C", "pure_seed", ">=", 98.0, 98.0, "percent", "Pure seed (minimum)", []),
    ("HY-INERT-F", "HY-INERT-C", "inert_matter", "<=", 2.0, 2.0, "percent", "Inert matter (maximum)", []),
    ("HY-OCS-F", "HY-OCS-C", "other_crop_seeds", "<=", 5, 10, "count_per_kilogram", "Other crop seeds (maximum)", []),
    ("HY-WEED-F", "HY-WEED-C", "weed_seeds", "<=", 5, 10, "count_per_kilogram", "Weed seeds (maximum)", []),
    ("HY-GERM-F", "HY-GERM-C", "germination", ">=", 65, 75, "percent", "Germination (minimum)", ["D-GSS011-02"]),
    ("HY-MOIST-F", "HY-MOIST-C", "moisture_content", "<=", 10.0, 10.0, "percent", "Moisture (maximum)", ["D-GSS011-01"]),
    ("HY-VAP-F", "HY-VAP-C", "moisture_content_vapour_proof_containers", "<=", 6.0, 6.0, "percent", "For vapour-proof containers (maximum)", []),
]:
    pair(kf, kc, HY, "Gossypium spp.", "hybrid cotton", _LAB, meas, op, vf, vc, unit,
         _KG if unit == "count_per_kilogram" else _DEN, HY_I, HY_P, 142, "V. Seed Standards",
         "Seed Standards table", row, disc=disc)

assert len(by_key) == len(records) == 104, (len(records), len(by_key))

canonical = {
    "schema": "gss-011/india-2013-canonical/v1",
    "mission": "GSS-011",
    "status": "candidate",
    "generated_from": "scripts/build_gss011.py",
    "basis": "scientific-library/seed-standards/foundation/SCIENTIFIC-REQUIREMENTS-MODEL.md core fields, aligned to GSS-002 register field names; no competing schema introduced",
    "scope": "India 2013 edition only; crops cotton (conventional + hybrid chapters), conventional wheat, hybrid maize. All other crops inventoried, not extracted.",
    "counts_by_crop": {c: sum(1 for r in records if r["crop"] == c) for c in ["wheat", "hybrid_maize", "cotton_conventional", "cotton_hybrid"]},
    "requirements": records,
}

# ---------------- Legacy reconciliation ----------------
def K(*keys):
    return [by_key[k] for k in keys]

legacy_map = [
    # GSS-001
    ("IN-2013-RICE-CERT-GERM", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "rice", "inventoried_not_extracted_scope", [], "scientific-library/seed-standards-India/01-cereals/paddy.md", 30, []),
    ("IN-2013-RICE-FOUND-GERM", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "rice", "inventoried_not_extracted_scope", [], "scientific-library/seed-standards-India/01-cereals/paddy.md", 30, []),
    ("IN-2013-RICE-CERT-PURITY", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "rice", "inventoried_not_extracted_scope", [], "scientific-library/seed-standards-India/01-cereals/paddy.md", 30, []),
    ("IN-2013-RICE-CERT-ISOLATION", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "rice", "inventoried_not_extracted_scope", [], "scientific-library/seed-standards-India/01-cereals/paddy.md", 29, []),
    ("IN-2013-RICE-CERT-MOISTURE", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "rice", "inventoried_not_extracted_scope", [], "scientific-library/seed-standards-India/01-cereals/paddy.md", 30, []),
    ("IN-2013-WHEAT-CERT-GERM", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "wheat", "reconciled_to_canonical", K("WH-GERM-C"), WH_I, 36, []),
    ("IN-2013-WHEAT-FOUND-GERM", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "wheat", "reconciled_to_canonical", K("WH-GERM-F"), WH_I, 36, []),
    ("IN-2013-WHEAT-CERT-MOISTURE", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "wheat", "reconciled_to_canonical", K("WH-MOIST-C"), WH_I, 36, []),
    ("IN-2013-WHEAT-CERT-OFFTYPES", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "wheat", "reconciled_to_canonical", K("WH-OFF-C"), WH_I, 36, []),
    ("IN-2013-MAIZE-HYBRID-CERT-GERM", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "hybrid_maize", "reconciled_to_canonical", K("MZ-GERM"), MZ_I, 52, []),
    ("IN-2013-MAIZE-HYBRID-CERT-ISOL-SAME", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "hybrid_maize", "reconciled_to_canonical", K("MZ-ISO-SAME"), MZ_I, 49, []),
    ("IN-2013-MAIZE-HYBRID-CERT-ISOL-DIFF", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "hybrid_maize", "reconciled_to_canonical", K("MZ-ISO-DIFF"), MZ_I, 49, []),
    ("IN-2013-MAIZE-HYBRID-CERT-PURITY", "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "hybrid_maize", "reconciled_to_canonical", K("MZ-PURE"), MZ_I, 52, []),
]
G002 = "scientific-library/seed-standards/missions/gss-002/evidence/INDIA-REQUIREMENT-REGISTER.json"
for n in range(1, 9):
    pg = 32 if n in (6, 7) else 31 if n == 8 else 30 if n in (3, 4, 5) else 29
    f = "scientific-library/seed-standards-India/01-cereals/paddy-hybrids.md" if n >= 6 else "scientific-library/seed-standards-India/01-cereals/paddy.md"
    legacy_map.append((f"GSS002-INDIA-{n:03d}", G002, "rice", "inventoried_not_extracted_scope", [], f, pg, []))
g002_canon = {
    9: K("WH-ISO-OTHER-F"), 10: K("WH-ISO-OTHER-C"), 11: K("WH-INSP"),
    12: K("WH-OFF-F"), 13: K("WH-OFF-C"), 14: K("WH-ISO-LSM-F", "WH-ISO-LSM-C"),
    15: K("WH-GERM-F", "WH-GERM-C"), 16: K("MZ-ISO-SAME"), 17: K("MZ-ISO-DIFF"),
    18: K("MZ-ISO-COMMONMALE-CONF"), 19: K("MZ-INSP"), 20: K("MZ-SEED-POLLEN"),
    21: K("MZ-SEED-POLLEN-CUM"), 22: K("MZ-SEED-OFF-FINAL"), 23: K("MZ-GERM"),
}
g002_disc = {9: ["D-GSS011-05"], 10: ["D-GSS011-05"], 14: ["D-GSS011-05"], 20: ["D-GSS011-13"], 21: ["D-GSS011-13"], 22: ["D-GSS011-13"]}
for n in range(9, 24):
    pg = 35 if n in (9, 10, 11, 14) else 36 if n in (12, 13, 15) else 49 if n in (16, 17, 18, 19) else 51 if n in (20, 21, 22) else 52
    f = WH_I if n < 16 else MZ_I
    legacy_map.append((f"GSS002-INDIA-{n:03d}", G002, "wheat" if n < 16 else "hybrid_maize",
                       "reconciled_to_canonical", g002_canon[n], f, pg, g002_disc.get(n, [])))
G004 = "scientific-library/seed-standards/missions/gss-004/evidence/NATIONAL-REQUIREMENT-REGISTER.json"
legacy_map += [
    ("GSS004-IN-RICE-HIST", G004, "rice", "inventoried_not_extracted_scope", [], "scientific-library/seed-standards-India/01-cereals/paddy.md", 30, []),
    ("GSS004-IN-WHEAT-HIST", G004, "wheat", "reconciled_to_canonical_split_by_class", K("WH-GERM-F", "WH-GERM-C"), WH_I, 36, ["D-GSS011-04"]),
    ("GSS004-IN-MZ-HIST", G004, "hybrid_maize", "reconciled_to_canonical", K("MZ-GERM"), MZ_I, 52, []),
]
G005 = "scientific-library/seed-standards/missions/gss-005/evidence/CROP-REQUIREMENT-REGISTER.json"
# resolve CT-ISO/HY-ISO generated keys by order: CT iso pairs are records 3-8 in CT sequence; HY 3-8 too.
ct_iso = [r["requirement_id"] for r in records if r["crop"] == "cotton_conventional" and r["measurand"] == "field_isolation"]
hy_iso = [r["requirement_id"] for r in records if r["crop"] == "cotton_hybrid" and r["measurand"] == "field_isolation"]
g005 = [
    ("GSS005-IN-CV-GF", K("CT-GERM-F")), ("GSS005-IN-CV-GC", K("CT-GERM-C")),
    ("GSS005-IN-CV-P", K("CT-PURE-F", "CT-PURE-C")), ("GSS005-IN-CV-M", K("CT-MOIST-F", "CT-MOIST-C")),
    ("GSS005-IN-CV-MVP", K("CT-VAP-F", "CT-VAP-C")), ("GSS005-IN-CV-ISO-F", [ct_iso[0]]), ("GSS005-IN-CV-ISO-C", [ct_iso[1]]),
    ("GSS005-IN-HY-GF", K("HY-GERM-F")), ("GSS005-IN-HY-GC", K("HY-GERM-C")),
    ("GSS005-IN-HY-P", K("HY-PURE-F", "HY-PURE-C")), ("GSS005-IN-HY-M", K("HY-MOIST-F", "HY-MOIST-C")),
    ("GSS005-IN-HY-MVP", K("HY-VAP-F", "HY-VAP-C")), ("GSS005-IN-HY-GEN", K("HY-GEN-C")),
    ("GSS005-IN-HY-OTF", K("HY-OFF-F")), ("GSS005-IN-HY-OTC", K("HY-OFF-C")),
    ("GSS005-IN-HY-POLL", K("HY-POLL-C")), ("GSS005-IN-HY-ISO", K("HY-ISO-BLOCKS-C")),
]
for lid, canon in g005:
    is_hy = "-HY-" in lid
    pg = {"GSS005-IN-HY-GEN": 141, "GSS005-IN-HY-OTF": 141, "GSS005-IN-HY-OTC": 141,
          "GSS005-IN-HY-POLL": 141, "GSS005-IN-HY-ISO": 140}.get(lid, 142 if is_hy else 138)
    if lid in ("GSS005-IN-CV-ISO-F", "GSS005-IN-CV-ISO-C"):
        pg = 137
    disc = []
    if lid == "GSS005-IN-HY-GC": disc = ["D-GSS011-02"]
    if lid == "GSS005-IN-HY-OTC": disc = ["D-GSS011-03"]
    if lid in ("GSS005-IN-HY-M", "GSS005-IN-HY-MVP"): disc = ["D-GSS011-01"] if lid.endswith("-M") else []
    legacy_map.append((lid, G005, "cotton_hybrid" if is_hy else "cotton_conventional",
                       "reconciled_to_canonical" + ("_split_by_class" if len(canon) == 2 else ""), canon,
                       HY_I if is_hy else CT_I, pg, disc))
G003 = "scientific-library/seed-standards/missions/gss-003/evidence/REGULATORY-THRESHOLD-LINKS.json"
legacy_map += [
    ("GSS003-LINK-001", G003, "rice", "reference_only_inventoried_not_extracted_scope", [], "scientific-library/seed-standards-India/01-cereals/paddy.md", 30, []),
    ("GSS003-LINK-002", G003, "wheat", "reference_only_threshold_link", K("WH-GERM-F", "WH-GERM-C"), WH_I, 36, []),
    ("GSS003-LINK-003", G003, "hybrid_maize", "reference_only_threshold_link", K("MZ-GERM"), MZ_I, 52, []),
]

reconciliation = {
    "schema": "gss-011/india-legacy-reconciliation/v1",
    "mission": "GSS-011",
    "status": "candidate",
    "inventory_sources": [
        "scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json (13)",
        "scientific-library/seed-standards/missions/gss-002/evidence/INDIA-REQUIREMENT-REGISTER.json (23 India)",
        "scientific-library/seed-standards/missions/gss-004/evidence/NATIONAL-REQUIREMENT-REGISTER.json (3 India of 19)",
        "scientific-library/seed-standards/missions/gss-005/evidence/CROP-REQUIREMENT-REGISTER.json (17 India cotton of 35)",
        "scientific-library/seed-standards/missions/gss-003/evidence/REGULATORY-THRESHOLD-LINKS.json (3 links referencing GSS-002; not independent India requirements)",
        "scientific-library/seed-standards/missions/gss-007/evidence/PORTFOLIO-CLAIM-LEDGER.json (240 records; India-source subset cross-checked: GSS-001 13, GSS-004 3, GSS-005 17 with IN-IMSC-2013)",
        "pilots/: scientific-library/seed-standards/pilots/{RICE,WHEAT,MAIZE}-SEED-STANDARDS.md and missions/gss-002/pilots/*-CROSSWALK.md (narrative duplicates, inventoried not separately structured)",
    ],
    "out_of_scope_inventoried": "rice/paddy + hybrid rice records (17 legacy: GSS-001 5, GSS-002 8, GSS-004 1, GSS-003 link 1) and all other India crops: retained in seed-standards-India transcription, not extracted in GSS-011 per owner scope (cotton, wheat, hybrid maize only). Wheat-hybrids and non-hybrid maize chapters likewise inventoried only.",
    "entries": [
        {"legacy_id": lid, "legacy_path": path, "crop": crop, "disposition": disp,
         "canonical_requirement_ids": canon, "india_transcription_file": f, "printed_pdf_page": pg,
         "discrepancy_ids": disc}
        for lid, path, crop, disp, canon, f, pg, disc in legacy_map
    ],
}

discrepancies = {
    "schema": "gss-011/discrepancy-register/v1",
    "mission": "GSS-011",
    "status": "candidate; all items preserved open, none guessed-corrected",
    "discrepancies": [
        {"id": "D-GSS011-01", "title": "Hybrid cotton moisture: reader strikethrough in annotated PDF vs printed 10.0%",
         "evidence": "India cotton-hybrids.md p.142 shows ~~Moisture 10.0%~~ with reader-marking note; printed-text/05-fibre-crops/cotton-hybrids.txt p.142 prints 'Moisture (maximum) 10.0% 10.0%' unstruck. Strikethrough is a reader marking, not printed standard.",
         "disposition": "Canonical records HY-MOIST-F/C carry printed value 10.0% with this flag; intent of reader marking unresolved; rights/regulatory review required.", "status": "open"},
        {"id": "D-GSS011-02", "title": "Hybrid cotton Certified germination: 2013 manual 75% vs TNAU webpage 65% (inherited GSS007-C001)",
         "evidence": "Manual p.142 Foundation 65 / Certified 75. GSS-007 C001 records TNAU hybrid page Certified 65%.",
         "disposition": "Canonical uses manual table (Foundation 65, Certified 75); external conflict preserved open.", "status": "open"},
        {"id": "D-GSS011-03", "title": "Hybrid cotton Certified off-types: 2013 manual 0.50% vs TNAU webpage 0.20% (inherited GSS007-C002); grow-out reading (GSS007-C003) also open",
         "evidence": "Manual p.141 Certified off-types 0.50 (seed parent/pollinator separately). GSS-007 C002/C003.",
         "disposition": "Canonical uses manual value with grow-out qualifiers; conflicts preserved.", "status": "open"},
        {"id": "D-GSS011-04", "title": "Wheat taxon: GSS004 'Triticum aestivum (other taxa need review)' vs printed 'Triticum spp.'",
         "evidence": "India wheat.md frontmatter/printed title Triticum spp.; GSS004-IN-WHEAT-HIST taxon narrower with own qualifier.",
         "disposition": "Canonical taxon = printed 'Triticum spp.'; GSS004 narrowing flagged, not propagated.", "status": "open"},
        {"id": "D-GSS011-05", "title": "Wheat isolation: GSS-002 merged other-varieties + nonconforming-same-variety rows into one record per class (both 3 m); India table has separate rows",
         "evidence": "India wheat.md p.35 isolation table rows 1-2; GSS002-INDIA-009/010 single merged characteristic per class.",
         "disposition": "Canonical keeps separate row-level records WH-ISO-OTHER-* and WH-ISO-NONCONF-* (same values, distinct traceability).", "status": "open_preserved_structural"},
        {"id": "D-GSS011-06", "title": "Hybrid maize legacy gaps: GSS-001/002 omitted same-hybrid-nonconforming (200 m) and common-male-nonconforming (200 m) isolation rows, male-parent pollen-shed off-types (0.50%), border-row conditional table, seed-ear off-types, and most Seed Standards rows",
         "evidence": "India maize-hybrids-sweet-corn.md pp.49-52 tables vs GSS001 4 maize records, GSS002 8 maize records.",
         "disposition": "Canonical extracts all chapter table rows; omissions recorded as legacy incompleteness, not as negative requirements.", "status": "open_preserved"},
        {"id": "D-GSS011-07", "title": "Conventional cotton legacy gaps: GSS-005 omitted different-ploidy isolation (5/5 m), nonconforming-same-variety isolation (50/30 m), field off-types, minimum inspections, inert matter / other-crop / weed seed rows",
         "evidence": "India cotton.md pp.137-138 vs GSS005-IN-CV-* (7 records).",
         "disposition": "Canonical extracts complete chapter tables; gaps flagged.", "status": "open_preserved"},
        {"id": "D-GSS011-08", "title": "Hybrid cotton legacy gaps: GSS-005 omitted Foundation pollen-shedding (0.050%), most isolation rows, inspections, inert/other-crop/weed rows",
         "evidence": "India cotton-hybrids.md pp.139-142 vs GSS005-IN-HY-* (10 records).",
         "disposition": "Canonical extracts complete chapter tables; gaps flagged.", "status": "open_preserved"},
        {"id": "D-GSS011-09", "title": "India source identity variants across missions; canonical mapping unapproved",
         "evidence": "NAT-IN-IMSC-2013-USER-PROVIDED (GSS-001), IM-SCS-2013 (GSS-002), IN-IMSC-2013 (GSS-004/005); GSS-008 proposes SOURCE-INDIA-CSCB-IMSC-2013, status probable_same_source_proposed_not_approved, record_rewrites=false.",
         "disposition": "GSS-011 uses IN-IMSC-2013 as working id, records mapping in every canonical record, does not rewrite legacy files.", "status": "open"},
        {"id": "D-GSS011-10", "title": "Amendments after 2013 inventoried only (2017-01-12 IMC S amendment, 2022-05-11 Appendix VII screens, revalidation circulars); content unreviewed",
         "evidence": "seed-standards-India/amendments/README.md status NOT fully checked.",
         "disposition": "Reserved to GSS-012 per owner decision; GSS-011 claims no current applicability.", "status": "open_GSS012"},
        {"id": "D-GSS011-11", "title": "General Standards (India pp.12-21: classes/generations, lot size, genetic purity XXIII, tags, validity) apply to extracted crops but are not extracted per-crop in GSS-011",
         "evidence": "India 00-general-standards.md; GSS-001/002 records are chapter-specific.",
         "disposition": "Gap recorded; chapter-level extraction only in GSS-011 to bound scope. General-standards extraction is a future prioritisation decision.", "status": "open_gap"},
        {"id": "D-GSS011-12", "title": "Public exposure of source PDF / printed-text / transcriptions on main predates rights clearance",
         "evidence": "GSS-001 rights posture: do not commit manual; commit b5583f5 placed PDF (sha256 in SOURCE-REGISTRY) + 218 printed-text files on public main. No file-level redistribution clearance recorded.",
         "disposition": "Containment documented in governance/CONTAINMENT-AND-RIGHTS.md; no deletion/history rewrite in GSS-011 (separate owner authorisation required); no new redistribution added by GSS-011.", "status": "open_containment"},
        {"id": "D-GSS011-13", "title": "Hybrid maize pollen-shed labelling: GSS-002 labels rows 'pollen-shedding female plants' vs India table wording (seed-parent tassels / male-parent off-types shed)",
         "evidence": "GSS002-INDIA-020..022 vs India maize p.51 specific-requirements table rows.",
         "disposition": "Canonical uses India table wording per row; legacy mapping retained in reconciliation.", "status": "open_preserved"},
    ],
}

pdf_hash = hashlib.sha256(PDF.read_bytes()).hexdigest()
source_registry = {
    "schema": "gss-011/source-registry/v1",
    "mission": "GSS-011",
    "status": "candidate",
    "sources": [{
        "source_id": SOURCE_ID,
        "canonical_candidate_unapproved": "SOURCE-INDIA-CSCB-IMSC-2013",
        "title": "Indian Minimum Seed Certification Standards (2013)",
        "issuer": "Central Seed Certification Board, Government of India",
        "edition": "2013",
        "jurisdiction": "IN",
        "restricted_evidence_store": "scientific-library/seed-standards-India/ (source PDF + printed-text + transcriptions, commit b5583f5 on main; preserved immutable in GSS-011)",
        "source_pdf_sha256": pdf_hash,
        "official_url_recorded_in_legacy": "https://agriculture.hp.gov.in/wp-content/uploads/2022/03/INDIAN_MINIMUM_SEED_CERTIFICATION_STANDARDS.pdf",
        "verification_status": "transcription checked against PDF numeric completeness per seed-standards-India/README.md (spot/manual ~30 tables; not a full human read of 605 pages)",
        "redistribution_rights": "not-established; no file-level clearance recorded; treat PDF/printed-text/transcriptions as restricted evidence pending assessment",
        "current_legal_effect": "unverified (GSS-012)",
        "amendments_inventoried_not_incorporated": [
            "2017-01-12 amendment to IMSCS-2013 (listed, not opened)",
            "2022-05-11 Appendix VII screen modification (listed, not opened)",
            "2016-2022 revalidation/relaxation letters + undated June 2026 revalidation circular (listed, not opened)",
        ],
    }],
}

(OUT / "evidence").mkdir(parents=True, exist_ok=True)
(OUT / "inventory").mkdir(parents=True, exist_ok=True)
(OUT / "evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json").write_text(json.dumps(canonical, indent=2) + "\n")
(OUT / "evidence/DISCREPANCY-REGISTER.json").write_text(json.dumps(discrepancies, indent=2) + "\n")
(OUT / "evidence/SOURCE-REGISTRY.json").write_text(json.dumps(source_registry, indent=2) + "\n")
(OUT / "inventory/INDIA-LEGACY-RECONCILIATION.json").write_text(json.dumps(reconciliation, indent=2) + "\n")
print(f"canonical={len(records)} counts={canonical['counts_by_crop']}")
print(f"legacy_entries={len(reconciliation['entries'])}")
print(f"pdf_sha256={pdf_hash}")
