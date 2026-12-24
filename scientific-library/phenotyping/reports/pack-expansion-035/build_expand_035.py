#!/usr/bin/env python3
"""PACK-EXPAND-035: bambara groundnut evaluation yield, dimension and quality descriptors.

Adds ten unused 2000 evaluation descriptors from the manual already carried as
bambara groundnut source 01:

  8.1.14  Number of days from planting to maturity [d]
  8.2.1   Pod length [mm]
  8.2.2   Pod width [mm]
  8.2.3   Shell thickness [1/100 mm]
  8.2.4   Shelling percentage [%]
  8.2.6   Number of seeds per pod
  8.2.8   Yield [g/m2]
  8.2.9   Seed length [mm]
  8.2.10  Seed width [mm]
  8.3.1   Protein content [% DW]

Pre-existing 104 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 105-144, 40 new
records). Candidate status only; no scientific, licence or publication
approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "bambara-groundnut" / "0.1.0"
RUN = "PACK-EXPAND-035 bambara groundnut evaluation yield, dimension and quality descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "10db5d748d67592c331e622d3d1766d451bc7aa2"
MARKER = "PACK-EXPAND-035"
NAMESPACE = "bm-bambara-wave3"
ID_PREFIX = "c3660001-0000-4000-8000-"
SOURCE_ID = "c3660000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/01-source.json"
SHA = "711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9"
CO_SHA = "94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe"
RELEASE = "2000 (revision of IBPGR/IITA/GTZ 1987)"
TAXON = "Vigna subterranea (L.) Verdc."
CITATION = (
    "Descriptors for bambara groundnut (Vigna subterranea) "
    "(IPGRI/IITA/BAMNET, 2000)"
)

TRAITS = [
    dict(
        code="days-planting-to-maturity-2000",
        label="Number of days from planting to maturity (bambara groundnut, descriptors 2000)",
        descriptor="8.1.14",
        name="Number of days from planting to maturity [d]",
        page="33",
        domains=["phenology"],
        scope={
            "anatomy": "whole plant (phenology)",
        },
        trait_definition=(
            "Number of days from planting to maturity in days [d] "
            "(evaluation descriptor 8.1.14); the source prints no maturity "
            "definition or method details."
        ),
        method_definition=(
            "Record the number of days from planting to maturity in days [d]; "
            "declare the maturity criterion, plant proportion, planting "
            "baseline and observation protocol (evaluation descriptor 8.1.14 "
            "prints none)."
        ),
        procedure=(
            "Record the number of days from planting to maturity; declare the "
            "planting baseline (sowing or emergence), maturity definition and "
            "plant proportion, assessment method, sample size and rounding "
            "(not printed for 8.1.14)."
        ),
        sampling_unit=(
            "days from planting to maturity (maturity criterion, sample size "
            "and assessment protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.1.14 prints only the name 'Number of days from planting to maturity [d]' with no method text, maturity definition, plant proportion threshold, planting or emergence baseline, sample size, assessment schedule or rounding rule; declare them.",
            "Continuous duration in days with definitional lower bound 0; the source prints no maximum or thresholds. Do not substitute another crop's maturity definition, a sowing-to-full-maturity definition or a calendar date without a declared conversion.",
            "Distinct from days from sowing to first flowering (7.2.1) and days from sowing to 50% flowering (7.2.2); do not merge phenological events.",
        ],
        unit="d",
        minimum=0,
        scale_description=(
            "Number of days from planting to maturity in days [d] "
            "(minimum 0; no maximum printed; maturity definition and method "
            "unstated)."
        ),
    ),
    dict(
        code="pod-length-2000",
        label="Pod length (bambara groundnut, descriptors 2000)",
        descriptor="8.2.1",
        name="Pod length [mm]",
        page="33",
        domains=["morphology"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "pod",
        },
        trait_definition=(
            "Pod length in mm, recorded within two months after harvest as "
            "the average length of 10 pods (evaluation descriptor 8.2.1)."
        ),
        method_definition=(
            "Within two months after harvest, measure pod length of 10 pods in "
            "mm and record the average; declare pod orientation and endpoints, "
            "instrument, hydration and rounding (evaluation descriptor 8.2.1)."
        ),
        procedure=(
            "Within two months after harvest, measure the length of 10 pods in "
            "mm and record the average; declare the pod axis and endpoints (for "
            "example base to tip or beak), instrument, pod maturity and "
            "hydration condition, pod selection rule and rounding."
        ),
        sampling_unit=(
            "10 pods within two months after harvest (pod selection and "
            "measurement protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.1 prints the timing (within two months after harvest), sample of 10 pods and average length in mm, but no pod axis or endpoints, whether the beak or shell is included, instrument, hydration or moisture condition, pod selection rule or rounding; declare them.",
            "Continuous length in mm with definitional lower bound 0; the source prints no maximum or thresholds.",
            "Distinct from pod width (8.2.2), shell thickness (8.2.3), pod shape (7.3.1) and seed length (8.2.9); do not substitute linear dimensions or derive volume or shape without declared geometry.",
        ],
        unit="mm",
        minimum=0,
        scale_description=(
            "Average pod length in mm over 10 pods recorded within two months "
            "after harvest (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="pod-width-2000",
        label="Pod width (bambara groundnut, descriptors 2000)",
        descriptor="8.2.2",
        name="Pod width [mm]",
        page="33",
        domains=["morphology"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "pod",
        },
        trait_definition=(
            "Pod width in mm, recorded within two months after harvest as the "
            "average width of 10 pods (evaluation descriptor 8.2.2)."
        ),
        method_definition=(
            "Within two months after harvest, measure pod width of 10 pods in "
            "mm and record the average; declare the width axis and widest "
            "point, instrument, hydration and rounding (evaluation descriptor "
            "8.2.2)."
        ),
        procedure=(
            "Within two months after harvest, measure the width of 10 pods in "
            "mm and record the average; declare the axis perpendicular to pod "
            "length, whether the widest point or another position is used, "
            "instrument, pod maturity and hydration condition, selection rule "
            "and rounding."
        ),
        sampling_unit=(
            "10 pods within two months after harvest (pod selection and "
            "measurement protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.2 prints the timing (within two months after harvest), sample of 10 pods and average width in mm, but no width axis or position on the pod, instrument, pod hydration or moisture condition, pod selection rule or rounding; declare them.",
            "Continuous length in mm with definitional lower bound 0; the source prints no maximum or thresholds.",
            "Distinct from pod length (8.2.1), shell thickness (8.2.3), pod shape (7.3.1) and seed width (8.2.10); do not treat pod width as pod length or infer volume without declared geometry.",
        ],
        unit="mm",
        minimum=0,
        scale_description=(
            "Average pod width in mm over 10 pods recorded within two months "
            "after harvest (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="shell-thickness-2000",
        label="Shell thickness (bambara groundnut, descriptors 2000)",
        descriptor="8.2.3",
        name="Shell thickness [1/100 mm]",
        page="33",
        domains=["morphology"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "pod shell",
        },
        trait_definition=(
            "Shell thickness in 1/100 mm, recorded within two months after "
            "harvest as the average thickness of 10 pods (evaluation "
            "descriptor 8.2.3). Unit preserved literally as printed "
            "[1/100 mm]."
        ),
        method_definition=(
            "Within two months after harvest, measure shell thickness of 10 "
            "pods in 1/100 mm and record the average; declare shell location "
            "and part, instrument, hydration and rounding (evaluation "
            "descriptor 8.2.3)."
        ),
        procedure=(
            "Within two months after harvest, measure the shell thickness of "
            "10 pods in units of 1/100 mm and record the average; declare "
            "whether thickness is measured at one or several shell positions, "
            "which pod wall or part is measured, instrument and scale unit, "
            "pod hydration or moisture condition, selection rule and rounding; "
            "do not convert 1/100 mm to mm or micrometres without a declared "
            "conversion."
        ),
        sampling_unit=(
            "10 pods within two months after harvest (shell measurement "
            "location, instrument and protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.3 prints heading unit '[1/100 mm]' and only 'recorded within two months after harvest; average thickness of 10 pods'; it prints no shell location or position, which shell wall or side, instrument, scale precision, pod hydration or moisture condition, selection rule or rounding; declare them.",
            "Continuous thickness in the literal printed unit 1/100 mm; 1/100 mm equals 10 micrometres, but no conversion is applied in the stored unit. Definitional lower bound 0; no maximum or thresholds printed.",
            "Distinct from pod length (8.2.1), pod width (8.2.2) and shelling percentage (8.2.4); do not substitute shell weight or thickness from another organ.",
        ],
        unit="1/100 mm",
        minimum=0,
        scale_description=(
            "Average shell thickness in the literal printed unit 1/100 mm "
            "over 10 pods recorded within two months after harvest (minimum 0; "
            "no maximum printed; unit not converted)."
        ),
    ),
    dict(
        code="shelling-percentage-2000",
        label="Shelling percentage (bambara groundnut, descriptors 2000)",
        descriptor="8.2.4",
        name="Shelling percentage [%]",
        page="33",
        domains=["yield-components"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "pod (shelling percentage; mature seed weight at 12% moisture content)",
        },
        trait_definition=(
            "Shelling percentage in percent, recorded within two months after "
            "harvest as the average percentage of 10 pods based on weight of "
            "mature seed at 12% moisture content (evaluation descriptor 8.2.4)."
        ),
        method_definition=(
            "Within two months after harvest, compute shelling percentage from "
            "10 pods based on weight of mature seed at 12% moisture content "
            "and record the average percentage; declare formula, denominator, "
            "moisture basis protocol and rounding (evaluation descriptor "
            "8.2.4)."
        ),
        procedure=(
            "Within two months after harvest, determine the weight of mature "
            "seed at 12% moisture content and record shelling percentage for "
            "10 pods, reporting the average percentage; declare the formula "
            "and numerator/denominator, whether the average of per-pod "
            "percentages or a ratio of pooled weights is used, shelling and "
            "cleaning method, the drying or moisture-adjustment protocol for "
            "the 12% basis, and rounding."
        ),
        sampling_unit=(
            "10 pods within two months after harvest, based on weight of "
            "mature seed at 12% moisture content (formula and moisture "
            "protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.4 prints recording timing (within two months after harvest), average of 10 pods, and 'based on weight of mature seed (at 12% moisture content)', but prints no formula, denominator (pod weight in shell), whether averages are ratios or means, shelling or cleaning procedure, moisture or drying protocol or rounding; declare them.",
            "Shelling percentage is a proportion with definitional bounds 0 to 100, but the source prints no numeric bounds, thresholds, cut-offs or reference moisture measurement method; the stored scale uses minimum 0 and no maximum rather than asserting an unprinted source limit.",
            "Distinct from 100-seed weight (8.2.7) and number of seeds per pod (8.2.6); do not substitute shelling percentages from another crop or treat shell weight as shelling percentage.",
        ],
        unit="%",
        minimum=0,
        scale_description=(
            "Average shelling percentage of 10 pods based on weight of mature "
            "seed at 12% moisture content, recorded within two months after "
            "harvest (minimum 0; no maximum printed; formula and moisture "
            "protocol unstated)."
        ),
    ),
    dict(
        code="seeds-per-pod-2000",
        label="Number of seeds per pod (bambara groundnut, descriptors 2000)",
        descriptor="8.2.6",
        name="Number of seeds per pod",
        page="33",
        domains=["yield-components"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "pod",
        },
        trait_definition=(
            "Average number of seeds per pod over 10 pods recorded within two "
            "months after harvest (evaluation descriptor 8.2.6)."
        ),
        method_definition=(
            "Within two months after harvest, count seeds in 10 pods and "
            "record the average number of seeds per pod; declare seed "
            "definition, pod selection, shelling method and rounding "
            "(evaluation descriptor 8.2.6)."
        ),
        procedure=(
            "Within two months after harvest, count the seeds in each of 10 "
            "pods and record the average number of seeds per pod; declare "
            "whether filled, aborted or damaged seeds are included, pod "
            "selection, shelling procedure and rounding."
        ),
        sampling_unit=(
            "10 pods recorded within two months after harvest (pod selection "
            "and seed definition unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.6 gives only 'average number of 10 pods recorded within two months after harvest'; it prints no pod selection, shelling method, seed definition (filled/aborted/immature) or rounding; declare them.",
            "Represented as a continuous minimum-0 scale because the reported value is a mean over pods; count-derived means may be fractional, so do not round or store as an integer unless a rounding rule is declared.",
            "Distinct from pods per plant (8.2.5), yield (8.2.8) and 100-seed weight (8.2.7); do not convert counts across units without a declared sample basis.",
        ],
        unit="seeds per pod",
        minimum=0,
        scale_description=(
            "Mean number of seeds per pod over 10 pods recorded within two "
            "months after harvest (minimum 0; count-derived continuous mean "
            "that may be fractional; no maximum printed)."
        ),
    ),
    dict(
        code="seed-yield-per-area-2000",
        label="Yield (bambara groundnut, descriptors 2000)",
        descriptor="8.2.8",
        name="Yield [g/m2]",
        page="33",
        domains=["yield-components"],
        scope={
            "anatomy": "seed (dried, per unit area)",
        },
        trait_definition=(
            "Yield in g/m2, recorded as weight of dried seed at 12% moisture "
            "content (evaluation descriptor 8.2.8). Unit preserved literally "
            "as printed [g/m2]."
        ),
        method_definition=(
            "Record yield as weight of dried seed at 12% moisture content in "
            "g/m2; declare harvest area and sampling frame, plot size, drying "
            "protocol, shelling status, cleaning and replication (evaluation "
            "descriptor 8.2.8)."
        ),
        procedure=(
            "Determine the weight of dried seed at 12% moisture content and "
            "express yield per square metre in literal units g/m2; declare "
            "harvest area and plot or sampling frame, number of plants or rows "
            "harvested, border or edge handling, drying or moisture-adjustment "
            "protocol for 12% moisture, shelling status (seed in shell or "
            "shelled), cleaning and impurity handling, replication and "
            "rounding."
        ),
        sampling_unit=(
            "weight of dried seed at 12% moisture content per unit area "
            "(harvest area, plot size, shelling status and sampling frame "
            "unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.8 prints only the heading 'Yield [g/m2]' and 'Weight of dried seed (at 12% moisture content)'; it prints no observation stage, harvest area or plot size, sampling frame, plant density, border or edge handling, drying method, shelling status (in-shell or shelled), cleaning or impurity handling, replication or rounding; declare them.",
            "Continuous yield in the literal printed unit g/m2; definitional lower bound 0; no maximum or thresholds printed. Do not silently convert g/m2 to kg/ha or another area basis.",
            "Distinct from 100-seed weight (8.2.7), number of seeds per pod (8.2.6), pods per plant (8.2.5) and shelling percentage (8.2.4); do not present per-plant yield or another crop's plot yield as this descriptor.",
        ],
        unit="g/m2",
        minimum=0,
        scale_description=(
            "Yield as weight of dried seed at 12% moisture content per square "
            "metre in the literal printed unit g/m2 (minimum 0; no maximum "
            "printed; harvest area and protocol unstated)."
        ),
    ),
    dict(
        code="seed-length-2000",
        label="Seed length (bambara groundnut, descriptors 2000)",
        descriptor="8.2.9",
        name="Seed length [mm]",
        page="34",
        domains=["morphology", "seed"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "seed",
        },
        trait_definition=(
            "Seed length in mm, recorded within two months after harvest as "
            "the average length of 10 seeds (evaluation descriptor 8.2.9)."
        ),
        method_definition=(
            "Within two months after harvest, measure seed length of 10 seeds "
            "in mm and record the average; declare seed axis and endpoints, "
            "instrument, hydration and rounding (evaluation descriptor 8.2.9)."
        ),
        procedure=(
            "Within two months after harvest, measure the length of 10 seeds "
            "in mm and record the average; declare the seed axis and "
            "endpoints, whether hilum or radicle orientation is fixed, "
            "instrument, seed hydration or moisture condition, selection rule "
            "and rounding."
        ),
        sampling_unit=(
            "10 seeds within two months after harvest (seed selection and "
            "orientation protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.9 prints timing (within two months after harvest), sample of 10 seeds and average length in mm, but no seed axis or endpoints, hilum orientation, instrument, hydration or moisture condition, selection rule or rounding; declare them.",
            "Continuous length in mm with definitional lower bound 0; the source prints no maximum or thresholds.",
            "Distinct from seed width (8.2.10), pod length (8.2.1), seed shape (7.4.1) and 100-seed weight (8.2.7); do not substitute width or weight for length or derive volume without declared geometry.",
        ],
        unit="mm",
        minimum=0,
        scale_description=(
            "Average seed length in mm over 10 seeds recorded within two "
            "months after harvest (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="seed-width-2000",
        label="Seed width (bambara groundnut, descriptors 2000)",
        descriptor="8.2.10",
        name="Seed width [mm]",
        page="34",
        domains=["morphology", "seed"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "seed",
        },
        trait_definition=(
            "Seed width in mm, recorded within two months after harvest as the "
            "average width of 10 seeds (evaluation descriptor 8.2.10)."
        ),
        method_definition=(
            "Within two months after harvest, measure seed width of 10 seeds "
            "in mm and record the average; declare the width axis and widest "
            "point, instrument, hydration and rounding (evaluation descriptor "
            "8.2.10)."
        ),
        procedure=(
            "Within two months after harvest, measure the width of 10 seeds in "
            "mm and record the average; declare the axis perpendicular to seed "
            "length, whether the widest point or another position is used, "
            "hilum orientation, instrument, seed hydration or moisture "
            "condition, selection rule and rounding."
        ),
        sampling_unit=(
            "10 seeds within two months after harvest (seed selection and "
            "orientation protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.10 prints timing (within two months after harvest), sample of 10 seeds and average width in mm, but no seed width axis or position, hilum orientation, instrument, hydration or moisture condition, selection rule or rounding; declare them.",
            "Continuous length in mm with definitional lower bound 0; the source prints no maximum or thresholds.",
            "Distinct from seed length (8.2.9), pod width (8.2.2), seed shape (7.4.1) and 100-seed weight (8.2.7); do not substitute length or weight for width or derive volume without declared geometry.",
        ],
        unit="mm",
        minimum=0,
        scale_description=(
            "Average seed width in mm over 10 seeds recorded within two months "
            "after harvest (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="protein-content-2000",
        label="Protein content (bambara groundnut, descriptors 2000)",
        descriptor="8.3.1",
        name="Protein content [% DW]",
        page="34",
        domains=["quality", "seed"],
        scope={
            "anatomy": "seed",
        },
        trait_definition=(
            "Protein content in percent dry weight, unit as printed [% DW] "
            "(evaluation descriptor 8.3.1); the source prints no analytical "
            "method or sample details."
        ),
        method_definition=(
            "Estimate seed protein content in % DW using a declared analytical "
            "method and sample protocol; no assay, conversion factor or stage "
            "is printed in evaluation descriptor 8.3.1."
        ),
        procedure=(
            "Estimate seed protein content in % DW using a declared analytical "
            "method and record the result; declare the seed sample and "
            "preparation, assay method (for example nitrogen determination and "
            "conversion factor), dry-weight determination, replication and "
            "rounding (not printed for 8.3.1)."
        ),
        sampling_unit=(
            "seed sample (sampling, preparation and laboratory protocol "
            "unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.3.1 prints only the heading 'Protein content [% DW]' with no analytical method, nitrogen conversion factor, sample preparation, sample size, replication, moisture or dry-weight determination or observation stage; declare them.",
            "Unit is literal printed % DW (percent dry weight); continuous minimum 0 with no maximum printed. Do not substitute fresh-weight %, g/100g or nitrogen percentage without a declared conversion.",
            "Distinct from fat content (8.3.2), carbohydrate content (8.3.3) and yield components; do not infer a standard chemical assay or reference method from the heading.",
        ],
        unit="% DW",
        minimum=0,
        scale_description=(
            "Seed protein content in percent dry weight (% DW) (minimum 0; no "
            "maximum printed; analytical method unstated)."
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
    assert SHA in source_meta["evidence_locator"]
    assert source_meta["release"] == RELEASE
    assert source_meta["licence_status"] == "unverified"
    assert source_meta["redistribution_allowed"] is False

    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 104, report["records_candidate"]
    assert report["coverage_domains"] == [
        "morphology", "phenology", "seed", "quality", "roots", "nutrient",
        "yield-components",
    ]
    for trait in TRAITS:
        for domain in trait["domains"]:
            assert domain in report["coverage_domains"], domain

    added = []
    new_files = []
    suffix = 105
    file_number = 105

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
            "source_release": RELEASE,
        }
        scope = {"taxon": TAXON}
        scope.update(trait["scope"])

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

        domain = {
            "description": trait["scale_description"],
            "minimum": trait["minimum"],
        }
        if "maximum" in trait:
            domain["maximum"] = trait["maximum"]
        scale_details = {
            "scale_type": "continuous",
            "value_domain": domain,
            "unit": trait["unit"],
        }
        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            scale_details,
        )
        new_files.append((f"{file_number}-{trait['code']}-scale.json", scale_rec))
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
        new_files.append((f"{file_number}-{trait['code']}-variable.json", variable_rec))
        suffix += 1
        file_number += 1

        entry = {
            "trait": trait["code"],
            "label": trait["label"],
            "descriptor": trait["descriptor"],
            "name": trait["name"],
            "locator": evidence_locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": "continuous",
            "unit": trait["unit"],
            "minimum": trait["minimum"],
        }
        if "maximum" in trait:
            entry["maximum"] = trait["maximum"]
        added.append(entry)

    assert suffix == 145 and file_number == 145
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

    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-035 adds ten unused 2000 bambara groundnut evaluation descriptors (8.1.14 Number of days from planting to maturity [d]; 8.2.1 Pod length [mm]; 8.2.2 Pod width [mm]; 8.2.3 Shell thickness [1/100 mm]; 8.2.4 Shelling percentage [%]; 8.2.6 Number of seeds per pod; 8.2.8 Yield [g/m2]; 8.2.9 Seed length [mm]; 8.2.10 Seed width [mm]; 8.3.1 Protein content [% DW]) as 40 candidate records (suffixes/files 105-144); the pack now has 36 trait slugs / 144 records. Pre-existing 104 records are byte-unchanged.",
        "PACK-EXPAND-035 scale semantics: all ten scales are continuous. Units preserved literally as printed: 8.1.14 d; 8.2.1/8.2.2/8.2.9/8.2.10 mm; 8.2.3 '1/100 mm' (not converted to mm or micrometres); 8.2.4 '%' (proportion semantics 0-100 noted in method assumptions, but source prints no bounds; stored scale minimum 0 with no maximum); 8.2.6 'seeds per pod' (count-derived continuous mean that may be fractional; do not round unless declared); 8.2.8 'g/m2' (do not silently convert to kg/ha); 8.3.1 '% DW'. All have definitional minimum 0.",
        "PACK-EXPAND-035 not-printed methods and timing: 8.1.14 prints only its title with no maturity definition, plant proportion, planting/emergence baseline, sample size or method; 8.2.1-8.2.4 and 8.2.6 print 'within two months after harvest' and averages of 10 pods with no instrument, axis/endpoints, shell position, formula/denominator, moisture protocol, seed definition or rounding; 8.2.9/8.2.10 print within two months after harvest and average of 10 seeds with no axis/endpoints, hilum orientation, instrument, hydration or rounding; 8.2.8 prints only 'Weight of dried seed (at 12% moisture content)' with no harvest area/plot size, sampling frame, drying method, shelling status, cleaning or replication; 8.3.1 prints only its heading with no analytical method, conversion factor, sample preparation, dry-weight determination or stage. Declare protocols per study.",
        "PACK-EXPAND-035 CO_366 lookup: local workbook scientific-library/resources/CO_366.xlsx (sha256 94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe; 163 data rows) inspected on 2026-12-24; no mapping accepted. Candidate variables found but all require human verification: 8.1.14 CO_366:0000176 Mat_DT_day and CO_366:0000349 DMat_Ct_Day (sowing/emergence to maturity or full maturity differs from planting to maturity; no stated proportion); 8.2.1 CO_366:0000212 PLng_M_mm; 8.2.2 CO_366:0000215 PWid_M_mm; 8.2.3 CO_366:0000247 ShellThk_M_um (unit um vs source 1/100 mm; method text says average width rather than thickness); 8.2.4 CO_366:0000336 Shell_Cp_Pct and CO_366:0000021 PShelling_Cp_pct (stage Harvest/Post-Harvest and naming differ; method typo in workbook); 8.2.6 CO_366:0000239 PSdN_Cp_sd (generic method without 10-pod sampling or timing); 8.2.8 CO_366:0000187 SdYAdjW_Cp_gm2 and CO_366:0000193 SdYAdjW_Cp_kgha (adjusted-weight basis, Harvest stage, per area or plant wording; kg/ha unit conversion) with fresh-weight yield variables as non-matches; 8.2.9 CO_366:0000218 SdLng_M_mm and 8.2.10 CO_366:0000221 SdWid_M_mm (workbook method descriptions swap length/width wording); 8.3.1 CO_366:0000027 SdProt_M_pct (unit % vs source % DW; method only says standard chemical method). No candidate for remaining descriptors was needed; all ten are candidate-only cross-references.",
        "PACK-EXPAND-035 append-only metadata: all 104 pre-existing records, earlier lock values and source 01 remain byte-unchanged (source 01 retains its legacy release metadata; PDF SHA-256 711190... matches the 2000 manual revision). New 035 records use local_code token '-2000-', source_release '2000 (revision of IBPGR/IITA/GTZ 1987)', accessed_date 2026-12-24 and full PDF SHA-256 locators; no new source file was added. Remaining manual descriptors include 7.1.5 photoperiodic reaction type, 7.2.3 banner length, 7.2.4 dark pigmentation on wings and banner, 7.4.2.2/7.4.2.3 seed colour/pattern subgroups, 8.3.2 fat content, 8.3.3 carbohydrate content, 9.1/9.2 abiotic stress susceptibility and the multi-state/marker sections; not started here (8.2.5 pods per plant was already encoded at suffix 61).",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-035 (2026-12-24) added 10 candidate bambara groundnut evaluation descriptors (8.1.14, 8.2.1-8.2.4, 8.2.6, 8.2.8-8.2.10, 8.3.1) from the 2000 manual; pre-existing 104 records unchanged; bambara groundnut now has 36 trait slugs / 144 records; see reports/pack-expansion-035/."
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
            "direct_to_main": True,
        },
        "crop": "bambara-groundnut",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 26,
        "before_trait_records": 26,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 36,
        "after_trait_records": 36,
        "before_hashes": before_hashes,
        "source_file_sha256": source_before_hash,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Descriptors for bambara groundnut (Vigna subterranea)",
            "publisher": "International Plant Genetic Resources Institute (IPGRI); International Institute of Tropical Agriculture (IITA); International Bambara Groundnut Network (BAMNET)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local copy re-verified 2026-12-24 against source 01 recorded SHA-256 (CGSPACE item 10568/72704)",
            "url": "https://hdl.handle.net/10568/72704",
            "sha_match": True,
        },
        "co_workbook": {
            "path": "scientific-library/resources/CO_366.xlsx",
            "sha256": CO_SHA,
            "data_rows": 163,
        },
        "pre_existing_metadata_note": "Records 01-16 (initial pack) use source_release '2000' and short locators without a PDF SHA; records 17-64 (PACK-EXPAND-001) use source_release '2000 (revision of IBPGR/IITA/GTZ 1987)' and truncated PDF SHA locators; records 65-104 (PACK-EXPAND-022) use that same release, full PDF SHA-256 locators and accessed_date 2026-12-22; all 104 remain byte-unchanged. PACK-EXPAND-035 records (105-144) use local_code '-2000-', source_release '2000 (revision of IBPGR/IITA/GTZ 1987)', accessed_date 2026-12-24 and full PDF SHA-256 locators; source 01 remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-035: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
