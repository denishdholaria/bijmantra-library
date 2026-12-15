#!/usr/bin/env python3
"""GSS-013 builder: General Standards (IMSCS 2013 pp.12-21) extraction.

Reuses the GSS-011 canonical field schema (gss-011/india-2013-canonical/v1
fields) for general provisions applicable to all crops. Generates:
  evidence/GENERAL-STANDARDS-CANONICAL.json
  evidence/APPLICABILITY-TO-CROPS.json
  evidence/APPENDIX-DISPOSITION.json
Run: python3 scientific-library/seed-standards/missions/gss-013/scripts/build_gss013.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
OUT = ROOT / "scientific-library/seed-standards/missions/gss-013"
records, by_key = [], {}

GI = "scientific-library/seed-standards-India/00-general-standards.md"
GP = "scientific-library/seed-standards-India/printed-text/00-general-standards.txt"
A5I = "scientific-library/seed-standards-India/appendices/appendix-05-maximum-lot-size.md"
A5P = "scientific-library/seed-standards-India/printed-text/appendices/appendix-05-maximum-lot-size.txt"
A9I = "scientific-library/seed-standards-India/appendices/appendix-09-grow-out-test.md"
A9P = "scientific-library/seed-standards-India/printed-text/appendices/appendix-09-grow-out-test.txt"

ALL4 = ["wheat", "hybrid_maize", "cotton_conventional", "cotton_hybrid"]


def add(key, section, phase, measurand, operator, value, unit, denom, page, row, column,
        qualifiers=None, exceptions=None, disc=None, sample_unit="not seed-sample based (general provision)",
        india=GI, printed=GP, applies=None, app_note=""):
    seq = len(records) + 1
    rid = f"GSS013-IN-GEN-{seq:03d}"
    records.append({
        "requirement_id": rid, "semantic_key": key, "status": "candidate",
        "review_status": "candidate; independent scientific, regulatory and rights review outstanding (rights parked per owner direction for internal developer base)",
        "current_legal_effect": "2013 edition provision; amendment overlay in GSS-012 where applicable; otherwise unverified (see GSS-012 gaps)",
        "jurisdiction": "IN", "authority_id": "CENTRAL-SEED-CERTIFICATION-BOARD-INDIA",
        "source_id": "IN-IMSC-2013", "document_edition": "2013",
        "crop": "all_crops", "crop_scientific_name": "not crop-specific (General Seed Certification Standards)",
        "production_system": "all certification production unless a crop chapter prescribes otherwise",
        "seed_class": column if column not in ("chapter requirement",) else "Foundation and Certified (as provision states)",
        "phase": phase, "measurand": measurand,
        "method_reference": None,
        "method_status": "not-established-from-General-Standards text; applicable procedure/appendix as cited per record",
        "operator": operator, "numeric_value": value, "unit": unit,
        "denominator_or_basis": denom, "sample_unit": sample_unit,
        "qualifiers": qualifiers or [], "exceptions": exceptions or [],
        "effective_from": None, "effective_to": None,
        "applicability_period_note": "2013 edition; see GSS-012 overlay for Appendix VII/XII amendments",
        "rights_status": "internal developer research base per owner direction 2026-12-14 (rights parked); source PDF not redistributed by this mission",
        "source_section": section,
        "source_traceability": {
            "source_document": "Indian Minimum Seed Certification Standards (2013), Central Seed Certification Board, Government of India — General Seed Certification Standards",
            "india_transcription_file": india, "printed_text_file": printed,
            "printed_pdf_page": page, "chapter_section": section,
            "table": "General Standards prose/table as cited", "row_label": row, "column_label": column,
        },
        "discrepancy_ids": disc or [],
        "_applies": applies if applies is not None else ALL4,
        "_app_note": app_note,
        "_section_roman": section.split(".")[0].strip() if section[0].isdigit() else section,
    })
    by_key[key] = rid
    return rid


# I-IV purpose/agency/eligibility
add("GEN-PURPOSE", "I. Purpose of Seed Certification", "general_certification", "certification_purpose", "applicable", None, "n/a",
    "programme-level purpose, no numeric threshold", 12, "Purpose of Seed Certification", "chapter requirement",
    ["Maintain and make available high-quality seed/propagating material of notified kinds/varieties ensuring genetic identity and purity, and achieving prescribed standards"])
add("GEN-AGENCY", "II. Certification Agency", "general_certification", "certification_authority", "applicable", None, "n/a",
    "institutional designation", 12, "Certification Agency notified under Section 8", "chapter requirement",
    ["Certification conducted by Certification Agency notified under Section 8 of the Seeds Act, 1966"])
add("GEN-PRODUCER", "III. Certified Seed Producer", "general_certification", "producer_definition", "definition", None, "n/a",
    "definition", 12, "Certified seed producer means", "chapter requirement")
add("GEN-ELIGIBLE", "IV. Eligibility Requirements for Certification of Crop Varieties", "general_certification", "variety_eligibility", "applicable", None, "n/a",
    "variety-level eligibility", 12, "only those varieties which are notified under Section 5", "chapter requirement",
    ["Only varieties notified under Section 5 of the Seeds Act, 1966 eligible for certification"])
# V classes
add("GEN-BREEDER-DEF", "V.A Breeder Seed", "seed_class_generation", "breeder_seed_definition", "definition", None, "n/a",
    "definition", 12, "Breeder seed is seed or vegetative propagating material directly controlled", "Breeder Seed",
    ["Controlled by originating/sponsoring breeder and/or personally supervised by qualified plant breeder; source for initial/recurring Foundation increase"])
add("GEN-BREEDER-QUALITY", "V.A Breeder Seed", "seed_class_generation", "breeder_seed_quality_labelling", "applicable", None, "n/a",
    "actual-basis labelling", 12, "shall be indicated on the label on actual basis", "Breeder Seed",
    ["Physical purity, inert matter, germination etc. indicated on label on actual basis; packed/supplied per Appendix-I"])
add("GEN-CERTIFIED-CLASSES", "V.B Certified Seed", "seed_class_generation", "certified_seed_classes", "applicable", None, "n/a",
    "class system", 13, "Certified seed shall consist of two classes, namely, Foundation and Certified", "Foundation and Certified (as provision states)",
    ["Certified by notified agency (or foreign agency recognised by Central Government notification in Official Gazette)"])
add("GEN-FOUND-I", "V.B.1 Certified Foundation seed", "seed_class_generation", "foundation_stage_I_source", "conditional", None, "n/a",
    "pedigree/generation rule", 13, "Foundation seed stage-I", "Foundation",
    ["Stage-I: progeny of Breeder seed, produced directly from Breeder seed"])
add("GEN-FOUND-II", "V.B.1 Certified Foundation seed", "seed_class_generation", "foundation_stage_II_source", "conditional", None, "n/a",
    "pedigree/generation rule", 13, "Foundation seed stage-II will not be used for further increase", "Foundation",
    ["Stage-II: progeny of Foundation Stage-I; Stage-II NOT used for further Foundation increase, only for Certified class production"])
add("GEN-FOUND-SAME-STD", "V.B.1 Certified Foundation seed", "seed_class_generation", "foundation_stage_standards_equality", "applicable", None, "n/a",
    "standards equality between stages", 13, "Minimum Seed Certification Standards shall be the same for both Foundation seed stage", "Foundation")
add("GEN-FOUND-TAG", "V.B.1 Certified Foundation seed", "labelling_tagging", "foundation_tag_colour", "applicable", None, "n/a",
    "tag requirement", 13, "Certification tag shall be of white colour for both", "Foundation",
    ["White tag for Stage-I and II, containing stage information"])
add("GEN-FOUND-II-GROUPS", "V.B.1(g) Foundation stage-II adoption", "seed_class_generation", "stage_II_adoption_groups", "applicable", None, "n/a",
    "crop-group list", 13, "Production of Foundation seed stage-II may be adopted", "Foundation",
    ["Ordinarily when Breeder seed in short supply (agency expressly feels); groups: vegetatively propagated, apomictic, self-pollinated, often/cross-pollinated, composites/synthetics, parental-line increase of hybrids"])
add("GEN-FOUND-SUPERVISION", "V.B.2 Production of Foundation seed", "field_inspection", "foundation_production_supervision", "applicable", None, "n/a",
    "agency supervision", 14, "Production of Foundation seed stage-I and II shall be supervised and approved", "Foundation")
add("GEN-CERTIFIED-SOURCE", "V.B.3 Certified seed", "seed_class_generation", "certified_seed_source", "applicable", None, "n/a",
    "pedigree/generation rule", 14, "Certified seed shall be the progeny of Foundation seed", "Certified")
add("GEN-CERT-INCREASE-3GEN", "V.B.3(b) Certified seed from Certified seed", "seed_class_generation", "certified_progeny_generations_beyond_foundation_I", "<=", 3, "generations",
    "generations beyond Foundation seed stage-I", 14, "does not exceed three generations beyond Foundation seed stage-I", "Certified",
    ["Only if agency determines genetic identity/purity not significantly altered AND genuine Foundation shortage despite reasonable efforts"])
add("GEN-CERT-TAG", "V.B.3(c) Certified seed tag", "labelling_tagging", "certified_tag_colour", "applicable", None, "n/a",
    "tag requirement", 14, "blue colour (shade ISI No. 104 AZURE BLUE)", "Certified")
add("GEN-CERT-NO-FURTHER", "V.B.3(d) Certified-from-Certified", "seed_class_generation", "certified_from_certified_eligibility", "applicable", None, "n/a",
    "eligibility restriction", 14, "not be eligible for further seed increase", "Certified",
    ["Tags superscribed: 'not eligible for further seed increase under certification'"],
    applies=["wheat", "cotton_conventional"], app_note="Downgrading/further-increase bar interacts with hybrid exclusion (see GEN-DOWNGRADE); hybrid chapters restrict classes separately.")
# VI-XII workflow
add("GEN-PHASES", "VI. Phases of Seed Certification", "general_certification", "certification_phases", "applicable", None, "n/a",
    "process phases a-f", 14, "Certification shall be completed in six broad phases", "chapter requirement",
    ["(a) application receipt/scrutiny (b) source/class verification (c) field inspections (d) post-harvest supervision incl. processing/packing (e) sampling/analysis incl. genetic purity / seed health tests if any (f) certificate grant, tagging/sealing"])
add("GEN-SOURCE-EVIDENCE", "VII. Establishing Source of Seed", "general_certification", "seed_source_verification", "conditional", None, "n/a",
    "evidence types list", 14, "Establishing Source of Seed", "chapter requirement",
    ["Evidence e.g. tags, seals, labels, containers, purchase/sale records; applies to both parents in two-parent-line production"])
add("GEN-FIELD-AREA", "VIII. Field Area for Certification", "field_inspection", "certified_field_area_limits", "applicable", None, "n/a",
    "no area limit", 15, "no minimum or maximum limit for the area", "chapter requirement")
add("GEN-UNIT-CONDITIONS", "IX. Unit of Certification", "field_inspection", "certification_unit_conditions", "conditional", None, "n/a",
    "composite conditions a-j", 15, "Unit of Certification", "chapter requirement",
    ["One variety; same class/stage; same growth stage representative; area corresponds to seed quantity reported (agency permission for larger area on economised seed rate); single crop never mixed; not >1/3 lodged/trailing; good husbandry; not inter/companion/ratoon unless Appendix-II permits"])
add("GEN-UNIT-MAXAREA", "IX. Unit of Certification", "field_inspection", "certification_unit_max_area", "<=", 10, "hectares",
    "area per certification unit for field inspection", 15, "does not exceed ten hectares", "chapter requirement")
add("GEN-UNIT-SEPARATION", "IX. Unit of Certification", "field_inspection", "certification_unit_field_separation", "<=", 50, "metres",
    "separation between fields in one unit (printed: not divided into fields separated by more than fifty meters)", 15, "separated by more than fifty meters", "chapter requirement")
add("GEN-CHA", "X. Use of Chemical Hybridizing Agents", "field_inspection", "cha_hybrid_production", "conditional", None, "n/a",
    "hybrid production condition", 15, "Chemical Hybridising Agents", "chapter requirement",
    ["CHA may be used on seed parent (female) in hybrid production; A/B-line minimum standards then not applicable to that hybrid; CHA hybrid seed compulsorily grow-out tested before certificate"],
    applies=["hybrid_maize", "cotton_hybrid"], app_note="Hybrid production only.")
add("GEN-FIELD-INSPECTION", "XI. Field inspection", "field_inspection", "field_inspection_conduct", "applicable", None, "n/a",
    "inspection conduct rules", 16, "Field inspection meant to verify those factors which can cause irreversible damage", "chapter requirement",
    ["By authorised technically-trained persons; without prior notice where irreversible genetic-purity/seed-health damage is at issue; report copy handed to producer/representative soon after completion"])
add("GEN-REINSPECTION", "XII. Re-inspection", "field_inspection", "reinspection_conditions", "conditional", None, "n/a",
    "re-inspection conditions", 16, "Re-inspection", "chapter requirement",
    ["On request after removing contamination sources within isolation distances / contaminated plants as directed; only if removal can ensure conformity and no irreversible damage; agency may do extra re-inspections beyond prescribed minimum at discretion"])
add("GEN-HARVEST", "XIII. Harvesting, Threshing and Transportation", "post_harvest_processing", "harvest_handling", "applicable", None, "n/a",
    "handling safeguard duty", 16, "Harvesting, Threshing and Transportation", "chapter requirement",
    ["Per agency guidelines; precautions against admixture/deterioration"])
add("GEN-BULKING", "XIV. Bulking", "post_harvest_processing", "bulking_conditions", "conditional", None, "n/a",
    "composite homogeneity conditions", 16, "Bulking of unprocessed seed stocks", "chapter requirement",
    ["Same producer, crop, variety, class/stage, season, similar agro-climatic conditions, same agency, similar appearance/moisture, adequately homogeneous"])
add("GEN-PROCESS-SCHEDULE", "XV. Seed Processing and Packing Schedule", "post_harvest_processing", "processing_packing_schedule", "applicable", None, "n/a",
    "agency schedule duty", 17, "Seed Processing and Packing Schedule", "chapter requirement",
    ["Agency communicates schedule soon after field certification; producer adheres; rescheduling accepted on genuine grounds"])
# XVI-XIX lot/processing
add("GEN-LOT-DEF", "XVI. Seed Lot", "lot_management", "seed_lot_definition", "definition", None, "n/a",
    "definition", 17, "physically identifiable quantity of seed which is homogeneous", "chapter requirement")
add("GEN-LOTSIZE-STD", "XVII. Lot Size", "lot_management", "maximum_lot_size_standard", "<=", 20000, "kilograms",
    "lot mass, seeds of rice size or larger", 17, "upto a maximum of 20,000 kilogrammes for seeds of the size of rice or larger", "chapter requirement",
    ["Appendices V crop maxima also apply (see GEN-APPV records)"])
add("GEN-LOTSIZE-EXCEPT", "XVII. Lot Size", "lot_management", "maximum_lot_size_exceptions", "<=", 40000, "kilograms",
    "lot mass for excepted kinds", 17, "except maize seed, seed potato, sweet potato, yams, taro and chow-chow", "chapter requirement",
    ["Excepted kinds: maize, seed potato, sweet potato, yams, taro, chow-chow"],
    applies=["hybrid_maize"], app_note="Among GSS-011 crops only maize is in the exception list; wheat/cotton fall under standard 20,000 kg (App V: wheat/cotton 200 quintals).")
add("GEN-LOTSIZE-SMALL", "XVII. Lot Size", "lot_management", "maximum_lot_size_small_seeds", "<=", 10000, "kilograms",
    "lot mass, seeds smaller than rice", 17, "10,000 kilogrammes for seeds smaller than rice", "chapter requirement")
add("GEN-LOTSIZE-TOL", "XVII. Lot Size", "lot_management", "maximum_lot_size_tolerance", "conditional", 5.0, "percent",
    "tolerance limit as printed (direction not specified)", 17, "subject to a tolerance limit of 5.0%", "chapter requirement",
    disc=["D-GSS013-03"])
add("GEN-LOT-EXCESS", "XVII. Lot Size", "lot_management", "lot_size_excess_handling", "applicable", None, "n/a",
    "subdivision duty", 17, "quantities in excess of the above maximum limits shall be sub-divided", "chapter requirement")
add("GEN-LOT-NUMBER", "XVIII. Construction of Seed Lot Number", "lot_management", "lot_number_construction", "applicable", None, "n/a",
    "procedure reference", 18, "Construction of Seed Lot Number", "chapter requirement",
    ["Procedure in Appendix-VI (inventoried, not extracted in GSS-013)"])
add("GEN-PROCESS-SCREENS", "XIX. Seed Processing", "post_harvest_processing", "processing_screen_use", "conditional", None, "n/a",
    "screen appendix reference", 18, "screen aperture size specified in Appendix-VII and VIII shall be used", "chapter requirement",
    ["Agency may deviate to smaller aperture in exigencies, recording reasons",
     "2022 modified bottom screens: see GSS-012 overlays (wheat/maize)"],
    sample_unit="processed seed lot / grading screens")
add("GEN-PROCESS-BELOW-SCREEN", "XIX. Seed Processing", "post_harvest_processing", "below_bottom_screen_fraction", "<=", 5.0, "percent",
    "by weight, processed seed below bottom screen used", 18, "shall not have seed of the size lower than the bottom screen used beyond 5.0% (by weight)", "chapter requirement",
    sample_unit="processed seed mass")
# XX-XXII treatment/sampling/analysis
add("GEN-TREATMENT", "XX. Seed Treatment", "post_harvest_processing", "seed_treatment_labelling", "conditional", None, "n/a",
    "treatment/labelling conditions", 18, "Seed Treatment", "chapter requirement",
    ["Agency may require treatment where variety susceptible / lot carries seed-borne pathogen and treatment available; pre-sowing treatment chemical dose in plastic packet inside container with directions/precautions; container displays treatment information",
     "Treated seed: (a) treated statement (b) chemical name/abbreviation (c) harmful-substance caution e.g. 'Do not Use for Food; Feed or Oil purposes'; mercurials/toxic: 'POISON' in red prominent type"])
add("GEN-SAMPLING", "XXI. Samples and Sampling of Seeds", "sampling_and_analysis", "composite_sample_split", "applicable", 3, "sample parts",
    "composite sample sufficient for three submitted-size samples, split equally", 18, "divided into three equal parts", "chapter requirement",
    ["Representative composite sample per Seed Testing Manual procedure after processing/treatment; 1 part to notified Seed Testing Laboratory, 1 to producer, 1 guard retained by agency"],
    sample_unit="composite seed sample")
add("GEN-ANALYSIS-TIME", "XXII. Seed Analysis Report", "sampling_and_analysis", "seed_analysis_report_deadline", "<=", 30, "days",
    "days from lab receipt, unless test requires >30 days", 18, "not later than 30 days from the date of receipt", "chapter requirement",
    sample_unit="submitted seed sample / seed lot")
# XXIII genetic purity
for key, val, cat, note in [
    ("GEN-GENPUR-FOUND", 99.00, "Foundation", "Foundation class, all crops"),
    ("GEN-GENPUR-CERT-VAR", 98.00, "Certified", "Certified varieties, composites, synthetics & multilines"),
    ("GEN-GENPUR-CERT-HYB", 95.00, "Certified", "Certified hybrids (general category)"),
    ("GEN-GENPUR-CERT-HYB-COTTON", 90.00, "Certified", "Certified hybrids of cotton, TPS, muskmelon, brinjal & tomato"),
    ("GEN-GENPUR-HYB-CASTOR", 85.00, "Certified", "Hybrid castor (printed row label '(vi) Hybrid castor')"),
]:
    add(key, "XXIII. Seed Standards of Genetic Purity", "genetic_purity", "minimum_genetic_purity", ">=", val, "percent",
        "percent genetic purity of certified seed lot (grow-out / as prescribed)", 19,
        "Seed Standards of Genetic Purity", cat, [note, "Unless otherwise prescribed"],
        sample_unit="seed lot (genetic purity test / grow-out as applicable)",
        disc=["D-GSS013-01"] if key in ("GEN-GENPUR-CERT-HYB", "GEN-GENPUR-CERT-HYB-COTTON") else [])
add("GEN-GROWOUT", "XXIII(b) Grow-out Test", "genetic_purity", "grow_out_test_trigger", "conditional", None, "n/a",
    "test trigger conditions", 19, "Grow-out Test", "chapter requirement",
    ["Agency conducts grow-out whenever prerequisite for certificate and where doubt arises; may be complemented by related laboratory tests; procedure Appendix-IX"])
add("GEN-RECLEAN", "XXIV. Recleaning, Resampling and Retesting", "sampling_and_analysis", "reclean_retest_occasions", "conditional", 1, "occasions",
    "permitted only once, on producer request, after failure to meet standards", 19, "shall be permitted only once", "chapter requirement")
add("GEN-INSECT-MAIZELEG", "XXV. Seed Standards for Insect Damage", "laboratory_seed_quality", "insect_damage", "<=", 1.0, "percent",
    "percent of seeds with apparent/visible insect damage (maize and legumes)", 19, "in excess of 1.0% for the seeds of maize and legumes", "Foundation and Certified (as provision states)",
    ["Both Foundation and Certified, unless otherwise prescribed"],
    applies=["hybrid_maize"], app_note="Maize explicitly in 1.0% category.")
add("GEN-INSECT-OTHER", "XXV. Seed Standards for Insect Damage", "laboratory_seed_quality", "insect_damage", "<=", 0.50, "percent",
    "percent of seeds with apparent/visible insect damage (other than maize/legumes)", 19, "0.50% for the seeds other than maize and legumes", "Foundation and Certified (as provision states)",
    ["Both Foundation and Certified, unless otherwise prescribed"],
    applies=["wheat", "cotton_conventional", "cotton_hybrid"], app_note="Residual category for wheat/cotton among GSS-011 crops.")
add("GEN-MOISTURE-TIMING", "XXVI. Seed Moisture Content", "laboratory_seed_quality", "moisture_compliance_timing", "applicable", None, "n/a",
    "compliance timing point", 19, "shall be met at the time of packing", "chapter requirement",
    ["Moisture standards (per-crop values incl. vapour-proof variants) applied at packing time"])
add("GEN-DOWNGRADE", "XXVII. Downgrading of Seed Class", "seed_class_generation", "class_downgrading", "conditional", None, "n/a",
    "class/eligibility condition", 20, "Downgrading of Seed Class", "chapter requirement",
    ["Field/lot failing registered class but meeting immediate lower class may be accepted for lower class on producer request",
     "NOT applicable to hybrids and their parents"],
    applies=["wheat", "cotton_conventional"], app_note="Excluded: hybrid maize, hybrid cotton and parental lines.")
add("GEN-TAG-SPEC", "XXVIII. Specification of the Certification Tag", "labelling_tagging", "certification_tag_specification", "applicable", None, "n/a",
    "appendix reference", 20, "Specification of the Certification Tag", "chapter requirement",
    ["Size, quality, colour, layout, contents per Appendix-X (inventoried)"])
add("GEN-PACK-CERT", "XXIX. Packing, Tagging, Sealing and Issuance of the Certificate", "labelling_tagging", "packing_tagging_certification", "applicable", None, "n/a",
    "post-analysis certification steps", 20, "Packing, Tagging, Sealing and Issuance", "chapter requirement",
    ["On conforming Seed Analysis Report (+ grow-out where prescribed): agency ensures packing/tagging/sealing/certificate; authorised official signs tag reverse + affixes name/designation stamp; containers durable/defect-free"])
add("GEN-ADVANCE-TAG", "XXIX(b) Advance tagging", "labelling_tagging", "advance_tagging", "conditional", None, "n/a",
    "permission condition", 20, "Advance tagging may be permitted", "chapter requirement",
    ["Permitted at agency discretion with proper safeguards"])
add("GEN-REFUSAL", "XXX. Refusal for Certification", "general_certification", "certification_refusal_appeal", "conditional", None, "n/a",
    "refusal/appeal route", 20, "Refusal for Certification", "chapter requirement",
    ["Agency may refuse field/lot not conforming to crop minimum standards (field and/or seed); subject to appeal to Appellate Authority under Seeds Act s.11(1); model composition Appendix-XI"])
# XXXI-XXXIII validity/revocation/records (base versions; overlay in GSS-012)
add("GEN-VALIDITY-INITIAL", "XXXI. Validity Period of the Certificate", "validity_and_records", "initial_certificate_validity", "applicable", 9, "months",
    "months from date of test at initial certification", 20, "validity period shall be nine months from the date of test", "chapter requirement",
    ["Base 2013 provision; Appendix-XII procedure + GSS-012 revalidation overlays apply thereafter"])
add("GEN-VALIDITY-EXT", "XXXI. Validity Period of the Certificate", "validity_and_records", "certificate_validity_extension", "conditional", 6, "months",
    "extension months on conforming retest", 20, "extended for six months provided on retesting seed conforms", "chapter requirement",
    ["Retest conformance: physical purity, germination, insect damage (all seeds except vegetatively propagating material, re-examined for crop-specified standards)",
     "Lot eligible for extension as long as it conforms; procedure Appendix-XII (see GSS-012 overlay chain)"])
add("GEN-REVOCATION", "XXXII. Revocation of Certificate", "validity_and_records", "certificate_revocation", "conditional", None, "n/a",
    "revocation grounds/procedure", 21, "Revocation of Certificate", "chapter requirement",
    ["Grounds: certificate obtained by misrepresentation of essential fact; or holder failed without reasonable cause to comply with Act/Rules conditions. Revocation under Seeds Act s.10 (certificate s.9(1) context) after show-cause opportunity"])
add("GEN-RECORDS-GRANTED", "XXXIII. Retention of Certification Records", "validity_and_records", "certification_records_retention_granted", ">=", 2, "years",
    "years from grant/extension of certificate", 21, "preserve in order all the documents including the guard samples for two years", "chapter requirement",
    ["Unless otherwise required for longer period; includes guard samples"])
add("GEN-RECORDS-REJECTED", "XXXIII. Retention of Certification Records", "validity_and_records", "certification_records_retention_rejected", ">=", 4, "years",
    "years from communication of rejection", 21, "four years in respect of rejected seed crops or lots", "chapter requirement")
# Appendix V rows for scope crops (quintals as printed)
for key, cropname, quintals, note in [
    ("GEN-APPV-WHEAT", "Wheat", 200, "Appendix V cereals row; = 20,000 kg if 1 quintal = 100 kg (conversion not printed — D-GSS013-05)"),
    ("GEN-APPV-MAIZE", "Maize", 400, "Appendix V millets row; = 40,000 kg on same conversion; consistent with §XVII maize exception"),
    ("GEN-APPV-COTTON", "Cotton", 200, "Appendix V fibres row; = 20,000 kg on same conversion; consistent with §XVII standard max"),
]:
    add(key, "Appendix V Maximum Lot Size", "lot_management", "maximum_lot_size_appendix_v", "<=", quintals, "quintals",
        "maximum lot size (quintals) as printed in Appendix V", 571, cropname, "Appendix V table",
        [note], disc=["D-GSS013-05"], india=A5I, printed=A5P)
# Appendix IX sample sizes for scope crops
add("GEN-APPX-GROWOUT-SAMPLE-BIGSEED", "Appendix IX Grow-out sampling", "genetic_purity", "grow_out_submitted_sample_size", "==", 1000, "grams",
    "submitted sample size for maize/cotton-size seed group", 585, "1,000 gm --for maize, cotton", "Appendix IX §II",
    ["Size group: maize, cotton, groundnut, soybean and similar-size species"], india=A9I, printed=A9P)
add("GEN-APPX-GROWOUT-SAMPLE-SMALLSEED", "Appendix IX Grow-out sampling", "genetic_purity", "grow_out_submitted_sample_size", "==", 500, "grams",
    "submitted sample size for wheat/paddy-size seed group (printed '5,00 gm')", 585, "for sorghum, wheat, paddy", "Appendix IX §II",
    ["Size group: sorghum, wheat, paddy and similar-size species"], india=A9I, printed=A9P)

for r in records:
    r["applies_to_gss011_crops"] = r.pop("_applies")
    r["applicability_note"] = r.pop("_app_note")
    r.pop("_section_roman")

doc = {
    "schema": "gss-013/general-canonical/v1 (fields = GSS-011 canonical schema)",
    "mission": "GSS-013", "status": "candidate",
    "scope": "IMSCS 2013 General Seed Certification Standards §§I-XXXIII (pp.12-21) + Appendix V rows and Appendix IX sample sizes for GSS-011 crops. Appendices otherwise inventoried (APPENDIX-DISPOSITION.json).",
    "counts": {"total": len(records),
               "numeric": sum(1 for r in records if isinstance(r["numeric_value"], (int, float))),
               "by_phase": {}},
    "requirements": records,
}
from collections import Counter
doc["counts"]["by_phase"] = dict(Counter(r["phase"] for r in records))

# Genetic-purity applicability mapping (explicit developer guidance)
GP = {r["semantic_key"]: r["requirement_id"] for r in records}
applicability = {
    "schema": "gss-013/applicability-to-gss011-crops/v1", "mission": "GSS-013", "status": "candidate",
    "precedence_rule": "General provisions apply unless a crop chapter prescribes otherwise ('unless otherwise prescribed' in §§XXIII/XXV; crop chapters amplify General Standards per their §I). Developer: evaluate crop-specific (GSS-011) first, general (GSS-013) where crop chapter is silent or expressly incorporates it; flag conflicts as discrepancies, never silently pick one.",
    "crop_mapping": [
        {"crop": "wheat", "production_system": "conventional wheat", "genetic_purity_record": GP["GEN-GENPUR-CERT-VAR"],
         "note": "Certified (varieties 98%) category; Foundation 99% via GEN-GENPUR-FOUND. Wheat chapter field-specific table sets off-types/disease, no genetic-purity % — general XXIII supplies it (confirming D-GSS013-01)."},
        {"crop": "hybrid_maize", "production_system": "hybrid maize", "genetic_purity_record": GP["GEN-GENPUR-CERT-HYB"],
         "note": "Certified hybrids 95% general category. Hybrid maize chapter (pp.48-52) sets field pollen/off-type maxima and lab standards but no lot genetic-purity % — general XXIII is the candidate source (D-GSS013-01)."},
        {"crop": "cotton_conventional", "production_system": "conventional cotton varieties", "genetic_purity_record": GP["GEN-GENPUR-CERT-VAR"],
         "note": "Certified varieties 98% / Foundation 99%."},
        {"crop": "cotton_hybrid", "production_system": "hybrid cotton", "genetic_purity_record": GP["GEN-GENPUR-CERT-HYB-COTTON"],
         "note": "Hybrid-cotton category 90% — consistent with chapter V(a) grow-out minimum 90% for emasculation-produced Certified lots (GSS011-IN-CTHYB grow-out record). General XXV insect category and XXVII downgrade exclusion apply as marked per record."},
    ],
    "per_record_applies_to": {r["semantic_key"]: {"requirement_id": r["requirement_id"], "applies_to": r["applies_to_gss011_crops"], "note": r["applicability_note"]} for r in records},
}

appendix_disposition = {
    "schema": "gss-013/appendix-disposition/v1", "mission": "GSS-013", "status": "candidate",
    "appendices": [
        {"appendix": "I Labelling of breeder seed (p.565)", "disposition": "inventoried_not_extracted", "reason": "referenced by GEN-BREEDER-QUALITY; label format detail deferred"},
        {"appendix": "II Inter-cropping oilseeds/pulses (p.566)", "disposition": "inventoried_not_extracted", "reason": "outside GSS-011 crop scope"},
        {"appendix": "III ODV standards (pp.567-568)", "disposition": "inventoried_not_extracted", "reason": "variety-distinguishability detail; candidate future mission"},
        {"appendix": "IV ODV determination (pp.569-570)", "disposition": "inventoried_not_extracted", "reason": "as Appendix III"},
        {"appendix": "V Maximum lot size (pp.571-575)", "disposition": "extracted_scope_crops_only", "records": [GP["GEN-APPV-WHEAT"], GP["GEN-APPV-MAIZE"], GP["GEN-APPV-COTTON"]], "reason": "wheat/maize/cotton rows extracted; remaining crops inventoried in transcription"},
        {"appendix": "VI Construction of lot numbers (pp.576-578)", "disposition": "inventoried_not_extracted", "reason": "numbering procedure; referenced by GEN-LOT-NUMBER"},
        {"appendix": "VII Screen aperture sizes (pp.579-583)", "disposition": "extracted_via_GSS012_overlay", "reason": "2022 modified bottom screens overlaid in GSS-012 for wheat/maize (+inventoried others); 2013 lists in transcription"},
        {"appendix": "VIII Screen apertures certain varieties (p.584)", "disposition": "inventoried_not_extracted", "reason": "variety-specific screens; deferred"},
        {"appendix": "IX Grow-out test (pp.585-587)", "disposition": "sampling_extracted_procedure_inventoried", "records": [GP["GEN-APPX-GROWOUT-SAMPLE-BIGSEED"], GP["GEN-APPX-GROWOUT-SAMPLE-SMALLSEED"]], "reason": "sample-size groups for scope crops extracted; full procedure inventoried"},
        {"appendix": "X Certification tag specification (p.588)", "disposition": "inventoried_not_extracted", "reason": "tag layout detail; referenced by GEN-TAG-SPEC"},
        {"appendix": "XI Appellate Authority model (p.589)", "disposition": "inventoried_not_extracted", "reason": "referenced by GEN-REFUSAL"},
        {"appendix": "XII Extension of validity (pp.590-591)", "disposition": "modelled_in_GSS012", "reason": "base text summarised in GSS-012 overlay chain (2013 base + 2017 amendment + OMs to 2025); GEN-VALIDITY-* records here are the 2013 base version"},
        {"appendix": "XIII Central Seed Certification Board (p.592)", "disposition": "inventoried_not_extracted", "reason": "institutional composition"},
        {"appendix": "XIV Certification agencies list (pp.593-595)", "disposition": "inventoried_not_extracted", "reason": "dated agency directory (2013); freshness unverified"},
        {"appendix": "XV Label potato minituber (p.596)", "disposition": "inventoried_not_extracted", "reason": "tissue-culture label; outside GSS-011 crop scope"},
        {"appendix": "XVI Label tissue-culture propagule (p.597)", "disposition": "inventoried_not_extracted", "reason": "tissue-culture label; outside GSS-011 crop scope"},
    ],
}

discrepancies = [
    {"id": "D-GSS013-01", "title": "Genetic purity source for hybrid maize: General §XXIII Certified-hybrids 95% vs hybrid-maize chapter silence (no lot genetic-purity % in pp.48-52 tables)", "status": "open"},
    {"id": "D-GSS013-02", "title": "Appendix XII para 5 extension runs 6 months 'from expiry of previous validity or date of test, whichever is earlier' vs General §XXXI 'extended for six months' (anchor unstated there) — within-document anchor difference preserved", "status": "open"},
    {"id": "D-GSS013-03", "title": "§XVII lot-size 'tolerance limit of 5.0%' — direction/basis as printed is unspecified; represented conditional, not as +/- rule", "status": "open"},
    {"id": "D-GSS013-04", "title": "Inherited: 2017 Appendix-XII amendment locator/duration conflicts (see GSS-012 D-GSS012-04/09); GSS-013 validity records are the 2013 base version only", "status": "open_cross_ref"},
    {"id": "D-GSS013-05", "title": "Appendix V maxima in quintals vs §XVII maxima in kilograms: scope-crop values agree only under 1 quintal = 100 kg conversion, which the manual does not print", "status": "open"},
    {"id": "D-GSS013-06", "title": "Reader highlight on §XXIII in source PDF (India transcription note, p.19) — printed table values are unambiguous; marking intent unknown", "status": "open_minor"},
    {"id": "D-GSS013-07", "title": "§XXIII printed row numbering jumps (i)(ii)(iii)(vi) in transcription — 'Hybrid castor 85%' labelled (vi); preserved as printed, possible manual numbering error", "status": "open_minor"},
]

OUT.joinpath("evidence").mkdir(parents=True, exist_ok=True)
(OUT / "evidence/GENERAL-STANDARDS-CANONICAL.json").write_text(json.dumps(doc, indent=2) + "\n")
(OUT / "evidence/APPLICABILITY-TO-CROPS.json").write_text(json.dumps(applicability, indent=2) + "\n")
(OUT / "evidence/APPENDIX-DISPOSITION.json").write_text(json.dumps(appendix_disposition, indent=2) + "\n")
(OUT / "evidence/DISCREPANCY-REGISTER.json").write_text(json.dumps(
    {"schema": "gss-013/discrepancy-register/v1", "mission": "GSS-013", "status": "candidate; all preserved open", "discrepancies": discrepancies}, indent=2) + "\n")
print(f"records={len(records)} numeric={doc['counts']['numeric']} by_phase={doc['counts']['by_phase']}")
