#!/usr/bin/env python3
"""PACK-EXPAND-033: quinoa stem, branch, panicle and grain descriptors.

Adds ten unused characterization descriptors from the 2013
Bioversity/FAO/PROINPA/INIAF/IFAD manual already carried as quinoa source 01:

  7.5.6    Striae colour (nominal 1/2/3/4 + 99)
  7.5.7    Plant lodging [%] (continuous % ratio of lodged to total plants;
           phenological phase qualifier 7.5.7.1)
  7.6.3    Position of primary branches (nominal 1/2)
  7.8.7    Panicle density (nominal 1/2/3; minimum descriptor)
  7.9.2    Perigonium appearance (nominal 1/2 at physiological maturity)
  7.9.3    Perigonium colour (nominal 1-15 + 99)
  7.9.5    Grain thickness [mm] (continuous mm, average of 20 grains
           excluding perigonium)
  7.9.7    Grain hectolitre weight [g/cm³] (continuous g/cm³ from grain
           weight in a known volume)
  7.9.9    Pericarp aspect (nominal 1 ashen / 2 sucrose, printed verbatim)
  7.9.11   Episperm appearance (nominal 1 vitreous / 2 opaque)

Pre-existing 184 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 185-224, 40 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "quinoa" / "0.1.0"
RUN = "PACK-EXPAND-033 quinoa stem/branch/panicle/grain descriptors (agent)"
DATE = "2026-12-23"
START_COMMIT = "2ede2488cc075756e8bd0b41d2f73d615e95a291"
MARKER = "PACK-EXPAND-033"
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
        code="striae-colour-2013",
        label="Striae colour (quinoa, IPGRI descriptors)",
        descriptor="7.5.6",
        name="Striae colour",
        page="30",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "striae in the middle part of the mid third (stem context, section 7.5)",
        },
        trait_definition=(
            "Striae colour observed in the middle part of the mid third at "
            "full flowering, scored 1 green, 2 yellow, 3 red, 4 purple or 99 "
            "other (elaborate in descriptor 7.9, Remarks) (characterization "
            "descriptor 7.5.6)."
        ),
        method_definition=(
            "At full flowering inspect the striae in the middle part of the "
            "mid third and score colour 1 green, 2 yellow, 3 red, 4 purple or "
            "99 other (elaborate in descriptor 7.9, Remarks) "
            "(characterization descriptor 7.5.6)."
        ),
        procedure=(
            "At full flowering, inspect striae colour in the middle part of "
            "the mid third and record 1 green, 2 yellow, 3 red, 4 purple or "
            "99 other; declare exact stem region, lighting, colour chart if "
            "used, magnification and sample. Elaborate state 99 and note the "
            "source's printed 'descriptor 7.9, Remarks' cross-reference."
        ),
        sampling_unit=(
            "striae in the middle part of the mid third at full flowering "
            "(sample size, exact stem region and magnification unstated)"
        ),
        assumptions=[
            "Descriptor 7.5.6 says 'Observed in the middle part of mid third at full flowering.' Section 7.5 is Stem; declare the exact stem region observed (and do not substitute mid third leaves from section 7.7).",
            "State 99 Other is printed with '(elaborate in descriptor 7.9, Remarks)'; the manual prints Collector remarks as 7.10 and has no 7.9 Remarks subsection. Preserve the cross-reference as printed, note the discrepancy and record the elaboration without silently redirecting it.",
            "Nominal states 1 green, 2 yellow, 3 red, 4 purple and 99 other are categories, not an ordered severity scale; retain 99 separately and do not average codes as linear values.",
            "Source gives no sample size, magnification, lighting, colour chart or exact portion of the mid third; declare them. Distinct from presence of striae (7.5.5) and main stem colour (7.5.3); record separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3, 4, 99],
        scale_description=(
            "Source states: 1 green; 2 yellow; 3 red; 4 purple; 99 other "
            "(elaborate in descriptor 7.9, Remarks) (striae observed in the "
            "middle part of the mid third at full flowering)."
        ),
    ),
    dict(
        code="plant-lodging-percent-2013",
        label="Plant lodging [%] (quinoa, IPGRI descriptors)",
        descriptor="7.5.7",
        name="Plant lodging [%]",
        page="30",
        domains=["harvestability"],
        scope={
            "anatomy": "accession stand (whole plants, lodging)",
        },
        trait_definition=(
            "Plant lodging [%], recorded as the ratio between the number of "
            "lodged plants and the total number of plants of the accession, "
            "with the phenological phase when lodging occurred indicated per "
            "descriptor 7.5.7.1 (characterization descriptor 7.5.7)."
        ),
        method_definition=(
            "Count the number of lodged plants and total number of plants of "
            "the accession, express lodged plants over total plants as a "
            "percentage, and indicate the phenological phase when lodging "
            "occurred (7.5.7.1); declare sample, lodged definition and "
            "assessment protocol (characterization descriptor 7.5.7)."
        ),
        procedure=(
            "Count the number of lodged plants and the total number of plants "
            "of the accession, compute the lodged-to-total ratio as a "
            "percentage and record in %; indicate the phenological phase when "
            "lodging occurred per 7.5.7.1; declare sample/plot size, what "
            "counts as lodged, single or cumulative assessment, method and "
            "timing."
        ),
        sampling_unit=(
            "plants of the accession (lodged and total plants counted; sample "
            "or plot size and assessment timing unstated)"
        ),
        assumptions=[
            "Descriptor 7.5.7 says 'Recorded as the ratio between number of lodged plants over total number of plants of the accession' and the heading prints [%]. Percentage bounds minimum 0 and maximum 100 are definitional, not source-printed thresholds; source prints no lodged definition, sample size, assessment method or timing; declare them.",
            "Sub-descriptor 7.5.7.1 Phenological phase instructs 'Indicate the phenological phase when it has occurred' but prints no phase states or vocabulary; it is a required qualifier and is not modeled as a separate state scale in this mission. Declare the phase in method/study metadata and do not invent codes.",
            "Do not substitute ordinal lodging susceptibility scales, stem angle, stem lying/breakage incidence or lodging scores for this percentage ratio; record the lodged/total count ratio and state the denominator.",
            "Distinct from main stem shape (7.5.1), diameter (7.5.2), colour (7.5.3), pigmented axils (7.5.4) and striae (7.5.5-7.5.6); record separately.",
        ],
        scale_type="continuous",
        unit="%",
        minimum=0,
        maximum=100,
        scale_description=(
            "Percentage of lodged plants in the accession, defined as the "
            "ratio of number of lodged plants over total number of plants of "
            "the accession; unit %; bounds minimum 0 and maximum 100 are "
            "definitional percentage bounds, not source-printed thresholds; "
            "phenological phase when lodging occurred is declared per 7.5.7.1."
        ),
    ),
    dict(
        code="position-of-primary-branches-2013",
        label="Position of primary branches (quinoa, IPGRI descriptors)",
        descriptor="7.6.3",
        name="Position of primary branches",
        page="30",
        domains=["morphology"],
        scope={
            "anatomy": "primary branches",
        },
        trait_definition=(
            "Position of primary branches, scored 1 oblique from main stem or "
            "2 slightly curved from the base (characterization descriptor "
            "7.6.3)."
        ),
        method_definition=(
            "Inspect primary branches and score their position 1 oblique from "
            "main stem or 2 slightly curved from the base; declare observation "
            "stage, branch definition and sample (characterization descriptor "
            "7.6.3)."
        ),
        procedure=(
            "Inspect primary branches and record 1 oblique from main stem or "
            "2 slightly curved from the base; declare observation stage (not "
            "printed for 7.6.3), sample size, which branches were assessed, "
            "branch definition and whether orientation/curvature was measured."
        ),
        sampling_unit=(
            "primary branches (observation stage, sample size and branch "
            "definition unstated)"
        ),
        assumptions=[
            "Source prints only states 1 oblique from main stem and 2 slightly curved from the base and gives no observation stage, sample size, branch definition, angle/curvature threshold or measurement method; declare them. Do not import physiological maturity from descriptor 7.6.2.",
            "States are nominal orientation categories, not an ordered severity scale; do not average codes as linear values or convert them to angles.",
            "Distinct from presence of branching (7.6.1), number of primary branches (7.6.2, recorded at physiological maturity) and growth habit (7.3); record separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2],
        scale_description=(
            "Source states: 1 oblique from main stem; 2 slightly curved from "
            "the base (position of primary branches; observation stage not "
            "printed)."
        ),
    ),
    dict(
        code="panicle-density-2013",
        label="Panicle density (quinoa, IPGRI descriptors)",
        descriptor="7.8.7",
        name="Panicle density",
        page="33",
        minimum_descriptor=True,
        domains=["morphology"],
        scope={
            "anatomy": "panicle",
        },
        trait_definition=(
            "Panicle density, scored 1 lax, 2 intermediate or 3 compact "
            "(characterization descriptor 7.8.7, minimum descriptor)."
        ),
        method_definition=(
            "Inspect the panicle and score density 1 lax, 2 intermediate or 3 "
            "compact; declare observation stage, sample and panicle part "
            "(characterization descriptor 7.8.7, minimum descriptor)."
        ),
        procedure=(
            "Inspect the panicle and record 1 lax, 2 intermediate or 3 "
            "compact; declare observation stage (not printed for 7.8.7), "
            "sample size, panicle part and any density definition or "
            "measurement protocol used."
        ),
        sampling_unit=(
            "panicles (observation stage, sample size, panicle part and "
            "density definition unstated)"
        ),
        assumptions=[
            "Asterisked minimum descriptor in source list; source prints only states 1 lax, 2 intermediate and 3 compact and no observation stage, sample size, panicle part, density definition or measurement protocol. Declare them; do not infer physiological maturity from adjacent panicle length/width descriptors (7.8.5-7.8.6).",
            "Nominal category states (three classes), not a continuous compactness measurement; do not average codes as linear values or collapse classes across studies without a declared crosswalk.",
            "Distinct from panicle shape (7.8.4), panicle length (7.8.5), panicle width (7.8.6), panicle colour (7.8.2-7.8.3) and leafiness; record separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3],
        scale_description=(
            "Source states: 1 lax; 2 intermediate; 3 compact (panicle "
            "density; minimum descriptor; observation stage not printed)."
        ),
    ),
    dict(
        code="perigonium-appearance-2013",
        label="Perigonium appearance (quinoa, IPGRI descriptors)",
        descriptor="7.9.2",
        name="Perigonium appearance",
        page="34",
        domains=["morphology", "seed"],
        scope={
            "stage": "physiological maturity",
            "anatomy": "perigonium (around grain)",
        },
        trait_definition=(
            "Perigonium appearance at physiological maturity, scored 1 "
            "semi-opened or 2 closed (completely covers the grain) "
            "(characterization descriptor 7.9.2)."
        ),
        method_definition=(
            "At physiological maturity inspect the perigonium around the "
            "grain and score appearance 1 semi-opened or 2 closed (completely "
            "covers the grain) (characterization descriptor 7.9.2)."
        ),
        procedure=(
            "At physiological maturity, inspect the perigonium and record 1 "
            "semi-opened or 2 closed (completely covers the grain); declare "
            "lighting, magnification, scoring unit (grain, panicle or plant) "
            "and sample."
        ),
        sampling_unit=(
            "grains/perigonia at physiological maturity (sample size and "
            "scoring unit unstated)"
        ),
        assumptions=[
            "Source says recorded at physiological maturity and prints only states 1 semi-opened and 2 closed (completely covers the grain); it gives no sample size, grain/panicle scoring unit, lighting, magnification or handling. Declare them.",
            "Parenthetical 'completely covers the grain' is part of the printed definition of state 2. Nominal categories are not an ordered severity scale; do not average codes as linear values.",
            "Distinct from perigonium colour (7.9.3), dehiscence degree (7.9.1), grain width (7.9.4) and grain thickness (7.9.5, which excludes the perigonium); record separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2],
        scale_description=(
            "Source states: 1 semi-opened; 2 closed (completely covers the "
            "grain) (perigonium at physiological maturity)."
        ),
    ),
    dict(
        code="perigonium-colour-2013",
        label="Perigonium colour (quinoa, IPGRI descriptors)",
        descriptor="7.9.3",
        name="Perigonium colour",
        page="34",
        domains=["quality", "seed"],
        scope={
            "anatomy": "perigonium (around grain)",
        },
        trait_definition=(
            "Perigonium colour, scored 1 green, 2 white, 3 cream, 4 yellow, 5 "
            "golden yellow, 6 pink, 7 red, 8 orange, 9 light coffee, 10 "
            "coffee, 11 dark coffee, 12 reddish coffee, 13 purple, 14 grey, "
            "15 black or 99 other (elaborate in descriptor 7.10 Remarks) "
            "(characterization descriptor 7.9.3)."
        ),
        method_definition=(
            "Inspect the perigonium and score colour 1-15 or 99 other "
            "(elaborate in descriptor 7.10 Remarks); declare stage, sample, "
            "perigonium part, lighting and colour chart (characterization "
            "descriptor 7.9.3)."
        ),
        procedure=(
            "Inspect the perigonium and record 1 green, 2 white, 3 cream, 4 "
            "yellow, 5 golden yellow, 6 pink, 7 red, 8 orange, 9 light coffee, "
            "10 coffee, 11 dark coffee, 12 reddish coffee, 13 purple, 14 "
            "grey, 15 black or 99 other; elaborate 99 in descriptor 7.10 "
            "Remarks and declare observation stage (not printed for 7.9.3), "
            "sample, perigonium part, lighting and colour chart."
        ),
        sampling_unit=(
            "perigonia (observation stage, sample size, grain/panicle scoring "
            "unit and colour chart unstated)"
        ),
        assumptions=[
            "Source prints states 1-15 plus 99 other, the 99-other elaboration instruction in descriptor 7.10 Remarks, and no observation stage, sample size, perigonium part, lighting or colour chart; declare them. Do not import physiological maturity from adjacent descriptors 7.9.2/7.9.4.",
            "Nominal colour categories include the coffee shade series (light, coffee, dark, reddish) and 99 other; do not treat them as an ordered scale or average codes as linear values. Keep 99 separate and elaborate it.",
            "Distinct grain layers: perigonium colour (7.9.3) versus pericarp colour (7.9.10) versus episperm colour (7.9.12); do not merge layer colours. Perigonium handling/removal is not prescribed for this descriptor; declare it per study.",
        ],
        scale_type="nominal",
        allowed=[
            1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 99,
        ],
        scale_description=(
            "Source states: 1 green; 2 white; 3 cream; 4 yellow; 5 golden "
            "yellow; 6 pink; 7 red; 8 orange; 9 light coffee; 10 coffee; 11 "
            "dark coffee; 12 reddish coffee; 13 purple; 14 grey; 15 black; 99 "
            "other (elaborate in descriptor 7.10 Remarks) (perigonium colour)."
        ),
    ),
    dict(
        code="grain-thickness-2013",
        label="Grain thickness [mm] (quinoa, IPGRI descriptors)",
        descriptor="7.9.5",
        name="Grain thickness [mm]",
        page="34",
        domains=["morphology", "seed"],
        scope={
            "anatomy": "grain (perigonium excluded)",
        },
        trait_definition=(
            "Grain thickness in millimetres averaged over 20 grains, "
            "excluding the perigonium (characterization descriptor 7.9.5)."
        ),
        method_definition=(
            "Measure grain thickness in millimetres on 20 grains excluding the "
            "perigonium and average the measurements (characterization "
            "descriptor 7.9.5)."
        ),
        procedure=(
            "Select 20 grains with perigonium excluded, measure each grain's "
            "thickness in mm following a declared orientation/axis, average "
            "the measurements and record in mm; declare observation stage "
            "(not printed), device, hydration/condition, orientation and "
            "rounding."
        ),
        sampling_unit=(
            "20 grains, perigonium excluded (observation stage, device, "
            "orientation and grain condition unstated)"
        ),
        assumptions=[
            "Source requires an average of 20 grains excluding the perigonium; it prints no observation stage, measuring device, grain orientation/axis defining thickness versus width, hydration/moisture condition or rounding. Declare them.",
            "Record in millimetres [mm]; source prints no numeric minimum, maximum or class thresholds. Minimum 0 is a definitional lower bound for a dimension, not a printed threshold.",
            "Distinct from grain width (7.9.4, also average of 20 grains excluding perigonium), 1000-grain weight (7.9.6) and grain shape (7.9.13); do not substitute thickness for width or compute volume without a declared geometry.",
        ],
        scale_type="continuous",
        unit="mm",
        minimum=0,
        scale_description=(
            "Average grain thickness in millimetres over 20 grains with the "
            "perigonium excluded; minimum 0 is a definitional lower bound; "
            "source prints no maximum or thresholds."
        ),
    ),
    dict(
        code="grain-hectolitre-weight-2013",
        label="Grain hectolitre weight [g/cm³] (quinoa, IPGRI descriptors)",
        descriptor="7.9.7",
        name="Grain hectolitre weight [g/cm³]",
        page="35",
        domains=["quality", "seed"],
        scope={
            "anatomy": "grain (known volume)",
        },
        trait_definition=(
            "Grain hectolitre weight in grams per cubic centimetre, from "
            "grain weight in a known volume (characterization descriptor "
            "7.9.7)."
        ),
        method_definition=(
            "Measure grain weight in a known volume and express grain "
            "hectolitre weight in g/cm³; declare sample, volume, device, "
            "filling protocol, grain condition and rounding (characterization "
            "descriptor 7.9.7)."
        ),
        procedure=(
            "Measure grain weight in a known volume and record the resulting "
            "grain hectolitre weight in g/cm³; declare observation stage (not "
            "printed), sample size, volume and device, filling/tapping "
            "protocol, whether perigonium or impurities are included, "
            "moisture basis and rounding."
        ),
        sampling_unit=(
            "grain sample in a known volume (observation stage, sample size, "
            "volume and perigonium/impurity handling unstated)"
        ),
        assumptions=[
            "Source wording is only 'Grain weight in a known volume' with heading unit [g/cm³]; it prints no observation stage, sample size, volume/device, filling or tapping protocol, moisture basis, impurity/perigonium handling or rounding. Declare them.",
            "Record in g/cm³ as printed; source prints no numeric minimum, maximum or class thresholds. Minimum 0 is a definitional lower bound for density, not a printed threshold. Preserve the printed title 'Grain hectolitre weight' and unit g/cm³; do not silently convert to kg/hL or another test-weight unit without a declared conversion.",
            "Distinct from 1000-grain weight (7.9.6), grain width (7.9.4), grain thickness (7.9.5) and seed yield per plant (7.9.8); mass per known volume is not single-grain weight.",
        ],
        scale_type="continuous",
        unit="g/cm³",
        minimum=0,
        scale_description=(
            "Grain hectolitre weight in g/cm³ from grain weight in a known "
            "volume; minimum 0 is a definitional lower bound for density; "
            "source prints no maximum or thresholds."
        ),
    ),
    dict(
        code="pericarp-aspect-2013",
        label="Pericarp aspect (quinoa, IPGRI descriptors)",
        descriptor="7.9.9",
        name="Pericarp aspect",
        page="35",
        domains=["quality", "seed"],
        scope={
            "anatomy": "grain pericarp",
        },
        trait_definition=(
            "Pericarp aspect, scored 1 ashen or 2 sucrose (state labels as "
            "printed; not a sucrose-content measurement) (characterization "
            "descriptor 7.9.9)."
        ),
        method_definition=(
            "Inspect the grain pericarp and score aspect 1 ashen or 2 sucrose "
            "(literal printed labels; not a sucrose-content measurement); "
            "declare observation stage, sample, lighting and magnification "
            "(characterization descriptor 7.9.9)."
        ),
        procedure=(
            "Inspect the grain pericarp and record 1 ashen or 2 sucrose as "
            "printed; declare observation stage (not printed for 7.9.9), "
            "sample size, lighting, magnification and any interpretation of "
            "the state labels."
        ),
        sampling_unit=(
            "grains/grain pericarp (observation stage, sample size and scoring "
            "unit unstated)"
        ),
        assumptions=[
            "Source prints exactly states '1 Ashen' and '2 Sucrose' with no definitions, observation stage, sample size, lighting, magnification or handling. The state 2 label 'Sucrose' is ambiguous and retained verbatim; it must not be interpreted as a sucrose-content measurement or replaced with another term without explicit adjudication.",
            "Nominal categories, not an ordered severity scale; do not average codes as linear values. State definitions are not printed beyond the labels; declare the scoring criteria used.",
            "Distinct from pericarp colour (7.9.10), episperm appearance (7.9.11), episperm colour (7.9.12) and grain shape (7.9.13); record separately. Do not confuse pericarp aspect with pericarp colour or seed composition.",
        ],
        scale_type="nominal",
        allowed=[1, 2],
        scale_description=(
            "Source states: 1 ashen; 2 sucrose (printed labels as written; no "
            "definitions printed) (grain pericarp)."
        ),
    ),
    dict(
        code="episperm-appearance-2013",
        label="Episperm appearance (quinoa, IPGRI descriptors)",
        descriptor="7.9.11",
        name="Episperm appearance",
        page="35",
        domains=["quality", "seed"],
        scope={
            "anatomy": "grain episperm",
        },
        trait_definition=(
            "Episperm appearance, scored 1 vitreous (translucent hyaline) or 2 "
            "opaque (characterization descriptor 7.9.11)."
        ),
        method_definition=(
            "Inspect the grain episperm and score appearance 1 vitreous "
            "(translucent hyaline) or 2 opaque; declare observation stage, "
            "sample, lighting, magnification and grain preparation "
            "(characterization descriptor 7.9.11)."
        ),
        procedure=(
            "Inspect the grain episperm and record 1 vitreous (translucent "
            "hyaline) or 2 opaque; declare observation stage (not printed for "
            "7.9.11), sample size, lighting, magnification and whether "
            "pericarp or perigonium was removed."
        ),
        sampling_unit=(
            "grains/grain episperm (observation stage, sample size and grain "
            "preparation unstated)"
        ),
        assumptions=[
            "Source prints only states 1 vitreous (translucent hyaline) and 2 opaque and gives no observation stage, sample size, lighting, magnification, grain preparation or definitions beyond the printed state labels; declare them.",
            "Nominal categories, not an ordered severity scale; do not average codes as linear values. Parenthetical 'translucent hyaline' is part of state 1 and is retained as printed; do not recode it as a transparency measurement.",
            "Distinct from episperm colour (7.9.12), pericarp colour (7.9.10), pericarp aspect (7.9.9) and grain shape (7.9.13); grain layers are distinct and recorded separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2],
        scale_description=(
            "Source states: 1 vitreous (translucent hyaline); 2 opaque "
            "(grain episperm)."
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
    assert len(manifest["record_files"]) == 184, len(manifest["record_files"])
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
    assert report["records_candidate"] == 184, report["records_candidate"]
    for trait in TRAITS:
        for domain in trait["domains"]:
            assert domain in report["coverage_domains"], domain

    added = []
    new_files = []
    suffix = 185
    file_number = 185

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

        if trait["scale_type"] == "continuous":
            value_domain = {
                "description": trait["scale_description"],
                "minimum": trait["minimum"],
            }
            if "maximum" in trait:
                value_domain["maximum"] = trait["maximum"]
            scale_details = {
                "scale_type": "continuous",
                "value_domain": value_domain,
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
        if trait.get("minimum_descriptor"):
            entry["minimum_descriptor"] = True
        if trait["scale_type"] == "continuous":
            entry["unit"] = trait["unit"]
            entry["minimum"] = trait["minimum"]
            if "maximum" in trait:
                entry["maximum"] = trait["maximum"]
        else:
            entry["allowed_values"] = trait["allowed"]
        added.append(entry)

    assert suffix == 225 and file_number == 225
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
        "PACK-EXPAND-033 adds 10 unused quinoa 2013 stem, branch, panicle and grain characterization descriptors (7.5.6, 7.5.7, 7.6.3, 7.8.7, 7.9.2, 7.9.3, 7.9.5, 7.9.7, 7.9.9, 7.9.11) as 40 candidate records (suffixes 185-224); the pack now has 56 trait slugs / 224 records. 7.5.6 is observed at full flowering; 7.9.2 at physiological maturity; 7.5.7 prints no fixed stage and requires its 7.5.7.1 phenological-phase qualifier; 7.6.3, 7.8.7, 7.9.3, 7.9.5, 7.9.7, 7.9.9 and 7.9.11 print no observation stage (not invented). 7.8.7 is the only asterisked minimum descriptor in this set.",
        "PACK-EXPAND-033 scale semantics: nominal scales 7.5.6 [1,2,3,4,99], 7.6.3 [1,2], 7.8.7 [1,2,3], 7.9.2 [1,2], 7.9.3 [1..15,99], 7.9.9 [1,2] (labels 1 ashen and 2 sucrose printed verbatim) and 7.9.11 [1,2]; continuous scales 7.5.7 plant lodging [%] with definitional bounds minimum 0 and maximum 100 (ratio of lodged plants over total accession plants, not a printed threshold), 7.9.5 grain thickness mm with minimum 0 and no printed maximum, and 7.9.7 grain hectolitre weight g/cm³ with minimum 0 and no printed maximum. Source prints no numeric thresholds for the continuous descriptors. Do not average nominal codes as linear values or convert categories to measurements.",
        "PACK-EXPAND-033 key caveats: 7.5.6 prints 'descriptor 7.9, Remarks' for state 99 while Collector remarks is 7.10 (preserve printed reference and discrepancy); 7.5.7 requires lodged/total accession plant ratio as % and has sub-descriptor 7.5.7.1 phenological phase with no printed states (declare phase as qualifier, not separately modeled, do not substitute ordinal lodging scales); 7.6.3 prints no stage or branch definition; 7.8.7 prints no stage; 7.9.2 state 2 closed completely covers the grain; 7.9.3 prints 15 coffee/pigment categories plus 99 other elaborated in 7.10 Remarks and no stage; 7.9.5 averages 20 grains excluding perigonium with no stage/device/orientation; 7.9.7 prints only grain weight in a known volume in g/cm³ with no stage/sample/volume/device/moisture and must not be silently converted to kg/hL; 7.9.9 state 2 'Sucrose' is a literal printed label, not a sucrose-content measurement; 7.9.11 vitreous (translucent hyaline)/opaque with no stage/preparation; grain layer colours/aspects must not be merged.",
        "PACK-EXPAND-033 CO_367 lookup: local workbook scientific-library/resources/CO_367.xlsx (sha256 a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c; 41 data rows) inspected on 2026-12-23; no mapping accepted. Candidates only: 7.5.7 CO_367:0000025 StmLodg_E_1to9 (trait CO_367:0000026 Stem lodging incidence, method CO_367:0000027, scale CO_367:0000028 1-3-5-7-9 Ordinal with percentage bins, stage Maturity (~ BBCH 89)) - continuous ratio vs ordinal bins and stage/definition need review; 7.8.7 CO_367:0000063 PcleDen_E_1to7 (trait CO_367:0000064 Panicle density, method CO_367:0000065, scale CO_367:0000066 1-3-5-7 Ordinal, stage Maturity (~ BBCH 89)) - source 3 nominal states vs CO 4 ordinal states and unprinted stage need review; 7.9.7 CO_367:0000129 SdHlW_M_g (trait CO_367:0000130 Seed hectoliter weight, method CO_367:0000131, scale CO_367:0000109 g Numerical, stage Maturity (~ BBCH 99)) - CO unit g and stage differ from source g/cm³ and unprinted stage, confirm quantity/volume and sampling. Related non-matches: CO_367:0000079 Stem striae is presence 0/1 not striae colour; CO_367:0000009 Plant branchiness and CO_367:0000013 Plant growth habit are not branch position; CO_367:0000075 Stem color is a different organ; CO_367:0000132 and CO_367:0000135 are seed average area/perimeter not grain thickness. No direct candidate found for 7.5.6, 7.6.3, 7.9.2, 7.9.3, 7.9.5, 7.9.9 or 7.9.11.",
        "PACK-EXPAND-033 append-only metadata: all 184 pre-existing records and earlier lock values remain byte-unchanged; source 01 remains byte-unchanged (release field legacy; PDF SHA-256 ec435f... matches 2013 manual). New 033 records use local_code token '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; no new source file was added.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-033 (2026-12-23) added 10 candidate quinoa stem/branch/panicle/grain characterization descriptors from the 2013 manual (7.5.6, 7.5.7, 7.6.3, 7.8.7, 7.9.2, 7.9.3, 7.9.5, 7.9.7, 7.9.9, 7.9.11); pre-existing 184 records unchanged; quinoa now has 56 trait slugs / 224 records; see reports/pack-expansion-033/."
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
        "before_distinct_trait_slugs": 46,
        "before_trait_records": 46,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 56,
        "after_trait_records": 56,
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
        "pre_existing_metadata_note": "Records 01-64 (PACK-EXPAND-003) use legacy local_code token '-2010-'; records 01-16 carry source_release '2010' and records 17-64 carry source_release 'IPGRI quinoa descriptors book (descriptor numbering as printed)' although the manual is dated 2013. Records 65-104 (PACK-EXPAND-021), 105-144 (PACK-EXPAND-031) and 145-184 (PACK-EXPAND-032) use '-2013-' and source_release '2013'. All 184 remain byte-unchanged. PACK-EXPAND-033 records (185-224) use '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; source 01 remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-033: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
