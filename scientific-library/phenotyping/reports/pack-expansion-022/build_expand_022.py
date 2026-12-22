#!/usr/bin/env python3
"""PACK-EXPAND-022: bambara groundnut vegetative evaluation descriptors.

Adds ten unused evaluation descriptors from the 2000 IPGRI/IITA/BAMNET manual
already carried as bambara-groundnut source 01:

  8.1.1   Peduncle length [mm]
  8.1.2   Number of flowers per peduncle
  8.1.3   Number of leaves
  8.1.4   Terminal leaflet length [mm]
  8.1.5   Terminal leaflet width [mm]
  8.1.6   Petiole length [mm]
  8.1.10  Internode length [mm]
  8.1.11  Number of nodes per stem
  8.1.12  Number of branches per stem
  8.1.13  Number of stems per plant

All source descriptors report averages; count-derived averages are represented
as continuous minimum-0 scales so fractional means are not forced to integers.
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
PACK = PHENO / "crops" / "bambara-groundnut" / "0.1.0"
RUN = "PACK-EXPAND-022 bambara groundnut evaluation descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "8e1ea742b502c4b3b84c6700ad95f2af7bdb1be2"
MARKER = "PACK-EXPAND-022"
NAMESPACE = "bm-bambara-wave3"
ID_PREFIX = "c3660001-0000-4000-8000-"
SOURCE_ID = "c3660000-0000-4000-8000-000000000001"
SHA = "711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9"
RELEASE = "2000 (revision of IBPGR/IITA/GTZ 1987)"
CITATION = (
    "Descriptors for bambara groundnut (Vigna subterranea) "
    "(IPGRI/IITA/BAMNET, 2000)"
)

TRAITS = [
    dict(
        code="peduncle-length-2000",
        label="Peduncle length (bambara groundnut, descriptors 2000)",
        descriptor="8.1.1",
        name="Peduncle length [mm]",
        page="32",
        domains=["morphology"],
        scope={"stage": "open flower", "anatomy": "peduncle"},
        trait_definition=(
            "Peduncle length in mm recorded at the stage of open flower as the "
            "average length of two peduncles from five healthy plants "
            "(evaluation descriptor 8.1.1)."
        ),
        method_definition=(
            "At the stage of open flower, measure two peduncles on each of "
            "five healthy plants in mm and average the ten peduncles "
            "(evaluation descriptor 8.1.1)."
        ),
        procedure=(
            "At open flower, measure the length of two peduncles on each of "
            "five healthy plants in mm and record the mean of the ten "
            "peduncles."
        ),
        sampling_unit="10 peduncles (two from each of five healthy plants), open flower",
        assumptions=[
            "Descriptor 8.1.1 states two peduncles of five healthy plants; descriptor 8.1.2 confirms that these are the 10 peduncles used. The source does not state peduncle selection position, measurement endpoints, instrument or rounding; declare them.",
            "Open-flower timing can span dates; declare the scoring date, flower-opening criterion and whether border plants were excluded.",
            "The reported value is a continuous mean length in mm; declare the summary statistic and precision, and do not convert to a class without a declared rule.",
        ],
        unit="mm",
        scale_description=(
            "Mean peduncle length in mm over two peduncles from each of five "
            "healthy plants at open flower (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="flowers-per-peduncle-2000",
        label="Number of flowers per peduncle (bambara groundnut, descriptors 2000)",
        descriptor="8.1.2",
        name="Number of flowers per peduncle",
        page="32",
        domains=["morphology"],
        scope={"stage": "open flower", "anatomy": "peduncle"},
        trait_definition=(
            "Average number of flowers per peduncle over the 10 peduncles "
            "used in descriptor 8.1.1 at open flower (evaluation descriptor "
            "8.1.2)."
        ),
        method_definition=(
            "Count flowers on the 10 peduncles at open flower that were used "
            "in descriptor 8.1.1 and average (evaluation descriptor 8.1.2)."
        ),
        procedure=(
            "At open flower, count the flowers on each of the 10 peduncles "
            "measured in descriptor 8.1.1 and record the mean number of "
            "flowers per peduncle."
        ),
        sampling_unit="10 peduncles (the sample used in descriptor 8.1.1), open flower",
        assumptions=[
            "Descriptor 8.1.2 is defined only as the average of the 10 peduncles used in 8.1.1; declare the open-flower scoring date, plant/plot selection and whether all 10 peduncles could be scored.",
            "The source does not define which flower structures count (open flowers versus buds or aborted flowers) or a counting method; declare the counting rule and timing.",
            "The source reports an average across peduncles, so the count-derived mean can be fractional; declare precision/rounding and do not treat it as an integer per-peduncle count without a declared rounding rule.",
        ],
        unit="flowers per peduncle",
        scale_description=(
            "Mean number of flowers per peduncle over the 10 peduncles used in "
            "descriptor 8.1.1 (minimum 0; count-derived continuous mean that "
            "may be fractional)."
        ),
    ),
    dict(
        code="number-of-leaves-2000",
        label="Number of leaves (bambara groundnut, descriptors 2000)",
        descriptor="8.1.3",
        name="Number of leaves",
        page="32",
        domains=["morphology"],
        scope={"stage": "two weeks after first flowering", "anatomy": "leaf"},
        trait_definition=(
            "Average number of leaves per plant over 10 plants recorded two "
            "weeks after first flowering (evaluation descriptor 8.1.3)."
        ),
        method_definition=(
            "Two weeks after first flowering, count leaves on 10 plants and "
            "record the average number of leaves (evaluation descriptor "
            "8.1.3)."
        ),
        procedure=(
            "Two weeks after first flowering, count the leaves on each of 10 "
            "plants and record the average number of leaves per plant."
        ),
        sampling_unit="10 plants, two weeks after first flowering",
        assumptions=[
            "Descriptor 8.1.3 gives an average number of 10 plants but does not state whether all leaves, fully expanded leaves or only green/functional leaves are counted, and does not clarify whether leaves or leaflets are the counting unit; declare the counting rule.",
            "The reference event is first flowering and the observation is two weeks later; declare how first flowering was determined, the observation date and whether border plants were excluded.",
            "The source reports an average across plants, so the count-derived mean can be fractional; declare precision/rounding and do not treat it as an integer count without a declared rounding rule.",
        ],
        unit="leaves per plant",
        scale_description=(
            "Mean number of leaves per plant over 10 plants two weeks after "
            "first flowering (minimum 0; count-derived continuous mean that "
            "may be fractional)."
        ),
    ),
    dict(
        code="terminal-leaflet-length-2000",
        label="Terminal leaflet length (bambara groundnut, descriptors 2000)",
        descriptor="8.1.4",
        name="Terminal leaflet length [mm]",
        page="32",
        domains=["morphology"],
        scope={"stage": "10 weeks after planting", "anatomy": "leaflet"},
        trait_definition=(
            "Terminal leaflet length in mm recorded 10 weeks after planting as "
            "the average length of three leaves at the fourth node of five "
            "healthy plants (evaluation descriptor 8.1.4)."
        ),
        method_definition=(
            "At 10 weeks after planting, measure the terminal leaflet length "
            "in mm on three leaves at the fourth node of five healthy plants "
            "and average (evaluation descriptor 8.1.4)."
        ),
        procedure=(
            "At 10 weeks after planting, measure the terminal leaflet length "
            "in mm for three leaves at the fourth node from five healthy "
            "plants and record the average."
        ),
        sampling_unit="three leaves at the fourth node of five healthy plants (whether three per plant is unstated), 10 weeks after planting",
        assumptions=[
            "Descriptor 8.1.4 says 'average length of three leaves at the fourth node of five healthy plants' without specifying whether three leaves were measured per plant (15 total) or another sampling design; declare the sampling design explicitly.",
            "The source does not define node counting direction (from base or apex), which terminal leaflet is measured, whether the leaf must be fully expanded, or measurement endpoints and instrument; declare each.",
            "Record the continuous mean in mm; declare rounding/precision and whether the sample included border plants.",
        ],
        unit="mm",
        scale_description=(
            "Mean terminal leaflet length in mm over three leaves at the "
            "fourth node of five healthy plants at 10 weeks after planting "
            "(minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="terminal-leaflet-width-2000",
        label="Terminal leaflet width (bambara groundnut, descriptors 2000)",
        descriptor="8.1.5",
        name="Terminal leaflet width [mm]",
        page="32",
        domains=["morphology"],
        scope={"stage": "10 weeks after planting", "anatomy": "leaflet"},
        trait_definition=(
            "Terminal leaflet width in mm recorded 10 weeks after planting as "
            "the average width of three leaves at the fourth node of five "
            "healthy plants (evaluation descriptor 8.1.5)."
        ),
        method_definition=(
            "At 10 weeks after planting, measure the terminal leaflet width in "
            "mm on three leaves at the fourth node of five healthy plants and "
            "average (evaluation descriptor 8.1.5)."
        ),
        procedure=(
            "At 10 weeks after planting, measure the terminal leaflet width in "
            "mm for three leaves at the fourth node from five healthy plants "
            "and record the average."
        ),
        sampling_unit="three leaves at the fourth node of five healthy plants (whether three per plant is unstated), 10 weeks after planting",
        assumptions=[
            "Descriptor 8.1.5 says 'average width of three leaves at the fourth node of five healthy plants' without specifying whether three leaves were measured per plant (15 total) or another sampling design; declare the sampling design explicitly.",
            "The source does not define the width axis or endpoints (for example widest point perpendicular to the midrib), which terminal leaflet is measured, whether the leaf must be fully expanded, or measurement instrument; declare each.",
            "Record the continuous mean in mm; declare rounding/precision and whether the sample included border plants.",
        ],
        unit="mm",
        scale_description=(
            "Mean terminal leaflet width in mm over three leaves at the "
            "fourth node of five healthy plants at 10 weeks after planting "
            "(minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="petiole-length-2000",
        label="Petiole length (bambara groundnut, descriptors 2000)",
        descriptor="8.1.6",
        name="Petiole length [mm]",
        page="32",
        domains=["morphology"],
        scope={"stage": "10 weeks after planting", "anatomy": "petiole"},
        trait_definition=(
            "Petiole length in mm recorded 10 weeks after planting as the "
            "average length of three leaves at the fourth node of five "
            "healthy plants (evaluation descriptor 8.1.6)."
        ),
        method_definition=(
            "At 10 weeks after planting, measure the petiole length in mm on "
            "three leaves at the fourth node of five healthy plants and "
            "average (evaluation descriptor 8.1.6)."
        ),
        procedure=(
            "At 10 weeks after planting, measure the petiole length in mm for "
            "three leaves at the fourth node from five healthy plants and "
            "record the average."
        ),
        sampling_unit="three leaves at the fourth node of five healthy plants (whether three per plant is unstated), 10 weeks after planting",
        assumptions=[
            "Descriptor 8.1.6 gives the same wording as 8.1.4/8.1.5 ('average length of three leaves at the fourth node of five healthy plants') and does not specify whether three petioles were measured per plant (15 total) or another sampling design; declare the sampling design explicitly.",
            "The source does not define petiole endpoints (stem attachment to leaflet or rachis junction), whether the petiolule/rachis is included, which leaf is selected, or the measuring instrument; declare each.",
            "Record the continuous mean in mm; declare rounding/precision, node counting direction and whether border plants were excluded.",
        ],
        unit="mm",
        scale_description=(
            "Mean petiole length in mm over three leaves at the fourth node of "
            "five healthy plants at 10 weeks after planting (minimum 0; no "
            "maximum printed)."
        ),
    ),
    dict(
        code="internode-length-2000",
        label="Internode length (bambara groundnut, descriptors 2000)",
        descriptor="8.1.10",
        name="Internode length [mm]",
        page="33",
        domains=["morphology"],
        scope={"stage": "10 weeks after planting", "anatomy": "stem"},
        trait_definition=(
            "Internode length in mm recorded 10 weeks after planting as the "
            "average length of the fourth internode of the three longest "
            "stems of five healthy plants (evaluation descriptor 8.1.10)."
        ),
        method_definition=(
            "At 10 weeks after planting, measure the fourth internode length "
            "in mm on the three longest stems of five healthy plants and "
            "average (evaluation descriptor 8.1.10)."
        ),
        procedure=(
            "At 10 weeks after planting, identify the three longest stems "
            "among five healthy plants, measure the fourth internode of each "
            "in mm and record the average."
        ),
        sampling_unit="three longest stems of five healthy plants, fourth internode, 10 weeks after planting",
        assumptions=[
            "Descriptor 8.1.10 says 'average length of fourth internode of three longest stems of five healthy plants' without stating whether the three longest stems were selected per plant or across the five plants; declare the selection design and how stem length was ranked.",
            "The source does not define whether the fourth internode is counted from the stem base or apex, the internode endpoints, whether border plants were excluded, or instrument/rounding; declare each.",
            "Record the continuous mean in mm and declare precision; do not pool with internode measurements at other nodes or stages.",
        ],
        unit="mm",
        scale_description=(
            "Mean fourth-internode length in mm over the three longest stems "
            "of five healthy plants at 10 weeks after planting (minimum 0; no "
            "maximum printed)."
        ),
    ),
    dict(
        code="nodes-per-stem-2000",
        label="Number of nodes per stem (bambara groundnut, descriptors 2000)",
        descriptor="8.1.11",
        name="Number of nodes per stem",
        page="33",
        domains=["morphology"],
        scope={"stage": "at harvest", "anatomy": "stem"},
        trait_definition=(
            "Average number of nodes per stem recorded at harvest over three "
            "stems of five healthy plants (evaluation descriptor 8.1.11)."
        ),
        method_definition=(
            "At harvest, count nodes on three stems of five healthy plants and "
            "record the average number of nodes per stem (evaluation "
            "descriptor 8.1.11)."
        ),
        procedure=(
            "At harvest, count nodes on each of three stems from five healthy "
            "plants and record the average number of nodes per stem."
        ),
        sampling_unit="three stems of five healthy plants, at harvest",
        assumptions=[
            "Descriptor 8.1.11 says 'average number of three stems of five healthy plants' without stating whether three stems were sampled per plant or across the five plants; declare the stem sampling design and selection criteria.",
            "The source does not define a node (including basal/cotyledonary nodes or damaged nodes), main versus lateral stems, or whether border plants were excluded; declare the counting rule and plant selection.",
            "The source reports an average across stems, so the count-derived mean can be fractional; declare precision/rounding and do not treat it as an integer count without a declared rounding rule.",
        ],
        unit="nodes per stem",
        scale_description=(
            "Mean number of nodes per stem over three stems of five healthy "
            "plants at harvest (minimum 0; count-derived continuous mean that "
            "may be fractional)."
        ),
    ),
    dict(
        code="branches-per-stem-2000",
        label="Number of branches per stem (bambara groundnut, descriptors 2000)",
        descriptor="8.1.12",
        name="Number of branches per stem",
        page="33",
        domains=["morphology"],
        scope={"stage": "at harvest", "anatomy": "stem"},
        trait_definition=(
            "Average number of branches per stem recorded at harvest over "
            "three stems of five healthy plants (evaluation descriptor 8.1.12)."
        ),
        method_definition=(
            "At harvest, count branches on three stems of five healthy plants "
            "and record the average number of branches per stem (evaluation "
            "descriptor 8.1.12)."
        ),
        procedure=(
            "At harvest, count branches on each of three stems from five "
            "healthy plants and record the average number of branches per stem."
        ),
        sampling_unit="three stems of five healthy plants, at harvest",
        assumptions=[
            "Descriptor 8.1.12 says 'average number of three stems of five healthy plants' without stating whether three stems were sampled per plant or across the five plants; declare the stem sampling design and selection criteria.",
            "The source does not define what constitutes a branch (branch order, minimum length, inclusion of reproductive or damaged branches) or whether branches are counted on the main stem or every sampled stem; declare the counting rule.",
            "The source reports an average across stems, so the count-derived mean can be fractional; declare precision/rounding and do not treat it as an integer count without a declared rounding rule.",
        ],
        unit="branches per stem",
        scale_description=(
            "Mean number of branches per stem over three stems of five healthy "
            "plants at harvest (minimum 0; count-derived continuous mean that "
            "may be fractional)."
        ),
    ),
    dict(
        code="stems-per-plant-2000",
        label="Number of stems per plant (bambara groundnut, descriptors 2000)",
        descriptor="8.1.13",
        name="Number of stems per plant",
        page="33",
        domains=["morphology"],
        scope={"stage": "at harvest", "anatomy": "stem"},
        trait_definition=(
            "Average number of stems per plant recorded at harvest as the "
            "average over five healthy plants (evaluation descriptor 8.1.13)."
        ),
        method_definition=(
            "At harvest, count stems on each of five healthy plants and record "
            "the average number of stems per plant (evaluation descriptor "
            "8.1.13)."
        ),
        procedure=(
            "At harvest, count the stems on each of five healthy plants and "
            "record the average number of stems per plant."
        ),
        sampling_unit="five healthy plants, at harvest",
        assumptions=[
            "Descriptor 8.1.13 says 'average number of five healthy plants' but does not define a stem (main stem versus lateral branches, whether stems must be viable or reproductive), plant selection or harvest timing; declare all of these.",
            "The source gives no rule for excluding damaged stems or border plants; declare exclusions and scoring date.",
            "The source reports an average across plants, so the count-derived mean can be fractional; declare precision/rounding. Keep distinct from branches per stem (8.1.12) and nodes per stem (8.1.11).",
        ],
        unit="stems per plant",
        scale_description=(
            "Mean number of stems per plant over five healthy plants at "
            "harvest (minimum 0; count-derived continuous mean that may be "
            "fractional)."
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
        locator = (
            f"{CITATION}, evaluation descriptor {trait['descriptor']} "
            f"{trait['name']}, printed p.{trait['page']}."
            f" PDF sha256 {SHA}."
        )
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": locator,
            "source_release": RELEASE,
        }
        scope = {"taxon": "Vigna subterranea (L.) Verdc."}
        scope.update(trait["scope"])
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
                "scale_type": "continuous",
                "value_domain": {
                    "description": trait["scale_description"],
                    "minimum": 0,
                },
                "unit": trait["unit"],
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
            "locator": locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": "continuous",
            "unit": trait["unit"],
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
    assert report["coverage_domains"] == [
        "morphology", "phenology", "seed", "quality", "roots", "nutrient",
        "yield-components",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-022 evaluation descriptors 8.1.1-8.1.6 and 8.1.10-8.1.13 report averages. Count-derived means (flowers per peduncle, leaves, nodes, branches, stems) are therefore represented as continuous minimum-0 scales that may be fractional; do not round or store as integers unless a rounding rule is declared. Length means are mm and continuous.",
        "PACK-EXPAND-022 sampling designs are underspecified in the source: 8.1.1/8.1.2 give two peduncles on five healthy plants (10 peduncles total); 8.1.3 gives an average of 10 plants but no leaf-counting rule; 8.1.4-8.1.6 give three leaves at the fourth node of five healthy plants without stating whether three per plant; 8.1.10 gives the fourth internode of three longest stems of five healthy plants without plant-level selection rules; 8.1.11/8.1.12 give three stems of five healthy plants without sampling design or branch/node definition; 8.1.13 gives five healthy plants without a stem definition. Declare protocols per study.",
        "PACK-EXPAND-022 source records no measurement instruments, rounding, border-plant exclusion, node-counting direction or endpoint conventions for these descriptors; declare them. Stems per plant (8.1.13), branches per stem (8.1.12) and nodes per stem (8.1.11) must not be pooled without a declared design.",
        "PACK-EXPAND-022 records use local_code year token '-2000-' and source_release '2000 (revision of IBPGR/IITA/GTZ 1987)' matching the 001-era records 17-64 and source 01; pre-existing v1 records 01-16 keep 'source_release' '2000' and remain byte-unchanged.",
        "PACK-EXPAND-022 crosswalk lookups against tracked CO_366.xlsx found candidate variable matches for all ten descriptors, but none is asserted as equivalent; several CO method/field texts contain discrepancies (for example CO_366:0000206 method says banner length and CO_366:0000203 growth stage says Harvest despite 10-week method text) that require human resolution.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-022 (2026-12-22) added 10 candidate vegetative evaluation descriptors from the 2000 bambara groundnut manual (8.1.1-8.1.6, 8.1.10-8.1.13); pre-existing records unchanged; see reports/pack-expansion-022/."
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
        "crop": "bambara-groundnut",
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
            "title": "Descriptors for bambara groundnut (Vigna subterranea)",
            "publisher": "International Plant Genetic Resources Institute (IPGRI); International Institute of Tropical Agriculture (IITA); International Bambara Groundnut Network (BAMNET)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "source hash re-verified against local copy (CGSPACE item 10568/72704)",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-16 use source_release '2000'; records 17-64 use source_release '2000 (revision of IBPGR/IITA/GTZ 1987)' and short SHA-prefixed locators. All remain byte-unchanged. PACK-EXPAND-022 records use source_release '2000 (revision of IBPGR/IITA/GTZ 1987)', local_code token '-2000-' and full SHA-256 locators.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-022: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
