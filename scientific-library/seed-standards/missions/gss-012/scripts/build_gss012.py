#!/usr/bin/env python3
"""GSS-012 builder: India regulatory-currentness overlay over GSS-011.

Encodes the operative contents of 8 retrieved amendment instruments
(HSSCA-hosted Government of India Seed Division OMs/amendment letter,
2016-2025), read as scanned PDFs 14 Dec 2026. Source PDFs are NOT committed:
only URLs + SHA-256 + independent summaries. Regenerates:
  evidence/INSTRUMENT-REGISTRY.json
  evidence/AMENDMENT-OVERLAY.json
  evidence/APPLICABILITY-TO-GSS011.json
Run from repo root:
  python3 scientific-library/seed-standards/missions/gss-012/scripts/build_gss012.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
OUT = ROOT / "scientific-library/seed-standards/missions/gss-012"
CDN = "https://cdnbbsr.s3waas.gov.in/s3cd0cbcc668fe4bc58e0af3cc7e0a653d/uploads"

instruments = [
    {
        "instrument_id": "IND-OM-2022-SCREEN-APPVII",
        "kind": "office_memorandum",
        "file_number_as_printed": "F.No. 2-27/2019-SD.IV (E-73240)",
        "issuer": "Government of India, Ministry of Agriculture & Farmers Welfare (Department of Agriculture & Farmers Welfare)",
        "date_as_printed": "2022-05-11",
        "signatory": "Dr Dilip Kumar Srivastava, Deputy Commissioner (QC)",
        "subject": "Modifications in Bottom/Grading Screen in Appendix VII of Indian Minimum Seed Certification Standards, 2013",
        "listing": {"agency": "Haryana State Seed Certification Agency", "category_url": "https://hssca.org.in/document-category/circulars-notifications/", "listed_date": "11/05/2022"},
        "source_url": f"{CDN}/2022/09/2022093085.pdf",
        "sha256": "ebfb7328f49f0901e3ca80e96611c86d5de6e97f56c2068eddc0bb1022e9594f",
        "pages": 2,
        "access_status": "retrieved; scanned PDF, read as page images 2026-12-14; no text layer",
        "operative_summary": "CSCB 21st meeting 13.04.2022 (chair: Secretary, DA&FW) reviewed Appendix VII bottom/grading screens; CSCB approved modifications for paddy, wheat, maize, chickpea, soybean, pigeon pea and finger millet (Annexure enclosed). Modified screens effective from date of issuance of the OM. Annexure markers: * addition proposed under Appendix VII, ** deletion proposed; r = round perforations, s = slotted (oblong) perforations.",
        "annexure_rows": [
            {"crop_category": "Paddy: Coarse grain/Bold type", "imscs_recommended_mm": "1.85s", "modified_mm": "1.85s, 2.00s*"},
            {"crop_category": "Paddy: Medium Slender", "imscs_recommended_mm": "1.80s", "modified_mm": "1.80s, 1.90s*"},
            {"crop_category": "Paddy: Fine/Super fine", "imscs_recommended_mm": "1.70s", "modified_mm": "1.60s*, 1.70s"},
            {"crop_category": "Wheat: T. aestivum", "imscs_recommended_mm": "1.8s**, 2.1s, 2.3s", "modified_mm": "2.1s, 2.2s*, 2.3s, 2.4s*"},
            {"crop_category": "Maize: Except Popcorn", "imscs_recommended_mm": "6.4r, 7.0r", "modified_mm": "6.4r, 7.0r, 8.0r*"},
            {"crop_category": "Chickpea: Bengal Gram/Kabuli/Very bold", "imscs_recommended_mm": "5.0r, 5.5r, 6.0r", "modified_mm": "5.0r, 5.5r, 6.0r, 6.5r*"},
            {"crop_category": "Soybean", "imscs_recommended_mm": "4.00s", "modified_mm": "4.00s, 3.75s*"},
            {"crop_category": "Pigeonpea", "imscs_recommended_mm": "3.20s, 4.00r, 4.75r", "modified_mm": "3.20s, 3.75r*, 4.00r, 4.75r, 5.00r*"},
            {"crop_category": "Finger millet", "imscs_recommended_mm": "1.4s", "modified_mm": "1.2r*, 1.4r*"},
        ],
    },
    {
        "instrument_id": "IND-AMD-2017-APPXII",
        "kind": "amendment_letter",
        "file_number_as_printed": "File No. 15-114/2014-SD-IV",
        "issuer": "Government of India, Ministry of Agriculture & Farmers Welfare, Dept. of Agriculture, Cooperation & Farmers Welfare (Seed Division)",
        "date_as_printed": "2017-01-12",
        "signatory": "D.S. Mishra, Dy. Commissioner (QC)",
        "subject": "Amendment in the Indian Minimum Seed Certification Standards-2013 (Appendix-XII)",
        "listing": {"agency": "Haryana State Seed Certification Agency", "listed_date": "12/01/2017"},
        "source_url": f"{CDN}/2022/09/2022092987.pdf",
        "sha256": "ee73c43c55a10cbe92d41ddf1d9f519ce873b125a5147f8811ce246e01dd47fd",
        "pages": 1,
        "access_status": "retrieved; scanned PDF, read as page image 2026-12-14",
        "operative_summary": "Competent Authority approved amendment in Appendix-XII: after para (e), three paras (f), (g), (h) added. (f) If revalidation requested after expiry of previous validity period, extension valid only 3 months from date of test. (g) After expiry, holder must withdraw left-over certified seed from sale and keep in safe custody/ambient (proper required) conditions till offered for revalidation; must not sell/keep for sale/offer/barter/otherwise supply unless validated by a Certification Agency. (h) Certification Agency shall maintain complete record of each lot offered for extension. Other Annexure-XII conditions unchanged.",
        "locator_note": "Letter text references 'Appendix-XII at para (f) 554'; printed Appendix XII in the 2013 transcription has 6 paras and para 6 already imposes the record duty (see D-GSS012-09).",
    },
    {
        "instrument_id": "IND-OM-2016-REVAL",
        "kind": "office_memorandum",
        "file_number_as_printed": "No.15-11/2014-SD.IV (Pt.)",
        "issuer": "Government of India, Ministry of Agriculture & Farmers Welfare (Department of Agriculture & Farmers Welfare)",
        "date_as_printed": "2016-02-19",
        "signatory": "(R.K. Trivedi), Dy. Comm. (QC)",
        "subject": "Relaxation for revalidation of seeds after expiry period",
        "listing": {"agency": "Haryana State Seed Certification Agency", "listed_date": "19/02/2016"},
        "source_url": f"{CDN}/2022/09/2022093043.pdf",
        "sha256": "1122c52238c7b68ad73bfad50154123d67c5a45f971c30f33ad542810e54df6f",
        "pages": 1,
        "access_status": "retrieved; scanned PDF, read as page image 2026-12-14",
        "operative_summary": "In continuation of OM of even number dated 26 Feb 2015: period to apply for revalidation of seed lots after expiry extended up to 31 Dec 2016. Agencies should consider applications up to 31.12.2016. Other Appendix-XII conditions unchanged incl. re-testing during revalidation must conform to prescribed standards.",
        "references": ["IND-OM-2015-02-26 (referenced, not retrieved)"],
    },
    {
        "instrument_id": "IND-OM-2018-REVAL",
        "kind": "office_memorandum",
        "file_number_as_printed": "No13-140/2014-SD.IV",
        "issuer": "Government of India, Ministry of Agriculture and Farmers Welfare (Department of Agriculture, Cooperation & Farmers Welfare)",
        "date_as_printed": "9th April 2018 (printed); handwritten 18-04-2018; HSSCA listing 18/04/2018; cited as 18.04.2018 in 2019 OM",
        "signatory": "Dr Dilip Kr. Srivastava, Asstt. Comm. (QC)",
        "subject": "Relaxation of revalidation of seed after expiry period",
        "listing": {"agency": "Haryana State Seed Certification Agency", "listed_date": "18/04/2018", "duplicate_listings": ["2022092978.pdf", "2022093093.pdf — identical SHA-256, same instrument listed twice"]},
        "source_url": f"{CDN}/2022/09/2022092978.pdf",
        "sha256": "bc564a96090894550d00c33a5f103c19528b1ff97db691c331c58982a3b7e0fb",
        "pages": 1,
        "access_status": "retrieved; scanned PDF, read as page image 2026-12-14",
        "operative_summary": "In continuation of OM of even no. dated 17 May 2017: period to apply for revalidation after expiry further extended up to 31 Dec 2018. Other Annexure-XII terms unchanged incl. re-testing must conform to minimum prescribed standards.",
        "references": ["IND-OM-2017-05-17 (referenced, not retrieved)"],
    },
    {
        "instrument_id": "IND-OM-2019-REVAL",
        "kind": "office_memorandum",
        "file_number_as_printed": "F. No. 15-11/2019-SD.IV (Pt. II)",
        "issuer": "Government of India, Ministry of Agriculture and Farmers Welfare (Department of Agriculture, Cooperation & Farmers Welfare)",
        "date_as_printed": "2019-08-27",
        "signatory": "Dr Dilip Kr. Srivastava, Asstt. Comm. (QC)",
        "subject": "Relaxation in revalidation of certified seed after expiry of validity period",
        "listing": {"agency": "Haryana State Seed Certification Agency", "listed_date": "27/08/2019"},
        "source_url": f"{CDN}/2022/09/2022093084.pdf",
        "sha256": "11b0e16d1301c0fe352b77184a988af06a4f1951d30338aff3488ece2a76a9dd",
        "pages": 1,
        "access_status": "retrieved; scanned PDF, read as page image 2026-12-14",
        "operative_summary": "In continuation of OM dated 18.04.2018: period to apply for revalidation after expiry extended up to 31 Dec 2020; agencies consider requests up to 31 Dec 2020 for first and second revalidation only; extension of validity valid for six months only as per IMSCS 2013; refrain from revalidating beyond 2nd revalidation. Other Annexure-XII terms unchanged incl. re-testing conforming to minimum prescribed standards.",
    },
    {
        "instrument_id": "IND-OM-2021-REVAL",
        "kind": "office_memorandum",
        "file_number_as_printed": "File No. 15-11/2020-SD.IV (Pt-II)",
        "issuer": "Government of India, Ministry of Agriculture & Farmers Welfare, Department of Agriculture, Cooperation & Farmers Welfare",
        "date_as_printed": "2021-04-09",
        "signatory": "Dr Dilip Kr. Srivastava, Deputy Comm. (QC)",
        "subject": "Relaxation for revalidation of certified seed after expiry of validity period",
        "listing": {"agency": "Haryana State Seed Certification Agency", "listed_date": "09/04/2021"},
        "source_url": f"{CDN}/2022/09/2022093082.pdf",
        "sha256": "21e8b54148ade25dec8401a09988851527fb67a676e73a53f9849002fadd04b6",
        "pages": 1,
        "access_status": "retrieved; scanned PDF, read as page image 2026-12-14",
        "operative_summary": "In continuation of OM dated 27.08.2019: period to apply for revalidation after expiry extended up to 31 Dec 2021 for first and second revalidation only; next revalidation will be for six months only from date of testing; refrain beyond 2nd revalidation. Other Annexure-XII terms unchanged incl. re-testing conforming to minimum prescribed standards.",
    },
    {
        "instrument_id": "IND-OM-2022-REVAL",
        "kind": "office_memorandum",
        "file_number_as_printed": "F. No. 15-11/2029-SD.IV (Pt-II) (E-82940) [as printed]",
        "issuer": "Government of India, Ministry of Agriculture & Farmers Welfare, Department of Agriculture & Farmers Welfare",
        "date_as_printed": "2022-05-04",
        "signatory": "Dr Dilip Kr. Srivastava, Deputy Commissioner (QC)",
        "subject": "Relaxation for revalidation of certified seed after expiry of validity period",
        "listing": {"agency": "Haryana State Seed Certification Agency", "listed_date": "04/05/2022"},
        "source_url": f"{CDN}/2022/09/2022093083.pdf",
        "sha256": "577caadf1209c25811e149d5ffb055005b12ff2f52b55edd94bbf6bc35bb0744",
        "pages": 1,
        "access_status": "retrieved; scanned PDF, read as page image 2026-12-14",
        "operative_summary": "In continuation of OM dated 09.04.2021: period to apply for revalidation (first revalidation) after expiry further extended till final recommendation of ICAR (no end date stated); first revalidation will be for six months only from date of testing; agencies may consider requests for first revalidation only and refrain from revalidation beyond 1st revalidation. Other Annexure-XII terms unchanged incl. re-testing conforming to minimum prescribed standards.",
        "references": ["ICAR-FINAL-RECOMMENDATION-REVAL (final recommendation of ICAR; status not retrieved)"],
    },
    {
        "instrument_id": "IND-OM-2025-REVAL",
        "kind": "office_memorandum",
        "file_number_as_printed": "F. No. 15-11/2029-SD.IV (Pt-II) (E-82940) [as printed]",
        "issuer": "Government of India, Ministry of Agriculture & Farmers Welfare, Department of Agriculture & Farmers Welfare",
        "date_as_printed": "2025-04-07",
        "signatory": "Dr Dilip Kr. Srivastava, Deputy Comm. (QC)",
        "subject": "Revalidation of certified seeds",
        "listing": {"agency": "Haryana State Seed Certification Agency", "listed_date": "undated on listing page 2; PDF path 2026/06 (posted June 2026)"},
        "source_url": f"{CDN}/2026/06/202606051918697558.pdf",
        "sha256": "c12b56f69983f467fa2cf3d3a0d0f763de2eeb771a0b6ed8c16fa8a4014daf6b",
        "pages": 2,
        "access_status": "retrieved; scanned PDF, read as page images 2026-12-14",
        "operative_summary": "In continuation of OM dated 19.12.2024: revalidation of seed lots shall be done after expiry but only one time, for six months from date of testing, subject to strict adherence to seed standards. Conditions: (1) testing in NABL-accredited seed testing lab under control of seed producing agency [wording as printed]; (2) lot must pass independent quality testing for germination, vigour, moisture content and purity at an accredited laboratory before revalidation approval; (3) storage conditions comply with prescribed standards incl. controlled humidity/temperature with periodic inspections to ensure viability; (4) granted only once per seed lot; (5) traceability system for revalidated seeds (certification, testing, storage records); (6) revalidated seeds marked distinctly, labels include test results and expiry details; (7) strict penalties for violations incl. falsification of test results / sale of substandard seeds. Other Annexure-XII terms unchanged incl. re-testing conforming to minimum prescribed standards.",
        "references": ["IND-OM-2024-12-19 (referenced, not retrieved)"],
    },
]

referenced_not_retrieved = [
    {"instrument_id": "IND-OM-2015-02-26", "status": "referenced_not_retrieved", "known_from": "IND-OM-2016-REVAL ('OM of even number dated 26th February 2015')", "content": "unknown"},
    {"instrument_id": "IND-OM-2017-05-17", "status": "referenced_not_retrieved", "known_from": "IND-OM-2018-REVAL ('O.M. of even no. dated 17th May, 2017')", "content": "unknown"},
    {"instrument_id": "IND-OM-2024-12-19", "status": "referenced_not_retrieved", "known_from": "IND-OM-2025-REVAL ('O.M. of even no. dated 19.12.2024')", "content": "unknown; intervening 2022-2025 position cannot be fully reconstructed"},
    {"instrument_id": "ICAR-FINAL-RECOMMENDATION-REVAL", "status": "referenced_not_retrieved", "known_from": "IND-OM-2022-REVAL (application period extended 'till final recommendation of ICAR')", "content": "unknown whether issued; 2025 OM does not state that it was"},
]

registry = {
    "schema": "gss-012/instrument-registry/v1",
    "mission": "GSS-012",
    "status": "candidate",
    "retrieved_on": "2026-12-14",
    "retrieval_method": "HSSCA circulars listing (pages 1-2) -> direct CDN PDFs -> rendered to images -> read. Source PDFs not committed; SHA-256 + URL retained for re-verification.",
    "completeness_note": "HSSCA is a state agency republishing central Seed Division instruments; completeness against a central gazette/OM master list is NOT established (D-GSS012-08).",
    "instruments": instruments,
    "referenced_not_retrieved": referenced_not_retrieved,
}

# ---------------- Overlay ----------------
def screen(oid, instrument, category, scope, old, modified, additions, deletions, india_row=None):
    return {
        "overlay_id": oid, "type": "appendix_vii_bottom_screen_modification",
        "instrument_id": instrument, "effective_from": "2022-05-11",
        "effective_basis": "OM: modified screens come into effect from date of issuance",
        "crop_category": category, "scope_vs_gss011": scope,
        "supersedes": "IMSCS 2013 Appendix VII bottom/grading screen list for this category",
        "old_bottom_screens_mm": old, "modified_bottom_screens_mm": modified,
        "additions": additions, "deletions": deletions,
        "india_2013_traceability": india_row or "scientific-library/seed-standards-India/appendices/appendix-07-screen-aperture-sizes.md (printed pp.579-583)",
        "status": "candidate",
    }

overlay = [
    screen("OVL-SCREEN-2022-WHEAT", "IND-OM-2022-SCREEN-APPVII", "Wheat: T. aestivum",
           "in_gss011_crop_scope", ["1.8s", "2.1s", "2.3s"], ["2.1s", "2.2s", "2.3s", "2.4s"],
           ["2.2s", "2.4s"], ["1.8s"],
           "Appendix VII cereals row 3 'Wheat: T. aestivum' bottom = 1.80s, 2.10s, 2.30s (matches OM recommended column)"),
    screen("OVL-SCREEN-2022-MAIZE", "IND-OM-2022-SCREEN-APPVII", "Maize: Except Popcorn",
           "in_gss011_crop_scope", ["6.4r", "7.0r"], ["6.4r", "7.0r", "8.0r"],
           ["8.0r"], [],
           "Appendix VII millets row 1 'Maize except popcorn' bottom = 6.40r, 7.00r (matches OM)"),
    screen("OVL-SCREEN-2022-PADDY-COARSE", "IND-OM-2022-SCREEN-APPVII", "Paddy: Coarse grain/Bold type",
           "inventoried_other_crop", ["1.85s"], ["1.85s", "2.00s"], ["2.00s"], []),
    screen("OVL-SCREEN-2022-PADDY-MEDIUM", "IND-OM-2022-SCREEN-APPVII", "Paddy: Medium Slender",
           "inventoried_other_crop", ["1.80s"], ["1.80s", "1.90s"], ["1.90s"], []),
    screen("OVL-SCREEN-2022-PADDY-FINE", "IND-OM-2022-SCREEN-APPVII", "Paddy: Fine/Super fine",
           "inventoried_other_crop", ["1.70s"], ["1.60s", "1.70s"], ["1.60s"], []),
    screen("OVL-SCREEN-2022-CHICKPEA", "IND-OM-2022-SCREEN-APPVII", "Chickpea: Bengal Gram/Kabuli/Very bold",
           "inventoried_other_crop", ["5.0r", "5.5r", "6.0r"], ["5.0r", "5.5r", "6.0r", "6.5r"], ["6.5r"], []),
    screen("OVL-SCREEN-2022-SOYBEAN", "IND-OM-2022-SCREEN-APPVII", "Soybean",
           "inventoried_other_crop", ["4.00s"], ["4.00s", "3.75s"], ["3.75s"], []),
    screen("OVL-SCREEN-2022-PIGEONPEA", "IND-OM-2022-SCREEN-APPVII", "Pigeonpea",
           "inventoried_other_crop", ["3.20s", "4.00r", "4.75r"], ["3.20s", "3.75r", "4.00r", "4.75r", "5.00r"], ["3.75r", "5.00r"], []),
    screen("OVL-SCREEN-2022-FINGERMILLET", "IND-OM-2022-SCREEN-APPVII", "Finger millet",
           "inventoried_other_crop", ["1.4s"], ["1.2r", "1.4r"], ["1.2r", "1.4r (perforation type also changes s->r as printed)"], ["1.4s"]),
    {
        "overlay_id": "OVL-SCREEN-2022-COTTON-CHECK",
        "type": "negative_check",
        "instrument_id": "IND-OM-2022-SCREEN-APPVII",
        "effective_from": None,
        "crop_category": "Cotton (Gossypium spp.)",
        "scope_vs_gss011": "in_gss011_crop_scope",
        "result": "no_cotton_row_in_annexure",
        "basis": "Annexure crops list is exhaustive in OM body: paddy, wheat, maize, chickpea, soybean, pigeon pea, finger millet. Cotton Appendix VII bottom screens (2013) therefore unchanged by this instrument.",
        "status": "candidate",
    },
]

def reval(oid, instrument, date, applies, validity, conditions, note):
    return {"overlay_id": oid, "type": "revalidation_provision_version",
            "instrument_id": instrument, "instrument_date": date,
            "applies_to": applies, "extension_validity": validity,
            "conditions": conditions, "note": note, "status": "candidate"}

overlay += [
    reval("OVL-REVAL-BASE-2013", "IMSCS-2013-General-XXXI+Appendix-XII", "2013",
          "certified seed lots (all crops); request may be made before expiry",
          "extension 6 months at each subsequent validation while seed conforms (Appendix XII para 1); General XXXI: 9-month validity, extendable 6 months on retest (physical purity, germination, insect damage; vegetative material re-examined per crop standards); extension period runs 6 months from expiry of previous validity or date of test, whichever earlier (Appendix XII para 5)",
          ["Sample tested for physical purity, germination, insect damage in notified seed laboratory (App XII para 3)",
           "Tags/labels/seals verified; date of test, validity period and extending agency rubber-stamped on tags (para 5)",
           "Complete record per lot offered for extension maintained by agency (para 6)"],
          "Base provision version. India transcription: 00-general-standards.md §XXXI (p.21) and appendices/appendix-12-validity-extension.md (pp.590-591)."),
    reval("OVL-REVAL-2016-WINDOW", "IND-OM-2016-REVAL", "2016-02-19",
          "applications to revalidate after expiry, up to 2016-12-31",
          "per Appendix-XII (unchanged)",
          ["Other Appendix-XII conditions unchanged incl. re-testing conformance"],
          "Relaxation window instrument; window now closed."),
    reval("OVL-REVAL-2017-AMENDMENT", "IND-AMD-2017-APPXII", "2017-01-12",
          "Appendix-XII paras (f)(g)(h) added after para (e); applies when revalidation requested after expiry of previous validity",
          "para (f): extension valid only for 3 months from date of test",
          ["(g) post-expiry stock withdrawn from sale, safe custody in ambient/proper required conditions until offered for revalidation; no selling/keeping for sale/offering/bartering/supplying unless validated by Certification Agency",
           "(h) agency maintains complete record of each lot offered for extension",
           "Other Annexure-XII conditions unchanged"],
          "Only retrieved instrument that amends the Appendix text itself (vs time-window relaxations). Relation to later 6-month statements unresolved (D-GSS012-04)."),
    reval("OVL-REVAL-2018-WINDOW", "IND-OM-2018-REVAL", "2018-04-09/18",
          "applications after expiry, up to 2018-12-31",
          "per Appendix-XII (unchanged)",
          ["Other terms unchanged incl. re-testing conformance"],
          "Window now closed. Date as printed 9 Apr, listing/citations 18 Apr (D-GSS012-01)."),
    reval("OVL-REVAL-2019-WINDOW", "IND-OM-2019-REVAL", "2019-08-27",
          "applications after expiry up to 2020-12-31, first and second revalidation only",
          "extension of validity valid for six months only as per IMSCS 2013",
          ["Refrain from revalidating beyond 2nd revalidation",
           "Other Annexure-XII terms unchanged incl. re-testing conformance"],
          "Window now closed."),
    reval("OVL-REVAL-2021-WINDOW", "IND-OM-2021-REVAL", "2021-04-09",
          "applications after expiry up to 2021-12-31, first and second revalidation only",
          "next revalidation six months only from date of testing",
          ["Refrain beyond 2nd revalidation",
           "Other Annexure-XII terms unchanged incl. re-testing conformance"],
          "Window now closed."),
    reval("OVL-REVAL-2022-FIRST", "IND-OM-2022-REVAL", "2022-05-04",
          "first revalidation applications after expiry, period extended till final ICAR recommendation (no end date stated)",
          "first revalidation six months only from date of testing",
          ["Agencies to consider first-revalidation requests only; refrain beyond 1st revalidation (tightens 2019/2021 2nd-revalidation allowance; transition unstated — D-GSS012-05)",
           "Other Annexure-XII terms unchanged incl. re-testing conformance"],
          "Open-ended window; supersession by 2024/2025 instruments unresolved (D-GSS012-06)."),
    reval("OVL-REVAL-2025-ONETIME", "IND-OM-2025-REVAL", "2025-04-07",
          "seed lots after expiry of validity period; one-time revalidation only",
          "six months from date of testing of seed lots",
          ["Testing in NABL-accredited seed testing lab under control of seed producing agency [wording as printed — D-GSS012-10]",
           "Independent quality testing (germination, vigour, moisture, purity) at accredited laboratory passed before approval",
           "Storage conditions per prescribed standards incl. controlled humidity/temperature, periodic inspections to ensure viability",
           "Granted only once per seed lot",
           "Traceability system implemented for revalidated seeds (certification, testing, storage records)",
           "Distinct marking; labels include test results and expiry details",
           "Strict penalties for violations incl. falsification of test results / sale of substandard seeds",
           "Other Annexure-XII terms unchanged incl. re-testing conformance to minimum prescribed standards"],
          "Latest retrieved instrument in chain. Candidate current position for developer modelling; legal confirmation outstanding."),
]

overlay_doc = {
    "schema": "gss-012/amendment-overlay/v1",
    "mission": "GSS-012",
    "status": "candidate",
    "base": "IMSCS 2013 (immutable) + GSS-011 canonical records (104); overlay records supersede only the provisions they name, from their effective dates",
    "overlays": overlay,
}

# resolve GSS-011 germination IDs by semantic key
canon = json.loads((ROOT / "scientific-library/seed-standards/missions/gss-011/evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json").read_text())
by_sem = {r["semantic_key"]: r["requirement_id"] for r in canon["requirements"]}
germ_linked = [by_sem[k] for k in ["WH-GERM-F", "WH-GERM-C", "MZ-GERM", "CT-GERM-F", "CT-GERM-C", "HY-GERM-F", "HY-GERM-C"]]

applicability = {
    "schema": "gss-012/applicability-to-gss011/v1",
    "mission": "GSS-012",
    "status": "candidate",
    "checked_against": "all 104 GSS-011 canonical requirement IDs",
    "findings": [
        {"overlay_id": "OVL-SCREEN-2022-WHEAT", "target_provision": "IMSCS Appendix VII bottom screens (wheat T. aestivum)",
         "gss011_canonical_superseded": [], "gss011_canonical_affected": [],
         "note": "Appendix VII processing screens were not extracted into the 104 canonical records; no canonical value changes. Developer must use modified bottom-screen list for wheat processing specs from 2022-05-11."},
        {"overlay_id": "OVL-SCREEN-2022-MAIZE", "target_provision": "IMSCS Appendix VII bottom screens (maize except popcorn)",
         "gss011_canonical_superseded": [], "gss011_canonical_affected": [],
         "note": "As wheat. Popcorn screens unchanged by this instrument (not in annexure)."},
        {"overlay_id": "OVL-SCREEN-2022-COTTON-CHECK", "target_provision": "IMSCS Appendix VII (cotton rows)",
         "gss011_canonical_superseded": [], "gss011_canonical_affected": [],
         "note": "Negative check: no cotton row in 2022 annexure; 2013 cotton screens stand per retrieved instruments."},
        {"overlay_id": "OVL-REVAL-* (chain 2013-2025)", "target_provision": "IMSCS General §XXXI + Appendix XII validity/revalidation lifecycle",
         "gss011_canonical_superseded": [], "gss011_canonical_affected": [],
         "note": "Validity lifecycle was not extracted per-crop in GSS-011 (gap D-GSS011-11). Overlay adds the lifecycle layer; crop standards themselves unchanged. On revalidation, re-testing must conform to minimum prescribed standards — developer linkage to germination records: " + ", ".join(germ_linked) + " (and corresponding purity/moisture records by crop/seed_class in GSS-011)."},
    ],
    "summary": "0 of 104 GSS-011 canonical records superseded by retrieved amendment instruments. 2 provision areas outside the 104 (Appendix VII screens, Appendix XII validity) now have versioned overlays. 'Unaffected' means unaffected by the retrieved instruments only — completeness caveat D-GSS012-08.",
    "developer_current_position_candidate": "For app modelling (candidate, pending reviewer confirmation): use modified Appendix VII bottom screens from 2022-05-11; model validity as 9-month initial validity -> 6-month extension on conforming retest (2013 base) -> post-expiry revalidation per latest retrieved regime (2025 OM: one-time only, 6 months from testing, 7 conditions). Preserve earlier provision versions for historical lots (lot date-of-test determines which version applies).",
}

discrepancies = [
    {"id": "D-GSS012-01", "title": "2018 OM date: printed 9 April 2018 vs handwritten 18-04-2018, HSSCA listing 18/04/2018, and 2019 OM citation '18.04.2018'", "status": "open"},
    {"id": "D-GSS012-02", "title": "2018 revalidation OM listed twice on HSSCA (2022092978.pdf and 2022093093.pdf) with identical SHA-256 — duplicate listing of one instrument, not two amendments", "status": "open"},
    {"id": "D-GSS012-03", "title": "2022 and 2025 revalidation OMs both bear file number '15-11/2029-SD.IV (Pt-II) (E-82940)' as printed — series-year anomaly preserved verbatim", "status": "open"},
    {"id": "D-GSS012-04", "title": "Post-expiry extension duration: 2017 amendment para (f) = 3 months from date of test, vs 2019/2021/2022/2025 instruments stating 6-month revalidation validity. Harmonisation (relaxation vs amendment) not stated in instruments", "status": "open"},
    {"id": "D-GSS012-05", "title": "2019/2021 allow first+second revalidation (refrain beyond 2nd); 2022 restricts to first only (refrain beyond 1st) without transition rule for lots already twice revalidated", "status": "open"},
    {"id": "D-GSS012-06", "title": "2022 open-ended window ('till final recommendation of ICAR') vs 2025 one-time regime issued in continuation of unretrieved 19.12.2024 OM — supersession/overlap unresolved", "status": "open"},
    {"id": "D-GSS012-07", "title": "Referenced instruments not retrieved: OMs 26.02.2015, 17.05.2017, 19.12.2024; ICAR final recommendation status unknown", "status": "open"},
    {"id": "D-GSS012-08", "title": "Completeness: HSSCA state-agency listing is the retrieval funnel, not a proven-complete central OM/gazette chain. Other CSCB/Seed Division instruments (other appendices, state variations, draft Seeds Bill 2025 noted in India stubs) not assessed", "status": "open"},
    {"id": "D-GSS012-09", "title": "2017 amendment locator 'Appendix-XII at para (f) 554' does not map cleanly to printed Appendix XII (6 paras); new para (h) duplicates printed para 6 record duty", "status": "open"},
    {"id": "D-GSS012-10", "title": "2025 OM condition 1 wording 'NABL accredited Seed testing lab that is on under control of the seed producing agency' as printed — tension with condition 2 independent accredited testing; interpretation needs reviewer", "status": "open"},
]

(OUT / "evidence").mkdir(parents=True, exist_ok=True)
(OUT / "evidence/INSTRUMENT-REGISTRY.json").write_text(json.dumps(registry, indent=2) + "\n")
(OUT / "evidence/AMENDMENT-OVERLAY.json").write_text(json.dumps(overlay_doc, indent=2) + "\n")
(OUT / "evidence/APPLICABILITY-TO-GSS011.json").write_text(json.dumps(applicability, indent=2) + "\n")
(OUT / "evidence/DISCREPANCY-REGISTER.json").write_text(json.dumps(
    {"schema": "gss-012/discrepancy-register/v1", "mission": "GSS-012", "status": "candidate; all preserved open", "discrepancies": discrepancies}, indent=2) + "\n")
print(f"instruments={len(instruments)} referenced={len(referenced_not_retrieved)} overlays={len(overlay)} discrepancies={len(discrepancies)}")
print("germ_linked=", germ_linked)
