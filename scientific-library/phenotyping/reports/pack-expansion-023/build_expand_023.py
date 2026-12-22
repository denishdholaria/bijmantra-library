#!/usr/bin/env python3
"""PACK-EXPAND-023: sesame evaluation and seed-quality descriptors.

Adds ten unused evaluation descriptors from the 2004 IPGRI sesame manual
already carried as sesame source 01:

  8.1.1   Days to emergence [d]
  8.1.3   Stem height from base to first branch [cm]
  8.1.4   Distance from base of lowest branch to first capsule [cm]
  8.1.5   Lodging susceptibility [%] (ordinal source states 0/3/5/7)
  8.1.6   Biomass yield per plant [g]
  8.1.7   Seed yield per plant [g]
  8.1.8   Harvest index [%]
  8.2.1   Seed crude protein content [g/100g DW]
  8.2.3   Oil content [% DW]
  8.3.1   Dry matter content [g/100g DW]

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
PACK = PHENO / "crops" / "sesame" / "0.1.0"
RUN = "PACK-EXPAND-023 sesame evaluation and seed-quality descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "a96667f3c47db78907072ccf18fedbbfec82ace2"
MARKER = "PACK-EXPAND-023"
NAMESPACE = "bm-sesame-m030"
ID_PREFIX = "f0300001-0000-4000-8000-"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
RELEASE = "2004"
CITATION = "IPGRI Descriptors for sesame (Sesamum spp.) (2004)"

TRAITS = [
    dict(
        code="days-to-emergence-2004",
        label="Days to emergence (sesame, IPGRI descriptors)",
        descriptor="8.1.1",
        name="Days to emergence [d]",
        page="46",
        domains=["phenology"],
        scope={"stage": "seedling emergence", "anatomy": "seedling"},
        trait_definition=(
            "Number of days from planting or first irrigation until 50% "
            "seedling emergence (evaluation descriptor 8.1.1)."
        ),
        method_definition=(
            "Count days from planting or first irrigation until 50% of "
            "seedlings have emerged (evaluation descriptor 8.1.1)."
        ),
        procedure=(
            "Starting from planting or first irrigation, count days until 50% "
            "seedling emergence and record the day count."
        ),
        sampling_unit="plot or row observation until 50% seedling emergence (sample denominator unstated)",
        assumptions=[
            "Descriptor 8.1.1 states days from planting or first irrigation until 50% seedling emergence; declare whether day zero is planting or first irrigation, what constitutes an emerged seedling, and the observation date and interval.",
            "The source gives no plot sample size, row or plant denominator for the 50% threshold, or census versus subsample rule; declare them and whether border plants are excluded.",
            "Record a continuous non-negative day count; declare rounding and precision, and do not convert to a class without a declared rule.",
        ],
        scale_type="continuous",
        unit="days",
        scale_description=(
            "Number of days from planting or first irrigation until 50% "
            "seedling emergence (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="stem-height-to-first-branch-2004",
        label="Stem height from base to first branch (sesame, IPGRI descriptors)",
        descriptor="8.1.3",
        name="Stem height from base to first branch [cm]",
        page="46",
        domains=["morphology"],
        scope={"anatomy": "stem"},
        trait_definition=(
            "Mean stem height from the base to the first branch in cm over "
            "five random plants from the middle of the plot (evaluation "
            "descriptor 8.1.3)."
        ),
        method_definition=(
            "Measure stem height from the base to the first branch in cm on "
            "five random plants from the middle of the plot and record the "
            "mean (evaluation descriptor 8.1.3)."
        ),
        procedure=(
            "Select five random plants from the middle of the plot and measure "
            "each stem in cm from the base to the first branch; record the mean."
        ),
        sampling_unit="five random plants from the middle of the plot",
        assumptions=[
            "Descriptor 8.1.3 gives the mean over five random plants from the middle of the plot but states no observation stage; the general note about maximum vegetative growth at 50% flowering is printed under characterization section 7, so declare the observation stage used for this evaluation descriptor.",
            "The source does not define 'base' (ground level versus a stem marker) or the first branch (branch order, cotyledonary branches, minimum length), nor the random-selection method, plot frame, border-plant exclusion or measurement instrument; declare each.",
            "Record a continuous mean in cm; declare precision and rounding. Keep distinct from plant height at flower initiation (characterization 7.3.1) and from distance from base of lowest branch to first capsule (8.1.4).",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean stem height from the base to the first branch in cm over "
            "five random plants from the middle of the plot (minimum 0; no "
            "maximum printed)."
        ),
    ),
    dict(
        code="lowest-branch-to-first-capsule-2004",
        label="Distance from base of lowest branch to first capsule (sesame, IPGRI descriptors)",
        descriptor="8.1.4",
        name="Distance from base of lowest branch to first capsule [cm]",
        page="46",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "branch and capsule"},
        trait_definition=(
            "Mean distance from the base of the lowest branch to the first "
            "capsule in cm over five random plants from the middle of the "
            "plot (evaluation descriptor 8.1.4)."
        ),
        method_definition=(
            "Measure the distance in cm from the base of the lowest branch to "
            "the first capsule on five random plants from the middle of the "
            "plot and record the mean (evaluation descriptor 8.1.4)."
        ),
        procedure=(
            "Select five random plants from the middle of the plot and measure "
            "in cm from the base of the lowest branch to the first capsule; "
            "record the mean."
        ),
        sampling_unit="five random plants from the middle of the plot",
        assumptions=[
            "Descriptor 8.1.4 gives the mean over five random plants from the middle of the plot but does not define 'base of lowest branch' (attachment to the main stem versus another point), how the lowest branch is identified, or which capsule counts as 'first' (lowest, earliest-formed or nearest); declare each.",
            "The source states no observation stage or capsule maturity and no random-selection method, plot frame, border-plant exclusion or measurement instrument; declare each.",
            "Record a continuous mean in cm; declare precision and rounding. Keep distinct from stem height to first branch (8.1.3) and from capsule length.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean distance from the base of the lowest branch to the first "
            "capsule in cm over five random plants from the middle of the "
            "plot (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="lodging-susceptibility-2004",
        label="Lodging susceptibility (sesame, IPGRI descriptors)",
        descriptor="8.1.5",
        name="Lodging susceptibility [%]",
        page="46",
        domains=["morphology", "harvestability"],
        scope={"stage": "seed maturity", "anatomy": "whole plant (lodging)"},
        trait_definition=(
            "Lodging susceptibility at seed maturity scored on source states "
            "0 none (all plants standing), 3 low, 5 medium or 7 high "
            "(evaluation descriptor 8.1.5)."
        ),
        method_definition=(
            "At seed maturity, score lodging susceptibility as the percentage "
            "of plants lodged using source states 0 none (all plants "
            "standing), 3 low, 5 medium or 7 high (evaluation descriptor "
            "8.1.5)."
        ),
        procedure=(
            "At seed maturity, score lodging susceptibility using source "
            "states 0 none (all plants standing), 3 low, 5 medium or 7 high."
        ),
        sampling_unit="plants at seed maturity (plot or stand basis; sample denominator unstated)",
        assumptions=[
            "Descriptor 8.1.5 is headed '[%]' and describes percentage of plants lodged, but the source prints only four coded states (0 none, 3 low, 5 medium, 7 high); no percentage cut-offs, denominator, intermediate codes or quantitative measurement rule are printed. Record the ordinal code; do not invent a continuous percentage or interpolate codes.",
            "Declare the definition of a lodged plant, whether lodging is scored once or repeatedly, the observation date and stage, the sampling frame and border-plant handling.",
            "Keep distinct from capsule dehiscence (characterization 7.6.13) and from mechanical seed-loss percentages; no equivalence is implied.",
        ],
        scale_type="ordinal",
        allowed_values=[0, 3, 5, 7],
        value_meanings=[
            "0 = None (all plants standing)",
            "3 = Low",
            "5 = Medium",
            "7 = High",
        ],
        scale_description=(
            "Source ordinal states at seed maturity: 0 none (all plants "
            "standing); 3 low; 5 medium; 7 high. Descriptor heading prints "
            "'[%]' but no percentage cut-offs or intermediate states are "
            "printed."
        ),
    ),
    dict(
        code="biomass-yield-per-plant-2004",
        label="Biomass yield per plant (sesame, IPGRI descriptors)",
        descriptor="8.1.6",
        name="Biomass yield per plant [g]",
        page="46",
        domains=["yield-components", "biomass"],
        scope={"stage": "physiological maturity", "anatomy": "whole plant (biomass)"},
        trait_definition=(
            "Mean biomass yield per plant in g from five randomly selected "
            "plants at physiological maturity (evaluation descriptor 8.1.6)."
        ),
        method_definition=(
            "At physiological maturity, determine biomass yield per plant in "
            "g for five randomly selected plants and record the mean "
            "(evaluation descriptor 8.1.6)."
        ),
        procedure=(
            "At physiological maturity, take five randomly selected plants, "
            "determine biomass yield per plant in g and record the mean."
        ),
        sampling_unit="five randomly selected plants at physiological maturity",
        assumptions=[
            "Descriptor 8.1.6 states the mean yield from five randomly selected plants at physiological maturity but does not define biomass yield (which plant parts are included, above-ground only or whole plant with roots, fresh or dry weight) or the moisture basis; declare all of these.",
            "Physiological maturity is not defined here; declare the maturity criterion, whether seed or capsules remain included, the random-selection method, plot frame, border-plant exclusion and weighing instrument.",
            "Record a continuous mean in g; declare precision and rounding. Do not pool with seed yield per plant (8.1.7) or harvest index (8.1.8) without a declared calculation.",
        ],
        scale_type="continuous",
        unit="g",
        scale_description=(
            "Mean biomass yield per plant in g from five randomly selected "
            "plants at physiological maturity (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="seed-yield-per-plant-2004",
        label="Seed yield per plant (sesame, IPGRI descriptors)",
        descriptor="8.1.7",
        name="Seed yield per plant [g]",
        page="46",
        domains=["yield-components"],
        scope={"anatomy": "plant (seed)"},
        trait_definition=(
            "Mean seed yield per plant in g over five randomly selected "
            "plants (evaluation descriptor 8.1.7)."
        ),
        method_definition=(
            "Determine seed yield per plant in g for five randomly selected "
            "plants and record the average (evaluation descriptor 8.1.7)."
        ),
        procedure=(
            "Select five random plants, determine seed yield per plant in g "
            "and record the average."
        ),
        sampling_unit="five randomly selected plants",
        assumptions=[
            "Descriptor 8.1.7 gives the average seed yield from five randomly selected plants but states no observation stage (for example physiological maturity or harvest), whether yield is fresh or dry weight, the moisture basis, or how seeds are cleaned; declare each.",
            "The source does not give a random-selection method, plot or row frame, border-plant exclusion or weighing precision; declare them.",
            "Record a continuous mean in g; declare precision and rounding. Keep distinct from seed yield per unit area, biomass yield per plant (8.1.6) and 1000-seed weight (characterization 7.7.5).",
        ],
        scale_type="continuous",
        unit="g",
        scale_description=(
            "Mean seed yield per plant in g over five randomly selected "
            "plants (minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="harvest-index-2004",
        label="Harvest index (sesame, IPGRI descriptors)",
        descriptor="8.1.8",
        name="Harvest index [%]",
        page="46",
        domains=["yield-components"],
        scope={"anatomy": "whole plant (grain and biological yield)"},
        trait_definition=(
            "Harvest index in percent as the ratio of total grain to total "
            "biological yield from randomly selected plants in a row "
            "(evaluation descriptor 8.1.8)."
        ),
        method_definition=(
            "Determine total grain and total biological yield from randomly "
            "selected plants in a row and calculate harvest index as their "
            "ratio in percent (evaluation descriptor 8.1.8)."
        ),
        procedure=(
            "Select random plants in a row, determine total grain yield and "
            "total biological yield, calculate the ratio of total grain to "
            "total biological yield in percent and record it."
        ),
        sampling_unit="randomly selected plants in a row (number of plants and pooling unit unstated)",
        assumptions=[
            "Descriptor 8.1.8 gives the ratio of total grain to total biological yield from randomly selected plants in a row but does not state the number of plants, how a row or plants are selected, or whether values are per plant, per row or pooled; declare the sampling and calculation unit.",
            "The source does not define grain versus biological yield (which organs are included), fresh or dry weight, moisture basis, or whether total grain and total biological yield are measured on the same plants; declare each.",
            "Record a continuous percentage with minimum 0 and no printed maximum; declare whether a 0-100 constraint is assumed and declare precision and rounding. Keep distinct from seed yield per plant (8.1.7) and biomass yield per plant (8.1.6).",
        ],
        scale_type="continuous",
        unit="%",
        scale_description=(
            "Harvest index as the ratio of total grain to total biological "
            "yield in percent from randomly selected plants in a row (minimum "
            "0; no maximum printed)."
        ),
    ),
    dict(
        code="seed-crude-protein-content-2004",
        label="Seed crude protein content (sesame, IPGRI descriptors)",
        descriptor="8.2.1",
        name="Seed crude protein content [g/100g DW]",
        page="46",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Seed crude protein content in g per 100 g dry weight, unit as "
            "printed [g/100g DW] (evaluation descriptor 8.2.1)."
        ),
        method_definition=(
            "Estimate seed crude protein content in g/100g DW and declare the "
            "analytical method and calculation; no assay method is printed in "
            "evaluation descriptor 8.2.1."
        ),
        procedure=(
            "Estimate seed crude protein content in g/100g DW using a declared "
            "analytical method and record the result."
        ),
        sampling_unit="seed sample (sampling and laboratory protocol unstated)",
        assumptions=[
            "Descriptor 8.2.1 prints only the trait name and unit '[g/100g DW]' with no analytical method; declare the assay (for example nitrogen determination and conversion factor), sample preparation, replication and laboratory protocol.",
            "The source does not define the seed sample (bulk harvest, seed lot or single plant), whether oil is extracted before protein determination, or the dry-weight determination; declare these.",
            "Record a continuous value in g/100g DW with minimum 0 and no maximum printed; declare precision and rounding. Do not impute an assay method or conversion factor from another crop.",
        ],
        scale_type="continuous",
        unit="g/100g DW",
        scale_description=(
            "Seed crude protein content in g/100g DW (g per 100 g dry weight) "
            "(minimum 0; no maximum printed)."
        ),
    ),
    dict(
        code="seed-oil-content-2004",
        label="Oil content (sesame, IPGRI descriptors)",
        descriptor="8.2.3",
        name="Oil content [% DW]",
        page="47",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Seed oil content in percent dry weight, unit printed [% DW] "
            "(evaluation descriptor 8.2.3)."
        ),
        method_definition=(
            "Estimate seed oil content in % DW and briefly indicate the "
            "estimation method with relevant reference(s) as required by "
            "evaluation descriptor 8.2.3."
        ),
        procedure=(
            "Estimate seed oil content in % DW by a declared method and record "
            "the method and relevant references with the value."
        ),
        sampling_unit="seed sample (sampling and laboratory protocol unstated; estimation method required)",
        assumptions=[
            "Descriptor 8.2.3 requires briefly indicating the estimation method with relevant references; it does not prescribe a method. Declare the extraction or measurement method, solvent or instrument, sample preparation, replication and references.",
            "The source does not define the seed sample, whether oil is expressed on a dry-weight basis using the same dry-weight determination as descriptor 8.3.1, or the reporting precision; declare each.",
            "Record a continuous value in % DW with minimum 0 and no maximum printed; declare rounding. Keep distinct from oil composition (8.2.4) and oil stability (8.2.5), which are not in this batch.",
        ],
        scale_type="continuous",
        unit="% DW",
        scale_description=(
            "Seed oil content in percent dry weight (% DW) (minimum 0; no "
            "maximum printed)."
        ),
    ),
    dict(
        code="seed-dry-matter-content-2004",
        label="Dry matter content (sesame, IPGRI descriptors)",
        descriptor="8.3.1",
        name="Dry matter content [g/100g DW]",
        page="47",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Seed dry matter content in g per 100 g DW, unit printed "
            "[g/100g DW] (evaluation descriptor 8.3.1)."
        ),
        method_definition=(
            "Determine seed dry matter content in g/100g DW using a declared "
            "drying or moisture method; no method is printed in evaluation "
            "descriptor 8.3.1."
        ),
        procedure=(
            "Determine seed dry matter content in g/100g DW by a declared "
            "method and record the result and formula."
        ),
        sampling_unit="seed sample (sampling and laboratory protocol unstated)",
        assumptions=[
            "Descriptor 8.3.1 prints only the trait name and unit '[g/100g DW]' with no drying or analytical method; declare the sample preparation, drying temperature and duration or other moisture determination, replication and calculation.",
            "The printed unit '[g/100g DW]' and the name dry matter content leave the reference basis (dry weight versus fresh weight and whether a value can approach 100) unspecified in the descriptor; record the unit exactly and declare the formula and denominator rather than reinterpreting it.",
            "The source does not define the seed sample, laboratory protocol or reporting precision; declare them. Record as continuous with minimum 0 and no maximum printed, and do not reconcile with oil content % DW (8.2.3) or other quality values without a declared moisture basis.",
        ],
        scale_type="continuous",
        unit="g/100g DW",
        scale_description=(
            "Seed dry matter content in g per 100 g dry weight as printed "
            "(g/100g DW) (minimum 0; no maximum printed)."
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
    assert manifest["source_files"] == ["sources/ipgri2004.json"]
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    source_rel = manifest["source_files"][0]
    source_before_hash = sha(PACK / source_rel)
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
        scope = {"taxon": "Sesamum indicum L."}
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

        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": {
                "description": trait["scale_description"],
            },
        }
        if trait["scale_type"] == "continuous":
            scale_details["value_domain"]["minimum"] = 0
            scale_details["unit"] = trait["unit"]
        else:
            scale_details["value_domain"]["allowed_values"] = trait["allowed_values"]
            scale_details["value_domain"]["value_meanings"] = trait["value_meanings"]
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

        added.append({
            "trait": trait["code"],
            "label": trait["label"],
            "descriptor": trait["descriptor"],
            "name": trait["name"],
            "locator": locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": trait["scale_type"],
            "unit": trait.get("unit"),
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
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["coverage_domains"] = report["coverage_domains"] + ["harvestability", "biomass"]
    report["unresolved"].extend([
        "PACK-EXPAND-023 evaluation descriptor 8.1.5 Lodging susceptibility is headed '[%]' but the source prints only ordinal states 0 none (all plants standing), 3 low, 5 medium and 7 high, with no percentage cut-offs, denominator, intermediate codes or quantitative rule; it is recorded as ordinal [0, 3, 5, 7] and must not be treated as a continuous percentage.",
        "PACK-EXPAND-023 sampling protocols are underspecified in the source: 8.1.1 gives no day-zero rule, 50% emergence denominator or observation interval; 8.1.3 gives five random plants from the middle of the plot but no observation stage, base or first-branch definition; 8.1.4 gives no definition of branch base or first capsule and no stage; 8.1.5 gives no lodged-plant definition or sampling frame; 8.1.6 gives no biomass definition, plant parts or moisture basis; 8.1.7 gives no stage, moisture basis or cleaning rule; 8.1.8 gives no plant number, row selection, grain or biological yield definition or moisture basis. Declare protocols per study.",
        "PACK-EXPAND-023 quality descriptors 8.2.1 seed crude protein content, 8.2.3 oil content and 8.3.1 dry matter content print no analytical or drying method (8.2.3 requires the recorder to briefly indicate the estimation method and references). Recorded units are verbatim [g/100g DW], [% DW] and [g/100g DW]; do not impute an assay, conversion factor, extraction method or moisture-basis formula from another crop.",
        "PACK-EXPAND-023 source metadata limits and legacy records: records 01-16 from Mission 030 use short descriptor locators without a PDF SHA-256; records 17-64 from PACK-EXPAND-007 include the full PDF SHA-256 and locators. All 64 pre-existing records remain byte-unchanged. New 023 records carry full SHA-256 locators and source_release '2004'.",
        "PACK-EXPAND-023 found no local sesame crop-ontology workbook in the tracked workbook registry (no Sesamum workbook among CO_320-CO_374); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-023 partially supersedes the earlier note that no oil records were created: oil content (8.2.3) is now recorded as a candidate alone, while oil composition (8.2.4) and oil stability (8.2.5) remain absent and no assay method is printed for oil content.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-023 (2026-12-22) added 10 candidate evaluation and seed-quality descriptors from the 2004 sesame manual (8.1.1, 8.1.3-8.1.8, 8.2.1, 8.2.3, 8.3.1); pre-existing 64 records unchanged; see reports/pack-expansion-023/."
    )
    dump(PACK / "report.json", report)

    assert sha(PACK / source_rel) == source_before_hash
    baseline = {
        "mission": MARKER,
        "start_commit": START_COMMIT,
        "foundation": {
            "branch": "main",
            "commit": START_COMMIT,
            "pull_request": None,
            "review_status": "direct-to-main workflow authorized by repository owner on 2026-12-21; no independent review claimed",
        },
        "crop": "sesame",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 16,
        "before_trait_records": 16,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 26,
        "after_trait_records": 26,
        "before_hashes": before_hashes,
        "source_file_sha256": source_before_hash,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Descriptors for sesame (Sesamum spp.) (2004)",
            "publisher": "International Board for Plant Genetic Resources (IPGRI)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "source hash re-verified against local copy (CGSPACE item 10568/72609)",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-16 (Mission 030) have short descriptor locators without a PDF SHA; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators. All 64 remain byte-unchanged. PACK-EXPAND-023 records use full SHA-256 locators, local_code token '-2004-' and source_release '2004'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-023: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
