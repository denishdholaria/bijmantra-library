#!/usr/bin/env python3
"""PACK-EXPAND-016: sweetpotato quality/nutrition/postharvest completion.

Adds the eight 1991 quality-characteristic descriptors (6.2.1-6.2.8) from
the full CIP/AVRDC/IBPGR manual, which the 2010 key booklet only summarises:

  dry matter %, nitrogen % (Kjeldahl), crude fibre % fresh weight,
  starch % dry weight, total alcohol-soluble sugar %, carotene mg/100 g
  fresh weight, keeping quality (3/5/7), sprouting ability (30-day count).

Pre-existing records are byte-unchanged. New records continue the pack's
ID/file sequence. Candidate status only; no scientific, licence or
publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "sweetpotato" / "0.1.0"
RUN = "PACK-EXPAND-016 sweetpotato quality completion (agent)"
DATE = "2026-12-16"
MARKER = "PACK-EXPAND-016"
SOURCE_ID = "c3310000-0000-4000-8000-000000000002"
SHA = "c03a5edf03c0bec726b82ce591af00c1f8daa761685b6c9adf23d4f8de3bd28f"
CITATION = "CIP, AVRDC and IBPGR (1991) Descriptors for Sweet Potato, Huamán (ed.)"

SOURCE = {
    "id": SOURCE_ID,
    "title": "Descriptors for sweet potato",
    "publisher": "International Board for Plant Genetic Resources (IBPGR); International Potato Center (CIP); Asian Vegetable Research and Development Center (AVRDC)",
    "url": "https://hdl.handle.net/10568/72951",
    "source_type": "institutional-manual",
    "accessed_date": DATE,
    "evidence_locator": (
        "Full 52-page PDF (CIP/AVRDC/IBPGR 1991, Huamán ed.), descriptors "
        "6.2.1-6.2.8, printed pp.75-76. PDF sha256 "
        f"{SHA} (CGSpace bitstream fb906b39-0c9f-47d7-abde-ef018f1fc721)."
    ),
    "licence_status": "unverified",
    "redistribution_allowed": False,
    "release": "1991",
    "sha256": SHA,
    "notes": (
        "Access depth: full_original read as page images (no text layer) for "
        "printed pp.75-76. Paraphrases only; no tables or figures reproduced. "
        "CGSpace item 10568/72951. The 52-page PDF also contains 6.2.9 and "
        "sections 7-8, which were not used for this mission."
    ),
}

TRAITS = [
    dict(
        code="storage-root-dry-matter-content-1991",
        stage="postharvest (storage root sample)",
        label="Storage root dry matter content (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.1",
        page="printed p.75 (PDF p.39)",
        domains=["quality"],
        trait_definition=(
            "Dry matter content of the storage root, expressed as a percentage "
            "of root weight."
        ),
        method_definition=(
            "Determine storage root dry matter content and report it as a "
            "percentage; the source names the characteristic but prescribes "
            "no method."
        ),
        procedure=(
            "Sample storage roots, determine dry matter content, and report "
            "the percentage; declare the drying or computation method and the "
            "weight basis."
        ),
        sampling_unit="storage roots (sample size not stated by source)",
        assumptions=[
            "The source gives no method, sample size or formula; studies must declare the drying/computation method and whether the denominator is fresh weight.",
            "Do not pool values produced by different drying or computation methods.",
        ],
        scale_type="continuous",
        value_domain={"description": "Dry matter content in percent (0-100).", "minimum": 0, "maximum": 100},
        unit="%",
    ),
    dict(
        code="storage-root-nitrogen-content-1991",
        stage="postharvest (storage root sample)",
        label="Storage root nitrogen content (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.2",
        page="printed p.75 (PDF p.39)",
        domains=["quality", "nutrient"],
        trait_definition=(
            "Nitrogen content of the storage root, expressed as a percentage "
            "and determined by the Kjeldahl method."
        ),
        method_definition=(
            "Determine storage root nitrogen content by the Kjeldahl method "
            "and report it as a percentage."
        ),
        procedure=(
            "Apply the Kjeldahl method to storage root samples and report "
            "nitrogen as a percentage of the declared basis."
        ),
        sampling_unit="storage root samples (sample size and basis not stated by source)",
        assumptions=[
            "The source does not state sample size or whether the percentage is on a fresh or dry weight basis; declare the basis.",
            "Nitrogen content is not protein content; any protein conversion requires a separately declared factor.",
        ],
        scale_type="continuous",
        value_domain={"description": "Nitrogen content in percent (0-100).", "minimum": 0, "maximum": 100},
        unit="% N",
    ),
    dict(
        code="storage-root-crude-fibre-1991",
        stage="postharvest (storage root sample)",
        label="Storage root crude fibre (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.3",
        page="printed p.75 (PDF p.39)",
        domains=["quality", "nutrient"],
        trait_definition=(
            "Crude fibre content of the storage root, expressed as a "
            "percentage of fresh weight."
        ),
        method_definition=(
            "Determine crude fibre content as a percentage of fresh weight; "
            "the source cites Hammett, Hernandez and Miller (1966) for "
            "suggested methodology."
        ),
        procedure=(
            "Apply the cited crude-fibre method to storage root samples and "
            "report the result as percentage fresh weight."
        ),
        sampling_unit="storage root samples (sample size not stated by source)",
        assumptions=[
            "The cited methodology was not inspected; studies must declare the exact crude-fibre protocol.",
            "The source fixes the fresh-weight basis; do not substitute dry-weight values.",
        ],
        scale_type="continuous",
        value_domain={"description": "Crude fibre in percent fresh weight (0-100).", "minimum": 0, "maximum": 100},
        unit="% fresh weight",
    ),
    dict(
        code="storage-root-starch-content-1991",
        stage="postharvest (storage root sample)",
        label="Storage root starch content (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.4",
        page="printed p.76 (PDF p.40)",
        domains=["quality", "nutrient"],
        trait_definition=(
            "Starch content of the storage root, expressed as a percentage of "
            "dry weight."
        ),
        method_definition=(
            "Determine starch content as a percentage of dry weight; the "
            "source cites Pharr and Sox (1982) and Jones et al. (1977) for "
            "suggested methodology."
        ),
        procedure=(
            "Apply a cited starch assay to dried storage root samples and "
            "report the result as percentage dry weight."
        ),
        sampling_unit="storage root samples (sample size not stated by source)",
        assumptions=[
            "The cited methods were not inspected; studies must declare the exact starch assay.",
            "The source fixes the dry-weight basis; do not pool with fresh-weight starch values.",
        ],
        scale_type="continuous",
        value_domain={"description": "Starch in percent dry weight (0-100).", "minimum": 0, "maximum": 100},
        unit="% dry weight",
    ),
    dict(
        code="storage-root-total-alcohol-soluble-sugar-1991",
        stage="postharvest (storage root sample)",
        label="Storage root total alcohol-soluble sugar (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.5",
        page="printed p.76 (PDF p.40)",
        domains=["quality", "nutrient"],
        trait_definition=(
            "Total alcohol-soluble sugar content of the storage root, "
            "expressed as a percentage."
        ),
        method_definition=(
            "Determine total alcohol-soluble sugar content by the "
            "phenol-sulfuric method (Hodge and Hofreiter 1972) and report it "
            "as a percentage."
        ),
        procedure=(
            "Extract alcohol-soluble sugars, apply the phenol-sulfuric "
            "method, and report the result as a percentage on the declared "
            "basis."
        ),
        sampling_unit="storage root samples (sample size and basis not stated by source)",
        assumptions=[
            "The source does not state sample size or whether the percentage is on a fresh or dry weight basis; declare both.",
            "The phenol-sulfuric method measures total carbohydrate under the stated extraction; do not equate it with a single sugar.",
        ],
        scale_type="continuous",
        value_domain={"description": "Total alcohol-soluble sugar in percent (0-100).", "minimum": 0, "maximum": 100},
        unit="%",
    ),
    dict(
        code="storage-root-carotene-content-1991",
        stage="postharvest (storage root sample)",
        label="Storage root carotene content (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.6",
        page="printed p.76 (PDF p.40)",
        domains=["quality", "nutrient"],
        trait_definition=(
            "Carotene content of the storage root, expressed in milligrams "
            "per 100 grams fresh weight."
        ),
        method_definition=(
            "Determine carotene content in mg/100 g fresh weight; the source "
            "cites Reddy and Sistrunk (1981) for suggested methodology."
        ),
        procedure=(
            "Apply the cited carotene method to fresh storage root samples "
            "and report mg/100 g fresh weight."
        ),
        sampling_unit="storage root samples (sample size not stated by source)",
        assumptions=[
            "The source says 'carotene' without naming beta-carotene or a specific isomer; declare the analyte.",
            "The cited methodology was not inspected; studies must declare the exact assay and calculation.",
        ],
        scale_type="continuous",
        value_domain={"description": "Carotene in mg per 100 g fresh weight (minimum 0).", "minimum": 0},
        unit="mg/100 g fresh weight",
    ),
    dict(
        code="storage-root-keeping-quality-1991",
        stage="stored storage root",
        label="Keeping quality of stored storage roots (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.7",
        page="printed p.76 (PDF p.40)",
        domains=["quality", "postharvest"],
        trait_definition=(
            "Keeping quality of stored storage roots, scored 3 poor, 5 medium "
            "or 7 good."
        ),
        method_definition=(
            "Observe stored storage roots and rate keeping quality as 3 poor, "
            "5 medium or 7 good."
        ),
        procedure=(
            "Store roots under declared conditions and assess keeping quality "
            "on the three-point scale."
        ),
        sampling_unit="stored storage roots (sample size, duration and conditions not stated by source)",
        assumptions=[
            "The source does not state storage duration, temperature, humidity or sample size; declare all four.",
            "Keep the 3/5/7 ordinal scale; do not convert it to a percentage or a continuous score.",
        ],
        scale_type="ordinal",
        value_domain={"description": "Source states: 3 poor; 5 medium; 7 good.", "allowed_values": [3, 5, 7]},
        unit=None,
    ),
    dict(
        code="storage-root-sprouting-ability-1991",
        stage="30 days after storage",
        label="Sprouting ability of stored storage roots (sweetpotato, IBPGR 1991 descriptors)",
        descriptor="6.2.8",
        page="printed p.76 (PDF p.40)",
        domains=["postharvest"],
        trait_definition=(
            "Number of sprouts per storage root after 30 days of storage, "
            "averaged over ten medium-sized roots."
        ),
        method_definition=(
            "Store medium-sized storage roots for 30 days, count sprouts on "
            "each of ten average roots, and report the number of sprouts per "
            "root."
        ),
        procedure=(
            "Select ten medium-sized roots, store them for 30 days under "
            "declared conditions, count sprouts per root, and report the mean."
        ),
        sampling_unit="10 medium-sized storage roots",
        assumptions=[
            "The source does not state storage temperature, humidity or light conditions; declare them.",
            "The source counts sprouts per root; do not substitute an ordinal sprouting score from another scale.",
        ],
        scale_type="continuous",
        value_domain={"description": "Mean number of sprouts per root after 30 days (minimum 0).", "minimum": 0},
        unit="sprouts per root",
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
    assert len(manifest["record_files"]) == 64, len(manifest["record_files"])
    assert len(manifest["source_files"]) == 1
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    dump(PACK / "sources" / "02-source.json", SOURCE)

    namespace = manifest["pack_id"]
    provenance_base = {
        "created_by_type": "agent",
        "created_by": RUN,
        "accessed_date": DATE,
    }
    added = []
    new_files = []
    suffix = 65
    file_number = 65

    for trait in TRAITS:
        scope = {
            "taxon": "Ipomoea batatas (L.) Lam.",
            "stage": trait["stage"],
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

        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": trait["value_domain"],
        }
        if trait["unit"]:
            scale_details["unit"] = trait["unit"]
        scale_rec = record(
            "scale", suffix, namespace, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope, scale_details,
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
            "domains": trait["domains"],
        })

    for name, obj in new_files:
        dump(PACK / "records" / name, obj)

    new_rel = [f"records/{name}" for name, _ in new_files]
    manifest["record_files"].extend(new_rel)
    manifest["source_files"].append("sources/02-source.json")
    dump(PACK / "manifest.json", manifest)

    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel in new_rel:
        locks["files"][rel] = sha(PACK / rel)
    locks["files"] = dict(sorted(locks["files"].items()))
    dump(locks_path, locks)

    report = load(PACK / "report.json")
    report["sources_checked"] = 2
    report["records_candidate"] = len(manifest["record_files"])
    for domain in ("nutrient", "postharvest"):
        if domain not in report["coverage_domains"]:
            report["coverage_domains"].append(domain)
    report["unresolved"].extend([
        "PACK-EXPAND-016 1991 quality descriptors: several methods are cited only by reference (crude fibre, starch, carotene) or are unspecified (dry matter); studies must declare and cite the exact assay.",
        "1991 nitrogen content is elemental nitrogen, not protein; the source gives no fresh/dry basis for nitrogen, sugar or dry matter. Declare the basis and do not pool methods.",
        "1991 keeping quality and sprouting ability state no storage duration/conditions (sprouting fixes 30 days only); declare the storage environment and sample size.",
        "1991 section 6.2 continues with 6.2.9 boiled-storage-root sensory descriptors (consistency, undesirable colour, texture, sweetness); those are out of scope for PACK-EXPAND-016 and require a declared cooking/panel protocol.",
    ])
    report["validation"]["notes"] = (
        "Generated candidate pack; validate.py run on the mission branch. Structural pass "
        "only — NOT scientific approval. PACK-EXPAND-002 (2026-12-14) added "
        "12 candidate traits from pack sources and PACK-EXPAND-016 "
        "(2026-12-16) added 8 quality/nutrition/postharvest traits from the "
        "1991 full manual (v1 records unchanged); see reports/pack-expansion-002/ "
        "and reports/pack-expansion-016/."
    )
    dump(PACK / "report.json", report)

    baseline = {
        "mission": MARKER,
        "start_commit": "e1006ee13232a230736f4e84dc3583e1f6ec6fe3",
        "foundation": {
            "branch": "research/pack-expand-015-legume-completions",
            "commit": "e1006ee13232a230736f4e84dc3583e1f6ec6fe3",
            "pull_request": 68,
            "review_status": "draft, unmerged",
        },
        "crop": "sweetpotato",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 16,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 16 + len(TRAITS),
        "before_hashes": before_hashes,
        "added": added,
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-016: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
