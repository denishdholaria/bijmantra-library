#!/usr/bin/env python3
"""PACK-EXPAND-020: grape evaluation descriptor completion.

Adds ten unused evaluation descriptors from the IPGRI 1997 Descriptors for
Grapevine manual already carried as grape source 01:

  7.1.5   Bunch length (ordinal 1/3/5/7/9, without peduncle)
  7.1.6   Berry: thickness of skin (ordinal 3/5/7, epidermis + hypodermis)
  7.1.7   Berry: pedicel length (ordinal 3/5/7)
  7.1.8   Berry: visibility of hilum (ordinal 1/2/3)
  7.1.9   Berry: must yield (ordinal 1-5, without pedicels, 3000 rpm)
  7.1.10  Physiological stage of full maturity of the berry (ordinal 1-9)
  7.1.11  Growth of axillary shoots (ordinal 1-9, >2 cm, middle third)
  7.1.12  Shoot: length of internodes (ordinal 1-9, mm class ranges)
  7.1.13  Percentage of berry set (ordinal 1-9)
  7.1.14  Single bunch weight (ordinal 1-9, mean of bunches/shoot of 10 shoots)

Pre-existing 64 records are byte-unchanged. New records continue the pack ID
and file sequence (suffixes 65-104). Candidate status only; no scientific,
licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "grape" / "0.1.0"
RUN = "PACK-EXPAND-020 grape evaluation descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "12a93b4726128690e37a032a21b333df8f1a1a6f"
MARKER = "PACK-EXPAND-020"
NAMESPACE = "bm-grape-wave3"
ID_PREFIX = "c3560001-0000-4000-8000-"
SOURCE_ID = "c3560000-0000-4000-8000-000000000001"
SHA = "9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a"
CITATION = "IPGRI Descriptors for Grapevine (1997)"
GENERAL_RULE = (
    "The manual's general rule requires observations on 10 plants or parts "
    "of plants; declare the actual sample."
)

TRAITS = [
    dict(
        code="bunch-length-1997",
        label="Bunch length (grapevine, IPGRI descriptors)",
        descriptor="7.1.5",
        name="Bunch length [O-202]",
        page="39",
        domains=["morphology"],
        anatomy="bunch",
        trait_definition=(
            "Bunch length without peduncle at stage 89, grouped from very short "
            "(1) to very long (9) (evaluation descriptor 7.1.5)."
        ),
        method_definition=(
            "At stage 89, score bunch length without the peduncle using source "
            "states 1 very short, 3 short, 5 intermediate, 7 long and 9 very "
            "long (evaluation descriptor 7.1.5)."
        ),
        procedure=(
            "At stage 89, exclude the peduncle, compare bunch length with the "
            "source states and record 1 very short, 3 short, 5 intermediate, "
            "7 long or 9 very long."
        ),
        sampling_unit="bunch (manual general rule: 10 plants or parts of plants)",
        assumptions=[
            "Source prints no cm thresholds for the five classes; declare any measured length alongside the class and do not convert class codes to centimetres.",
            GENERAL_RULE,
            "Distinct from bunch peduncle length (6.2.4) and bunch size (6.2.2); do not pool.",
        ],
        allowed=[1, 3, 5, 7, 9],
        states=(
            "1 very short; 3 short; 5 intermediate; 7 long; 9 very long "
            "(bunch length without peduncle)"
        ),
    ),
    dict(
        code="berry-skin-thickness-1997",
        label="Berry thickness of skin (grapevine, IPGRI descriptors)",
        descriptor="7.1.6",
        name="Berry: thickness of skin [O-228, U-45]",
        page="40",
        domains=["morphology"],
        anatomy="berry skin (epidermis plus hypodermis)",
        trait_definition=(
            "Thickness of berry skin (epidermis plus hypodermis) at stage 89, "
            "grouped as 3 thin (about 100 µm), 5 medium (about 175 µm) or 7 "
            "thick (about 250 µm); see Fig. 21 (evaluation descriptor 7.1.6)."
        ),
        method_definition=(
            "At stage 89, assess berry skin thickness including epidermis and "
            "hypodermis using source states 3 thin, 5 medium and 7 thick and "
            "Fig. 21 (evaluation descriptor 7.1.6)."
        ),
        procedure=(
            "At stage 89, prepare berry skin sections as illustrated in the "
            "source's Fig. 21, include epidermis and hypodermis, and record "
            "3 thin (about 100 µm), 5 medium (about 175 µm) or 7 thick (about "
            "250 µm)."
        ),
        sampling_unit="berry (manual general rule: 10 plants or parts of plants)",
        assumptions=[
            "Approximate µm values are source class descriptors, not measured limits; Fig. 21 is not reproduced. Sectioning, measuring device, number of berries and sampling position are unstated; declare them.",
            GENERAL_RULE,
            "Skin thickness includes both epidermis and hypodermis; declare any different preparation or layer definition.",
        ],
        allowed=[3, 5, 7],
        states=(
            "3 thin (about 100 µm); 5 medium (about 175 µm); 7 thick (about "
            "250 µm) (berry skin thickness, epidermis plus hypodermis)"
        ),
    ),
    dict(
        code="berry-pedicel-length-1997",
        label="Berry pedicel length (grapevine, IPGRI descriptors)",
        descriptor="7.1.7",
        name="Berry: pedicel length [O-238]",
        page="40",
        domains=["morphology"],
        anatomy="berry pedicel",
        trait_definition=(
            "Berry pedicel length at stage 89, grouped as 3 short, 5 "
            "intermediate or 7 long (evaluation descriptor 7.1.7)."
        ),
        method_definition=(
            "At stage 89, score berry pedicel length using source states 3 "
            "short, 5 intermediate and 7 long (evaluation descriptor 7.1.7)."
        ),
        procedure=(
            "At stage 89, observe the pedicel of berries and record 3 short, "
            "5 intermediate or 7 long."
        ),
        sampling_unit="berry pedicel (manual general rule: 10 plants or parts of plants)",
        assumptions=[
            "Source prints no mm thresholds for the classes and does not state which berries or pedicel landmark are measured; declare these.",
            GENERAL_RULE,
            "Distinct from bunch peduncle length (6.2.4) and berry ease of detachment from pedicel (6.2.13); do not pool.",
        ],
        allowed=[3, 5, 7],
        states="3 short; 5 intermediate; 7 long (berry pedicel length)",
    ),
    dict(
        code="berry-hilum-visibility-1997",
        label="Berry visibility of hilum (grapevine, IPGRI descriptors)",
        descriptor="7.1.8",
        name="Berry: visibility of hilum [O-229, U-46]",
        page="40",
        domains=["morphology"],
        anatomy="berry hilum",
        trait_definition=(
            "Visibility of the hilum on the berry at stage 89, scored 1 "
            "unclear, 2 slightly clear or 3 very clear (evaluation descriptor "
            "7.1.8)."
        ),
        method_definition=(
            "At stage 89, inspect berries and score hilum visibility as 1 "
            "unclear, 2 slightly clear or 3 very clear (evaluation descriptor "
            "7.1.8)."
        ),
        procedure=(
            "At stage 89, examine the berry hilum and record 1 unclear, 2 "
            "slightly clear or 3 very clear."
        ),
        sampling_unit="berry (manual general rule: 10 plants or parts of plants)",
        assumptions=[
            "Source prints no method detail, lighting condition or sample size beyond the general 10-plants-or-parts rule; declare these.",
            "Visibility states 1/2/3 are ordered clarity ranks, not a measured quantity; record observer and lighting conditions.",
        ],
        allowed=[1, 2, 3],
        states="1 unclear; 2 slightly clear; 3 very clear (berry hilum visibility)",
    ),
    dict(
        code="berry-must-yield-1997",
        label="Berry must yield (grapevine, IPGRI descriptors)",
        descriptor="7.1.9",
        name="Berry: must yield [O-233]",
        page="40",
        domains=["quality"],
        anatomy="berry must",
        trait_definition=(
            "Must yield at stage 89 from berries without pedicels, crushed and "
            "centrifuged at 3000 rpm, grouped from very little (<50 ml "
            "juice/100 g berries) to very high (>90 ml juice/100 g berries) "
            "(evaluation descriptor 7.1.9)."
        ),
        method_definition=(
            "At stage 89, remove pedicels, crush berries, centrifuge at 3000 "
            "rpm and score must yield in ml juice/100 g berries using source "
            "states 1 very little (<50) to 5 very high (>90) (evaluation "
            "descriptor 7.1.9)."
        ),
        procedure=(
            "At stage 89, take berries without pedicels, crush them, centrifuge "
            "at 3000 rpm, determine juice yield per 100 g berries and record "
            "1 very little (<50 ml), 2 little (50-65 ml), 3 medium (66-75 ml), "
            "4 high (76-90 ml) or 5 very high (>90 ml)."
        ),
        sampling_unit="berries without pedicels (manual general rule: 10 plants or parts of plants)",
        assumptions=[
            "The 3000 rpm centrifugation step is part of the source method; do not pool with uncentrifuged, pressed or otherwise extracted juice yields.",
            "Printed class ranges have gaps (for example 65-66 ml and 75-76 ml); record the class without interpolation.",
            "Number of berries, replicate extractions and temperature are unstated; declare them.",
        ],
        allowed=[1, 2, 3, 4, 5],
        states=(
            "1 very little (<50 ml juice/100 g berries); 2 little (50-65 ml); "
            "3 medium (66-75 ml); 4 high (76-90 ml); 5 very high (>90 ml)"
        ),
    ),
    dict(
        code="berry-full-maturity-stage-1997",
        label="Physiological stage of full maturity of the berry (grapevine, IPGRI descriptors)",
        descriptor="7.1.10",
        name="Physiological stage of full maturity of the berry [O-304]",
        page="41",
        domains=["phenology"],
        anatomy="berry",
        trait_definition=(
            "Physiological stage of full maturity of the berry (maximum sugar "
            "content of the berry) at stage 89, grouped from very early (1) to "
            "very late (9) (evaluation descriptor 7.1.10)."
        ),
        method_definition=(
            "At stage 89, record the physiological stage of full maturity of "
            "the berry (maximum sugar content) using source states 1 very "
            "early, 3 early, 5 medium, 7 late and 9 very late (evaluation "
            "descriptor 7.1.10)."
        ),
        procedure=(
            "At stage 89, determine the point of maximum sugar content of the "
            "berry per the study's measurement plan and assign relative "
            "maturity state 1 very early, 3 early, 5 medium, 7 late or 9 very "
            "late."
        ),
        sampling_unit="berry (manual general rule: 10 plants or parts of plants)",
        assumptions=[
            "Source defines full maturity by maximum sugar content but does not state the measurement method, sampling interval or reference varieties; declare them.",
            "This is a relative phenology class, not a sugar concentration; do not pool with must sugar content (7.1.17) or berry ripening time (7.1.4).",
            GENERAL_RULE,
        ],
        allowed=[1, 3, 5, 7, 9],
        states=(
            "1 very early; 3 early; 5 medium; 7 late; 9 very late "
            "(physiological stage of full maturity, maximum sugar content)"
        ),
    ),
    dict(
        code="axillary-shoot-growth-1997",
        label="Growth of axillary shoots (grapevine, IPGRI descriptors)",
        descriptor="7.1.11",
        name="Growth of axillary shoots [O-352]",
        page="41",
        domains=["morphology"],
        anatomy="axillary shoots",
        trait_definition=(
            "Growth of axillary shoots at stage 89, based on number and length "
            "of axillary shoots more than 2 cm long and averaged within the "
            "middle third of shoots close to the trunk, scored very weak (1) "
            "to very strong (9) (evaluation descriptor 7.1.11)."
        ),
        method_definition=(
            "At stage 89, assess axillary shoots more than 2 cm long within "
            "the middle third of shoots close to the trunk, average growth "
            "and score 1 very weak to 9 very strong (evaluation descriptor "
            "7.1.11)."
        ),
        procedure=(
            "At stage 89, identify axillary shoots more than 2 cm long on "
            "shoots close to the trunk, average within the middle third of "
            "the shoot and record 1 very weak, 3 weak, 5 medium, 7 strong or "
            "9 very strong."
        ),
        sampling_unit=(
            "axillary shoots in the middle third of shoots close to the trunk "
            "(manual general rule: 10 plants or parts of plants)"
        ),
        assumptions=[
            "The 2 cm length threshold is part of the descriptor; do not count shorter axillary shoots.",
            "Source says average of axillary shoots within the middle third of shoots close to the trunk but gives no weighting formula; declare the aggregation rule.",
            "Distinct from simple axillary-shoot presence and from main-shoot length descriptors.",
        ],
        allowed=[1, 3, 5, 7, 9],
        states=(
            "1 very weak; 3 weak; 5 medium; 7 strong; 9 very strong "
            "(axillary shoots >2 cm, middle third of shoots close to trunk)"
        ),
    ),
    dict(
        code="shoot-internode-length-1997",
        label="Shoot length of internodes (grapevine, IPGRI descriptors)",
        descriptor="7.1.12",
        name="Shoot: length of internodes [O-353]",
        page="41",
        domains=["morphology"],
        anatomy="shoot internodes",
        trait_definition=(
            "Shoot internode length at stage 89, grouped as 1 very short (<60 "
            "mm), 3 short (~90 mm), 5 medium (~120 mm), 7 long (~150 mm) and "
            "9 very long (>180 mm) (evaluation descriptor 7.1.12)."
        ),
        method_definition=(
            "At stage 89, score shoot internode length using source states 1 "
            "very short (<60 mm) through 9 very long (>180 mm) (evaluation "
            "descriptor 7.1.12)."
        ),
        procedure=(
            "At stage 89, measure shoot internodes and record 1 very short "
            "(<60 mm), 3 short (~90 mm), 5 medium (~120 mm), 7 long (~150 mm) "
            "or 9 very long (>180 mm)."
        ),
        sampling_unit="shoot internodes (manual general rule: 10 plants or parts of plants)",
        assumptions=[
            "Source states class ranges in mm but does not state which internodes or how many are measured; declare the sampling rule.",
            "Grouped classes have gaps between printed ranges; do not interpolate or treat class codes as linear measurements.",
        ],
        allowed=[1, 3, 5, 7, 9],
        states=(
            "1 very short (<60 mm); 3 short (~90 mm); 5 medium (~120 mm); "
            "7 long (~150 mm); 9 very long (>180 mm)"
        ),
    ),
    dict(
        code="berry-set-percentage-1997",
        label="Percentage of berry set (grapevine, IPGRI descriptors)",
        descriptor="7.1.13",
        name="Percentage of berry set [O-501]",
        page="41",
        domains=["yield-components"],
        anatomy="berries per bunch relative to flowers per inflorescence",
        trait_definition=(
            "Percentage of berry set at stage 89, the percentage of berries "
            "per bunch relative to number of flowers per inflorescence, "
            "grouped from very low (<10%) to very high (>80%) (evaluation "
            "descriptor 7.1.13)."
        ),
        method_definition=(
            "At stage 89, count berries per bunch and flowers per "
            "inflorescence, calculate percentage berry set and score 1 very "
            "low (<10%) through 9 very high (>80%) (evaluation descriptor "
            "7.1.13)."
        ),
        procedure=(
            "At stage 89, count berries per bunch and flowers per "
            "inflorescence, calculate berries divided by flowers as a "
            "percentage and record 1 very low (<10%), 3 low (20-30%), 5 "
            "medium (40-50%), 7 high (60-70%) or 9 very high (>80%)."
        ),
        sampling_unit=(
            "bunch berries and inflorescence flowers (manual general rule: "
            "10 plants or parts of plants)"
        ),
        assumptions=[
            "Denominator is the number of flowers per inflorescence; declare any different denominator (for example flowers per bunch) and do not pool.",
            "Printed class ranges have gaps (for example 10-20% and 30-40%); record the class without interpolation.",
            "How flowers are counted and whether aborted or damaged berries are included are unstated; declare the counting rule.",
        ],
        allowed=[1, 3, 5, 7, 9],
        states=(
            "1 very low (<10%); 3 low (20-30%); 5 medium (40-50%); 7 high "
            "(60-70%); 9 very high (>80%) (berries per bunch relative to "
            "flowers per inflorescence)"
        ),
    ),
    dict(
        code="single-bunch-weight-1997",
        label="Single bunch weight (grapevine, IPGRI descriptors)",
        descriptor="7.1.14",
        name="Single bunch weight [O-502]",
        page="41",
        domains=["yield-components"],
        anatomy="bunch",
        trait_definition=(
            "Single bunch weight at stage 89, the mean of all bunches per "
            "shoot of 10 shoots, grouped as 1 very low (<100 g), 3 low "
            "(150-250 g), 5 medium (350-450 g), 7 high (650-950 g) and 9 very "
            "high (>1200 g) (evaluation descriptor 7.1.14)."
        ),
        method_definition=(
            "At stage 89, weigh all bunches per shoot across 10 shoots, "
            "compute mean bunch weight and score 1 very low (<100 g) through "
            "9 very high (>1200 g) (evaluation descriptor 7.1.14)."
        ),
        procedure=(
            "At stage 89, weigh all bunches per shoot on 10 shoots, average "
            "and record 1 very low (<100 g), 3 low (150-250 g), 5 medium "
            "(350-450 g), 7 high (650-950 g) or 9 very high (>1200 g)."
        ),
        sampling_unit="all bunches per shoot of 10 shoots (mean basis)",
        assumptions=[
            "Source requires mean of all bunches per shoot across 10 shoots; do not substitute a single bunch or a per-hectare yield.",
            "Printed class ranges have gaps (for example 100-150 g and 250-350 g); record the class without interpolation and record the measured mean in g alongside.",
            "Source does not state whether bunches are weighed with or without pedicels, the weighing device or the moisture basis; declare these.",
            "Distinct from single berry weight (7.1.15) and bunch weight per hectare (7.1.16).",
        ],
        allowed=[1, 3, 5, 7, 9],
        states=(
            "1 very low (<100 g); 3 low (150-250 g); 5 medium (350-450 g); "
            "7 high (650-950 g); 9 very high (>1200 g) (mean of all bunches "
            "per shoot of 10 shoots)"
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
    assert len(manifest["record_files"]) == 64, len(manifest["record_files"])
    assert len(manifest["source_files"]) == 1, len(manifest["source_files"])
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    added = []
    new_files = []
    suffix = 65
    file_number = 65

    for trait in TRAITS:
        evidence_locator = (
            f"{CITATION}, evaluation descriptor {trait['descriptor']} "
            f"{trait['name']}, printed p.{trait['page']}. "
            f"PDF sha256 {SHA}."
        )
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": evidence_locator,
            "source_release": "1997",
        }
        scope = {
            "taxon": "Vitis spp.",
            "stage": "89",
            "anatomy": trait["anatomy"],
        }
        trait_rec = record(
            "trait", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            {
                "trait_domains": trait["domains"],
                "research_purposes": ["source-specific fingerprinting and experimental phenotyping"],
                "documentation_level": "D2",
            },
        )
        new_files.append((f"{file_number:02d}-{trait['code']}-trait.json", trait_rec))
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
        new_files.append((f"{file_number:02d}-{trait['code']}-method.json", method_rec))
        method_id = method_rec["id"]
        suffix += 1
        file_number += 1

        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            {
                "scale_type": "ordinal",
                "value_domain": {
                    "description": "Source states: " + trait["states"] + ".",
                    "allowed_values": trait["allowed"],
                },
            },
        )
        new_files.append((f"{file_number:02d}-{trait['code']}-scale.json", scale_rec))
        scale_id = scale_rec["id"]
        suffix += 1
        file_number += 1

        variable_rec = record(
            "variable", suffix, trait["code"], trait["label"],
            "Source-specific combination of trait, method and scale: " + trait["label"] + ".",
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
        new_files.append((f"{file_number:02d}-{trait['code']}-variable.json", variable_rec))
        suffix += 1
        file_number += 1

        added.append({
            "trait": trait["code"],
            "label": trait["label"],
            "descriptor": trait["descriptor"],
            "name": trait["name"],
            "locator": evidence_locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": "ordinal",
            "allowed_values": trait["allowed"],
        })

    assert suffix == 105 and file_number == 105
    for name, obj in new_files:
        dump(PACK / "records" / name, obj)

    new_rel = [f"records/{name}" for name, _ in new_files]
    manifest["record_files"].extend(new_rel)
    dump(PACK / "manifest.json", manifest)

    for rel in new_rel:
        locks["files"][rel] = sha(PACK / rel)
    dump(locks_path, locks)

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 64, report["records_candidate"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-020 1997 evaluation descriptors 7.1.5-7.1.14 are grouped ordinal classes; printed thresholds are absent (7.1.5 bunch length, 7.1.7 berry pedicel length) or have gaps (7.1.9 must yield, 7.1.12 internode length, 7.1.13 berry set, 7.1.14 bunch weight). Do not interpolate classes or treat codes as linear measurements; record measured values alongside where taken.",
        "PACK-EXPAND-020 1997 descriptor 7.1.9 must yield requires berries without pedicels crushed and centrifuged at 3000 rpm; do not pool with uncentrifuged or other extraction methods. 7.1.6 skin thickness includes epidermis and hypodermis and relies on Fig. 21 (not reproduced); declare sectioning, device and sampling position.",
        "PACK-EXPAND-020 1997 descriptors 7.1.10 full maturity (maximum sugar content), 7.1.11 axillary shoots >2 cm averaged in the middle third near the trunk, and 7.1.13 berry set leave measurement/counting methods and denominators unstated; declare them. 7.1.8 hilum visibility leaves lighting and observer conditions unstated.",
        "Pre-existing 1997 pack records 01-16 carry source_release '2010' although the source release is 1997; preserved byte-unchanged in this append-only mission and noted for human review. New PACK-EXPAND-020 records use source_release '1997'.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-020 (2026-12-22) added 10 candidate evaluation descriptors from the IPGRI 1997 manual (descriptors 7.1.5-7.1.14); pre-existing records unchanged; see reports/pack-expansion-020/."
    )
    dump(PACK / "report.json", report)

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
        "before_distinct_trait_slugs": 16,
        "before_trait_records": 16,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 26,
        "after_trait_records": 26,
        "before_hashes": before_hashes,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Descriptors for grapevine (Vitis spp.)",
            "release": "1997",
            "sha256": SHA,
            "retrieved_via": "CGSPACE DSpace REST bitstream 23d2764b-dd2a-419e-b0b8-fd8ace0ed8c8 (item 10568/72784)",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-16 carry source_release '2010' although source release is 1997; left byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-020: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
