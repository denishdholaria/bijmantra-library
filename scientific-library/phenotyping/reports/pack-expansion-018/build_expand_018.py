#!/usr/bin/env python3
"""PACK-EXPAND-018: banana evaluation/yield descriptor completion.

Adds nine section-7 evaluation descriptors from the 1996 IPGRI/INIBAP/CIRAD
manual already carried as banana source 02:

  7.3  Planting to shooting [d]
  7.5  Ratoon crop cycle 2 [d]
  7.7  Pseudostem girth [cm]
  7.8  Height of following ratoon [cm]
  7.11 Number of fruits
  7.13 Fruit diameter [mm]
  7.14 Fruit weight [g]
  7.15 Number of living (functional) leaves at flowering
  7.16 Number of living (functional) leaves at harvest

Pre-existing 64 records are byte-unchanged. New records continue the pack ID
and file sequence (suffixes 65-100). Candidate status only; no scientific,
licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "banana" / "0.1.0"
RUN = "PACK-EXPAND-018 banana evaluation descriptors (agent)"
DATE = "2026-12-21"
START_COMMIT = "f97d12688461819c9051f461f39c767f0b17b45e"
MARKER = "PACK-EXPAND-018"
SOURCE_ID = "c3250000-0000-4000-8000-000000000002"
SHA = "ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c"
CITATION = "Descriptors for Banana (Musa spp.) (IPGRI/INIBAP/CIRAD 1996)"

SECTION7_ASSUMPTION = (
    "Section 7 requires the cycle under evaluation (7.1) and the number of "
    "plants evaluated (7.2) as context, and records mean and standard "
    "deviation; declare all three."
)

TRAITS = [
    dict(
        code="planting-to-shooting-1996",
        label="Planting to shooting (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.3",
        page="printed p.49",
        domains=["phenology"],
        scope={"taxon": "Musa spp.", "stage": "planting to shooting"},
        trait_definition=(
            "Days from planting until the emergence of the first bract "
            "(descriptor 7.3)."
        ),
        method_definition=(
            "Record the interval from planting until the first bract emerges "
            "and express it in days (descriptor 7.3)."
        ),
        procedure=(
            "Record the planting date and the date the first bract emerges; "
            "compute the elapsed days. Make observations per section 7 at "
            "harvest when the first ripe fruit develops on the bunch, and "
            "record mean and standard deviation."
        ),
        sampling_unit="plant (basis per study)",
        assumptions=[
            "The source states only the start (planting) and end (emergence of the first bract) events; declare the date source, planting-material type and whether only the plant crop is followed.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="integer",
        value_domain={
            "description": "Days from planting until the first bract emerges (minimum 0).",
            "minimum": 0,
        },
        unit="days",
    ),
    dict(
        code="ratoon-crop-cycle-1996",
        label="Ratoon crop cycle 2 (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.5",
        page="printed p.49",
        domains=["phenology"],
        scope={"taxon": "Musa spp.", "stage": "ratoon crop cycle 2"},
        trait_definition=(
            "Days between two successive harvests for ratoon crop cycle 2 "
            "(descriptor 7.5)."
        ),
        method_definition=(
            "Compute the number of days between two successive harvests for "
            "ratoon crop cycle 2 (descriptor 7.5)."
        ),
        procedure=(
            "For ratoon crop cycle 2, record the date of the preceding harvest "
            "and the date of the next harvest and compute the elapsed days. "
            "Record mean and standard deviation per section 7."
        ),
        sampling_unit="plant (basis per study)",
        assumptions=[
            "The source labels this ratoon crop cycle 2 and defines it as days between two successive harvests; do not pool it with the plant crop cycle (7.4) or with another ratoon cycle.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="integer",
        value_domain={
            "description": "Days between two successive harvests for ratoon crop cycle 2 (minimum 0).",
            "minimum": 0,
        },
        unit="days",
    ),
    dict(
        code="pseudostem-girth-1996",
        label="Pseudostem girth (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.7",
        page="printed p.49",
        domains=["morphology"],
        scope={
            "taxon": "Musa spp.",
            "stage": "evaluation at harvest",
            "anatomy": "pseudostem",
        },
        trait_definition=(
            "Pseudostem girth in cm measured 1 m from the base of the "
            "pseudostem (descriptor 7.7)."
        ),
        method_definition=(
            "Measure pseudostem girth in cm at 1 m from the base of the "
            "pseudostem (descriptor 7.7)."
        ),
        procedure=(
            "Measure the pseudostem girth in cm at a point 1 m from the base "
            "of the pseudostem; record mean and standard deviation per "
            "section 7."
        ),
        sampling_unit="pseudostem (basis per study)",
        assumptions=[
            "The source specifies only the 1 m height reference; declare whether the recorded value is circumference or diameter, the measuring device, and how the 1 m height is established.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="continuous",
        value_domain={
            "description": "Pseudostem girth at 1 m from the base of the pseudostem, in cm (minimum 0).",
            "minimum": 0,
        },
        unit="cm",
    ),
    dict(
        code="following-ratoon-height-1996",
        label="Height of following ratoon (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.8",
        page="printed p.49",
        domains=["morphology"],
        scope={
            "taxon": "Musa spp.",
            "stage": "evaluation at harvest",
            "anatomy": "pseudostem",
        },
        trait_definition=(
            "Height of the following ratoon in cm, measured from the base of "
            "the pseudostem to the last leaf axil (descriptor 7.8)."
        ),
        method_definition=(
            "Measure the height of the following ratoon in cm from the base "
            "of the pseudostem to the last leaf axil (descriptor 7.8)."
        ),
        procedure=(
            "On the following ratoon, measure from the base of the pseudostem "
            "to the last leaf axil and record the value in cm; record mean "
            "and standard deviation per section 7."
        ),
        sampling_unit="following ratoon (basis per study)",
        assumptions=[
            "The source does not define how the last leaf axil is identified or which ratoon sequence 'following' refers to; declare both.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="continuous",
        value_domain={
            "description": "Height from the base of the pseudostem to the last leaf axil on the following ratoon, in cm (minimum 0).",
            "minimum": 0,
        },
        unit="cm",
    ),
    dict(
        code="number-of-fruits-1996",
        label="Number of fruits (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.11",
        page="printed p.49",
        domains=["yield-components"],
        scope={
            "taxon": "Musa spp.",
            "stage": "harvest",
            "anatomy": "bunch",
        },
        trait_definition="Number of fruits on the bunch (descriptor 7.11).",
        method_definition=(
            "Count the number of fruits on the bunch (descriptor 7.11)."
        ),
        procedure=(
            "Count the fruits on the bunch and record the count; record mean "
            "and standard deviation per section 7."
        ),
        sampling_unit="bunch (bunch-level basis inferred from section 7; declare)",
        assumptions=[
            "The source gives the descriptor name only; bunch-level counting is inferred from the section 7 bunch context and must be declared, including how incomplete hands are treated.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="integer",
        value_domain={
            "description": "Number of fruits on the bunch (minimum 0).",
            "minimum": 0,
        },
        unit="fruits per bunch",
    ),
    dict(
        code="fruit-diameter-1996",
        label="Fruit diameter (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.13",
        page="printed p.49",
        domains=["morphology"],
        scope={
            "taxon": "Musa spp.",
            "stage": "harvest",
            "anatomy": "fruit",
        },
        trait_definition=(
            "Fruit diameter in mm recorded on the central external fruit of "
            "the middle hand (descriptor 7.13)."
        ),
        method_definition=(
            "Measure fruit diameter in mm on the central external fruit of "
            "the middle hand (descriptor 7.13)."
        ),
        procedure=(
            "Select the central external fruit of the middle hand, measure "
            "its diameter in mm and record mean and standard deviation per "
            "section 7."
        ),
        sampling_unit="central external fruit of the middle hand",
        assumptions=[
            "The source does not state the measurement axis (for example lateral versus ventral-dorsal) or the position along the fruit; declare both.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="continuous",
        value_domain={
            "description": "Fruit diameter of the central external fruit of the middle hand, in mm (minimum 0).",
            "minimum": 0,
        },
        unit="mm",
    ),
    dict(
        code="fruit-weight-1996",
        label="Fruit weight (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.14",
        page="printed p.50",
        domains=["yield-components"],
        scope={
            "taxon": "Musa spp.",
            "stage": "harvest",
            "anatomy": "fruit",
        },
        trait_definition=(
            "Average fruit weight in g, calculated by dividing the collective "
            "weight of the hands (cut from the peduncle) by the number of "
            "fruits (descriptor 7.14)."
        ),
        method_definition=(
            "Cut the hands from the peduncle, weigh them collectively in g, "
            "divide by the number of fruits, and record the average fruit "
            "weight in g (descriptor 7.14)."
        ),
        procedure=(
            "Cut the hands from the peduncle, record their collective weight "
            "in g and the number of fruits, then divide the collective weight "
            "of the hands by the number of fruits; record mean and standard "
            "deviation per section 7."
        ),
        sampling_unit="hand collective weight and fruit count per bunch",
        assumptions=[
            "The source prescribes a derived average, not individual fruit weights; declare the fresh/dry basis and whether peduncle or rachis tissue is excluded.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="continuous",
        value_domain={
            "description": "Average fruit weight from collective hand weight divided by fruit number, in g (minimum 0).",
            "minimum": 0,
        },
        unit="g",
    ),
    dict(
        code="living-leaves-at-flowering-1996",
        label="Number of living (functional) leaves at flowering (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.15",
        page="printed p.50",
        domains=["morphology"],
        scope={
            "taxon": "Musa spp.",
            "stage": "flowering",
            "anatomy": "leaf",
        },
        trait_definition=(
            "Number of living (functional) leaves on the plant at flowering "
            "(descriptor 7.15)."
        ),
        method_definition=(
            "Count the living (functional) leaves at flowering "
            "(descriptor 7.15)."
        ),
        procedure=(
            "At flowering, count the living (functional) leaves on the plant "
            "and record the count; record mean and standard deviation per "
            "section 7."
        ),
        sampling_unit="plant",
        assumptions=[
            "The source does not define 'living (functional)' (for example a green-area threshold) or whether the peduncle, bract or senescent leaves are counted; declare the counting rule.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="integer",
        value_domain={
            "description": "Number of living (functional) leaves at flowering (minimum 0).",
            "minimum": 0,
        },
        unit="leaves",
    ),
    dict(
        code="living-leaves-at-harvest-1996",
        label="Number of living (functional) leaves at harvest (banana, IPGRI/INIBAP descriptors)",
        descriptor="7.16",
        page="printed p.50",
        domains=["morphology"],
        scope={
            "taxon": "Musa spp.",
            "stage": "harvest",
            "anatomy": "leaf",
        },
        trait_definition=(
            "Number of living (functional) leaves on the plant at harvest "
            "(descriptor 7.16)."
        ),
        method_definition=(
            "Count the living (functional) leaves at harvest "
            "(descriptor 7.16)."
        ),
        procedure=(
            "At harvest, count the living (functional) leaves on the plant "
            "and record the count; record mean and standard deviation per "
            "section 7."
        ),
        sampling_unit="plant",
        assumptions=[
            "The source does not define 'living (functional)' (for example a green-area threshold) or whether the peduncle, bract or senescent leaves are counted; declare the counting rule.",
            SECTION7_ASSUMPTION,
        ],
        scale_type="integer",
        value_domain={
            "description": "Number of living (functional) leaves at harvest (minimum 0).",
            "minimum": 0,
        },
        unit="leaves",
    ),
]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(kind, suffix, namespace, code, label, definition, provenance, scope, details):
    return {
        "schema_version": "0.1.0",
        "id": f"c3250001-0000-4000-8000-{suffix:012d}",
        "version": 1,
        "kind": kind,
        "namespace": namespace,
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
    assert len(manifest["source_files"]) == 2
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    namespace = manifest["pack_id"]
    added = []
    new_files = []
    suffix = 65
    file_number = 65

    for trait in TRAITS:
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": (
                f"{CITATION}, descriptor {trait['descriptor']}, "
                f"{trait['page']}. PDF sha256 {SHA}."
            ),
            "source_release": "1996",
        }
        trait_rec = record(
            "trait", suffix, namespace, trait["code"], trait["label"],
            trait["trait_definition"], provenance, trait["scope"],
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
            "method", suffix, namespace, trait["code"], trait["label"],
            trait["method_definition"], provenance, trait["scope"],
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
            "scale", suffix, namespace, trait["code"], trait["label"],
            trait["trait_definition"], provenance, trait["scope"],
            {
                "scale_type": trait["scale_type"],
                "value_domain": trait["value_domain"],
                "unit": trait["unit"],
            },
        )
        new_files.append((f"{file_number:02d}-{trait['code']}-scale.json", scale_rec))
        scale_id = scale_rec["id"]
        suffix += 1
        file_number += 1

        variable_rec = record(
            "variable", suffix, namespace, trait["code"], trait["label"],
            "Source-specific combination of trait, method and scale: " + trait["label"] + ".",
            provenance, trait["scope"],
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
            "locator": provenance["evidence_locator"],
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
        })

    assert suffix == 101 and file_number == 101
    for name, obj in new_files:
        dump(PACK / "records" / name, obj)

    new_rel = [f"records/{name}" for name, _ in new_files]
    manifest["record_files"].extend(new_rel)
    dump(PACK / "manifest.json", manifest)

    for rel in new_rel:
        locks["files"][rel] = sha(PACK / rel)
    dump(locks_path, locks)

    report = load(PACK / "report.json")
    report["records_candidate"] = len(manifest["record_files"])
    report["sources_checked"] = len(manifest["source_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-018 1996 manual section 7 evaluation descriptors: the source requires the cycle under evaluation (7.1) and number of plants evaluated (7.2) as context, and mean/standard deviation; these are not traits and studies must declare them.",
        "1996 section 7 leaves several measurement definitions unstated: 'functional' leaf threshold for 7.15-7.16, measurement axis and position for fruit diameter 7.13, circumference versus diameter and device for pseudostem girth 7.7, landmark identification for following-ratoon height 7.8, and the counting unit for number of fruits 7.11.",
        "1996 descriptors 7.4, 7.6, 7.9, 7.10 and 7.12 duplicate concepts already in the 2010 key packet; they were not duplicated here. 7.1 and 7.2 are study metadata.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-018 (2026-12-21) added 9 candidate evaluation traits from "
          "the 1996 full manual (section 7, descriptors 7.3, 7.5, 7.7, 7.8, "
          "7.11, 7.13, 7.14, 7.15 and 7.16); pre-existing records unchanged; "
          "see reports/pack-expansion-018/."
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
        "crop": "banana",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 16,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 16 + len(TRAITS),
        "before_hashes": before_hashes,
        "added": added,
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-018: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
