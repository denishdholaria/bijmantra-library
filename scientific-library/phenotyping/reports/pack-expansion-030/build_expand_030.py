#!/usr/bin/env python3
"""PACK-EXPAND-030: grape evaluation and rootstock descriptors.

Adds eight unused evaluation descriptors from the IPGRI 1997 Descriptors for
Grapevine manual already carried as grape source 01:

  7.1.2   Time of bud burst [U-2] (non-fruit varieties only, BBCH 5-9)
  7.1.3   Inflorescence: number of inflorescences per shoot [O-153] (61-68)
  7.1.16  Bunch weight [kg/ha] [O-504] (stage 89)
  7.1.17  Sugar content of must [%] [O-505] (stage 89)
  7.1.18  Total acid content of must [O-506] (stage 89)
  7.1.19  Rootstock: yield of canes/ha [O-551] (stage 00)
  7.1.20  Rootstock: formation of callus (upper end) [O-552] (no stage bracket)
  7.1.21  Rootstock: adventitious root formation [O-553] (no stage bracket)

Pre-existing 104 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 105-136, 32 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "grape" / "0.1.0"
RUN = "PACK-EXPAND-030 grape evaluation and rootstock descriptors (agent)"
DATE = "2026-12-23"
START_COMMIT = "b209a03acfde362e9fe58e5d939562fcaeda6c29"
MARKER = "PACK-EXPAND-030"
NAMESPACE = "bm-grape-wave3"
ID_PREFIX = "c3560001-0000-4000-8000-"
SOURCE_ID = "c3560000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/01-source.json"
SHA = "9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a"
RELEASE = "1997"
TAXON = "Vitis spp."
CITATION = "IPGRI Descriptors for Grapevine (1997)"
GENERAL_RULE = (
    "The manual's general rule requires observations on 10 plants or parts "
    "of plants; declare the actual sample."
)

TRAITS = [
    dict(
        code="time-of-bud-burst-non-fruit-1997",
        label=(
            "Time of bud burst, non-fruit varieties (grapevine, IPGRI "
            "descriptors)"
        ),
        descriptor="7.1.2",
        name="Time of bud burst",
        locator_detail=(
            "[U-2] [5-9] (only varieties not for fruit production; starred "
            "minimum/highly discriminating descriptor)"
        ),
        page="39",
        stage="BBCH 5-9 (bud burst)",
        anatomy="whole vine (buds)",
        domains=["phenology"],
        trait_definition=(
            "Time of bud burst at BBCH 5-9 for varieties not used for fruit "
            "production, grouped from very early (1) to very late (9) "
            "(evaluation descriptor 7.1.2)."
        ),
        method_definition=(
            "At BBCH 5-9, score the time of bud burst for varieties not used "
            "for fruit production using source states 1 very early, 3 early, "
            "5 medium, 7 late and 9 very late, and declare variety-use scope "
            "(evaluation descriptor 7.1.2)."
        ),
        procedure=(
            "At BBCH 5-9, on varieties not used for fruit production, record "
            "bud burst timing as 1 very early, 3 early, 5 medium, 7 late or 9 "
            "very late; declare the scoring date basis and any forcing or "
            "field conditions alongside."
        ),
        sampling_unit=(
            "whole vines at BBCH 5-9 (manual general rule: 10 plants or parts "
            "of plants)"
        ),
        assumptions=[
            "Parallel descriptor to 7.1.1 (fruit-production varieties), but source 7.1.2 is restricted to varieties not for fruit production; record variety use/scope and do not pool 7.1.1 and 7.1.2 observations without explicit labelling.",
            "Grouped ordinal timing classes use printed values 1, 3, 5, 7, 9; no day thresholds, calendar anchor, forcing conditions or scoring interval are printed. Declare these and record actual dates alongside classes where taken.",
            "Descriptor is starred (★) in the source as a minimum/highly discriminating descriptor; the star is a curation priority, not an extra state. Source prints UPOV code [U-2] with no OIV code and BBCH stage bracket [5-9].",
            GENERAL_RULE,
        ],
        values=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states (only varieties not for fruit production): 1 very "
            "early; 3 early; 5 medium; 7 late; 9 very late."
        ),
    ),
    dict(
        code="inflorescences-per-shoot-1997",
        label=(
            "Inflorescence: number of inflorescences per shoot (grapevine, "
            "IPGRI descriptors)"
        ),
        descriptor="7.1.3",
        name="Inflorescence: number of inflorescences per shoot",
        locator_detail="[O-153] [61-68] (printed reference 6.2.2)",
        page="39",
        stage="61-68",
        anatomy="inflorescences per shoot",
        domains=["yield-components"],
        trait_definition=(
            "Number of inflorescences per shoot at stage 61-68, grouped as "
            "ordered classes 1 up to 1, 2 from 1.1 to 2, 3 from 2.1 to 3 and "
            "4 more than 3 (evaluation descriptor 7.1.3)."
        ),
        method_definition=(
            "At stages 61-68, count inflorescences per shoot and assign source "
            "class 1 up to 1, 2 1.1 to 2, 3 2.1 to 3 or 4 more than 3; "
            "declare shoot sampling and counting rule (evaluation descriptor "
            "7.1.3)."
        ),
        procedure=(
            "At stages 61-68, count inflorescences per shoot, declare the "
            "shoots sampled and whether counts are averaged, and record 1 up "
            "to 1, 2 1.1 to 2, 3 2.1 to 3 or 4 more than 3."
        ),
        sampling_unit=(
            "shoots at stages 61-68 (manual general rule: 10 plants or parts "
            "of plants)"
        ),
        assumptions=[
            "Ordered grouped count classes use printed codes 1-4 with fractional class boundaries; do not convert codes to raw counts or interpolate counts within or between classes. Source prints no counting-window or averaging rule beyond the general 10-plant sample and shoot-middle-third guidance; declare them.",
            "Source prints reference `(6.2.2)` beside 7.1.3; this evaluation record uses its own 1-4 class scale and is distinct from characterization bunch-size descriptor 6.2.2.",
            "Distinct from percentage of berry set (7.1.13) and bunch weight per hectare (7.1.16); declare whether lateral or secondary shoots and all inflorescences are counted.",
            GENERAL_RULE,
        ],
        values=[1, 2, 3, 4],
        scale_description=(
            "Source states: 1 up to 1; 2 1.1 to 2; 3 2.1 to 3; 4 more than 3 "
            "(number of inflorescences per shoot)."
        ),
    ),
    dict(
        code="bunch-weight-per-hectare-1997",
        label="Bunch weight per hectare (grapevine, IPGRI descriptors)",
        descriptor="7.1.16",
        name="Bunch weight [kg/ha]",
        locator_detail="[O-504] [89] (printed reference 6.2.27)",
        page="42",
        stage="89",
        anatomy="bunch yield per hectare",
        domains=["yield-components"],
        trait_definition=(
            "Bunch weight as yield in kg/ha at stage 89, grouped as 3 low, 5 "
            "medium or 7 high; source prints a conversion factor of 1.3 from "
            "hl/ha to kg/ha (evaluation descriptor 7.1.16)."
        ),
        method_definition=(
            "At stage 89, determine bunch yield in kg/ha and score 3 low, 5 "
            "medium or 7 high; preserve the source's printed 1.3 conversion "
            "factor from hl/ha to kg/ha and declare yield basis and "
            "measurement method (evaluation descriptor 7.1.16)."
        ),
        procedure=(
            "At stage 89, measure or calculate bunch yield per hectare, record "
            "the measured value and unit basis alongside 3 low, 5 medium or 7 "
            "high, and apply the printed 1.3 factor when converting hl/ha to "
            "kg/ha; declare whether yield is experimental or farm-scale and "
            "the harvesting/sampling rule."
        ),
        sampling_unit=(
            "bunch yield per hectare at stage 89 (manual general rule: 10 "
            "plants or parts of plants); declare harvested area and vine "
            "sample"
        ),
        assumptions=[
            "Only three states are printed (3 low, 5 medium, 7 high); no numeric kg/ha or hl/ha thresholds are printed. Do not invent thresholds or interpolate classes; record the measured yield alongside the state.",
            "Source says the conversion factor of 1.3 converts hl/ha into kg/ha. If a study reports hl/ha, preserve the original and converted units and the printed factor; do not present a calculated conversion as an observed measurement.",
            "Descriptor title is Bunch weight [kg/ha] while the source note calls it yield (kg/ha); it is distinct from single bunch weight (7.1.14, mean of all bunches per shoot of 10 shoots), single berry weight (7.1.15) and rootstock cane yield (7.1.19). Declare plot/vineyard area, harvest timing and whether yield is per plot or per hectare.",
            GENERAL_RULE,
        ],
        values=[3, 5, 7],
        scale_description=(
            "Source states: 3 low; 5 medium; 7 high. Bunch yield is printed in "
            "kg/ha with a source conversion factor of 1.3 from hl/ha; no "
            "numeric state thresholds are printed."
        ),
    ),
    dict(
        code="must-sugar-content-1997",
        label="Sugar content of must (grapevine, IPGRI descriptors)",
        descriptor="7.1.17",
        name="Sugar content of must [%]",
        locator_detail="[O-505] [89] (printed reference 6.2.28)",
        page="42",
        stage="89",
        anatomy="must",
        domains=["quality"],
        trait_definition=(
            "Sugar content of must at stage 89, grouped as 3 low (about 15% "
            "sugar), 5 medium (about 18% sugar) or 7 high (about 21% sugar), "
            "with cluster yield and method to be specified in descriptor 7.2 "
            "Notes (evaluation descriptor 7.1.17)."
        ),
        method_definition=(
            "At stage 89, determine must sugar content using the declared "
            "method and cluster-yield basis, score 3 low (about 15% sugar), 5 "
            "medium (about 18% sugar) or 7 high (about 21% sugar), and record "
            "cluster yield and method in descriptor 7.2 Notes (evaluation "
            "descriptor 7.1.17)."
        ),
        procedure=(
            "At stage 89, specify cluster yield and the method used in "
            "descriptor 7.2 Notes; measure or estimate must sugar content and "
            "record 3 low (about 15% sugar), 5 medium (about 18% sugar) or 7 "
            "high (about 21% sugar) with the measured value and method "
            "alongside."
        ),
        sampling_unit=(
            "must from berries at stage 89 (manual general rule: 10 plants or "
            "parts of plants); declare cluster yield and sampling"
        ),
        assumptions=[
            "Printed percentages are approximate (source uses `~`): 3 low (~15% sugar), 5 medium (~18% sugar), 7 high (~21% sugar). Only these three states exist; do not treat the percentages as exact cut-offs or interpolate intermediate states. Record measured sugar and units alongside the class.",
            "Source explicitly requires specifying cluster yield and method used in descriptor 7.2 Notes; declare how must was obtained, the cluster-yield basis, measurement technique and any sampling or temperature detail.",
            "Unit [%] appears in the descriptor title; the grouped classes do not establish a continuous scale or conversion rule. Distinct from physiological stage of full maturity (7.1.10) and from total acid content of must (7.1.18); do not pool measurement methods without alignment.",
            GENERAL_RULE,
        ],
        values=[3, 5, 7],
        scale_description=(
            "Source states: 3 low (~15% sugar); 5 medium (~18% sugar); 7 high "
            "(~21% sugar). Printed percentages are approximate labels, not "
            "exact thresholds."
        ),
    ),
    dict(
        code="must-total-acid-content-1997",
        label="Total acid content of must (grapevine, IPGRI descriptors)",
        descriptor="7.1.18",
        name="Total acid content of must",
        locator_detail="[O-506] [89] (printed reference 6.2.29)",
        page="42",
        stage="89",
        anatomy="must",
        domains=["quality"],
        trait_definition=(
            "Total acid content of must at stage 89, expressed in "
            "milliequivalents (tartaric acid or sulphuric acid) and grouped "
            "from 1 very low to 9 very high; source prints milliequivalent "
            "class values and corresponding tartaric acid and sulphuric acid "
            "g/L columns, from an average of healthy fully turgescent berries "
            "of all bunches of 10 shoots (evaluation descriptor 7.1.18)."
        ),
        method_definition=(
            "At stage 89, average healthy fully turgescent berries from all "
            "bunches of 10 shoots, determine total acid content in "
            "milliequivalents using tartaric acid or sulphuric acid, and "
            "assign 1 very low, 3 low, 5 medium, 7 high or 9 very high while "
            "retaining the source's tartaric acid and sulphuric acid g/L "
            "columns (evaluation descriptor 7.1.18)."
        ),
        procedure=(
            "At stage 89, sample healthy fully turgescent berries from all "
            "bunches of 10 shoots and average the acid determination. Express "
            "total acid in milliequivalents and record 1 very low (41 meq; "
            "tartaric acid ≤3 g/L; sulphuric acid ≤2 g/L), 3 low (82 meq; 6 "
            "g/L; 4 g/L), 5 medium (123 meq; 9 g/L; 6 g/L), 7 high (164 meq; "
            "12 g/L; 8 g/L) or 9 very high (205 meq; 15 g/L; 10 g/L), "
            "preserving which acid basis is used; declare the analytical "
            "method."
        ),
        sampling_unit=(
            "healthy fully turgescent berries from all bunches of 10 shoots, "
            "averaged (manual general rule: 10 plants or parts of plants)"
        ),
        assumptions=[
            "Source requires averaging healthy, fully turgescent berries from all bunches of 10 shoots; declare berry selection, whether seeds/skins are included in must preparation, and the analytical method.",
            "Source prints two acid bases: milliequivalents plus tartaric acid [g/L] and sulphuric acid [g/L] columns. State which basis was measured and record the measured value and basis; do not silently convert between tartaric and sulphuric acid expressions or invent additional limits. Only the state 1 row prints `≤`; other numeric column entries are printed class values, not automatically upper limits.",
            "Grouped ordinal states 1-9 use printed values 1, 3, 5, 7, 9 with class values 41-205 meq; do not interpolate between classes or average class codes as linear measurements. Stage bracket [89] and printed reference `(6.2.29)` are retained.",
            "Distinct from must sugar content (7.1.17) and from berry maturity stage (7.1.10); declare the titration or measurement method and the acid-equivalence convention.",
            GENERAL_RULE,
        ],
        values=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states and printed class columns: 1 very low (41 meq; "
            "tartaric acid ≤3 g/L; sulphuric acid ≤2 g/L); 3 low (82 meq; "
            "tartaric acid 6 g/L; sulphuric acid 4 g/L); 5 medium (123 meq; "
            "tartaric acid 9 g/L; sulphuric acid 6 g/L); 7 high (164 meq; "
            "tartaric acid 12 g/L; sulphuric acid 8 g/L); 9 very high (205 "
            "meq; tartaric acid 15 g/L; sulphuric acid 10 g/L)."
        ),
    ),
    dict(
        code="rootstock-cane-yield-1997",
        label=(
            "Rootstock yield of canes per hectare (grapevine, IPGRI "
            "descriptors)"
        ),
        descriptor="7.1.19",
        name="Rootstock: yield of canes/ha",
        locator_detail=(
            "[O-551] [00] (printed reference 6.1.55; subdescriptor headings "
            "7.1.19.1 and 7.1.19.2 print no states or methods)"
        ),
        page="42",
        stage="00",
        anatomy="rootstock canes",
        domains=["yield-components"],
        trait_definition=(
            "Rootstock yield of canes per hectare at stage 00, grouped from 1 "
            "very low to 9 very high; source lists Rupestris du Lot at state "
            "1, 3309 Couderc at state 5 and Kober 5BB at state 9 as examples "
            "(evaluation descriptor 7.1.19)."
        ),
        method_definition=(
            "At stage 00, determine rootstock cane yield per hectare and score "
            "1 very low, 3 low, 5 medium, 7 high or 9 very high; declare cane "
            "measurement method, sampling and area basis (evaluation "
            "descriptor 7.1.19)."
        ),
        procedure=(
            "At stage 00, determine rootstock cane yield per hectare, record "
            "the measured value and method alongside, and assign 1 very low, 3 "
            "low, 5 medium, 7 high or 9 very high."
        ),
        sampling_unit=(
            "rootstock canes at stage 00; declare cane sampling, vine count "
            "and area basis (manual general rule: 10 plants or parts of "
            "plants)"
        ),
        assumptions=[
            "Source prints no numeric cane-yield thresholds, unit conversion, pruning/measurement protocol or timing within stage bracket [00]; example rootstocks (Rupestris du Lot, 3309 Couderc, Kober 5BB) illustrate states but are not numeric limits. Declare method, sample and area basis.",
            "Immediately below 7.1.19 the source prints only headings 7.1.19.1 Number of vines per hectare and 7.1.19.2 Total length of rootstocks [m/ha], with no states or methods. Do not merge these subdescriptors into 7.1.19 or invent methods/states for them.",
            "Grouped ordinal states use printed values 1, 3, 5, 7, 9 and are not directly linear measurements. Stage bracket [00] and printed reference `(6.1.55)` are retained; keep distinct from bunch weight per hectare (7.1.16), rootstock callus formation (7.1.20) and rootstock adventitious root formation (7.1.21).",
            GENERAL_RULE,
        ],
        values=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states: 1 very low (example Rupestris du Lot); 3 low; 5 "
            "medium (example 3309 Couderc); 7 high; 9 very high (example "
            "Kober 5BB). No numeric thresholds printed."
        ),
    ),
    dict(
        code="rootstock-callus-formation-1997",
        label=(
            "Rootstock callus formation at upper end (grapevine, IPGRI "
            "descriptors)"
        ),
        descriptor="7.1.20",
        name="Rootstock: formation of callus (upper end)",
        locator_detail=(
            "[O-552] (printed reference 6.1.56; no stage bracket printed)"
        ),
        page="43",
        stage=None,
        anatomy="rootstock upper end (woody cuttings)",
        domains=["morphology"],
        trait_definition=(
            "Formation of callus at the upper end of rootstock woody cuttings "
            "at 25-30°C, grouped from 1 very low to 9 very high, with method "
            "to be specified in descriptor 7.2 Notes (evaluation descriptor "
            "7.1.20)."
        ),
        method_definition=(
            "At 25-30°C, observe callus formation at the upper end of woody "
            "rootstock cuttings, score 1 very low, 3 low, 5 medium, 7 high or "
            "9 very high, and specify the method in descriptor 7.2 Notes "
            "(evaluation descriptor 7.1.20)."
        ),
        procedure=(
            "Carry out the assessment at 25-30°C on woody rootstock cuttings, "
            "observe callus at the upper end, and record 1 very low, 3 low, 5 "
            "medium, 7 high or 9 very high; specify incubation and evaluation "
            "method in descriptor 7.2 Notes."
        ),
        sampling_unit=(
            "woody rootstock cuttings, upper end, at 25-30°C (manual general "
            "rule: 10 plants or parts of plants); declare cutting number and "
            "sampling"
        ),
        assumptions=[
            "No BBCH stage bracket is printed for 7.1.20; do not invent one. Source specifies 25-30°C, woody cuttings and the upper end, and requires method details in descriptor 7.2 Notes; declare duration, humidity/light, cutting preparation and scoring timing.",
            "Grouped ordinal states use printed values 1, 3, 5, 7, 9. Source prints example rootstocks (41B at state 3, Kober 5BB at state 5, Vitis riparia 'Gloire de Montpellier' at state 7) but no numeric callus thresholds or area/volume measure. Do not convert states to callus size or percentage without a declared measure.",
            "Printed reference `(6.1.56)` is retained; keep distinct from rootstock adventitious root formation (7.1.21) and rootstock cane yield (7.1.19). Do not pool callus and root formation outcomes.",
            GENERAL_RULE,
        ],
        values=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states: 1 very low; 3 low (example 41B); 5 medium (example "
            "Kober 5BB); 7 high (example Vitis riparia 'Gloire de "
            "Montpellier'); 9 very high. No numeric thresholds printed."
        ),
    ),
    dict(
        code="rootstock-adventitious-root-formation-1997",
        label=(
            "Rootstock adventitious root formation (grapevine, IPGRI "
            "descriptors)"
        ),
        descriptor="7.1.21",
        name="Rootstock: adventitious root formation",
        locator_detail=(
            "[O-553] (printed reference 6.1.57; no stage bracket printed)"
        ),
        page="43",
        stage=None,
        anatomy="rootstock adventitious roots (woody cuttings)",
        domains=["morphology"],
        trait_definition=(
            "Capability of rootstock to form adventitious roots under normal "
            "propagation conditions, assessed on woody cuttings and grouped "
            "from 1 very low to 9 very high, with method to be specified in "
            "descriptor 7.2 Notes (evaluation descriptor 7.1.21)."
        ),
        method_definition=(
            "Observe adventitious root formation on woody rootstock cuttings "
            "under normal propagation conditions, score 1 very low, 3 low, 5 "
            "medium, 7 high or 9 very high, and specify the method in "
            "descriptor 7.2 Notes (evaluation descriptor 7.1.21)."
        ),
        procedure=(
            "Under normal propagation conditions, observe woody rootstock "
            "cuttings for adventitious root formation and record 1 very low, 3 "
            "low, 5 medium, 7 high or 9 very high; specify propagation "
            "conditions and scoring method in descriptor 7.2 Notes."
        ),
        sampling_unit=(
            "woody rootstock cuttings under normal propagation conditions "
            "(manual general rule: 10 plants or parts of plants); declare "
            "cutting number and sampling"
        ),
        assumptions=[
            "No BBCH stage bracket is printed for 7.1.21; do not invent one. Source requires normal propagation conditions, observations on woody cuttings and method details in descriptor 7.2 Notes; declare rooting substrate, temperature, humidity, light, cutting type/age, assessment time and root scoring method.",
            "Grouped ordinal states use printed values 1, 3, 5, 7, 9. Source prints example rootstocks (Vitis berlandieri at state 1, Kober 5BB at state 5, Vitis riparia 'Gloire de Montpellier' at state 9) but no numeric root-count or percentage thresholds. Do not convert states to root counts or percentages without a declared measurement and basis.",
            "Printed reference `(6.1.57)` is retained; keep distinct from rootstock callus formation (7.1.20) and rootstock cane yield (7.1.19). Do not pool callus and adventitious root outcomes.",
            GENERAL_RULE,
        ],
        values=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states: 1 very low (example Vitis berlandieri); 3 low; 5 "
            "medium (example Kober 5BB); 7 high; 9 very high (example Vitis "
            "riparia 'Gloire de Montpellier'). No numeric thresholds printed."
        ),
    ),
]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(kind, suffix, code, label, definition, provenance, scope, details):
    return {
        "schema_version": "0.1.0",
        "id": f"{ID_PREFIX}{suffix:012d}",
        "version": 1,
        "kind": kind,
        "namespace": NAMESPACE,
        "local_code": f"{code}-{kind}",
        "label": label if kind == "trait" else f"{label} — {kind}",
        "definition": definition,
        "status": "candidate",
        "origin": "bijmantra",
        "evidence_class": "verified-primary",
        "source_ids": [SOURCE_ID],
        "provenance": provenance,
        "scope": scope,
        "details": details,
    }


def main():
    manifest = load(PACK / "manifest.json")
    assert len(manifest["record_files"]) == 104, len(manifest["record_files"])
    assert manifest["source_files"] == [SOURCE_REL], manifest["source_files"]
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    source_before_hash = sha(PACK / SOURCE_REL)
    source_meta = load(PACK / SOURCE_REL)
    assert source_meta["id"] == SOURCE_ID
    assert source_meta["release"] == RELEASE
    assert SHA in source_meta["evidence_locator"]
    assert source_meta["licence_status"] == "unverified"
    assert source_meta["redistribution_allowed"] is False

    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    added = []
    new_files = []
    suffix = 105
    file_number = 105

    for trait in TRAITS:
        evidence_locator = (
            f"{CITATION}, evaluation descriptor {trait['descriptor']} "
            f"{trait['name']} {trait['locator_detail']}, printed p."
            f"{trait['page']}. PDF sha256 {SHA}."
        )
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": evidence_locator,
            "source_release": RELEASE,
        }
        scope = {
            "taxon": TAXON,
            "anatomy": trait["anatomy"],
        }
        if trait["stage"] is not None:
            scope["stage"] = trait["stage"]

        trait_rec = record(
            "trait", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            {
                "trait_domains": trait["domains"],
                "research_purposes": [
                    "source-specific fingerprinting and experimental phenotyping"
                ],
                "documentation_level": "D2",
            },
        )
        new_files.append((f"{file_number}-{trait['code']}-trait.json", trait_rec))
        trait_id = trait_rec["id"]
        suffix += 1
        file_number += 1

        method_rec = record(
            "method", suffix, trait["code"], trait["label"],
            trait["method_definition"], provenance, scope,
            {
                "procedure": trait["procedure"],
                "sampling_unit": trait["sampling_unit"],
                "assumptions": trait["assumptions"],
            },
        )
        new_files.append((f"{file_number}-{trait['code']}-method.json", method_rec))
        method_id = method_rec["id"]
        suffix += 1
        file_number += 1

        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            {
                "scale_type": "ordinal",
                "value_domain": {
                    "description": trait["scale_description"],
                    "allowed_values": trait["values"],
                },
            },
        )
        new_files.append((f"{file_number}-{trait['code']}-scale.json", scale_rec))
        scale_id = scale_rec["id"]
        suffix += 1
        file_number += 1

        variable_rec = record(
            "variable", suffix, trait["code"], trait["label"],
            "Source-specific combination of trait, method and scale: "
            + trait["label"] + ".",
            provenance, scope,
            {
                "trait_ref": {"id": trait_id, "version": 1},
                "method_ref": {"id": method_id, "version": 1},
                "scale_ref": {"id": scale_id, "version": 1},
                "documentation_level": "D2",
                "experimental_verification": "none",
                "comparability": "insufficient evidence",
            },
        )
        new_files.append((f"{file_number}-{trait['code']}-variable.json", variable_rec))
        suffix += 1
        file_number += 1

        added.append({
            "trait": trait["code"],
            "label": trait["label"],
            "descriptor": trait["descriptor"],
            "name": trait["name"],
            "stage": trait["stage"],
            "anatomy": trait["anatomy"],
            "locator": evidence_locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": "ordinal",
            "allowed_values": trait["values"],
        })

    assert suffix == 137 and file_number == 137
    for name, obj in new_files:
        lowered = json.dumps(obj, ensure_ascii=False).lower()
        assert "review" not in lowered, name
        assert "approval" not in lowered, name
        dump(PACK / "records" / name, obj)

    new_rel = [f"records/{name}" for name, _ in new_files]
    manifest["record_files"].extend(new_rel)
    dump(PACK / "manifest.json", manifest)

    for rel in new_rel:
        locks["files"][rel] = sha(PACK / rel)
    dump(locks_path, locks)

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 104, report["records_candidate"]
    assert set(report["coverage_domains"]) >= {
        "morphology", "quality", "phenology", "yield-components"
    }, report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-030 adds 8 unused grapevine evaluation/rootstock descriptors from the IPGRI 1997 manual (7.1.2, 7.1.3, 7.1.16, 7.1.17, 7.1.18, 7.1.19, 7.1.20, 7.1.21) as 32 candidate records (suffixes 105-136); the pack now has 34 trait slugs / 136 records. Scopes and stages are preserved as printed: 7.1.2 is restricted to varieties not for fruit production at BBCH [5-9], is parallel to 7.1.1 (fruit-production varieties; do not pool) and is starred (★) as a minimum/highly discriminating descriptor; 7.1.3 uses stage [61-68]; 7.1.16-7.1.18 use stage [89]; 7.1.19 uses stage [00]; 7.1.20 and 7.1.21 print no stage bracket and no stage is invented.",
        "PACK-EXPAND-030 scale semantics: all 8 new scales are grouped ordinal with printed codes: 7.1.2 [1,3,5,7,9], 7.1.3 [1,2,3,4], 7.1.16 [3,5,7], 7.1.17 [3,5,7], 7.1.18 [1,3,5,7,9], 7.1.19 [1,3,5,7,9], 7.1.20 [1,3,5,7,9], 7.1.21 [1,3,5,7,9]. No continuous unit is declared. Missing thresholds/caveats: 7.1.2 has no day/calendar anchor; 7.1.3 prints 1 up to 1, 1.1 to 2, 2.1 to 3 and more than 3 with no averaging rule; 7.1.16 prints only 3 low/5 medium/7 high, no kg/ha thresholds and a conversion factor of 1.3 from hl/ha to kg/ha; 7.1.17 prints approximate ~15/~18/~21% sugar labels for 3/5/7 and requires cluster yield and method in 7.2 Notes; these approximations are not exact cut-offs.",
        "PACK-EXPAND-030 descriptor 7.1.18 prints milliequivalents with tartaric acid [g/L] and sulphuric acid [g/L] columns and requires an average of healthy fully turgescent berries of all bunches of 10 shoots. State 1 prints <=3 g/L tartaric and <=2 g/L sulphuric; the other numeric entries are printed class values, not automatically upper limits. Preserve the chosen acid basis and do not silently convert between tartaric and sulphuric expressions or interpolate classes.",
        "PACK-EXPAND-030 rootstock descriptors: 7.1.19 prints [00], no numeric cane-yield thresholds, example rootstocks at states 1/5/9, and only headings 7.1.19.1 Number of vines per hectare and 7.1.19.2 Total length of rootstocks [m/ha] below it with no states or methods (do not merge or invent); 7.1.20 specifies 25-30°C, woody cuttings, upper end and method in 7.2 Notes with no stage bracket; 7.1.21 specifies normal propagation conditions, woody cuttings and method in 7.2 Notes with no stage bracket. Examples (Rupestris du Lot, 3309 Couderc, Kober 5BB, 41B, Vitis riparia 'Gloire de Montpellier', Vitis berlandieri) illustrate states and are not numeric limits; callus formation and adventitious root formation remain distinct.",
        "PACK-EXPAND-030 CO_356 lookup: local workbook scientific-library/resources/CO_356.xlsx (sha256 28eae3dc6dec259730fb818c41e634a3a60ef3271869d512204953bef8d9406f; 165 variable rows / 156 trait IDs) inspected on 2026-12-23; no mapping accepted. Candidates are 7.1.3 CO_356:1000092 (trait CO_356:2000061; OIV:153; scale S1_4; class Nominal; 1-2-3-4), 7.1.16 CO_356:1000248 (trait CO_356:2000168; OIV:504; S1_9_by2; synonym Yield per m2), 7.1.17 CO_356:1000219 (trait CO_356:2000146; OIV:505; S1_9_by2; trait description Necessary complement:Sampling date), 7.1.18 CO_356:1000234 (trait CO_356:2000158; OIV:506; S1_9_by2), 7.1.19 CO_356:1000197 (trait CO_356:2000130; OIV:551; S1_9_by2), 7.1.20 CO_356:1000196 (trait CO_356:2000129; OIV:552; S1_9_by2), 7.1.21 CO_356:1000195 (trait CO_356:2000128; OIV:553; S1_9_by2). No 7.1.2 non-fruit candidate found; CO_356:1000226 BUDB_OIV is linked to 7.1.1/OIV:301/UPOV:1 (fruit-production scope) and must not be pooled with 7.1.2. All candidates require scale-class (CO nominal vs source ordered), state-label, unit (including kg/ha vs per m2), growth-stage and method-detail verification; CO_356:1000153 MUST_pH_OIV is pH not total acid.",
        "PACK-EXPAND-030 legacy and prior-mission metadata: all 104 pre-existing records remain byte-unchanged, including records 01-16 with short locators and source_release '2010', records 17-64 with full locators and source_release '1997', and records 65-104 with PACK-EXPAND-020 full locators and source_release '1997'. Source 01 remains byte-unchanged (release 1997, licence_status unverified, redistribution_allowed false). New 030 records use source_release '1997', accessed_date 2026-12-23 and full locators carrying the source PDF SHA-256; no new source file was added.",
        "PACK-EXPAND-030 append-only disclosure: the pre-existing PACK-EXPAND-004 7.1.1 method record (suffix 54) states that non-fruit descriptor 7.1.2 is a parallel descriptor not encoded; it remains byte-unchanged under the append-only rule. PACK-EXPAND-030 now encodes 7.1.2 separately for varieties not used for fruit production; keep variety use/scope declared and do not pool 7.1.1 and 7.1.2 observations without labelling.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-030 (2026-12-23) added 8 candidate grapevine descriptors from the IPGRI 1997 manual (7.1.2, 7.1.3, 7.1.16-7.1.21); pre-existing 104 records unchanged; grape now has 34 trait slugs / 136 records; see reports/pack-expansion-030/."
    )
    dump(PACK / "report.json", report)

    assert sha(PACK / SOURCE_REL) == source_before_hash
    baseline = {
        "mission": MARKER,
        "start_commit": START_COMMIT,
        "foundation": {
            "branch": "main",
            "commit": START_COMMIT,
            "pull_request": None,
            "review_status": "direct-to-main workflow authorized by repository owner on 2026-12-21; no independent review claimed",
        },
        "crop": "grape",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 26,
        "before_trait_records": 26,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 34,
        "after_trait_records": 34,
        "before_hashes": before_hashes,
        "source_file_sha256": source_before_hash,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Descriptors for grapevine (Vitis spp.)",
            "publisher": "International Plant Genetic Resources Institute (IPGRI)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local full-manual PDF re-verified 2026-12-23 against source 01 recorded SHA-256; original CGSPACE DSpace bitstream 23d2764b-dd2a-419e-b0b8-fd8ace0ed8c8 (item 10568/72784) retrieval retained in source metadata",
            "url": "https://hdl.handle.net/10568/72784",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-16 (Wave 3 pending-packs) use short locators without a PDF SHA and source_release '2010'; records 17-64 (PACK-EXPAND-004) and 65-104 (PACK-EXPAND-020) use full PDF SHA-256 locators and source_release '1997'. All 104 remain byte-unchanged. PACK-EXPAND-030 records (105-136) use full PDF SHA-256 locators, source_release '1997' and accessed date 2026-12-23; source 01 remains byte-unchanged. The pre-existing 7.1.1 method record (suffix 54) says 7.1.2 was not encoded; it remains byte-unchanged and the new 7.1.2 records supersede that statement prospectively.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-030: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
