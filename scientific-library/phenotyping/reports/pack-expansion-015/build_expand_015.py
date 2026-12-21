#!/usr/bin/env python3
"""PACK-EXPAND-015: complete three Wave-1 legume packs to 16 trait slugs.

Adds source-verified descriptors from the original IBPGR manuals that the
2010 key-descriptor booklets only summarise:

  cowpea      IBPGR 1983  seed shape 4.3.1; pod width 6.2.10
  common bean IBPGR 1982  terminal leaflet length 4.1.1; nodes to first
                          inflorescence 4.2.1; flower buds per inflorescence
                          4.2.3; pod cross-section 4.2.8
  faba bean   IBPGR 1985  leaflet size 4.1.3

Pre-existing records are byte-unchanged. New records continue each pack's
ID/file sequence. Candidate status only; no scientific, licence or
publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "crops"
RUN = "PACK-EXPAND-015 legume completion (agent)"
DATE = "2026-12-16"
MARKER = "PACK-EXPAND-015"

TAXON = {
    "cowpea": "Vigna unguiculata (L.) Walp.",
    "common-bean": "Phaseolus vulgaris L.",
    "faba-bean": "Vicia faba L.",
}

SOURCES = {
    "cowpea": {
        "id": "c3400000-0000-4000-8000-000000000003",
        "title": "Descriptors for cowpea",
        "publisher": "International Board for Plant Genetic Resources (IBPGR)",
        "url": "https://hdl.handle.net/10568/72871",
        "source_type": "institutional-manual",
        "accessed_date": DATE,
        "evidence_locator": (
            "Full 30-page PDF (AGPG: IBPGR/82/80, June 1983), descriptors 4.2.7, "
            "4.3.1 and Figure 1, 6.2.10, printed pp.15-17, 22. PDF sha256 "
            "652f8e7154b3b67af895c560cc8281aabba63e0bebb0bf64a18a221ff589f5a8 "
            "(retrieved via CGIAR Genebank Platform copy)."
        ),
        "licence_status": "unverified",
        "redistribution_allowed": False,
        "release": "1983 (AGPG: IBPGR/82/80, June 1983)",
        "notes": (
            "Access depth: full_original (30 pp. scanned PDF with text layer read "
            "directly). Paraphrases only; no descriptor tables reproduced. CGSpace "
            "item 10568/72871; direct copy "
            "genebanks.cgiar.org/wp-content/uploads/2009/06/descriptors_cowpea.pdf."
        ),
    },
    "common-bean": {
        "id": "c3350000-0000-4000-8000-000000000002",
        "title": "Phaseolus vulgaris descriptors",
        "publisher": "International Board for Plant Genetic Resources (IBPGR)",
        "url": "https://hdl.handle.net/10568/72698",
        "source_type": "institutional-manual",
        "accessed_date": DATE,
        "evidence_locator": (
            "Full 37-page image-only PDF, descriptors 4.1.1, 4.2.1, 4.2.3, 4.2.8 "
            "and Figures 1-2, printed pp.9-12. PDF sha256 "
            "3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781 "
            "(CGSpace bitstream f9a56aa4-2514-4aad-b961-cc04650ffcb5)."
        ),
        "licence_status": "unverified",
        "redistribution_allowed": False,
        "release": "1982",
        "notes": (
            "Access depth: full_original read as page images (no text layer). "
            "Paraphrases only; no tables or figures reproduced."
        ),
    },
    "faba-bean": {
        "id": "c3650000-0000-4000-8000-000000000002",
        "title": "Faba bean descriptors",
        "publisher": "International Board for Plant Genetic Resources (IBPGR)",
        "url": "https://hdl.handle.net/10568/72876",
        "source_type": "institutional-manual",
        "accessed_date": DATE,
        "evidence_locator": (
            "Full 23-page image-only PDF, descriptor 4.1.3, printed p.8. PDF "
            "sha256 93f706c410eee3b99689be87bf6c522b30c5b0848059ed2ffdeb9494146fc958 "
            "(CGSpace bitstream e5a81aac-90fc-4298-b22c-910fb25b7f30)."
        ),
        "licence_status": "unverified",
        "redistribution_allowed": False,
        "release": "1985",
        "notes": (
            "Access depth: full_original read as page images (no text layer). "
            "Paraphrases only; no tables reproduced."
        ),
    },
}

# Calendar of new traits: (code, human label, source release, locator, scope,
# domains, trait definition, method definition, procedure, sampling unit,
# assumptions, scale type, value domain, unit)
TRAITS = {
    "cowpea": [
        dict(
            code="seed-shape-1983",
            label="Seed shape (cowpea, IBPGR 1983 descriptors)",
            source_release="1983 (AGPG: IBPGR/82/80)",
            locator=(
                "IBPGR Descriptors for cowpea (1983), descriptor 4.3.1 and "
                "Figure 1, printed p.17. PDF sha256 "
                "652f8e7154b3b67af895c560cc8281aabba63e0bebb0bf64a18a221ff589f5a8."
            ),
            stage="mature dry seed",
            anatomy="seed",
            domains=["morphology", "seed"],
            trait_definition=(
                "Shape class of mature dry cowpea seeds, assigned from the five "
                "states illustrated in IBPGR 1983 Figure 1: kidney, ovoid, "
                "crowder, globose or rhomboid."
            ),
            method_definition=(
                "Assign mature dry seeds to one of the five illustrated shape "
                "classes (1 kidney, 2 ovoid, 3 crowder, 4 globose, 5 rhomboid) "
                "by visual comparison with IBPGR 1983 Figure 1."
            ),
            procedure=(
                "Examine mature dry seeds and compare the seed outline with the "
                "five reference drawings in Figure 1; assign the matching class. "
                "The source states no sample size, replication or observer rule."
            ),
            sampling_unit="mature dry seeds (sample size not stated by source)",
            assumptions=[
                "Class boundaries are defined by a figure, not by measurement; "
                "borderline seeds require an explicit within-lot rule.",
                "The source gives no sample size or replication; studies must declare both.",
            ],
            scale_type="nominal",
            value_domain={
                "description": (
                    "Source states: 1 kidney; 2 ovoid; 3 crowder; 4 globose; "
                    "5 rhomboid (Figure 1)."
                ),
                "allowed_values": [1, 2, 3, 4, 5],
            },
            unit=None,
        ),
        dict(
            code="pod-width-1983",
            label="Pod width (cowpea, IBPGR 1983 descriptors)",
            source_release="1983 (AGPG: IBPGR/82/80)",
            locator=(
                "IBPGR Descriptors for cowpea (1983), descriptor 6.2.10, printed "
                "p.22. PDF sha256 "
                "652f8e7154b3b67af895c560cc8281aabba63e0bebb0bf64a18a221ff589f5a8."
            ),
            stage="mature pod",
            anatomy="pod",
            domains=["morphology", "yield-components"],
            trait_definition=(
                "Mean width of ten mature cowpea pods, measured on the same ten "
                "pods used for the pod-length descriptor 4.2.7."
            ),
            method_definition=(
                "Measure the width of each of the ten pods already selected for "
                "pod length (descriptor 4.2.7) and report the mean in centimetres."
            ),
            procedure=(
                "Using the 10 mature pods measured for length under 4.2.7, "
                "measure the width of each pod and calculate the arithmetic mean."
            ),
            sampling_unit="10 mature pods from 10 randomly selected plants (as specified for 4.2.7)",
            assumptions=[
                "Descriptor 6.2.10 cross-references '4.2.10' for the length sample, "
                "but the 1983 list has no descriptor 4.2.10; 4.2.7 is the pod-length "
                "descriptor. The cross-reference is read as 4.2.7 and preserved here.",
                "The source does not define the measurement axis beyond 'width'; "
                "record the axis and orientation used.",
            ],
            scale_type="continuous",
            value_domain={
                "description": "Mean pod width in centimetres (minimum 0).",
                "minimum": 0,
            },
            unit="cm",
        ),
    ],
    "common-bean": [
        dict(
            code="terminal-leaflet-length-1982",
            label="Terminal leaflet length (common bean, IBPGR 1982 descriptors)",
            source_release="1982",
            locator=(
                "IBPGR Phaseolus vulgaris descriptors (1982), descriptor 4.1.1, "
                "printed p.9. PDF sha256 "
                "3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781."
            ),
            stage="third trifoliate leaf",
            anatomy="terminal leaflet",
            domains=["morphology"],
            trait_definition=(
                "Length of the terminal leaflet of the third trifoliate leaf, "
                "measured from the pulvinus to the leaf tip on field-grown plants."
            ),
            method_definition=(
                "Measure the terminal leaflet of the third trifoliate leaf from "
                "the pulvinus to the leaf tip on plants grown under field conditions."
            ),
            procedure=(
                "Select the third trifoliate leaf on field-grown plants and "
                "measure its terminal leaflet from pulvinus to tip."
            ),
            sampling_unit=(
                "terminal leaflet of the third trifoliate leaf (sample size not "
                "stated by source)"
            ),
            assumptions=[
                "The source does not state sample size, replication or which plants are sampled.",
                "Third-trifoliate position and field-grown conditions are part of "
                "the definition; other leaf positions or protected environments are "
                "different variables.",
                "The source gives no measurement unit; studies must declare the "
                "unit used (e.g. mm or cm) and never pool unit systems.",
            ],
            scale_type="continuous",
            value_domain={
                "description": (
                    "Leaflet length in the study's declared unit (the source "
                    "states no unit; minimum 0)."
                ),
                "minimum": 0,
            },
            unit=None,
        ),
        dict(
            code="nodes-to-first-inflorescence-1982",
            label="Node number on main stem to first inflorescence (common bean, IBPGR 1982 descriptors)",
            source_release="1982",
            locator=(
                "IBPGR Phaseolus vulgaris descriptors (1982), descriptor 4.2.1, "
                "printed p.9. PDF sha256 "
                "3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781."
            ),
            stage="first inflorescence",
            anatomy="main stem",
            domains=["morphology"],
            trait_definition=(
                "Number of nodes on the main stem from the base to the first "
                "inflorescence, averaged over five plants; for indeterminate "
                "types to the first axillary inflorescence, for determinate "
                "types to the terminal inflorescence."
            ),
            method_definition=(
                "Count main-stem nodes from the base to the first inflorescence "
                "on five plants and report the average; use the first axillary "
                "inflorescence for indeterminate types and the terminal "
                "inflorescence for determinate types."
            ),
            procedure=(
                "On each of five plants, count main-stem nodes from the base to "
                "the type-specific first inflorescence and report the mean."
            ),
            sampling_unit="5 plants",
            assumptions=[
                "The source does not define whether the cotyledonary node is counted; declare the starting node.",
                "The endpoint depends on the declared growth habit (terminal vs "
                "first axillary inflorescence).",
            ],
            scale_type="continuous",
            value_domain={
                "description": "Mean node count per plant (minimum 0).",
                "minimum": 0,
            },
            unit="nodes",
        ),
        dict(
            code="flower-buds-per-inflorescence-1982",
            label="Flower buds per inflorescence (common bean, IBPGR 1982 descriptors)",
            source_release="1982",
            locator=(
                "IBPGR Phaseolus vulgaris descriptors (1982), descriptor 4.2.3 "
                "and footnote 1, printed p.10. PDF sha256 "
                "3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781."
            ),
            stage="flowering",
            anatomy="inflorescence",
            domains=["morphology", "yield-components"],
            trait_definition=(
                "Average number of flower buds counted on one inflorescence from "
                "each of ten plants; terminal inflorescence for determinate "
                "types, lateral inflorescence third from the apex for "
                "indeterminate types."
            ),
            method_definition=(
                "Count flower buds on one inflorescence from each of 10 plants "
                "and report the average; for determinate types count the terminal "
                "inflorescence, for indeterminate types the lateral inflorescence "
                "third from the apex (source footnote 1)."
            ),
            procedure=(
                "For each of 10 plants, select the type-specific inflorescence, "
                "count its flower buds, and report the arithmetic mean."
            ),
            sampling_unit="10 plants, one inflorescence per plant",
            assumptions=[
                "The source footnote fixes inflorescence position by growth habit; record the position used.",
                "A flower bud is not morphologically defined (size/stage); declare the counting rule.",
            ],
            scale_type="continuous",
            value_domain={
                "description": "Mean number of flower buds per inflorescence (minimum 0).",
                "minimum": 0,
            },
            unit="flower buds per inflorescence",
        ),
        dict(
            code="pod-cross-section-1982",
            label="Pod cross-section (common bean, IBPGR 1982 descriptors)",
            source_release="1982",
            locator=(
                "IBPGR Phaseolus vulgaris descriptors (1982), descriptor 4.2.8 "
                "and Figure 1, printed pp.11-12. PDF sha256 "
                "3eb78298f72ba764ef18eb6a01d6d72a84949cae542e6505d0eaf772e0a72781."
            ),
            stage="fully expanded immature pod",
            anatomy="pod",
            domains=["morphology"],
            trait_definition=(
                "Cross-section shape class of fully expanded immature common "
                "bean pods: very flat, pear shaped, round elliptic, figure of "
                "eight, or other, as illustrated in IBPGR 1982 Figure 1."
            ),
            method_definition=(
                "View or cut fully expanded immature pods in cross-section and "
                "assign one of the five classes illustrated in Figure 1."
            ),
            procedure=(
                "Take fully expanded immature pods, view the cross-section, and "
                "assign the class matching Figure 1."
            ),
            sampling_unit="fully expanded immature pods (sample size not stated by source)",
            assumptions=[
                "Classes are defined by a drawing, not by measured dimensions.",
                "The source does not state sample size, replication or the sectioning method.",
            ],
            scale_type="nominal",
            value_domain={
                "description": (
                    "Source states: 1 very flat; 2 pear shaped; 3 round elliptic; "
                    "4 figure of eight; 5 other (specify in notes)."
                ),
                "allowed_values": [1, 2, 3, 4, 5],
            },
            unit=None,
        ),
    ],
    "faba-bean": [
        dict(
            code="leaflet-size-1985",
            label="Leaflet size (faba bean, IBPGR 1985 descriptors)",
            source_release="1985",
            locator=(
                "IBPGR Faba bean descriptors (1985), descriptor 4.1.3, printed "
                "p.8. PDF sha256 "
                "93f706c410eee3b99689be87bf6c522b30c5b0848059ed2ffdeb9494146fc958."
            ),
            stage="intermediate flowering nodes",
            anatomy="leaflet",
            domains=["morphology"],
            trait_definition=(
                "Size class of leaflets on fully expanded leaves at the "
                "intermediate flowering nodes: small, medium or large."
            ),
            method_definition=(
                "Observe fully expanded leaves at the intermediate flowering "
                "nodes and assign leaflet size as 3 small, 5 medium or 7 large."
            ),
            procedure=(
                "At the intermediate flowering nodes, select fully expanded "
                "leaves and assign the leaflet size class."
            ),
            sampling_unit=(
                "fully expanded leaves at intermediate flowering nodes (sample "
                "size not stated by source)"
            ),
            assumptions=[
                "Size classes are relative; the source gives no dimension thresholds.",
                "Leaf position is fixed to fully expanded leaves at intermediate flowering nodes.",
            ],
            scale_type="ordinal",
            value_domain={
                "description": "Source states: 3 small; 5 medium; 7 large.",
                "allowed_values": [3, 5, 7],
            },
            unit=None,
        ),
    ],
}

# Pack bookkeeping: (first new file number, first new ID suffix).
BOOK = {
    "cowpea": dict(dir="cowpea", id_prefix="c3400001", file_start=57, id_start=57,
                   expected_records=56, expected_sources=2, before_slugs=14),
    "common-bean": dict(dir="common-bean", id_prefix="c3350001", file_start=49, id_start=49,
                        expected_records=48, expected_sources=1, before_slugs=12),
    "faba-bean": dict(dir="faba-bean", id_prefix="c3650001", file_start=61, id_start=61,
                      expected_records=60, expected_sources=1, before_slugs=15),
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(kind, prefix, suffix, namespace, code, label, definition, source_id,
           provenance, scope, details):
    return {
        "schema_version": "0.1.0",
        "id": f"{prefix}-0000-4000-8000-{suffix:012d}",
        "version": 1,
        "kind": kind,
        "namespace": namespace,
        "local_code": f"{code}-{kind}",
        "label": label if kind == "trait" else f"{label} — {kind}",
        "definition": definition,
        "status": "candidate",
        "origin": "bijmantra",
        "evidence_class": "verified-primary",
        "source_ids": [source_id],
        "provenance": provenance,
        "scope": scope,
        "details": details,
    }


def main():
    packs = {crop: ROOT / book["dir"] / "0.1.0" for crop, book in BOOK.items()}
    baseline = {"mission": MARKER, "start_commit": "a6b1fac", "crops": {}}

    for crop, book in BOOK.items():
        folder = packs[crop]
        manifest = load(folder / "manifest.json")
        assert len(manifest["record_files"]) == book["expected_records"], crop
        assert len(manifest["source_files"]) == book["expected_sources"], crop
        for rel in manifest["record_files"]:
            assert MARKER not in load(folder / rel)["provenance"]["created_by"], crop

        before_hashes = {rel: sha(folder / rel) for rel in manifest["record_files"]}
        source = SOURCES[crop]
        dump(folder / "sources" / f"{len(manifest['source_files']) + 1:02d}-source.json", source)

        source_id = source["id"]
        namespace = manifest["pack_id"]
        provenance_base = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
        }
        new_files = []
        suffix = book["id_start"]
        file_number = book["file_start"]
        added = []

        for trait in TRAITS[crop]:
            scope = {"taxon": TAXON[crop]}
            if trait["stage"]:
                scope["stage"] = trait["stage"]
            if trait["anatomy"]:
                scope["anatomy"] = trait["anatomy"]
            provenance = {
                **provenance_base,
                "evidence_locator": trait["locator"],
                "source_release": trait["source_release"],
            }
            trait_rec = record(
                "trait", book["id_prefix"], suffix, namespace, trait["code"],
                trait["label"], trait["trait_definition"], source_id, provenance,
                scope,
                {
                    "trait_domains": trait["domains"],
                    "research_purposes": [
                        "source-specific fingerprinting and experimental phenotyping"
                    ],
                    "documentation_level": "D2",
                },
            )
            new_files.append((f"{file_number:02d}-{trait['code']}-trait.json", trait_rec))
            trait_id = trait_rec["id"]
            file_number += 1
            suffix += 1

            method_rec = record(
                "method", book["id_prefix"], suffix, namespace, trait["code"],
                trait["label"], trait["method_definition"], source_id, provenance,
                scope,
                {
                    "procedure": trait["procedure"],
                    "sampling_unit": trait["sampling_unit"],
                    "assumptions": trait["assumptions"],
                },
            )
            new_files.append((f"{file_number:02d}-{trait['code']}-method.json", method_rec))
            method_id = method_rec["id"]
            file_number += 1
            suffix += 1

            scale_details = {
                "scale_type": trait["scale_type"],
                "value_domain": trait["value_domain"],
            }
            if trait["unit"]:
                scale_details["unit"] = trait["unit"]
            scale_rec = record(
                "scale", book["id_prefix"], suffix, namespace, trait["code"],
                trait["label"], trait["trait_definition"], source_id, provenance,
                scope, scale_details,
            )
            new_files.append((f"{file_number:02d}-{trait['code']}-scale.json", scale_rec))
            scale_id = scale_rec["id"]
            file_number += 1
            suffix += 1

            variable_rec = record(
                "variable", book["id_prefix"], suffix, namespace, trait["code"],
                trait["label"],
                "Source-specific combination of trait, method and scale: "
                + trait["label"] + ".",
                source_id, provenance, scope,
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
            file_number += 1
            suffix += 1

            added.append({
                "trait": trait["code"],
                "label": trait["label"],
                "locator": trait["locator"],
                "source_id": source_id,
                "domains": trait["domains"],
            })

        for name, obj in new_files:
            dump(folder / "records" / name, obj)

        new_rel = [f"records/{name}" for name, _ in new_files]
        manifest["record_files"].extend(new_rel)
        manifest["source_files"].append(
            f"sources/{len(manifest['source_files']) + 1:02d}-source.json"
        )
        dump(folder / "manifest.json", manifest)

        locks_path = folder / "record-locks.sha256.json"
        locks = load(locks_path)
        for rel in new_rel:
            locks["files"][rel] = sha(folder / rel)
        locks["files"] = dict(sorted(locks["files"].items()))
        dump(locks_path, locks)

        report = load(folder / "report.json")
        report["sources_checked"] += 1
        report["records_candidate"] = len(manifest["record_files"])
        report["validation"]["notes"] = (
            "Generated candidate pack; validate.py run on main. Structural pass "
            "only — NOT scientific approval. PACK-EXPAND-001 (2026-12-14) and "
            "PACK-EXPAND-015 (2026-12-16) added candidate traits from pack "
            "sources (v1 records unchanged); see reports/pack-expansion-001/ and "
            "reports/pack-expansion-015/."
        )
        dump(folder / "report.json", report)

        baseline["crops"][crop] = {
            "before_records": book["expected_records"],
            "before_distinct_trait_slugs": book["before_slugs"],
            "after_records": len(manifest["record_files"]),
            "after_distinct_trait_slugs": book["before_slugs"] + len(TRAITS[crop]),
            "before_hashes": before_hashes,
            "added": added,
        }

    dump(ROOT.parent / "reports" / "pack-expansion-015" / "EXPANSION-BASELINE.json", baseline)
    print("PACK-EXPAND-015: wrote", sum(len(v) for v in TRAITS.values()), "traits,",
          sum(4 * len(v) for v in TRAITS.values()), "records")


if __name__ == "__main__":
    main()
