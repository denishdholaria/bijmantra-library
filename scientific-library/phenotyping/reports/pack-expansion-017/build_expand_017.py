#!/usr/bin/env python3
"""PACK-EXPAND-017: sweetpotato boiled-root sensory completion.

Adds the four 1991 descriptor 6.2.9 characters (consistency, undesirable
colour, texture, sweetness) that follow the 6.2.1-6.2.8 chemistry/storage
block completed by PACK-EXPAND-016:

  6.2.9.1 consistency of boiled storage root (9-point ordinal)
  6.2.9.2 undesirable colour of boiled storage root (10-point nominal)
  6.2.9.3 texture of boiled storage root flesh (1/3/5/7/9 ordinal)
  6.2.9.4 sweetness of boiled storage root flesh (1/3/5/7 ordinal)

Pre-existing 96 records are byte-unchanged. New records continue the pack's
ID/file sequence. Candidate status only; no scientific, licence or publication
approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "sweetpotato" / "0.1.0"
RUN = "PACK-EXPAND-017 sweetpotato boiled-root sensory completion (agent)"
DATE = "2026-12-16"
MARKER = "PACK-EXPAND-017"
SOURCE_ID = "c3310000-0000-4000-8000-000000000002"
SHA = "c03a5edf03c0bec726b82ce591af00c1f8daa761685b6c9adf23d4f8de3bd28f"
CITATION = "CIP, AVRDC and IBPGR (1991) Descriptors for Sweet Potato, Huamán (ed.)"
TRAITS = [
    dict(
        code="boiled-storage-root-consistency-1991",
        label="Consistency of boiled storage root (sweetpotato, IBPGR 1991 descriptor 6.2.9.1)",
        descriptor="6.2.9.1",
        page="printed p.77 (PDF p.41)",
        trait_definition=(
            "Consistency of the boiled storage root flesh, scored on a "
            "9-point scale from watery to very hard and non-cooked."
        ),
        method_definition=(
            "Boil commercial-size storage roots of approximately the same "
            "dimensions, totally immersed, for approximately the same time "
            "for all accessions compared; score consistency on the source's "
            "9-point scale and record the average score of at least three "
            "people."
        ),
        procedure=(
            "Select commercial-size roots of similar dimensions, boil them "
            "fully immersed for a declared duration, and have at least three "
            "assessors score consistency independently; record the average "
            "score and the individual scores."
        ),
        assumptions=[
            "The source states no root count, dimension tolerance, boiling duration, water temperature/altitude, cooling time or panel training; declare all of them.",
            "The 9-point scale is ordinal. The source prescribes averaging at least three assessors' scores; report the individual scores and the aggregation rule, and do not treat the codes as a linear measurement.",
        ],
        scale_type="ordinal",
        value_domain={
            "description": (
                "Source states: 1 watery; 2 extremely soft; 3 very soft; "
                "4 soft; 5 slightly hard; 6 moderately hard; 7 hard; "
                "8 very hard; 9 very hard and non-cooked."
            ),
            "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9],
        },
    ),
    dict(
        code="boiled-storage-root-undesirable-colour-1991",
        label="Undesirable colour of boiled storage root (sweetpotato, IBPGR 1991 descriptor 6.2.9.2)",
        descriptor="6.2.9.2",
        page="printed p.77 (PDF p.41)",
        trait_definition=(
            "Undesirable colour of the boiled storage root, classified on a "
            "10-point nominal scale from none to purple."
        ),
        method_definition=(
            "Boil commercial-size storage roots of approximately the same "
            "dimensions, totally immersed, for approximately the same time "
            "for all accessions compared; classify undesirable colour on the "
            "source's 0-9 scale. The source asks for the average score of at "
            "least three people, but these are nominal categories; record the "
            "individual classes and a declared aggregate such as the modal "
            "class instead of treating the codes as ordered intensities."
        ),
        procedure=(
            "Select commercial-size roots of similar dimensions, boil them "
            "fully immersed for a declared duration, and have at least three "
            "assessors classify undesirable colour independently; record all "
            "classes and a declared nominal aggregate."
        ),
        assumptions=[
            "The source states no root count, dimension tolerance, boiling duration, water temperature/altitude, cooling time or panel training; declare all of them.",
            "The 0-9 codes are nominal colour classes, not an ordered intensity scale. Do not compute a mean code as if it were continuous; report the modal class or the full assessor distribution and declare the rule.",
        ],
        scale_type="nominal",
        value_domain={
            "description": (
                "Source states: 0 none; 1 some beige; 2 much beige; "
                "3 slightly green or grey; 4 green; 5 grey; 6 beige and "
                "green; 7 beige and grey; 8 beige and purple; 9 purple."
            ),
            "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        },
    ),
    dict(
        code="boiled-storage-root-flesh-texture-1991",
        label="Texture of boiled storage root flesh (sweetpotato, IBPGR 1991 descriptor 6.2.9.3)",
        descriptor="6.2.9.3",
        page="printed p.77 (PDF p.41)",
        trait_definition=(
            "Texture of the boiled storage root flesh, scored on a 5-point "
            "scale from dry to very moist."
        ),
        method_definition=(
            "Boil commercial-size storage roots of approximately the same "
            "dimensions, totally immersed, for approximately the same time "
            "for all accessions compared; score texture on the source's "
            "1/3/5/7/9 scale and record the average score of at least three "
            "people."
        ),
        procedure=(
            "Select commercial-size roots of similar dimensions, boil them "
            "fully immersed for a declared duration, and have at least three "
            "assessors score texture independently; record the average score "
            "and the individual scores."
        ),
        assumptions=[
            "The source states no root count, dimension tolerance, boiling duration, water temperature/altitude, cooling time or panel training; declare all of them.",
            "The 1/3/5/7/9 codes are ordinal, not a continuous percentage; preserve the source codes and do not interpolate unlisted values.",
        ],
        scale_type="ordinal",
        value_domain={
            "description": "Source states: 1 dry; 3 somewhat dry; 5 intermediate; 7 moist; 9 very moist.",
            "allowed_values": [1, 3, 5, 7, 9],
        },
    ),
    dict(
        code="boiled-storage-root-flesh-sweetness-1991",
        label="Sweetness of boiled storage root flesh (sweetpotato, IBPGR 1991 descriptor 6.2.9.4)",
        descriptor="6.2.9.4",
        page="printed p.78 (PDF p.42)",
        trait_definition=(
            "Sweetness of the boiled storage root flesh, scored on a 4-point "
            "scale from not at all sweet to sweet."
        ),
        method_definition=(
            "Boil commercial-size storage roots of approximately the same "
            "dimensions, totally immersed, for approximately the same time "
            "for all accessions compared; score sweetness on the source's "
            "1/3/5/7 scale and record the average score of at least three "
            "people."
        ),
        procedure=(
            "Select commercial-size roots of similar dimensions, boil them "
            "fully immersed for a declared duration, and have at least three "
            "assessors score sweetness independently; record the average "
            "score and the individual scores."
        ),
        assumptions=[
            "The source states no root count, dimension tolerance, boiling duration, water temperature/altitude, cooling time or panel training; declare all of them.",
            "The 1/3/5/7 codes are ordinal sensory scores, not Brix or a chemical sugar measurement; do not convert them to a percentage or a 9-point scale.",
        ],
        scale_type="ordinal",
        value_domain={
            "description": "Source states: 1 not at all sweet; 3 slightly sweet; 5 moderately sweet; 7 sweet.",
            "allowed_values": [1, 3, 5, 7],
        },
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
        "id": f"c3310001-0000-4000-8000-{suffix:012d}",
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
    assert len(manifest["record_files"]) == 96, len(manifest["record_files"])
    assert len(manifest["source_files"]) == 2
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    namespace = manifest["pack_id"]
    provenance_base = {
        "created_by_type": "agent",
        "created_by": RUN,
        "accessed_date": DATE,
    }
    added = []
    new_files = []
    suffix = 97
    file_number = 97

    for trait in TRAITS:
        scope = {
            "taxon": "Ipomoea batatas (L.) Lam.",
            "stage": "boiled storage root",
            "anatomy": "storage root",
        }
        provenance = {
            **provenance_base,
            "evidence_locator": (
                f"{CITATION}, descriptor {trait['descriptor']}, {trait['page']}. "
                f"PDF sha256 {SHA}."
            ),
            "source_release": "1991",
        }
        trait_rec = record(
            "trait", suffix, namespace, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            {
                "trait_domains": ["quality"],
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
            trait["method_definition"], provenance, scope,
            {
                "procedure": trait["procedure"],
                "sampling_unit": "commercial-size storage roots; at least 3 assessors (root count not stated by source)",
                "assumptions": trait["assumptions"],
            },
        )
        new_files.append((f"{file_number:02d}-{trait['code']}-method.json", method_rec))
        method_id = method_rec["id"]
        suffix += 1
        file_number += 1

        scale_rec = record(
            "scale", suffix, namespace, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            {
                "scale_type": trait["scale_type"],
                "value_domain": trait["value_domain"],
            },
        )
        new_files.append((f"{file_number:02d}-{trait['code']}-scale.json", scale_rec))
        scale_id = scale_rec["id"]
        suffix += 1
        file_number += 1

        variable_rec = record(
            "variable", suffix, namespace, trait["code"], trait["label"],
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
            "locator": provenance["evidence_locator"],
            "source_id": SOURCE_ID,
            "domains": ["quality"],
        })

    for name, obj in new_files:
        dump(PACK / "records" / name, obj)

    new_rel = [f"records/{name}" for name, _ in new_files]
    manifest["record_files"].extend(new_rel)
    dump(PACK / "manifest.json", manifest)

    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel in new_rel:
        locks["files"][rel] = sha(PACK / rel)
    locks["files"] = dict(sorted(locks["files"].items()))
    dump(locks_path, locks)

    report = load(PACK / "report.json")
    report["records_candidate"] = len(manifest["record_files"])
    superseded = (
        "1991 section 6.2 continues with 6.2.9 boiled-storage-root sensory "
        "descriptors (consistency, undesirable colour, texture, sweetness); "
        "those are out of scope for PACK-EXPAND-016 and require a declared "
        "cooking/panel protocol."
    )
    replacement = (
        "PACK-EXPAND-016 did not include 6.2.9 boiled-storage-root sensory "
        "descriptors (consistency, undesirable colour, texture, sweetness); "
        "PACK-EXPAND-017 later added them from the same source with a "
        "declared cooking/panel protocol."
    )
    report["unresolved"] = [replacement if note == superseded else note for note in report["unresolved"]]
    report["unresolved"].extend([
        "PACK-EXPAND-017 6.2.9 sensory descriptors: the source prescribes no root count, boiling duration, water temperature/altitude, cooling time or panel training; studies must declare all of them.",
        "6.2.9.2 undesirable colour is nominal; the source's instruction to average at least three assessors is not meaningful for nominal classes. Record the modal class or full distribution and do not compute a mean code.",
        "6.2.9.1, 6.2.9.3 and 6.2.9.4 are ordinal sensory scores; do not treat them as continuous measurements, Brix values or chemical sugar/starch values.",
    ])
    report["validation"]["notes"] = (
        "Generated candidate pack; validate.py run on the mission branch. "
        "Structural pass only — NOT scientific approval. PACK-EXPAND-002 "
        "(2026-12-14) added 12 candidate traits from pack sources, "
        "PACK-EXPAND-016 (2026-12-16) added 8 quality/nutrition/postharvest "
        "traits from the 1991 full manual, and PACK-EXPAND-017 (2026-12-16) "
        "added 4 boiled-root sensory traits from the same manual (earlier "
        "records unchanged); see reports/pack-expansion-002/, "
        "reports/pack-expansion-016/ and reports/pack-expansion-017/."
    )
    dump(PACK / "report.json", report)

    baseline = {
        "mission": MARKER,
        "start_commit": "90c7a8316e4ff457f4c3d58678d4c63d0613ebd2",
        "foundation": {
            "branch": "research/pack-expand-016-sweetpotato-quality",
            "commit": "90c7a8316e4ff457f4c3d58678d4c63d0613ebd2",
            "pull_request": 69,
            "review_status": "draft, unmerged",
        },
        "crop": "sweetpotato",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 24,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 24 + len(TRAITS),
        "before_hashes": before_hashes,
        "added": added,
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-017: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
