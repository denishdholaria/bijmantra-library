#!/usr/bin/env python3
"""PACK-EXPAND-034: remaining cleanly encodable quinoa characterization descriptors.

Adds the two remaining unused 2013 characterization descriptors that are not
trial-management metadata or documented ambiguity/analyte-list gaps, from the
Bioversity/FAO/PROINPA/INIAF/IFAD manual already carried as quinoa source 01:

  7.2     Type of growth (nominal 1 herbaceous, 2 shrubby; no stage printed)
  7.9.12  Episperm colour (nominal 1-8 + 99; minimum descriptor; no stage printed)

Pre-existing 224 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 225-232, 8 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "quinoa" / "0.1.0"
RUN = "PACK-EXPAND-034 quinoa remaining characterization descriptors (agent)"
DATE = "2026-12-23"
START_COMMIT = "b8efa914e51bf20440075e7e78e611599eac7f1a"
MARKER = "PACK-EXPAND-034"
NAMESPACE = "bm-quinoa-wave3"
ID_PREFIX = "c3670001-0000-4000-8000-"
SOURCE_ID = "c3670000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/01-source.json"
SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"
RELEASE = "2013"
TAXON = "Chenopodium quinoa Willd."
CITATION = (
    "Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives "
    "(Bioversity International/FAO/PROINPA/INIAF/IFAD, 2013)"
)

TRAITS = [
    dict(
        code="type-of-growth-2013",
        label="Type of growth (quinoa, IPGRI descriptors)",
        descriptor="7.2",
        name="Type of growth",
        page="28",
        domains=["morphology"],
        scope={
            "anatomy": "whole plant (type of growth)",
        },
        trait_definition=(
            "Type of growth, scored 1 herbaceous or 2 shrubby "
            "(characterization descriptor 7.2)."
        ),
        method_definition=(
            "Inspect the whole plant and score type of growth as 1 herbaceous "
            "or 2 shrubby; declare observation stage, sample size and plant "
            "basis (characterization descriptor 7.2)."
        ),
        procedure=(
            "Inspect the whole plant and record 1 herbaceous or 2 shrubby; "
            "declare observation stage (not printed for 7.2), sample size, "
            "plant basis and any criteria used to distinguish herbaceous from "
            "shrubby growth."
        ),
        sampling_unit=(
            "whole plants (observation stage, sample size and plant basis "
            "unstated)"
        ),
        assumptions=[
            "Source prints only states 1 herbaceous and 2 shrubby for descriptor 7.2 and gives no observation stage, sample size, plant basis, height/woodiness threshold or measurement method; declare them. Section 7 preamble sampling instructions are printed for quantitative descriptors, while 7.2 is nominal; do not assume they apply silently.",
            "States are nominal categories, not an ordered severity scale; do not average codes as linear values or convert them to measurements.",
            "Distinct from growth habit (7.3, simple/branched to bottom third/second third/main panicle undefined); do not merge type of growth with branching architecture. Sowing density (7.1) is a trial-management descriptor and is not modeled here.",
        ],
        scale_type="nominal",
        allowed=[1, 2],
        scale_description=(
            "Source states: 1 herbaceous; 2 shrubby (type of growth; "
            "observation stage not printed)."
        ),
    ),
    dict(
        code="episperm-colour-2013",
        label="Episperm colour (quinoa, IPGRI descriptors)",
        descriptor="7.9.12",
        name="Episperm colour",
        page="35",
        minimum_descriptor=True,
        domains=["quality", "seed"],
        scope={
            "anatomy": "grain episperm",
        },
        trait_definition=(
            "Episperm colour, scored 1 transparent, 2 white, 3 cream, 4 light "
            "coffee, 5 coffee, 6 dark coffee, 7 reddish coffee, 8 black or 99 "
            "other (elaborate in descriptor 7.10 Remarks) (characterization "
            "descriptor 7.9.12, minimum descriptor)."
        ),
        method_definition=(
            "Inspect the grain episperm and score colour 1 transparent, 2 "
            "white, 3 cream, 4 light coffee, 5 coffee, 6 dark coffee, 7 "
            "reddish coffee, 8 black or 99 other (elaborate in descriptor 7.10 "
            "Remarks); declare observation stage, sample, lighting, "
            "magnification, grain preparation and colour chart "
            "(characterization descriptor 7.9.12, minimum descriptor)."
        ),
        procedure=(
            "Inspect the grain episperm and record 1 transparent, 2 white, 3 "
            "cream, 4 light coffee, 5 coffee, 6 dark coffee, 7 reddish coffee, "
            "8 black or 99 other; elaborate 99 in descriptor 7.10 Remarks and "
            "declare observation stage (not printed for 7.9.12), sample size, "
            "lighting, magnification, grain preparation/removal and colour "
            "chart."
        ),
        sampling_unit=(
            "grains/grain episperm (observation stage, sample size, "
            "preparation and colour chart unstated)"
        ),
        assumptions=[
            "Asterisked minimum descriptor in the source list; source prints states 1-8 plus 99 other (elaborate in descriptor 7.10 Remarks) and no observation stage, sample size, lighting, magnification, grain preparation or colour chart; declare them. Do not import physiological maturity from adjacent grain descriptors.",
            "Nominal colour categories include the coffee shade series (light, coffee, dark, reddish) and 99 other; do not treat them as an ordered scale or average codes as linear values. Keep 99 separate and elaborate it in descriptor 7.10 Remarks.",
            "Distinct grain layers/aspects: episperm colour (7.9.12) versus pericarp colour (7.9.10), perigonium colour (7.9.3), episperm appearance (7.9.11) and pericarp aspect (7.9.9); do not merge layer colours or substitute appearance for colour. Grain preparation/removal is not prescribed for this descriptor; declare it per study.",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3, 4, 5, 6, 7, 8, 99],
        scale_description=(
            "Source states: 1 transparent; 2 white; 3 cream; 4 light coffee; "
            "5 coffee; 6 dark coffee; 7 reddish coffee; 8 black; 99 other "
            "(elaborate in descriptor 7.10 Remarks) (minimum descriptor; grain "
            "episperm)."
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
    assert len(manifest["record_files"]) == 224, len(manifest["record_files"])
    assert manifest["source_files"] == [SOURCE_REL], manifest["source_files"]
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    source_before_hash = sha(PACK / SOURCE_REL)
    source_meta = load(PACK / SOURCE_REL)
    assert source_meta["id"] == SOURCE_ID
    assert SHA in source_meta["evidence_locator"]
    assert source_meta["release"] == "IPGRI quinoa descriptors book (descriptor numbering as printed)"
    assert source_meta["licence_status"] == "unverified"
    assert source_meta["redistribution_allowed"] is False

    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 224, report["records_candidate"]
    for trait in TRAITS:
        for domain in trait["domains"]:
            assert domain in report["coverage_domains"], domain

    added = []
    new_files = []
    suffix = 225
    file_number = 225

    for trait in TRAITS:
        min_note = " (minimum descriptor)" if trait.get("minimum_descriptor") else ""
        evidence_locator = (
            f"{CITATION}, characterization descriptor {trait['descriptor']} "
            f"{trait['name']}{min_note}, printed p.{trait['page']}. "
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

        scale_details = {
            "scale_type": "nominal",
            "value_domain": {
                "description": trait["scale_description"],
                "allowed_values": trait["allowed"],
            },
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
            "scale_type": trait["scale_type"],
            "allowed_values": trait["allowed"],
        }
        if trait.get("minimum_descriptor"):
            entry["minimum_descriptor"] = True
        added.append(entry)

    assert suffix == 233 and file_number == 233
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
        "PACK-EXPAND-034 adds the two remaining cleanly encodable unused quinoa 2013 characterization descriptors (7.2 Type of growth; 7.9.12 Episperm colour, minimum descriptor) as 8 candidate records (suffixes 225-232); the pack now has 58 trait slugs / 232 records. Both print no observation stage (not invented). 7.9.12 is an asterisked minimum descriptor; 7.2 is a nominal whole-plant growth-type category.",
        "PACK-EXPAND-034 scale semantics: nominal scales 7.2 [1,2] (1 herbaceous, 2 shrubby) and 7.9.12 [1..8,99] (transparent, white, cream, light coffee, coffee, dark coffee, reddish coffee, black, 99 other elaborated in descriptor 7.10 Remarks). Do not average nominal codes as linear values or convert categories to measurements.",
        "PACK-EXPAND-034 key caveats: 7.2 prints no stage/sample size/plant basis/woodiness threshold and must not be merged with growth habit (7.3); section 7 quantitative-descriptor preamble rules are not silently applied; 7.9.12 prints no stage/sample/lighting/magnification/grain preparation/colour chart, keeps coffee shade series and 99 other elaborated in 7.10 Remarks, and grain layer colours/appearance (7.9.3, 7.9.9, 7.9.10, 7.9.11) must not be merged. Remaining quinoa manual descriptors are documented gaps/policy exclusions: 7.1 sowing density and 8.1 sowing date are trial-management descriptors (not encoded), 8.12 harvest index prints an ambiguous formula layout without unit (do not encode guessed parentheses), 8.14/8.14.1 seed protein composition/essential amino acids is an analyte list plus mg/g protein heading without a per-sample scale (not encoded).",
        "PACK-EXPAND-034 CO_367 lookup: local workbook scientific-library/resources/CO_367.xlsx (sha256 a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c; 41 data rows) inspected on 2026-12-23; no mapping accepted. No direct candidate found for 7.2 (CO_367:0000013 GH_E_1to7 Plant growth habit, trait CO_367:0000014, method CO_367:0000015, scale CO_367:0000016 1-3-5-7 Ordinal at Maturity (~ BBCH 89), is growth-habit descriptor 7.3, not type of growth) or 7.9.12 (no episperm or pericarp colour variable; CO seed average RGB variables CO_367:0000138 Seed average red color, CO_367:0000142 Seed average green color and CO_367:0000145 Seed average blue color are numerical image colour metrics, not categorical episperm colour; CO_367:0000071 Panicle color is a different organ).",
        "PACK-EXPAND-034 append-only metadata: all 224 pre-existing records and earlier lock values remain byte-unchanged; source 01 remains byte-unchanged (legacy release field; PDF SHA-256 ec435f... matches 2013 manual). New 034 records use local_code token '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; no new source file was added.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-034 (2026-12-23) added the two remaining cleanly encodable candidate quinoa characterization descriptors from the 2013 manual (7.2 Type of growth; 7.9.12 Episperm colour, minimum descriptor); pre-existing 224 records unchanged; quinoa now has 58 trait slugs / 232 records; see reports/pack-expansion-034/."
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
        "crop": "quinoa",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 56,
        "before_trait_records": 56,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 58,
        "after_trait_records": 58,
        "before_hashes": before_hashes,
        "source_file_sha256": source_before_hash,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives",
            "publisher": "Bioversity International, FAO, PROINPA, INIAF and IFAD",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local copy re-verified 2026-12-23 against source 01 recorded SHA-256 (CGSPACE item 10568/69165)",
            "url": "https://hdl.handle.net/10568/69165",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-64 (PACK-EXPAND-003) use legacy local_code token '-2010-'; records 01-16 carry source_release '2010' and records 17-64 carry source_release 'IPGRI quinoa descriptors book (descriptor numbering as printed)' although the manual is dated 2013. Records 65-104 (PACK-EXPAND-021), 105-144 (PACK-EXPAND-031), 145-184 (PACK-EXPAND-032) and 185-224 (PACK-EXPAND-033) use '-2013-' and source_release '2013'. All 224 remain byte-unchanged. PACK-EXPAND-034 records (225-232) use '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; source 01 remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-034: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
