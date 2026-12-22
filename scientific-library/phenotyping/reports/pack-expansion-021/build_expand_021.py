#!/usr/bin/env python3
"""PACK-EXPAND-021: quinoa evaluation descriptor completion.

Adds ten unused evaluation/stress descriptors from the 2013 Bioversity/FAO/
PROINPA/INIAF/IFAD manual already carried as quinoa source 01:

  8.2   Emergence vigour (ordinal 1/2/3)
  8.6   Number of days to end of flowering [d] (integer days)
  8.7   Number of days to milk stage [d] (integer days)
  8.8   Number of days to soft dough stage [d] (integer days)
  8.9   Number of days to 50% physiological maturity [d] (minimum descriptor)
  8.11  Effusion of saponin (printed "Eflusion of saponin"; 0/3/5/7)
  8.13  Seed protein content [% DW] (minimum descriptor)
  9.1   Reaction to frost (susceptibility 1/3/5/7/9; minimum descriptor)
  9.3   Reaction to drought (susceptibility 1/3/5/7/9; minimum descriptor)
  9.5   Reaction to hail (susceptibility 1/3/5/7/9)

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
PACK = PHENO / "crops" / "quinoa" / "0.1.0"
RUN = "PACK-EXPAND-021 quinoa evaluation descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "b9a1f27489d4cb437afc8edf35524ffa080e5e02"
MARKER = "PACK-EXPAND-021"
NAMESPACE = "bm-quinoa-wave3"
ID_PREFIX = "c3670001-0000-4000-8000-"
SOURCE_ID = "c3670000-0000-4000-8000-000000000001"
SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"
CITATION = (
    "Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives "
    "(Bioversity International/FAO/PROINPA/INIAF/IFAD, 2013)"
)
STAGE9_SUFFIX = (
    " (section 9 susceptibility scale printed p.38)"
)
STRESS_STATES = (
    "1 very low or no visible sign of susceptibility; 3 low; 5 intermediate; "
    "7 high; 9 very high (section 9 susceptibility scale, printed p.38)"
)

TRAITS = [
    dict(
        code="emergence-vigour-2013",
        label="Emergence vigour (quinoa, IPGRI descriptors)",
        descriptor="8.2",
        name="Emergence vigour",
        page="37",
        domains=["phenology", "seedling"],
        scope={"stage": "emergence", "anatomy": "seedling"},
        trait_definition=(
            "Emergence vigour, the seed's capability during seedling "
            "germination and emergence, scored 1 low, 2 regular or 3 high "
            "(evaluation descriptor 8.2)."
        ),
        method_definition=(
            "Score emergence vigour of the seedling stand at emergence as 1 "
            "low, 2 regular or 3 high (evaluation descriptor 8.2)."
        ),
        procedure=(
            "At emergence, observe the seedling stand and record 1 low, 2 "
            "regular or 3 high for emergence vigour."
        ),
        sampling_unit="seedling stand (plot basis unstated)",
        assumptions=[
            "Descriptor 8.2 gives no sample size, plot area, number of replicates or observation timing; declare them alongside the score.",
            "Emergence vigour is an ordinal 1/2/3 class scale, not a germination percentage or seedling count; do not average codes as linear measurements.",
            "Descriptor wording covers seed capability during germination and emergence; declare whether germination and emergence were scored together or separately.",
        ],
        scale_type="ordinal",
        allowed=[1, 2, 3],
        states="1 low; 2 regular; 3 high (seedling emergence vigour)",
    ),
    dict(
        code="days-to-end-of-flowering-2013",
        label="Number of days to end of flowering (quinoa, IPGRI descriptors)",
        descriptor="8.6",
        name="Number of days to end of flowering [d]",
        page="37",
        domains=["phenology"],
        scope={"stage": "end of flowering (100% of plants with opened flowers)", "anatomy": "whole plant"},
        trait_definition=(
            "Number of days from sowing until 100% of plants have opened "
            "flowers (evaluation descriptor 8.6)."
        ),
        method_definition=(
            "Count days from sowing until 100% of plants have opened flowers "
            "(evaluation descriptor 8.6)."
        ),
        procedure=(
            "From the sowing date, count days until 100% of plants have "
            "opened flowers and record the integer day count."
        ),
        sampling_unit="plot plants (100% threshold), single sowing date",
        assumptions=[
            "Origin is the sowing date and the event is 100% of plants with opened flowers; declare the plant population scored, observation frequency and how opened flowers are identified.",
            "Distinct from days to start of flowering (8.4) and days to 50% flowering (8.5); do not merge thresholds or pool counts.",
            "Source defines no fixed observation interval; declare the scoring interval and rounding convention for day counts.",
        ],
        scale_type="integer",
        unit="days",
        minimum=0,
        scale_description="Days from sowing until 100% of plants have opened flowers (minimum 0).",
    ),
    dict(
        code="days-to-milk-stage-2013",
        label="Number of days to milk stage (quinoa, IPGRI descriptors)",
        descriptor="8.7",
        name="Number of days to milk stage [d]",
        page="37",
        domains=["phenology"],
        scope={"stage": "milk stage (50% of plants release whitish liquid if pressed)", "anatomy": "whole plant"},
        trait_definition=(
            "Number of days from sowing until 50% of plants release whitish "
            "liquid if pressed (milk stage; evaluation descriptor 8.7)."
        ),
        method_definition=(
            "Count days from sowing until 50% of plants release whitish liquid "
            "if pressed (evaluation descriptor 8.7)."
        ),
        procedure=(
            "From the sowing date, count days until 50% of plants release "
            "whitish liquid when pressed and record the integer day count."
        ),
        sampling_unit="plot plants (50% threshold), single sowing date",
        assumptions=[
            "Descriptor 8.7 does not state which grain or tissue is pressed, the sampling procedure, sample size, observation frequency or rounding rule; declare them.",
            "The event is 50% of plants releasing whitish liquid; do not substitute a single-plant observation or a fixed calendar date.",
            "Distinct from days to soft dough stage (8.8) and days to 50% physiological maturity (8.9); do not pool event counts.",
        ],
        scale_type="integer",
        unit="days",
        minimum=0,
        scale_description="Days from sowing until 50% of plants release whitish liquid if pressed (minimum 0).",
    ),
    dict(
        code="days-to-soft-dough-stage-2013",
        label="Number of days to soft dough stage (quinoa, IPGRI descriptors)",
        descriptor="8.8",
        name="Number of days to soft dough stage [d]",
        page="37",
        domains=["phenology"],
        scope={"stage": "soft dough stage (50% of plants with soft dough appearance)", "anatomy": "whole plant"},
        trait_definition=(
            "Number of days from sowing until 50% of plants have reached a "
            "soft dough appearance (evaluation descriptor 8.8)."
        ),
        method_definition=(
            "Count days from sowing until 50% of plants have reached a soft "
            "dough appearance (evaluation descriptor 8.8)."
        ),
        procedure=(
            "From the sowing date, count days until 50% of plants have reached "
            "a soft dough appearance and record the integer day count."
        ),
        sampling_unit="plot plants (50% threshold), single sowing date",
        assumptions=[
            "Descriptor 8.8 gives no operational definition of soft dough (grain or liquid assessment), sample size, observation frequency or rounding rule; declare them.",
            "Distinct from days to milk stage (8.7) and days to 50% physiological maturity (8.9); do not merge phenological events.",
            "Origin is sowing date; declare the sowing date and whether delayed or staggered sowings were scored.",
        ],
        scale_type="integer",
        unit="days",
        minimum=0,
        scale_description="Days from sowing until 50% of plants have reached a soft dough appearance (minimum 0).",
    ),
    dict(
        code="days-to-50pct-physiological-maturity-2013",
        label="Number of days to 50% physiological maturity (quinoa, IPGRI descriptors)",
        descriptor="8.9",
        name="Number of days to 50% physiological maturity [d]",
        page="37",
        domains=["phenology"],
        scope={"stage": "50% physiological maturity", "anatomy": "whole plant"},
        trait_definition=(
            "Number of days from sowing until 50% of plants reach "
            "physiological maturity (evaluation descriptor 8.9, minimum "
            "descriptor)."
        ),
        method_definition=(
            "Count days from sowing until 50% of plants reach physiological "
            "maturity (evaluation descriptor 8.9, minimum descriptor)."
        ),
        procedure=(
            "From the sowing date, count days until 50% of plants reach "
            "physiological maturity and record the integer day count; declare "
            "the operational maturity criterion used."
        ),
        sampling_unit="plot plants (50% threshold), single sowing date",
        assumptions=[
            "Descriptor 8.9 prints only the name and no operational physiological-maturity criterion (for example seed moisture, hardness or colour); declare the criterion, sample size, observation frequency and rounding rule.",
            "Origin is sowing date; do not substitute flowering or harvest dates.",
            "Distinct from days to soft dough stage (8.8) and days to 50% flowering (8.5); do not merge phenological events or pool counts across criteria.",
        ],
        scale_type="integer",
        unit="days",
        minimum=0,
        scale_description=(
            "Days from sowing until 50% of plants reach physiological maturity "
            "(minimum 0; operational criterion unstated)."
        ),
    ),
    dict(
        code="saponin-effusion-2013",
        label="Effusion of saponin (quinoa, IPGRI descriptors)",
        descriptor="8.11",
        name="Effusion of saponin",
        page="38",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Saponin effusion grade from foam produced in test tubes after "
            "stirring 0.5 g of the sample in 5 ml distilled water, scored 0 "
            "none, 3 few, 5 intermediate or 7 many (evaluation descriptor "
            "8.11; printed 'Eflusion of saponin')."
        ),
        method_definition=(
            "Stir 0.5 g of sample in 5 ml distilled water in a test tube, "
            "observe the foam produced and score saponin effusion as 0 none, "
            "3 few, 5 intermediate or 7 many (evaluation descriptor 8.11)."
        ),
        procedure=(
            "Place 0.5 g of the sample in a test tube with 5 ml distilled "
            "water, stir, observe foam production and record 0 none, 3 few, "
            "5 intermediate or 7 many."
        ),
        sampling_unit="0.5 g sample (sample preparation, replication and particle size unstated)",
        assumptions=[
            "Descriptor 8.11 prints 'Eflusion of saponin'; it is treated as saponin effusion (foam test) with the source spelling retained in the descriptor locator.",
            "Source states 0.5 g sample in 5 ml distilled water but gives no stirring time or speed, water temperature, tube dimensions, reading/settling time, sample particle size or replication; declare them.",
            "Distinct from binary saponin presence (8.10) and from saponin content quantification; do not convert the 0/3/5/7 foam grades into a concentration or presence call without a declared crosswalk.",
            "Ordinal grades 0/3/5/7 are ranks, not linear foam volumes; do not average codes as measurements.",
        ],
        scale_type="ordinal",
        allowed=[0, 3, 5, 7],
        states=(
            "0 none; 3 few; 5 intermediate; 7 many (foam produced in test tubes "
            "after stirring 0.5 g sample in 5 ml distilled water)"
        ),
    ),
    dict(
        code="seed-protein-content-2013",
        label="Seed protein content (quinoa, IPGRI descriptors)",
        descriptor="8.13",
        name="Seed protein content [% DW]",
        page="38",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Seed protein content expressed as a percentage of dry seed weight "
            "(% DW), per 100 g dry seed weight (evaluation descriptor 8.13, "
            "minimum descriptor)."
        ),
        method_definition=(
            "Determine seed protein content as a percentage of dry seed "
            "weight (% DW) (evaluation descriptor 8.13, minimum descriptor)."
        ),
        procedure=(
            "Assay the seed sample, express protein content as a percentage "
            "of dry seed weight against 100 g dry seed and record in % DW "
            "with the assay method and conversion factor."
        ),
        sampling_unit="dry seed sample (mass, grinding, replication and assay method unstated)",
        assumptions=[
            "Source says 'Percentage of 100 g of dry seed weight' and gives no assay method (for example Kjeldahl or Dumas), nitrogen-to-protein conversion factor, replication, grinding or subsampling protocol; declare them.",
            "Express as % dry weight (% DW); do not pool with fresh-weight protein percentages or g/kg forage crude protein without a declared basis conversion.",
            "Distinct from seed protein composition by amino acid (8.14); content percentage is not amino-acid composition.",
            "Continuous 0-100% bounds are percentage definition bounds, not source-printed calibration limits.",
        ],
        scale_type="continuous",
        unit="% DW",
        minimum=0,
        maximum=100,
        scale_description=(
            "Seed protein content as a percentage of 100 g dry seed weight "
            "(% DW; percentage bounds minimum 0, maximum 100)."
        ),
    ),
    dict(
        code="reaction-to-frost-2013",
        label="Reaction to frost (quinoa, IPGRI descriptors)",
        descriptor="9.1",
        name="Reaction to frost",
        page="39",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to frost scored under natural conditions during cold or "
            "warm season on the section 9 susceptibility scale from 1 very low "
            "or no visible sign of susceptibility to 9 very high (evaluation "
            "descriptor 9.1, minimum descriptor)."
        ),
        method_definition=(
            "Under natural conditions during cold or warm season, score "
            "reaction to frost on the susceptibility scale 1 very low or no "
            "visible sign of susceptibility, 3 low, 5 intermediate, 7 high or "
            "9 very high (evaluation descriptor 9.1, minimum descriptor)."
        ),
        procedure=(
            "Observe plants under natural frost conditions during cold or warm "
            "season and record susceptibility 1 very low or no visible sign, "
            "3 low, 5 intermediate, 7 high or 9 very high."
        ),
        sampling_unit="plants under natural conditions (sample size and scoring timing unstated)",
        assumptions=[
            "Scored under natural conditions only; the source says conditions should be clearly specified. Declare season (cold or warm), location, frost event/date, exposure and scoring timing after the event.",
            "Lower scores mean lower susceptibility (greater frost tolerance): 1 = very low or no visible sign of susceptibility; 9 = very high. Do not invert or rescale without a declared transformation.",
            "No damage symptoms, plant part, sample size or observation interval are printed; declare them and do not pool with controlled-environment freezing tests.",
        ],
        scale_type="ordinal",
        allowed=[1, 3, 5, 7, 9],
        states=STRESS_STATES,
    ),
    dict(
        code="reaction-to-drought-2013",
        label="Reaction to drought (quinoa, IPGRI descriptors)",
        descriptor="9.3",
        name="Reaction to drought",
        page="39",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to drought scored under natural conditions during the "
            "diurnal period for at least four weeks on the section 9 "
            "susceptibility scale from 1 very low or no visible sign of "
            "susceptibility to 9 very high (evaluation descriptor 9.3, minimum "
            "descriptor)."
        ),
        method_definition=(
            "Under natural conditions during the diurnal period for at least "
            "four weeks, score reaction to drought on the susceptibility "
            "scale 1 very low or no visible sign of susceptibility, 3 low, 5 "
            "intermediate, 7 high or 9 very high (evaluation descriptor 9.3, "
            "minimum descriptor)."
        ),
        procedure=(
            "Observe plants under natural drought conditions during the "
            "diurnal period for at least four weeks and record susceptibility "
            "1 very low or no visible sign, 3 low, 5 intermediate, 7 high or "
            "9 very high."
        ),
        sampling_unit="plants under natural conditions for at least four weeks (sample size and scoring schedule unstated)",
        assumptions=[
            "Descriptor 9.3 requires natural conditions during the diurnal period for at least four weeks; declare the scoring period and observation schedule, location, rainfall/soil-moisture context and which diurnal interval was treated as scoring time.",
            "Lower scores mean lower susceptibility (greater drought tolerance): 1 = very low or no visible sign of susceptibility; 9 = very high. Do not invert or rescale without a declared transformation.",
            "No drought severity metric, plant part, sample size or specific four-week window relative to sowing is printed; declare them and do not pool with managed drought or pot assays.",
        ],
        scale_type="ordinal",
        allowed=[1, 3, 5, 7, 9],
        states=STRESS_STATES,
    ),
    dict(
        code="reaction-to-hail-2013",
        label="Reaction to hail (quinoa, IPGRI descriptors)",
        descriptor="9.5",
        name="Reaction to hail",
        page="39",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to hail scored under natural conditions on the section "
            "9 susceptibility scale from 1 very low or no visible sign of "
            "susceptibility to 9 very high (evaluation descriptor 9.5)."
        ),
        method_definition=(
            "Under natural conditions, score reaction to hail on the "
            "susceptibility scale 1 very low or no visible sign of "
            "susceptibility, 3 low, 5 intermediate, 7 high or 9 very high "
            "(evaluation descriptor 9.5)."
        ),
        procedure=(
            "Observe plants after natural hail exposure and record "
            "susceptibility 1 very low or no visible sign, 3 low, 5 "
            "intermediate, 7 high or 9 very high."
        ),
        sampling_unit="plants under natural conditions (sample size and scoring timing unstated)",
        assumptions=[
            "Descriptor 9.5 gives no additional procedure beyond the section 9 rule: scored under natural conditions, which should be clearly specified. Declare hail event/date, intensity or duration if known, location, scoring timing and sample size.",
            "Lower scores mean lower susceptibility (greater hail tolerance): 1 = very low or no visible sign of susceptibility; 9 = very high. Do not invert or rescale without a declared transformation.",
            "No plant part or damage-symptom definition is printed; declare it and do not pool with simulated-hail treatments.",
        ],
        scale_type="ordinal",
        allowed=[1, 3, 5, 7, 9],
        states=STRESS_STATES,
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
        )
        if trait["descriptor"].startswith("9."):
            locator = locator[:-1] + STAGE9_SUFFIX + "."
        locator += f" PDF sha256 {SHA}."
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": locator,
            "source_release": "2013",
        }
        scope = {"taxon": "Chenopodium quinoa Willd."}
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

        if trait["scale_type"] == "ordinal":
            scale_details = {
                "scale_type": "ordinal",
                "value_domain": {
                    "description": "Source states: " + trait["states"] + ".",
                    "allowed_values": trait["allowed"],
                },
            }
        elif trait["scale_type"] == "integer":
            scale_details = {
                "scale_type": "integer",
                "value_domain": {
                    "description": trait["scale_description"],
                    "minimum": trait["minimum"],
                },
                "unit": trait["unit"],
            }
        else:
            scale_details = {
                "scale_type": "continuous",
                "value_domain": {
                    "description": trait["scale_description"],
                    "minimum": trait["minimum"],
                    "maximum": trait["maximum"],
                },
                "unit": trait["unit"],
            }
        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            scale_details,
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

        entry = {
            "trait": trait["code"],
            "label": trait["label"],
            "descriptor": trait["descriptor"],
            "name": trait["name"],
            "locator": locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": trait["scale_type"],
        }
        if trait["scale_type"] == "ordinal":
            entry["allowed_values"] = trait["allowed"]
        else:
            entry["unit"] = trait["unit"]
        added.append(entry)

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
    if "abiotic-stress" not in report["coverage_domains"]:
        report["coverage_domains"].append("abiotic-stress")
    report["unresolved"].extend([
        "PACK-EXPAND-021 2013 evaluation descriptors: 8.2 emergence vigour is ordinal 1/2/3; 8.6-8.9 are integer days from sowing; 8.11 saponin effusion is ordinal 0/3/5/7; 8.13 seed protein content is % DW; 9.1/9.3/9.5 are ordinal susceptibility 1-9. Do not average ordinal classes as linear values.",
        "PACK-EXPAND-021 descriptors 8.2, 8.6-8.9, 8.11, 8.13 and 9.5 print no sample size, plot basis, observation interval, assay method or device details; 8.9 prints no physiological-maturity criterion and 9.1/9.3/9.5 are scored under natural conditions only. Declare criteria, conditions and protocols per study; do not pool with controlled-environment results.",
        "PACK-EXPAND-021 section 9 susceptibility scale runs 1 = very low or no visible sign of susceptibility to 9 = very high; lower scores mean lower susceptibility (greater tolerance). Do not invert or rescale without a declared transformation.",
        "PACK-EXPAND-021 descriptor 8.11 is printed 'Eflusion of saponin' (foam after stirring 0.5 g sample in 5 ml distilled water; 0 none, 3 few, 5 intermediate, 7 many); the source gives no stirring time/speed, water temperature or reading time. It is kept distinct from binary saponin presence (8.10).",
        "Pre-existing quinoa records 01-64 use legacy local_code year token '-2010-' and carry source_release '2010' (records 01-16) or 'IPGRI quinoa descriptors book (descriptor numbering as printed)' (records 17-64) although the manual is dated 2013; preserved byte-unchanged in this append-only mission. New PACK-EXPAND-021 records use local_code token '-2013-' and source_release '2013'.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-021 (2026-12-22) added 10 candidate evaluation/stress descriptors from the 2013 quinoa manual (descriptors 8.2, 8.6-8.9, 8.11, 8.13, 9.1, 9.3, 9.5); pre-existing records unchanged; see reports/pack-expansion-021/."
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
        "crop": "quinoa",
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
            "title": "Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives",
            "publisher": "Bioversity International, FAO, PROINPA, INIAF and IFAD",
            "release": "2013",
            "sha256": SHA,
            "retrieved_via": "source hash re-verified against local copy (CGSPACE item 10568/69165)", 
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-64 use legacy local_code year token '-2010-'; records 01-16 carry source_release '2010' and records 17-64 carry source_release 'IPGRI quinoa descriptors book (descriptor numbering as printed)' although the manual is dated 2013. Preserved byte-unchanged; new 021 records use '-2013-' and source_release '2013'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-021: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
