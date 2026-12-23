#!/usr/bin/env python3
"""PACK-EXPAND-032: remaining quinoa leaf and panicle descriptors.

Adds ten unused characterization descriptors from the 2013
Bioversity/FAO/PROINPA/INIAF/IFAD manual already carried as quinoa source 01:

  7.7.3   Number of teeth on leaf blade (continuous mean, teeth per leaf)
  7.7.4   Petiole length [cm] (continuous cm)
  7.7.5   Maximum leaf length [cm] (continuous cm)
  7.7.6   Maximum leaf width [cm] (continuous cm)
  7.7.7   Petiole colour (nominal 1/2/3)
  7.7.8   Leaf lamina colour (nominal 1/2/3)
  7.7.9   Leaf granules colour (nominal 0/1/2/3/4)
  7.8.2   Panicle colour at flowering (nominal 1/2/3/4, minimum descriptor)
  7.8.3   Panicle colour at physiological maturity (nominal 1-14 + 99, minimum)
  7.8.6   Panicle width [cm] (continuous cm, minimum descriptor)

Pre-existing 144 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 145-184, 40 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "quinoa" / "0.1.0"
RUN = "PACK-EXPAND-032 quinoa remaining leaf and panicle descriptors (agent)"
DATE = "2026-12-23"
START_COMMIT = "f682ed22df1e380d79f361d607adda7225c1efe5"
MARKER = "PACK-EXPAND-032"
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
        code="number-of-teeth-on-leaf-blade-2013",
        label="Number of teeth on leaf blade (quinoa, IPGRI descriptors)",
        descriptor="7.7.3",
        name="Number of teeth on leaf blade",
        page="31",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "leaf blade (7.7.3 says basal leaves; section 7.7 preamble says mid third main-stem leaves)",
        },
        trait_definition=(
            "Total number of teeth per leaf blade averaged over at least 10 leaves "
            "(one leaf per plant) at full flowering; descriptor 7.7.3 text says "
            "basal leaves while the section 7.7 preamble says mid third leaves of "
            "the main stem (characterization descriptor 7.7.3)."
        ),
        method_definition=(
            "At full flowering count the total number of teeth per leaf on at "
            "least 10 leaves (one leaf per plant) and average the counts; declare "
            "whether sampled leaves were basal (7.7.3 text) or mid third main-stem "
            "leaves (section 7.7 preamble), tooth inclusion rule and magnification "
            "(characterization descriptor 7.7.3)."
        ),
        procedure=(
            "At full flowering, select at least 10 leaves (one leaf per plant), "
            "count all teeth on each leaf blade, average the counts and record "
            "teeth per leaf; declare whether leaf position followed 7.7.3's basal "
            "leaves or the section 7.7 preamble's mid third main-stem leaves, "
            "tooth inclusion criteria, magnification and sample."
        ),
        sampling_unit=(
            "at least 10 leaves, one leaf per plant, at full flowering (leaf "
            "position conflict between 7.7.3 text and section 7.7 preamble)"
        ),
        assumptions=[
            "Leaf-position conflict is preserved: section 7.7 preamble says 'Description of the mid third leaves of main stem, selected from at least 10 plants. At full flowering.' but descriptor 7.7.3 says 'Total number of teeth per leaf, average of at least 10 basal leaves (one leaf per plant).' Declare which position was sampled; do not silently equate basal and mid third leaves.",
            "Source requires one leaf per plant and an average of at least 10 leaves but prints no tooth counting rule (for example whether small basal lobes or serrations count), magnification or rounding. Declare them.",
            "Average teeth per leaf is a non-negative continuous quantity because means of counts can be fractional; do not classify it as an ordinal margin score or equate it with leaf margin (7.7.2).",
            "Distinct from leaf margin (7.7.2) and leaf dimensions (7.7.4-7.7.6); record separately.",
        ],
        scale_type="continuous",
        unit="teeth per leaf",
        minimum=0,
        scale_description=(
            "Average total number of teeth per leaf blade over at least 10 "
            "leaves (one leaf per plant) at full flowering; minimum 0; source "
            "prints no maximum or thresholds. Leaf-position conflict preserved "
            "between 7.7.3 basal leaves text and section 7.7 mid third "
            "main-stem preamble."
        ),
    ),
    dict(
        code="petiole-length-2013",
        label="Petiole length [cm] (quinoa, IPGRI descriptors)",
        descriptor="7.7.4",
        name="Petiole length [cm]",
        page="31",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "petiole of mid third leaves of main stem",
        },
        trait_definition=(
            "Petiole length in centimetres averaged over at least 10 plants "
            "(one leaf per plant) on mid third leaves of the main stem at full "
            "flowering, measured as shown in printed Fig. 5 (not reproduced) "
            "(characterization descriptor 7.7.4)."
        ),
        method_definition=(
            "At full flowering select mid third leaves of the main stem from at "
            "least 10 plants (one leaf per plant), measure petiole length in "
            "centimetres following printed Fig. 5 (not reproduced) and average; "
            "declare endpoints, device and rounding (characterization "
            "descriptor 7.7.4)."
        ),
        procedure=(
            "At full flowering, select one mid third main-stem leaf from each of "
            "at least 10 plants, measure petiole length in cm using the endpoints "
            "illustrated in printed Fig. 5 (not reproduced), average the "
            "measurements and record in cm; declare device, exact endpoints, "
            "rounding and orientation."
        ),
        sampling_unit=(
            "mid third main-stem leaves from at least 10 plants, one leaf per "
            "plant, at full flowering"
        ),
        assumptions=[
            "Section 7.7 preamble instructs describing mid third leaves of main stem, selected from at least 10 plants, at full flowering; 7.7.4 requires average of at least 10 plants (one leaf per plant) and refers to printed Fig. 5 for the measurement. Fig. 5 is not reproduced; declare exact petiole endpoints (attachment to lamina base versus stem), device, rounding and orientation.",
            "Record in centimetres [cm]; source prints no numeric minimum, maximum or class thresholds. Minimum 0 is a definitional lower bound for length, not a printed threshold.",
            "Distinct from leaf length (7.7.5), leaf width (7.7.6) and petiole colour (7.7.7); do not sum petiole and blade into leaf length unless a declared protocol says so.",
        ],
        scale_type="continuous",
        unit="cm",
        minimum=0,
        scale_description=(
            "Petiole length in centimetres on mid third leaves of the main stem "
            "at full flowering, average of at least 10 plants (one leaf per "
            "plant); minimum 0; source prints no maximum or thresholds."
        ),
    ),
    dict(
        code="maximum-leaf-length-2013",
        label="Maximum leaf length [cm] (quinoa, IPGRI descriptors)",
        descriptor="7.7.5",
        name="Maximum leaf length [cm]",
        page="31",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "mid third leaves of main stem (maximum leaf length)",
        },
        trait_definition=(
            "Maximum leaf length in centimetres averaged over at least 10 plants "
            "(one leaf per plant) on mid third leaves of the main stem at full "
            "flowering, measured following printed Fig. 5 (not reproduced) "
            "(characterization descriptor 7.7.5)."
        ),
        method_definition=(
            "At full flowering select mid third leaves of the main stem from at "
            "least 10 plants (one leaf per plant), measure maximum leaf length in "
            "centimetres following printed Fig. 5 (not reproduced) and average; "
            "declare endpoints, device and rounding (characterization "
            "descriptor 7.7.5)."
        ),
        procedure=(
            "At full flowering, select one mid third main-stem leaf from each of "
            "at least 10 plants, measure maximum leaf length in cm using the "
            "endpoints illustrated in printed Fig. 5 (not reproduced), average "
            "the measurements and record in cm; declare device, exact endpoints, "
            "rounding and orientation."
        ),
        sampling_unit=(
            "mid third main-stem leaves from at least 10 plants, one leaf per "
            "plant, at full flowering"
        ),
        assumptions=[
            "Section 7.7 preamble instructs describing mid third leaves of main stem, selected from at least 10 plants, at full flowering; 7.7.5 requires average of at least 10 plants (one leaf per plant) and refers to printed Fig. 5 for leaf length measurement. Fig. 5 is not reproduced; declare exact leaf-length endpoints (lamina base to apex, whether petiole excluded), device, rounding and orientation.",
            "Record in centimetres [cm]; source prints no numeric minimum, maximum or class thresholds. Minimum 0 is a definitional lower bound for length, not a printed threshold.",
            "Distinct from petiole length (7.7.4), maximum leaf width (7.7.6) and leaf margin (7.7.2); do not convert leaf length to area or combine with width without a declared protocol.",
        ],
        scale_type="continuous",
        unit="cm",
        minimum=0,
        scale_description=(
            "Maximum leaf length in centimetres on mid third leaves of the main "
            "stem at full flowering, average of at least 10 plants (one leaf per "
            "plant); minimum 0; source prints no maximum or thresholds."
        ),
    ),
    dict(
        code="maximum-leaf-width-2013",
        label="Maximum leaf width [cm] (quinoa, IPGRI descriptors)",
        descriptor="7.7.6",
        name="Maximum leaf width [cm]",
        page="31",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "mid third leaves of main stem (maximum leaf width)",
        },
        trait_definition=(
            "Maximum leaf width in centimetres averaged over at least 10 plants "
            "(one leaf per plant) on mid third leaves of the main stem at full "
            "flowering, measured following printed Fig. 5 (not reproduced) "
            "(characterization descriptor 7.7.6)."
        ),
        method_definition=(
            "At full flowering select mid third leaves of the main stem from at "
            "least 10 plants (one leaf per plant), measure maximum leaf width in "
            "centimetres following printed Fig. 5 (not reproduced) and average; "
            "declare measurement plane, device and rounding (characterization "
            "descriptor 7.7.6)."
        ),
        procedure=(
            "At full flowering, select one mid third main-stem leaf from each of "
            "at least 10 plants, measure maximum leaf width in cm using the "
            "orientation illustrated in printed Fig. 5 (not reproduced), average "
            "the measurements and record in cm; declare device, exact width "
            "plane, whether lobes or teeth were included, rounding and sample."
        ),
        sampling_unit=(
            "mid third main-stem leaves from at least 10 plants, one leaf per "
            "plant, at full flowering"
        ),
        assumptions=[
            "Section 7.7 preamble instructs describing mid third leaves of main stem, selected from at least 10 plants, at full flowering; 7.7.6 requires average of at least 10 plants (one leaf per plant) and refers to printed Fig. 5 for leaf width measurement. Fig. 5 is not reproduced; declare exact width plane, whether lobes or teeth are included, device, rounding and orientation.",
            "Record in centimetres [cm]; source prints no numeric minimum, maximum or class thresholds. Minimum 0 is a definitional lower bound for width, not a printed threshold.",
            "Distinct from maximum leaf length (7.7.5), petiole length (7.7.4), panicle width (7.8.6) and whole leaf-size ordinal scores; do not merge dimensions or convert width to area.",
        ],
        scale_type="continuous",
        unit="cm",
        minimum=0,
        scale_description=(
            "Maximum leaf width in centimetres on mid third leaves of the main "
            "stem at full flowering, average of at least 10 plants (one leaf per "
            "plant); minimum 0; source prints no maximum or thresholds."
        ),
    ),
    dict(
        code="petiole-colour-2013",
        label="Petiole colour (quinoa, IPGRI descriptors)",
        descriptor="7.7.7",
        name="Petiole colour",
        page="31",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "petiole of mid third leaves of main stem",
        },
        trait_definition=(
            "Petiole colour of mid third leaves of the main stem selected from "
            "at least 10 plants at full flowering, scored 1 green, 2 green-red "
            "(ridged/variegated) or 3 red (characterization descriptor 7.7.7)."
        ),
        method_definition=(
            "At full flowering select mid third leaves of the main stem from at "
            "least 10 plants and score petiole colour 1 green, 2 green-red "
            "(ridged/variegated) or 3 red (characterization descriptor 7.7.7)."
        ),
        procedure=(
            "At full flowering, select mid third main-stem leaves from at least "
            "10 plants, inspect petiole colour and record 1 green, 2 green-red "
            "(ridged/variegated) or 3 red; declare lighting, colour chart if "
            "used, petiole section and sample."
        ),
        sampling_unit=(
            "mid third main-stem leaf petioles from at least 10 plants at full "
            "flowering (number of petioles scored per plant unstated)"
        ),
        assumptions=[
            "Section 7.7 preamble instructs mid third leaves of main stem, selected from at least 10 plants, at full flowering; 7.7.7 prints no separate stage, sample size, petiole section, lighting or colour chart. Declare them.",
            "Nominal states 1 green, 2 green-red (ridged/variegated) and 3 red are printed categories, not an ordered severity or pigment-intensity scale; retain state 2 as printed and do not average codes as linear values.",
            "Distinct from leaf lamina colour (7.7.8), leaf granules colour (7.7.9) and main stem colour (7.5.3); score organs separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3],
        scale_description=(
            "Source states: 1 green; 2 green-red (ridged/variegated); 3 red "
            "(petiole of mid third main-stem leaves at full flowering)."
        ),
    ),
    dict(
        code="leaf-lamina-colour-2013",
        label="Leaf lamina colour (quinoa, IPGRI descriptors)",
        descriptor="7.7.8",
        name="Leaf lamina colour",
        page="31",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "leaf lamina of mid third leaves of main stem",
        },
        trait_definition=(
            "Leaf lamina colour of mid third leaves of the main stem selected "
            "from at least 10 plants at full flowering, scored 1 green, 2 "
            "green-red (ridged/variegated) or 3 red (characterization "
            "descriptor 7.7.8)."
        ),
        method_definition=(
            "At full flowering select mid third leaves of the main stem from at "
            "least 10 plants and score leaf lamina colour 1 green, 2 green-red "
            "(ridged/variegated) or 3 red (characterization descriptor 7.7.8)."
        ),
        procedure=(
            "At full flowering, select mid third main-stem leaves from at least "
            "10 plants, inspect leaf lamina colour and record 1 green, 2 "
            "green-red (ridged/variegated) or 3 red; declare lighting, colour "
            "chart if used, lamina surface and sample."
        ),
        sampling_unit=(
            "mid third main-stem leaf laminae from at least 10 plants at full "
            "flowering (leaf count and lamina surface unstated)"
        ),
        assumptions=[
            "Section 7.7 preamble instructs mid third leaves of main stem, selected from at least 10 plants, at full flowering; 7.7.8 prints no separate stage, sample size, lamina surface, lighting or colour chart. Declare them.",
            "Nominal states 1 green, 2 green-red (ridged/variegated) and 3 red are printed categories, not an ordered severity or pigment-intensity scale; retain state 2 as printed and do not average codes as linear values.",
            "Distinct from petiole colour (7.7.7), leaf granules colour (7.7.9) and main stem colour (7.5.3); score organs separately.",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3],
        scale_description=(
            "Source states: 1 green; 2 green-red (ridged/variegated); 3 red "
            "(leaf lamina of mid third main-stem leaves at full flowering)."
        ),
    ),
    dict(
        code="leaf-granules-colour-2013",
        label="Leaf granules colour (quinoa, IPGRI descriptors)",
        descriptor="7.7.9",
        name="Leaf granules colour",
        page="32",
        domains=["morphology"],
        scope={
            "stage": "full flowering",
            "anatomy": "leaf granules (mid third main-stem leaves per section 7.7 preamble)",
        },
        trait_definition=(
            "Leaf granules colour observed at full flowering, scored 0 absent, "
            "1 white, 2 white-red (ridged/variegated), 3 purple or 4 red "
            "(characterization descriptor 7.7.9)."
        ),
        method_definition=(
            "At full flowering inspect leaves and score leaf granules colour 0 "
            "absent, 1 white, 2 white-red (ridged/variegated), 3 purple or 4 red "
            "(characterization descriptor 7.7.9)."
        ),
        procedure=(
            "At full flowering, inspect leaves for granule presence and colour "
            "and record 0 absent, 1 white, 2 white-red (ridged/variegated), 3 "
            "purple or 4 red; declare leaf surface(s), magnification, lighting, "
            "colour chart if used and sample."
        ),
        sampling_unit=(
            "leaves at full flowering (sample size beyond section 7.7 preamble "
            "unstated; granules per leaf unstated)"
        ),
        assumptions=[
            "Descriptor 7.7.9 states observed at full flowering; section 7.7 preamble says mid third leaves of main stem selected from at least 10 plants. Source gives no definition of granules, magnification, leaf surface, number of leaves or granules, or lighting/colour chart. Declare them.",
            "State 0 absent is distinct from the four colour states 1 white, 2 white-red (ridged/variegated), 3 purple and 4 red; retain 2 as printed. Nominal categories: do not treat 0-4 as an ordered severity scale or average codes.",
            "Distinct from petiole colour (7.7.7), leaf lamina colour (7.7.8) and main stem colour (7.5.3); score separately.",
        ],
        scale_type="nominal",
        allowed=[0, 1, 2, 3, 4],
        scale_description=(
            "Source states: 0 absent; 1 white; 2 white-red (ridged/variegated); "
            "3 purple; 4 red (leaf granules observed at full flowering)."
        ),
    ),
    dict(
        code="panicle-colour-at-flowering-2013",
        label="Panicle colour at flowering (quinoa, IPGRI descriptors)",
        descriptor="7.8.2",
        name="Panicle colour at flowering",
        page="32",
        minimum_descriptor=True,
        domains=["morphology"],
        scope={"stage": "flowering", "anatomy": "panicle"},
        trait_definition=(
            "Panicle colour at flowering, scored 1 green, 2 purple, 3 red or 4 "
            "mixture (purple and red) (characterization descriptor 7.8.2, "
            "minimum descriptor)."
        ),
        method_definition=(
            "At flowering observe the panicle and score colour 1 green, 2 "
            "purple, 3 red or 4 mixture (purple and red) (characterization "
            "descriptor 7.8.2, minimum descriptor)."
        ),
        procedure=(
            "At flowering, inspect the panicle and record 1 green, 2 purple, 3 "
            "red or 4 mixture (purple and red); declare panicle part(s), sample "
            "size, lighting and colour chart if used."
        ),
        sampling_unit=(
            "panicles at flowering (sample size, number of panicles per plant "
            "and panicle part unstated)"
        ),
        assumptions=[
            "Asterisked minimum descriptor in the source list; observed at flowering. Source gives no sample size, panicle part, lighting or colour chart. Declare them.",
            "State 4 is printed as 'Mixture (purple and red)' only; do not generalize to arbitrary bicolour or collapse it into purple or red. Nominal states 1-4 are categories, not an ordered severity scale; do not average codes as linear values.",
            "Distinct from panicle colour at physiological maturity (7.8.3), main stem colour (7.5.3) and other panicle traits (shape 7.8.4, length 7.8.5, width 7.8.6, density 7.8.7).",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3, 4],
        scale_description=(
            "Source states: 1 green; 2 purple; 3 red; 4 mixture (purple and red) "
            "(panicle at flowering; minimum descriptor)."
        ),
    ),
    dict(
        code="panicle-colour-at-physiological-maturity-2013",
        label="Panicle colour at physiological maturity (quinoa, IPGRI descriptors)",
        descriptor="7.8.3",
        name="Panicle colour at physiological maturity",
        page="32",
        minimum_descriptor=True,
        domains=["morphology"],
        scope={"stage": "physiological maturity", "anatomy": "panicle"},
        trait_definition=(
            "Panicle colour at physiological maturity, scored 1 white, 2 purple, "
            "3 red, 4 pink, 5 yellow, 6 orange, 7 brown, 8 grey, 9 black, 10 red "
            "and white, 11 red and pink, 12 red and yellow, 13 green, 14 red and "
            "green or 99 other (characterization descriptor 7.8.3, minimum "
            "descriptor)."
        ),
        method_definition=(
            "At physiological maturity observe the panicle and score colour on "
            "states 1-14 or 99 other (elaborate in descriptor 7.10 Remarks) "
            "(characterization descriptor 7.8.3, minimum descriptor)."
        ),
        procedure=(
            "At physiological maturity, inspect the panicle and record 1 white, "
            "2 purple, 3 red, 4 pink, 5 yellow, 6 orange, 7 brown, 8 grey, 9 "
            "black, 10 red and white, 11 red and pink, 12 red and yellow, 13 "
            "green, 14 red and green or 99 other; elaborate 99 in 7.10 Remarks "
            "and declare panicle part(s), sample size, lighting and colour chart "
            "if used."
        ),
        sampling_unit=(
            "panicles at physiological maturity (sample size, number of panicles "
            "per plant and panicle part unstated)"
        ),
        assumptions=[
            "Asterisked minimum descriptor in source list; observed at physiological maturity. Source gives no sample size, panicle part, lighting or colour chart. Declare them.",
            "States 1-14 are printed nominal colour categories including compound red-and-white, red-and-pink, red-and-yellow and red-and-green classes plus 99 other; keep compound states intact, do not split them, do not average codes as linear values and elaborate 99 in descriptor 7.10 Remarks.",
            "Distinct from panicle colour at flowering (7.8.2), main stem colour (7.5.3) and other panicle traits (shape 7.8.4, length 7.8.5, width 7.8.6, density 7.8.7).",
        ],
        scale_type="nominal",
        allowed=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 99],
        scale_description=(
            "Source states: 1 white; 2 purple; 3 red; 4 pink; 5 yellow; 6 "
            "orange; 7 brown; 8 grey; 9 black; 10 red and white; 11 red and "
            "pink; 12 red and yellow; 13 green; 14 red and green; 99 other "
            "(elaborate in descriptor 7.10 Remarks) at physiological maturity "
            "(minimum descriptor)."
        ),
    ),
    dict(
        code="panicle-width-2013",
        label="Panicle width [cm] (quinoa, IPGRI descriptors)",
        descriptor="7.8.6",
        name="Panicle width [cm]",
        page="33",
        minimum_descriptor=True,
        domains=["morphology"],
        scope={
            "stage": "physiological maturity",
            "anatomy": "main panicle (maximum width)",
        },
        trait_definition=(
            "Maximum width of the main panicle in centimetres at physiological "
            "maturity, averaged over at least 10 plants (characterization "
            "descriptor 7.8.6, minimum descriptor)."
        ),
        method_definition=(
            "At physiological maturity measure the maximum width of the main "
            "panicle in centimetres on at least 10 plants and average; declare "
            "device, exact width plane and rounding (characterization "
            "descriptor 7.8.6, minimum descriptor)."
        ),
        procedure=(
            "At physiological maturity, measure the maximum width of the main "
            "panicle in cm for at least 10 plants, average the measurements and "
            "record in cm; declare device, exact measurement plane, whether "
            "branches or leaf tips were included, rounding and sample."
        ),
        sampling_unit="main panicles at physiological maturity; average of at least 10 plants",
        assumptions=[
            "Asterisked minimum descriptor in source list; source requires maximum width of the main panicle at physiological maturity and average of at least 10 plants. It prints no measuring device, exact width plane, whether branches or leaf tips are included, or rounding; declare them.",
            "Record in centimetres [cm]; source prints no numeric minimum, maximum or class thresholds. Minimum 0 is a definitional lower bound for width, not a printed threshold.",
            "Distinct from main panicle length (7.8.5), panicle density (7.8.7), panicle shape (7.8.4) and leaf width (7.7.6); do not merge width with length or density.",
        ],
        scale_type="continuous",
        unit="cm",
        minimum=0,
        scale_description=(
            "Maximum width of the main panicle in centimetres at physiological "
            "maturity, averaged over at least 10 plants (minimum 0; source "
            "prints no maximum or thresholds)."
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
    assert len(manifest["record_files"]) == 144, len(manifest["record_files"])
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
    suffix = 145
    file_number = 145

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
        if trait.get("minimum_descriptor"):
            entry["minimum_descriptor"] = True
        if trait["scale_type"] == "continuous":
            entry["unit"] = trait["unit"]
            entry["minimum"] = trait["minimum"]
        else:
            entry["allowed_values"] = trait["allowed"]
        added.append(entry)

    assert suffix == 185 and file_number == 185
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
    assert report["records_candidate"] == 144, report["records_candidate"]
    assert "morphology" in report["coverage_domains"], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-032 adds 10 unused quinoa 2013 leaf and panicle characterization descriptors (7.7.3, 7.7.4, 7.7.5, 7.7.6, 7.7.7, 7.7.8, 7.7.9, 7.8.2, 7.8.3, 7.8.6) as 40 candidate records (suffixes 145-184); the pack now has 46 trait slugs / 184 records. Section 7.7 preamble gives full flowering and mid third leaves of the main stem selected from at least 10 plants for 7.7.3-7.7.8, but 7.7.3 text says average of at least 10 basal leaves (one leaf per plant) - preserve the position discrepancy and declare sampling; 7.7.9 is observed at full flowering; 7.8.2 is at flowering; 7.8.3 and 7.8.6 are at physiological maturity. 7.8.2, 7.8.3 and 7.8.6 are asterisked minimum descriptors.",
        "PACK-EXPAND-032 scale semantics: nominal scales 7.7.7 [1,2,3], 7.7.8 [1,2,3], 7.7.9 [0,1,2,3,4], 7.8.2 [1,2,3,4], 7.8.3 [1..14,99] (including compound red-and-white/red-and-pink/red-and-yellow/red-and-green states and 99 other to elaborate in 7.10 Remarks); continuous scales 7.7.3 teeth per leaf with minimum 0 (average of counts; fractional mean possible), 7.7.4 cm with minimum 0, 7.7.5 cm with minimum 0, 7.7.6 cm with minimum 0, 7.8.6 cm with minimum 0. Source prints no numeric maxima or thresholds for the continuous descriptors. Do not average nominal codes as linear values or convert categories to measurements.",
        "PACK-EXPAND-032 key caveats: 7.7.3 leaf-position conflict (basal leaves in descriptor text versus mid third main-stem leaves in section preamble) must be declared and not silently resolved; 7.7.4, 7.7.5 and 7.7.6 rely on printed Fig. 5 (not reproduced) for measurement endpoints and print no device, exact endpoint/plane or rounding; 7.7.7 and 7.7.8 have no separate stage or sample rule beyond the section 7.7 preamble and print no colour chart, lighting or petiole/lamina section; 7.7.9 has state 0 absent plus four colour states, is not ordered severity, and source gives no granule definition, magnification, leaf surface or sample beyond the preamble; 7.8.2 mixture state 4 means purple and red only; 7.8.3 compound states must be kept intact and 99 other elaborated in 7.10 Remarks; 7.8.2/7.8.3/7.8.6 print no sample size, panicle part, lighting or colour chart, and 7.8.6 requires maximum width of the main panicle, not mean width, with no device/plane/rounding printed.",
        "PACK-EXPAND-032 CO_367 lookup: local workbook scientific-library/resources/CO_367.xlsx (sha256 a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c) inspected on 2026-12-23; no mapping accepted. Candidates only: 7.8.2 and 7.8.3 share CO_367:0000071 PcleCol_E_4to16 (trait CO_367:0000072 Panicle color; method CO_367:0000073; scale CO_367:0000074 Panicle color 13-16-4-7-15 Nominal; stage Maturity (~ BBCH 89)); for 7.8.2 the CO stage differs from source flowering and categories differ from source 1-4 including purple-red mixture; for 7.8.3 source 14+99 states differ from CO six categories/codes and the CO maturity stage needs mapping to physiological maturity; both require category, code, stage and sampling verification. No direct candidate found for 7.7.3, 7.7.4, 7.7.5, 7.7.6, 7.7.7, 7.7.8, 7.7.9 or 7.8.6; CO_367:0000091 Leaf margin is categorical margin not tooth count, CO_367:0000075 Stem color is a different organ, and CO_367:0000041 is Panicle length not panicle width.",
        "PACK-EXPAND-032 append-only metadata: all 144 pre-existing records and earlier lock values remain byte-unchanged; source 01 remains byte-unchanged (release field legacy; PDF SHA-256 ec435f... matches 2013 manual). New 032 records use local_code token '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; no new source file was added.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-032 (2026-12-23) added 10 candidate quinoa leaf/panicle characterization descriptors from the 2013 manual (7.7.3, 7.7.4, 7.7.5, 7.7.6, 7.7.7, 7.7.8, 7.7.9, 7.8.2, 7.8.3, 7.8.6); pre-existing 144 records unchanged; quinoa now has 46 trait slugs / 184 records; see reports/pack-expansion-032/."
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
        "before_distinct_trait_slugs": 36,
        "before_trait_records": 36,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 46,
        "after_trait_records": 46,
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
        "pre_existing_metadata_note": "Records 01-64 (PACK-EXPAND-003) use legacy local_code token '-2010-'; records 01-16 carry source_release '2010' and records 17-64 carry source_release 'IPGRI quinoa descriptors book (descriptor numbering as printed)' although the manual is dated 2013. Records 65-104 (PACK-EXPAND-021) and 105-144 (PACK-EXPAND-031) use '-2013-' and source_release '2013'. All 144 remain byte-unchanged. PACK-EXPAND-032 records (145-184) use '-2013-', source_release '2013', accessed_date 2026-12-23 and full PDF SHA-256 locators; source 01 remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-032: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
