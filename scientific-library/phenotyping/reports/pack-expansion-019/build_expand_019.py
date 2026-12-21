#!/usr/bin/env python3
"""PACK-EXPAND-019: maize deferred 1991 descriptor completion.

Adds ten further-characterization/evaluation descriptors from the 1991
IBPGR/CIMMYT manual already carried as maize source 08:

  4.1.6  Foliage (ordinal 3/5/7)
  4.1.7  Number of leaves above the uppermost ear including ear leaf
  4.1.8  Tillering index (tillers per plant)
  4.1.12 Sheath pubescence (ordinal 3/5/7)
  4.1.13 Tassel type (nominal 1/2/3)
  4.2.3  Kernel row arrangement (nominal 1/2/3/4)
  4.3.3  1000 kernel weight [g] (adjusted to 10% moisture)
  6.1.1  Total number of leaves per plant
  6.1.2  Leaf length [cm]
  6.1.3  Leaf width [cm]

Pre-existing 96 records are byte-unchanged. New records continue the pack ID
and file sequence (suffixes 81-120). Candidate status only; no scientific,
licence or publication approval. Also corrects report.json sources_checked
from 7 to 8 to match the manifest's eight source files (disclosed).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "maize" / "0.1.0"
RUN = "PACK-EXPAND-019 maize deferred descriptors (agent)"
DATE = "2026-12-21"
START_COMMIT = "82368a47a09f2538b886ea028d4a940790f3210f"
MARKER = "PACK-EXPAND-019"
NAMESPACE = "bm-maize-mission005"
SOURCE_ID = "7a500000-0000-4000-8000-000000000008"
SHA = "bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e"
CITATION = "Descriptors for Maize (1991)"

SECTION6_SAMPLE = (
    "Section 6.1 intro requires observation on at least 20 representative "
    "plants per accession when applicable; declare the actual sample."
)

TRAITS = [
    dict(
        code="foliage-1991",
        label="Foliage rating (maize, IBPGR/CIMMYT descriptors)",
        descriptor="4.1.6",
        name="Foliage",
        page="38",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "after milk stage",
            "anatomy": "foliage (total leaf surface)",
        },
        trait_definition=(
            "Foliage rating of total leaf surface after milk stage on at "
            "least 20 representative plants (descriptor 4.1.6, states "
            "3/5/7)."
        ),
        method_definition=(
            "Rate total leaf surface after milk stage on at least 20 "
            "representative plants using states 3 small, 5 intermediate, "
            "7 large (descriptor 4.1.6)."
        ),
        procedure=(
            "After milk stage, rate the total leaf surface of at least 20 "
            "representative plants on the source's 3/5/7 scale and record "
            "the score."
        ),
        sampling_unit="at least 20 representative plants",
        assumptions=[
            "Source does not define the leaf-surface benchmark for small, intermediate or large; declare the reference and rating convention.",
            "Ordinal states 3/5/7 are ranks, not linear measures; do not average as interval quantities without a stated scale use.",
            "Descriptor 4.1.6 states at least 20 representative plants; declare whether per-plant or plot-level rating was used.",
        ],
        scale_type="ordinal",
        value_domain={
            "description": "Source states: 3 small; 5 intermediate; 7 large (foliage rating after milk stage).",
            "allowed_values": [3, 5, 7],
        },
    ),
    dict(
        code="leaves-above-ear-1991",
        label="Number of leaves above the uppermost ear including ear leaf (maize, IBPGR/CIMMYT descriptors)",
        descriptor="4.1.7",
        name="Number of leaves above the uppermost ear including ear leaf",
        page="38",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "after milk stage",
            "anatomy": "leaves above uppermost ear (including ear leaf)",
        },
        trait_definition=(
            "Number of leaves above the uppermost ear including the ear "
            "leaf, counted on at least 20 representative plants after milk "
            "stage (descriptor 4.1.7)."
        ),
        method_definition=(
            "After milk stage, count leaves above the uppermost ear "
            "including the ear leaf on at least 20 representative plants "
            "(descriptor 4.1.7)."
        ),
        procedure=(
            "After milk stage, on at least 20 representative plants count "
            "leaves above the uppermost ear, including the ear leaf, and "
            "record the count."
        ),
        sampling_unit="at least 20 representative plants",
        assumptions=[
            "Source does not define how the uppermost ear is identified or whether senescent or damaged leaves are included; declare the counting rule.",
            "Descriptor 4.1.7 is a per-plant count of leaves above the uppermost ear including the ear leaf; do not pool it with 6.1.1 total leaves per plant.",
        ],
        scale_type="integer",
        value_domain={
            "description": "Number of leaves above the uppermost ear including the ear leaf (minimum 0).",
            "minimum": 0,
        },
        unit="leaves per plant",
    ),
    dict(
        code="tillering-index-1991",
        label="Tillering index (maize, IBPGR/CIMMYT descriptors)",
        descriptor="4.1.8",
        name="Tillering index",
        page="38",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "flowering",
            "anatomy": "tillers",
        },
        trait_definition=(
            "Average number of tillers per plant at flowering from more "
            "than 20 representative plants (descriptor 4.1.8)."
        ),
        method_definition=(
            "At flowering, count tillers per plant on more than 20 "
            "representative plants and average to give the tillering index "
            "(descriptor 4.1.8)."
        ),
        procedure=(
            "At flowering, count tillers on each of more than 20 "
            "representative plants and record the mean number of tillers "
            "per plant."
        ),
        sampling_unit="more than 20 representative plants (mean basis)",
        assumptions=[
            "Source says more than 20 representative plants (unlike descriptors specifying at least 20); declare the actual sample size and averaging rule.",
            "Source does not define a tiller (for example basal shoots versus all side shoots) or whether ear-bearing tillers are counted; declare the counting rule.",
            "Tillering index is a mean count per plant and is distinct from total leaves (6.1.1) and leaf senescence scores.",
        ],
        scale_type="continuous",
        value_domain={
            "description": "Average number of tillers per plant at flowering (minimum 0).",
            "minimum": 0,
        },
        unit="tillers per plant",
    ),
    dict(
        code="sheath-pubescence-1991",
        label="Sheath pubescence (maize, IBPGR/CIMMYT descriptors)",
        descriptor="4.1.12",
        name="Sheath pubescence",
        page="39",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "flowering",
            "anatomy": "leaf sheath",
        },
        trait_definition=(
            "Sheath pubescence scored sparse, intermediate or dense at "
            "flowering (descriptor 4.1.12, states 3/5/7)."
        ),
        method_definition=(
            "At flowering, score sheath pubescence as 3 sparse, 5 "
            "intermediate or 7 dense (descriptor 4.1.12)."
        ),
        procedure=(
            "At flowering, observe the leaf sheath and score pubescence "
            "using the source states 3 sparse, 5 intermediate, 7 dense."
        ),
        sampling_unit="leaf sheath (basis per study; sample size unstated)",
        assumptions=[
            "Source does not specify which leaf sheath or level is observed, the number of plants sampled, or lighting/hand-lens conditions; declare these.",
            "Ordinal states 3/5/7 are density ranks, not linear quantities; do not treat as interval measures without a stated scale use.",
        ],
        scale_type="ordinal",
        value_domain={
            "description": "Source states: 3 sparse; 5 intermediate; 7 dense (sheath pubescence at flowering).",
            "allowed_values": [3, 5, 7],
        },
    ),
    dict(
        code="tassel-type-1991",
        label="Tassel type (maize, IBPGR/CIMMYT descriptors)",
        descriptor="4.1.13",
        name="Tassel type",
        page="39",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "milk stage",
            "anatomy": "tassel",
        },
        trait_definition=(
            "Tassel branching type at milk stage: 1 primary, 2 "
            "primary-secondary, 3 primary-secondary-tertiary "
            "(descriptor 4.1.13, Fig. 1)."
        ),
        method_definition=(
            "At milk stage, classify tassel type using 1 primary, 2 "
            "primary-secondary or 3 primary-secondary-tertiary "
            "(descriptor 4.1.13, Fig. 1)."
        ),
        procedure=(
            "At milk stage, compare the tassel branching pattern with the "
            "source's Fig. 1 and record state 1, 2 or 3."
        ),
        sampling_unit="tassel (basis per study; sample size unstated)",
        assumptions=[
            "Source classification relies on Fig. 1 tassel ramification illustrations, which are not reproduced; studies must use the original figure and legend.",
            "Source does not specify the number of plants or tassels sampled; declare sample size and selection.",
            "Nominal states 1/2/3 are categories, not quantities; do not average.",
        ],
        scale_type="nominal",
        value_domain={
            "description": "Source states: 1 primary; 2 primary-secondary; 3 primary-secondary-tertiary (tassel type at milk stage, Fig. 1).",
            "allowed_values": [1, 2, 3],
        },
    ),
    dict(
        code="kernel-row-arrangement-1991",
        label="Kernel row arrangement (maize, IBPGR/CIMMYT descriptors)",
        descriptor="4.2.3",
        name="Kernel row arrangement",
        locator_extra=" + Fig. 2",
        page="40",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "after harvest (uppermost ear)",
            "anatomy": "ear (kernel rows)",
        },
        trait_definition=(
            "Kernel row arrangement of the uppermost ear: 1 regular, 2 "
            "irregular, 3 straight, 4 spiral (descriptor 4.2.3, Fig. 2)."
        ),
        method_definition=(
            "After harvest, classify kernel row arrangement of the "
            "uppermost ear using states 1 regular, 2 irregular, 3 straight "
            "and 4 spiral (descriptor 4.2.3, Fig. 2)."
        ),
        procedure=(
            "After harvest, on the uppermost ear compare kernel row "
            "arrangement with the source's Fig. 2 and record state 1, 2, "
            "3 or 4."
        ),
        sampling_unit="uppermost ear (basis per study; section 4.2 ear data uses at least 20 representative plants)",
        assumptions=[
            "Source category interpretation depends on Fig. 2 diagrams, which are not reproduced; use the original figure to distinguish regular/irregular, straight and spiral.",
            "Nominal states 1-4 are categories, not a quantity; distinct from number of kernel rows (4.2.4).",
            "Section 4.2 intro states after harvest using all ears on at least 20 representative plants for 4.2.1-4.2.2 while 4.2.3 says use the uppermost ear; declare sample size and which ear is used.",
        ],
        scale_type="nominal",
        value_domain={
            "description": "Source states: 1 regular; 2 irregular; 3 straight; 4 spiral (kernel row arrangement of uppermost ear, Fig. 2).",
            "allowed_values": [1, 2, 3, 4],
        },
    ),
    dict(
        code="thousand-kernel-weight-1991",
        label="1000 kernel weight (maize, IBPGR/CIMMYT descriptors)",
        descriptor="4.3.3",
        name="1000 kernel weight [g]",
        page="42",
        domains=["yield-components"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "after harvest",
            "anatomy": "kernels",
        },
        trait_definition=(
            "Weight of 1000 kernels in g, adjusted to 10% moisture content "
            "(descriptor 4.3.3)."
        ),
        method_definition=(
            "Record 1000-kernel weight in g adjusted to 10% moisture "
            "content (descriptor 4.3.3)."
        ),
        procedure=(
            "After harvest, weigh 1000 kernels, adjust the weight to 10% "
            "moisture content and record the result in g."
        ),
        sampling_unit="1000 kernels (basis per study)",
        assumptions=[
            "Source gives only the 10% moisture adjustment and does not state sample selection, replication, drying/measurement method or adjustment formula; declare these.",
            "Do not pool with unadjusted seed mass, per-plot grain mass or 12.5% moisture-adjusted ontology candidates; preserve the moisture basis.",
        ],
        scale_type="continuous",
        value_domain={
            "description": "1000-kernel weight in g adjusted to 10% moisture content (minimum 0).",
            "minimum": 0,
        },
        unit="g",
    ),
    dict(
        code="total-leaves-per-plant-1991",
        label="Total number of leaves per plant (maize, IBPGR/CIMMYT descriptors)",
        descriptor="6.1.1",
        name="Total number of leaves per plant",
        page="44",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "after flowering",
            "anatomy": "leaves",
        },
        trait_definition=(
            "Total number of leaves per plant after flowering, observed on "
            "at least 20 representative plants (descriptor 6.1.1)."
        ),
        method_definition=(
            "After flowering, count total leaves per plant on at least 20 "
            "representative plants (descriptor 6.1.1)."
        ),
        procedure=(
            "After flowering, on at least 20 representative plants count "
            "the total number of leaves per plant and record the count."
        ),
        sampling_unit="at least 20 representative plants",
        assumptions=[
            "Source does not define which leaves count (for example senescent, emerged, damaged or the ear/flag leaf); declare the counting rule.",
            SECTION6_SAMPLE,
            "Distinct from 4.1.7 leaves above the uppermost ear including ear leaf.",
        ],
        scale_type="integer",
        value_domain={
            "description": "Total number of leaves per plant after flowering (minimum 0).",
            "minimum": 0,
        },
        unit="leaves per plant",
    ),
    dict(
        code="leaf-length-1991",
        label="Leaf length (maize, IBPGR/CIMMYT descriptors)",
        descriptor="6.1.2",
        name="Leaf length [cm]",
        page="44",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "after flowering",
            "anatomy": "leaf subtending uppermost ear",
        },
        trait_definition=(
            "Leaf length in cm from ligule to apex of the leaf subtending "
            "the uppermost ear, after flowering on at least 20 "
            "representative plants (descriptor 6.1.2)."
        ),
        method_definition=(
            "After flowering, measure the leaf subtending the uppermost "
            "ear from ligule to apex in cm on at least 20 representative "
            "plants (descriptor 6.1.2)."
        ),
        procedure=(
            "After flowering, identify the leaf subtending the uppermost "
            "ear, measure from ligule to apex in cm on at least 20 "
            "representative plants and record the length."
        ),
        sampling_unit="at least 20 representative plants (leaf subtending uppermost ear)",
        assumptions=[
            "Source does not state measuring device, leaf condition or how the uppermost ear is identified; declare these.",
            SECTION6_SAMPLE,
            "Leaf width 6.1.3 is measured on the same leaf; leaf length is distinct from leaf counts (4.1.7/6.1.1) and derived venation index (6.1.4).",
        ],
        scale_type="continuous",
        value_domain={
            "description": "Leaf length from ligule to apex, in cm (minimum 0).",
            "minimum": 0,
        },
        unit="cm",
    ),
    dict(
        code="leaf-width-1991",
        label="Leaf width (maize, IBPGR/CIMMYT descriptors)",
        descriptor="6.1.3",
        name="Leaf width [cm]",
        page="44",
        domains=["morphology"],
        scope={
            "taxon": "Zea mays L.",
            "stage": "after flowering",
            "anatomy": "leaf subtending uppermost ear",
        },
        trait_definition=(
            "Leaf width in cm measured mid-way along the leaf subtending "
            "the uppermost ear, on the same leaf as descriptor 6.1.2, "
            "after flowering on at least 20 representative plants "
            "(descriptor 6.1.3)."
        ),
        method_definition=(
            "After flowering, measure width in cm mid-way along the same "
            "leaf subtending the uppermost ear used for length on at "
            "least 20 representative plants (descriptor 6.1.3)."
        ),
        procedure=(
            "Using the same leaf subtending the uppermost ear measured "
            "for 6.1.2, measure width in cm mid-way along its length on "
            "at least 20 representative plants and record the value."
        ),
        sampling_unit="at least 20 representative plants (same leaf as 6.1.2)",
        assumptions=[
            "Source does not define the midpoint calculation, whether the leaf is flattened, or the measuring device; declare these.",
            SECTION6_SAMPLE,
            "Must be paired with the same leaf as 6.1.2; do not mix leaves across plants.",
        ],
        scale_type="continuous",
        value_domain={
            "description": "Leaf width mid-way along the leaf subtending the uppermost ear, in cm (minimum 0).",
            "minimum": 0,
        },
        unit="cm",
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
        "id": f"7a400000-0000-4000-8000-{suffix:012d}",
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
    assert len(manifest["record_files"]) == 96, len(manifest["record_files"])
    assert len(manifest["source_files"]) == 8, len(manifest["source_files"])
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    added = []
    new_files = []
    suffix = 81
    file_number = 81

    for trait in TRAITS:
        evidence_locator = (
            f"{CITATION}, descriptor {trait['descriptor']} {trait['name']}"
            f"{trait.get('locator_extra', '')}, printed p.{trait['page']}. "
            f"PDF sha256 {SHA}."
        )
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": evidence_locator,
            "source_release": "1991",
        }
        trait_rec = record(
            "trait", suffix, trait["code"], trait["label"],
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
            "method", suffix, trait["code"], trait["label"],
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

        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": trait["value_domain"],
        }
        if trait["scale_type"] in ("integer", "continuous"):
            scale_details["unit"] = trait["unit"]
        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, trait["scope"],
            scale_details,
        )
        new_files.append((f"{file_number:02d}-{trait['code']}-scale.json", scale_rec))
        scale_id = scale_rec["id"]
        suffix += 1
        file_number += 1

        variable_rec = record(
            "variable", suffix, trait["code"], trait["label"],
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
            "name": trait["name"],
            "locator": evidence_locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": trait["scale_type"],
            "unit": trait.get("unit"),
        })

    assert suffix == 121 and file_number == 121
    for name, obj in new_files:
        dump(PACK / "records" / name, obj)

    new_rel = [f"records/{name}" for name, _ in new_files]
    manifest["record_files"].extend(new_rel)
    dump(PACK / "manifest.json", manifest)

    for rel in new_rel:
        locks["files"][rel] = sha(PACK / rel)
    dump(locks_path, locks)

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 7, report["sources_checked"]
    report["records_candidate"] = len(manifest["record_files"])
    report["sources_checked"] = len(manifest["source_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-019 1991 descriptors: rankings/measurements 4.1.6 foliage, 4.1.7 leaves above ear, 4.1.8 tillering index, 4.1.12 sheath pubescence, 4.1.13 tassel type and 4.2.3 kernel row arrangement leave sample-size, landmark, leaf-counting or figure-detail rules unstated; studies must declare them. 4.1.7/6.1.1 leaf counts remain distinct from 4.1.8 tillering index.",
        "PACK-EXPAND-019 1991 descriptor 4.3.3 1000-kernel weight states only adjustment to 10% moisture; sample selection, replication, drying/measurement method and adjustment formula are unstated. Preserve the moisture basis; do not pool with unadjusted mass or 12.5% moisture-adjusted ontology candidates.",
        "PACK-EXPAND-019 1991 descriptors 6.1.1-6.1.3 require at least 20 representative plants per accession when applicable; leaf-counting rule, ligule/apex and mid-width landmarks and measuring device are unstated. Leaf width 6.1.3 must be measured on the same leaf as 6.1.2 length.",
        "report.json sources_checked corrected from 7 to 8 to match the manifest's eight source files (source 8 was added by PACK-EXPAND-008); no source file changed.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-019 (2026-12-21) added 10 candidate descriptors from the 1991 IBPGR/CIMMYT manual (descriptors 4.1.6, 4.1.7, 4.1.8, 4.1.12, 4.1.13, 4.2.3, 4.3.3, 6.1.1, 6.1.2 and 6.1.3); pre-existing records unchanged; sources_checked corrected to 8 to match the manifest; see reports/pack-expansion-019/."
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
        "crop": "maize",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 17,
        "before_trait_records": 20,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 27,
        "after_trait_records": 30,
        "before_hashes": before_hashes,
        "added": added,
        "report_hygiene": {
            "sources_checked_before": 7,
            "sources_checked_after": 8,
            "manifest_source_files": len(manifest["source_files"]),
            "note": "corrected stale count to match manifest; source files unchanged",
        },
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-019: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
