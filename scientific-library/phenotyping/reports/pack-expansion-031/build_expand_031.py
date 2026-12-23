#!/usr/bin/env python3
"""PACK-EXPAND-031: quinoa characterization and abiotic-stress descriptors.

Adds ten unused descriptors from the 2013 Bioversity/FAO/PROINPA/INIAF/IFAD
manual already carried as quinoa source 01:

  7.5.1   Main stem shape (nominal 1/2)
  7.5.2   Main stem diameter [mm] (continuous mm)
  7.5.4   Presence of pigmented axils (nominal 0/1/2 including undetermined)
  7.5.5   Presence of striae (nominal 0/1)
  7.6.1   Presence of branching (nominal 0/1)
  7.7.1   Leaf shape (nominal 1/2)
  7.7.2   Leaf margin (nominal 1/2/3)
  7.8.1   Male sterility (nominal 0/1)
  9.2     Reaction to high temperatures (ordinal susceptibility 1/3/5/7/9)
  9.4     Reaction to high soil moisture (ordinal susceptibility 1/3/5/7/9)

Pre-existing 104 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 105-144, 40 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "quinoa" / "0.1.0"
RUN = "PACK-EXPAND-031 quinoa characterization and abiotic-stress descriptors (agent)"
DATE = "2026-12-23"
START_COMMIT = "8c3ab13178da45786c47c80f99b54ff38800015e"
MARKER = "PACK-EXPAND-031"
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
STRESS_SCALE_SUFFIX = " (section 9 susceptibility scale printed p.38)"
STRESS_STATES = (
    "1 very low or no visible sign of susceptibility; 3 low; 5 intermediate; "
    "7 high; 9 very high (section 9 susceptibility scale, printed p.38)"
)

TRAITS = [
    dict(
        code="main-stem-shape-2013",
        label="Main stem shape (quinoa, IPGRI descriptors)",
        descriptor="7.5.1",
        name="Main stem shape",
        section="characterization",
        page="28",
        domains=["morphology"],
        scope={"stage": "physiological maturity", "anatomy": "main stem (bottom third, cross section)"},
        trait_definition=(
            "Main stem cross-sectional shape in the bottom third at physiological "
            "maturity, scored as 1 cylindrical or 2 angular (characterization "
            "descriptor 7.5.1)."
        ),
        method_definition=(
            "At physiological maturity observe a cross-sectional view of the "
            "main stem bottom third and score 1 cylindrical or 2 angular; see "
            "printed Fig. 4 (not reproduced) (characterization descriptor 7.5.1)."
        ),
        procedure=(
            "At physiological maturity, view or cut the main stem in cross-section "
            "in the bottom third and record 1 cylindrical or 2 angular; declare "
            "section height, cutting/view method, orientation and sample."
        ),
        sampling_unit="main stem cross-sections at physiological maturity (sample size unstated)",
        assumptions=[
            "Source prints 'Cross sectional view. Observed on the bottom third at physiological maturity. See Fig. 4.' Fig. 4 is not reproduced; declare exact section height within the bottom third, cutting/view method, orientation and sample size.",
            "Nominal states 1 cylindrical and 2 angular describe shape only; do not convert to diameter or transverse area and do not average codes as linear measurements.",
            "Distinct from main stem diameter (7.5.2), main stem colour (7.5.3) and plant height (7.4); record alongside measurements without merging states.",
        ],
        scale_type="nominal",
        allowed=[1, 2],
        scale_description=(
            "Source states: 1 cylindrical; 2 angular (main stem cross-section in "
            "the bottom third at physiological maturity)."
        ),
    ),
    dict(
        code="main-stem-diameter-2013",
        label="Main stem diameter [mm] (quinoa, IPGRI descriptors)",
        descriptor="7.5.2",
        name="Main stem diameter [mm]",
        section="characterization",
        page="29",
        domains=["morphology"],
        scope={"stage": "physiological maturity", "anatomy": "main stem (middle of bottom third)"},
        trait_definition=(
            "Main stem diameter in millimetres recorded in the middle of the plant "
            "bottom third at physiological maturity, average of at least 10 plants "
            "(characterization descriptor 7.5.2)."
        ),
        method_definition=(
            "At physiological maturity measure main stem diameter in millimetres "
            "in the middle of the plant bottom third and average at least 10 "
            "plants; declare measuring device and sample (characterization "
            "descriptor 7.5.2)."
        ),
        procedure=(
            "At physiological maturity, measure the main stem diameter in the "
            "middle of the plant bottom third for at least 10 plants, average the "
            "measurements and record in mm; declare device, exact height, rounding "
            "and whether stems were live or dry."
        ),
        sampling_unit="main stems at physiological maturity; average of at least 10 plants",
        assumptions=[
            "Source requires measurement in the middle of the plant bottom third at physiological maturity and an average of at least 10 plants; it does not name the measuring device, exact height, rounding precision or measurements per stem. Declare them.",
            "Record in millimetres [mm]; source prints no numeric minimum, maximum or class thresholds. Minimum 0 is a definitional lower bound for a diameter, not a printed threshold.",
            "Distinct from main stem shape (7.5.1), main stem colour (7.5.3) and plant height (7.4); declare cross-sectional axis and stem condition before pooling studies.",
        ],
        scale_type="continuous",
        unit="mm",
        minimum=0,
        scale_description=(
            "Main stem diameter in millimetres in the middle of the plant bottom "
            "third at physiological maturity (average of at least 10 plants; lower "
            "bound 0)."
        ),
    ),
    dict(
        code="pigmented-axils-presence-2013",
        label="Presence of pigmented axils (quinoa, IPGRI descriptors)",
        descriptor="7.5.4",
        name="Presence of pigmented axils",
        section="characterization",
        page="29",
        domains=["morphology"],
        scope={"stage": "flowering", "anatomy": "main stem and primary branch axils"},
        trait_definition=(
            "Presence of pigmented axils observed at the intersection of main stem "
            "and primary branches at flowering, scored 0 absent, 1 present or 2 "
            "undetermined (characterization descriptor 7.5.4)."
        ),
        method_definition=(
            "At flowering observe the intersection of main stem and primary "
            "branches and score pigmented axils 0 absent, 1 present or 2 "
            "undetermined (for example plants with red stem and branches where "
            "patency cannot be seen) (characterization descriptor 7.5.4)."
        ),
        procedure=(
            "At flowering, inspect axils where primary branches meet the main stem "
            "and record 0 absent, 1 present or 2 undetermined (for example plants "
            "with red stem and branches where presence cannot be seen); declare "
            "lighting, plant sample and number of axils inspected."
        ),
        sampling_unit="axils at main stem and primary branch intersections at flowering (number of plants/axils unstated)",
        assumptions=[
            "Source defines state 2 as 'Undetermined (e.g. plants with red stem and branches, where the presence of pigmented axils cannot be seen.)'; retain 2 as a printed state and do not collapse it into absent or present without a declared rule.",
            "Observed at flowering at the intersection of main stem and primary branches; source gives no sample size, number of axils per plant or lighting protocol. Declare them.",
            "Nominal 0/1/2 codes are not a pigment intensity scale; do not average codes as linear measurements or pool with main stem colour (7.5.3).",
        ],
        scale_type="nominal",
        allowed=[0, 1, 2],
        scale_description=(
            "Source states: 0 absent; 1 present; 2 undetermined (e.g. plants with "
            "red stem and branches where presence of pigmented axils cannot be seen)."
        ),
    ),
    dict(
        code="stem-striae-presence-2013",
        label="Presence of striae (quinoa, IPGRI descriptors)",
        descriptor="7.5.5",
        name="Presence of striae",
        section="characterization",
        page="30",
        domains=["morphology"],
        scope={"stage": "flowering", "anatomy": "main stem"},
        trait_definition=(
            "Presence of striae on the main stem at plant flowering, scored 0 "
            "absent or 1 present (characterization descriptor 7.5.5)."
        ),
        method_definition=(
            "At plant flowering inspect the main stem and score presence of striae "
            "0 absent or 1 present (characterization descriptor 7.5.5)."
        ),
        procedure=(
            "At plant flowering, inspect the main stem for streaks or stripes and "
            "record 0 absent or 1 present; declare stem section, lighting, any "
            "magnification and sample."
        ),
        sampling_unit="main stems at plant flowering (sample size and stem section unstated)",
        assumptions=[
            "Source prints only 0 absent and 1 present, observed on the main stem at plant flowering; declare stem section, lighting, magnification if used and sample size.",
            "Nominal binary presence/absence; do not include striae colour (7.5.6) in this state and do not recode or average codes.",
            "Distinct from main stem colour (7.5.3) and striae colour (7.5.6); record separately.",
        ],
        scale_type="nominal",
        allowed=[0, 1],
        scale_description="Source states: 0 absent; 1 present (main stem striae at plant flowering).",
    ),
    dict(
        code="branching-presence-2013",
        label="Presence of branching (quinoa, IPGRI descriptors)",
        descriptor="7.6.1",
        name="Presence of branching",
        section="characterization",
        page="30",
        domains=["morphology"],
        scope={"anatomy": "whole plant (branching)"},
        trait_definition=(
            "Presence of branching scored 0 absent or 1 present "
            "(characterization descriptor 7.6.1)."
        ),
        method_definition=(
            "Inspect the plant for branching and score 0 absent or 1 present "
            "(characterization descriptor 7.6.1)."
        ),
        procedure=(
            "Inspect the plant and record whether branching is absent (0) or "
            "present (1); declare growth stage, which nodes or branches were "
            "assessed and sample."
        ),
        sampling_unit="whole plants (growth stage, sample size and branch definition unstated)",
        assumptions=[
            "Source prints only 0 absent and 1 present and gives no observation stage, branch-size threshold or plant-part detail. Declare growth stage, what counts as a branch, sample size and protocol.",
            "Nominal presence/absence is not a branch count or branchiness score; do not equate with number of primary branches (7.6.2), position of primary branches (7.6.3) or ordinal branchiness scoring systems.",
            "Record separately from other branching descriptors; do not average 0/1 codes as measurements.",
        ],
        scale_type="nominal",
        allowed=[0, 1],
        scale_description="Source states: 0 absent; 1 present (presence of branching).",
    ),
    dict(
        code="leaf-shape-2013",
        label="Leaf shape (quinoa, IPGRI descriptors)",
        descriptor="7.7.1",
        name="Leaf shape",
        section="characterization",
        page="30",
        domains=["morphology"],
        scope={"stage": "full flowering", "anatomy": "mid third leaves of main stem"},
        trait_definition=(
            "Leaf shape of mid third leaves of the main stem selected from at least "
            "10 plants at full flowering, scored 1 rhomboidal or 2 triangular "
            "(characterization descriptor 7.7.1)."
        ),
        method_definition=(
            "At full flowering select mid third leaves of the main stem from at "
            "least 10 plants and score leaf shape 1 rhomboidal or 2 triangular "
            "(characterization descriptor 7.7.1)."
        ),
        procedure=(
            "At full flowering, select mid third leaves of the main stem from at "
            "least 10 plants, view the leaf outline and record 1 rhomboidal or 2 "
            "triangular; declare leaf position, sample and whether margin teeth were considered."
        ),
        sampling_unit="mid third leaves of the main stem from at least 10 plants at full flowering",
        assumptions=[
            "Section 7.7 preamble instructs describing mid third leaves of the main stem, selected from at least 10 plants, at full flowering; source does not state leaf number per plant, orientation or whether margin teeth inform shape. Declare them.",
            "Nominal states 1 rhomboidal and 2 triangular are shape classes; do not convert to length/width ratios or average codes.",
            "Distinct from leaf margin (7.7.2), leaf size (7.7.4-7.7.6) and leaf colour (7.7.7-7.7.9); record side by side where measured.",
        ],
        scale_type="nominal",
        allowed=[1, 2],
        scale_description=(
            "Source states: 1 rhomboidal; 2 triangular (mid third main-stem "
            "leaves at full flowering)."
        ),
    ),
    dict(
        code="leaf-margin-2013",
        label="Leaf margin (quinoa, IPGRI descriptors)",
        descriptor="7.7.2",
        name="Leaf margin",
        section="characterization",
        page="31",
        domains=["morphology"],
        scope={"stage": "full flowering", "anatomy": "mid third leaves of main stem"},
        trait_definition=(
            "Leaf margin of mid third leaves of the main stem selected from at "
            "least 10 plants at full flowering, scored 1 entire, 2 dentate or 3 "
            "serrate (characterization descriptor 7.7.2)."
        ),
        method_definition=(
            "At full flowering select mid third leaves of the main stem from at "
            "least 10 plants and score leaf margin 1 entire, 2 dentate or 3 "
            "serrate (characterization descriptor 7.7.2)."
        ),
        procedure=(
            "At full flowering, select mid third leaves of the main stem from at "
            "least 10 plants, inspect the margin and record 1 entire, 2 dentate or "
            "3 serrate; declare leaf position, magnification and sample."
        ),
        sampling_unit="mid third leaves of the main stem from at least 10 plants at full flowering",
        assumptions=[
            "Section 7.7 preamble instructs describing mid third leaves of the main stem, selected from at least 10 plants, at full flowering; source prints no magnification, leaf number per plant or distinction within the mid third. Declare them.",
            "Nominal states 1 entire, 2 dentate and 3 serrate are printed categorical codes, not an ordered severity scale; do not average codes as linear values or recode to other state numbers.",
            "Distinct from leaf shape (7.7.1) and number of teeth on leaf blade (7.7.3); record separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3],
        scale_description="Source states: 1 entire; 2 dentate; 3 serrate.",
    ),
    dict(
        code="male-sterility-2013",
        label="Male sterility (quinoa, IPGRI descriptors)",
        descriptor="7.8.1",
        name="Male sterility",
        section="characterization",
        page="32",
        domains=["reproductive"],
        scope={"stage": "full flowering", "anatomy": "flowers (anthers and stigma)"},
        trait_definition=(
            "Male sterility observed at full flowering, scored 0 absent (stigma "
            "exsertion) or 1 present (absence of anthers) (characterization "
            "descriptor 7.8.1)."
        ),
        method_definition=(
            "At full flowering observe flowers and score male sterility 0 absent "
            "(stigma exsertion) or 1 present (absence of anthers) "
            "(characterization descriptor 7.8.1)."
        ),
        procedure=(
            "At full flowering, inspect flowers for anthers and stigma exsertion "
            "and record 0 absent (stigma exsertion) or 1 present (absence of "
            "anthers); declare how flowers were sampled, whether bagging or "
            "fertility tests were used and whether scoring was per flower or plant."
        ),
        sampling_unit="flowers at full flowering (number of flowers/plants and scoring protocol unstated)",
        assumptions=[
            "Source prints 0 Absent (stigma exsertion) and 1 Present (absence of anthers), observed at full flowering; the absence/presence refers to male sterility (anther absence), not general flower presence. Retain the printed parentheticals.",
            "Source gives no magnification, number of flowers or plants scored, bagging, pollen viability or seed-set confirmation protocol. Declare them; do not infer male sterility from exserted stigma alone without declaring the criterion.",
            "Nominal 0/1 class; do not pool with other reproductive traits or infer genetic male sterility status from a single flower.",
        ],
        scale_type="nominal",
        allowed=[0, 1],
        scale_description=(
            "Source states: 0 absent (stigma exsertion); 1 present (absence of "
            "anthers)."
        ),
    ),
    dict(
        code="reaction-to-high-temperatures-2013",
        label="Reaction to high temperatures (quinoa, IPGRI descriptors)",
        descriptor="9.2",
        name="Reaction to high temperatures",
        section="evaluation",
        page="39",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to high temperatures scored under natural conditions during "
            "warm season on the section 9 susceptibility scale from 1 very low or "
            "no visible sign of susceptibility to 9 very high (evaluation "
            "descriptor 9.2)."
        ),
        method_definition=(
            "Under natural conditions during warm season, score reaction to high "
            "temperatures on the susceptibility scale 1 very low or no visible "
            "sign of susceptibility, 3 low, 5 intermediate, 7 high or 9 very high "
            "(evaluation descriptor 9.2)."
        ),
        procedure=(
            "Observe plants under natural high-temperature conditions during warm "
            "season and record susceptibility 1 very low or no visible sign, 3 "
            "low, 5 intermediate, 7 high or 9 very high; specify the conditions."
        ),
        sampling_unit="plants under natural conditions during warm season (sample size and scoring timing unstated)",
        assumptions=[
            "Recorded under natural conditions during warm season only; section 9 requires conditions to be clearly specified. Declare location, season/warm period, temperature or heat event if recorded, plant part and scoring timing.",
            "Lower scores mean lower susceptibility (greater heat tolerance): 1 = very low or no visible sign of susceptibility; 9 = very high. Do not invert or rescale without a declared transformation.",
            "No heat threshold, symptom definition, sample size or observation interval is printed; declare them and do not pool with controlled-environment heat assays.",
        ],
        scale_type="ordinal",
        allowed=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states: 1 very low or no visible sign of susceptibility; 3 "
            "low; 5 intermediate; 7 high; 9 very high (section 9 susceptibility "
            "scale, printed p.38)."
        ),
    ),
    dict(
        code="reaction-to-high-soil-moisture-2013",
        label="Reaction to high soil moisture (quinoa, IPGRI descriptors)",
        descriptor="9.4",
        name="Reaction to high soil moisture",
        section="evaluation",
        page="39",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to high soil moisture scored under natural conditions on "
            "the section 9 susceptibility scale from 1 very low or no visible "
            "sign of susceptibility to 9 very high (evaluation descriptor 9.4)."
        ),
        method_definition=(
            "Under natural conditions, score reaction to high soil moisture on the "
            "susceptibility scale 1 very low or no visible sign of susceptibility, "
            "3 low, 5 intermediate, 7 high or 9 very high (evaluation descriptor "
            "9.4)."
        ),
        procedure=(
            "Observe plants under natural high soil moisture conditions and record "
            "susceptibility 1 very low or no visible sign, 3 low, 5 intermediate, "
            "7 high or 9 very high; specify the conditions."
        ),
        sampling_unit="plants under natural conditions (sample size and scoring timing unstated)",
        assumptions=[
            "Descriptor 9.4 gives no additional procedure beyond section 9: scored under natural conditions, which should be clearly specified. Declare waterlogging/soil-moisture event, duration, drainage context, location, plant part and scoring timing.",
            "Lower scores mean lower susceptibility (greater tolerance of high soil moisture): 1 = very low or no visible sign of susceptibility; 9 = very high. Do not invert or rescale without a declared transformation.",
            "No soil-moisture threshold, symptom definition, sample size or observation interval is printed; declare them and do not pool with managed waterlogging or pot assays.",
        ],
        scale_type="ordinal",
        allowed=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states: 1 very low or no visible sign of susceptibility; 3 "
            "low; 5 intermediate; 7 high; 9 very high (section 9 susceptibility "
            "scale, printed p.38)."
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
    assert source_meta["release"] == "IPGRI quinoa descriptors book (descriptor numbering as printed)"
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
        if trait["descriptor"].startswith("9."):
            evidence_locator = (
                f"{CITATION}, evaluation descriptor {trait['descriptor']} "
                f"{trait['name']}, printed p.{trait['page']}{STRESS_SCALE_SUFFIX}. "
                f"PDF sha256 {SHA}."
            )
        else:
            evidence_locator = (
                f"{CITATION}, characterization descriptor {trait['descriptor']} "
                f"{trait['name']}, printed p.{trait['page']}. PDF sha256 {SHA}."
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

        if trait["scale_type"] == "continuous":
            scale_details = {
                "scale_type": "continuous",
                "value_domain": {
                    "description": trait["scale_description"],
                    "minimum": trait["minimum"],
                },
                "unit": trait["unit"],
            }
        else:
            scale_details = {
                "scale_type": trait["scale_type"],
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
        }
        if trait["scale_type"] == "continuous":
            entry["unit"] = trait["unit"]
            entry["minimum"] = trait["minimum"]
        else:
            entry["allowed_values"] = trait["allowed"]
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

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 104, report["records_candidate"]
    assert set(report["coverage_domains"]) >= {
        "morphology", "abiotic-stress"
    }, report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    if "reproductive" not in report["coverage_domains"]:
        report["coverage_domains"].append("reproductive")
    report["unresolved"].extend([
        "PACK-EXPAND-031 adds 10 unused quinoa 2013 characterization and abiotic-stress descriptors (7.5.1, 7.5.2, 7.5.4, 7.5.5, 7.6.1, 7.7.1, 7.7.2, 7.8.1, 9.2, 9.4) as 40 candidate records (suffixes 105-144); the pack now has 36 trait slugs / 144 records. Stages/anatomy preserved from printed methods: 7.5.1 and 7.5.2 at physiological maturity on main stem bottom third; 7.5.4 at flowering on main stem/primary branch axils; 7.5.5 at plant flowering on main stem; 7.6.1 prints no stage; 7.7.1 and 7.7.2 at full flowering on mid third main-stem leaves selected from at least 10 plants; 7.8.1 at full flowering on flowers; 9.2 under natural warm-season conditions; 9.4 under natural conditions with no extra printed stage.",
        "PACK-EXPAND-031 scale semantics: nominal scales 7.5.1 [1,2], 7.5.4 [0,1,2], 7.5.5 [0,1], 7.6.1 [0,1], 7.7.1 [1,2], 7.7.2 [1,2,3], 7.8.1 [0,1]; continuous scale 7.5.2 in mm with minimum 0 (definitional diameter lower bound; source prints no numeric min/max/threshold); ordinal scales 9.2 and 9.4 use [1,3,5,7,9] on the section 9 susceptibility scale. Do not average nominal or ordinal codes as linear values or convert codes to measurements.",
        "PACK-EXPAND-031 key caveats: 7.5.1 relies on printed Fig. 4 (not reproduced) for cross-sectional orientation; 7.5.2 requires the average of at least 10 plants but names no measuring device, exact height or rounding; 7.5.4 explicitly retains state 2 Undetermined (e.g. red stem/branches where pigmentation cannot be seen) and must not be collapsed; 7.5.5/7.6.1/7.7.1/7.7.2 give no sample size apart from section 7.7's at least 10 plants; 7.7.2 codes 1 entire/2 dentate/3 serrate are categorical not ordered severity; 7.8.1 0 absent (stigma exsertion) / 1 present (absence of anthers) must retain the printed male-sterility parentheticals and is not fertility confirmation; 9.2/9.4 lower scores mean lower susceptibility (greater tolerance), conditions must be clearly specified, and no heat/soil-moisture thresholds or symptom definitions are printed.",
        "PACK-EXPAND-031 CO_367 lookup: local workbook scientific-library/resources/CO_367.xlsx (sha256 a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c; 40 variable rows) inspected on 2026-12-23; no mapping accepted. Candidates are 7.5.2 CO_367:0000044 StmDiaBse_M_mm (trait CO_367:0000045 Stem diameter near plant base; method CO_367:0000046; scale CO_367:0000047 mm Numerical; stage Maturity (~ BBCH 89)), 7.5.4 CO_367:0000083 AxlPig_E_0to1 (trait CO_367:0000084 Axil pigmentation; method CO_367:0000085; scale CO_367:0000086 0-1 Nominal; stage Flowering (~ BBCH 69); CO has only 0/1, omitting source state 2 Undetermined), 7.5.5 CO_367:0000079 StmStr_E_0to1 (trait CO_367:0000080 Stem striae; method CO_367:0000081; scale CO_367:0000082 0-1 Nominal; stage Flowering (~ BBCH 69)), 7.7.1 CO_367:0000087 StmLfShp_E_1to2 (trait CO_367:0000088 Stem leaf shape; method CO_367:0000089; scale CO_367:0000090 1-2 Nominal; stage Flowering (~ BBCH 69)), 7.7.2 CO_367:0000091 LfMgn_E_1to5 (trait CO_367:0000092 Leaf margin; method CO_367:0000093; scale CO_367:0000094 1-3-5 Nominal; stage Flowering (~ BBCH 69); CO state codes 1/3/5 differ from source 1/2/3). No direct candidate found for 7.5.1, 7.6.1, 7.8.1, 9.2 or 9.4; CO_367:0000009 Brnch_E_1to7 (Plant branchiness, Ordinal 1-3-5-7, Maturity) measures overall branch amount rather than binary branching presence and is not a 7.6.1 match. All candidates require scale/state-code, stage, sampling and method-detail verification.",
        "PACK-EXPAND-031 legacy and prior-mission metadata: all 104 pre-existing records remain byte-unchanged, including records 01-16 with local_code token '-2010-' and source_release '2010' and records 17-64 with '-2010-' token and source_release 'IPGRI quinoa descriptors book (descriptor numbering as printed)' (PACK-EXPAND-003) plus records 65-104 with '-2013-' token and source_release '2013' (PACK-EXPAND-021). Source 01 remains byte-unchanged (release field legacy; PDF SHA-256 ec435f... matches 2013 manual). New 031 records use local_code token '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; no new source file was added.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-031 (2026-12-23) added 10 candidate quinoa characterization/abiotic-stress descriptors from the 2013 manual (7.5.1, 7.5.2, 7.5.4, 7.5.5, 7.6.1, 7.7.1, 7.7.2, 7.8.1, 9.2, 9.4); pre-existing 104 records unchanged; quinoa now has 36 trait slugs / 144 records; see reports/pack-expansion-031/."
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
            "title": "Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives",
            "publisher": "Bioversity International, FAO, PROINPA, INIAF and IFAD",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local copy re-verified 2026-12-23 against source 01 recorded SHA-256 (CGSPACE item 10568/69165)",
            "url": "https://hdl.handle.net/10568/69165",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-64 (PACK-EXPAND-003) use legacy local_code token '-2010-'; records 01-16 carry source_release '2010' and records 17-64 carry source_release 'IPGRI quinoa descriptors book (descriptor numbering as printed)' although the manual is dated 2013. Records 65-104 (PACK-EXPAND-021) use '-2013-' and source_release '2013'. All 104 remain byte-unchanged. PACK-EXPAND-031 records (105-144) use '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; source 01 remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-031: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
