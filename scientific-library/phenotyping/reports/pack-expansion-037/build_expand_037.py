#!/usr/bin/env python3
"""PACK-EXPAND-037: sesame seedling, root, stem-hairiness and hair-shape descriptors.

Adds ten unused 2004 characterization descriptors from the sesame manual
already carried as sesame source 01:

  7.1.1  Leaf enations
  7.1.2  Colour of cotyledons
  7.1.3  Shape of cotyledons
  7.1.4  Cotyledon hairiness
  7.1.5  Insertion of cotyledons
  7.1.6  Length of cotyledon [mm]
  7.1.7  Length of hypocotyl [mm]
  7.2.3  Root system
  7.3.3  Stem hairiness
  7.3.4  Shape of hair

Pre-existing 104 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 105-144, 40 new
records). Candidate status only; no scientific, licence or publication
approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "sesame" / "0.1.0"
RUN = "PACK-EXPAND-037 sesame seedling, root, stem-hairiness and hair-shape descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "2ca6b4bba2a0f3380aa1da354423d8a688b049a8"
MARKER = "PACK-EXPAND-037"
NAMESPACE = "bm-sesame-m030"
ID_PREFIX = "f0300001-0000-4000-8000-"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/ipgri2004.json"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
RELEASE = "2004"
TAXON = "Sesamum indicum L."
CITATION = "IPGRI Descriptors for sesame (Sesamum spp.) (2004)"
SEEDLING_STAGE = "within 7 to 15 days after germination"

TRAITS = [
    dict(
        code="leaf-enations-2004",
        label="Leaf enations (sesame, IPGRI descriptors)",
        descriptor="7.1.1",
        name="Leaf enations",
        page="28",
        domains=["morphology", "seedling"],
        scope={
            "stage": SEEDLING_STAGE,
            "anatomy": "leaf (enations)",
        },
        trait_definition=(
            "Leaf enations scored absent (0) or present (1) on seedlings "
            "observed within 7 to 15 days after germination "
            "(characterization descriptor 7.1.1)."
        ),
        method_definition=(
            "At 7 to 15 days after germination, inspect seedling leaves and "
            "score leaf enations as absent (0) or present (1); declare the "
            "leaf position inspected, enation definition, number of seedlings "
            "and leaves scored, lighting and observer rule (characterization "
            "descriptor 7.1.1 prints only the two states)."
        ),
        procedure=(
            "Within 7 to 15 days after germination, inspect seedling leaves "
            "and score leaf enations as absent (0) or present (1); declare "
            "which leaf or leaf position is examined, how an enation is "
            "distinguished from other leaf structures, the number of "
            "seedlings or leaves scored, lighting and observer replication."
        ),
        sampling_unit=(
            "seedling leaves observed within 7 to 15 days after germination "
            "(leaf position, number of seedlings and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.1 prints the heading 'Leaf enations' and states 0 absent, 1 present; section 7.1 states observations are made within 7 to 15 days after germination, but no leaf position or age, enation definition, sample size, replication, lighting or observer rule is printed; declare them.",
            "Nominal binary scale [0,1]; do not treat 0/1 as a continuous measurement or average codes.",
            "The section 7 preamble says quantitative descriptors are recorded as the mean of at least five measurements per individual accession, but no sample rule is printed specifically for this qualitative descriptor.",
            "Scope anatomy is recorded as leaf (enations) and stage as within 7 to 15 days after germination; no other organ or timing is printed.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present (characterization descriptor "
            "7.1.1, printed p.28)."
        ),
    ),
    dict(
        code="cotyledon-colour-2004",
        label="Colour of cotyledons (sesame, IPGRI descriptors)",
        descriptor="7.1.2",
        name="Colour of cotyledons",
        page="28",
        domains=["morphology", "seedling"],
        scope={
            "stage": SEEDLING_STAGE,
            "anatomy": "cotyledons",
        },
        trait_definition=(
            "Cotyledon colour classified as green (1) or green with white "
            "margin (2) on seedlings observed within 7 to 15 days after "
            "germination (characterization descriptor 7.1.2)."
        ),
        method_definition=(
            "At 7 to 15 days after germination, inspect seedling cotyledons "
            "and classify colour as green (1) or green with white margin (2); "
            "declare lighting, colour reference, cotyledon age, sample size "
            "and observer rule (characterization descriptor 7.1.2 prints only "
            "the two states)."
        ),
        procedure=(
            "Within 7 to 15 days after germination, inspect cotyledons under "
            "declared lighting and classify colour as green (1) or green with "
            "white margin (2); declare whether the margin must be visible on "
            "one or both cotyledons, colour chart or reference, sample size "
            "and observer replication."
        ),
        sampling_unit=(
            "seedling cotyledons observed within 7 to 15 days after "
            "germination (sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.2 prints the heading 'Colour of cotyledons' and states 1 green, 2 green with white margin; section 7.1 states observations are made within 7 to 15 days after germination, and the section 7 preamble notes that only main colours are listed; no lighting, colour chart, margin width threshold, sample size or replication is printed; declare them.",
            "Nominal scale [1,2]; do not rank, average or interpolate states or treat the codes as quantities.",
            "No intermediate colour categories or 'other' state are printed for 7.1.2; record other forms only under a declared extension and descriptor 7.8 Remarks.",
            "Scope anatomy is recorded as cotyledons and stage as within 7 to 15 days after germination.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2],
        scale_description=(
            "Source states: 1 green; 2 green with white margin "
            "(characterization descriptor 7.1.2, printed p.28)."
        ),
    ),
    dict(
        code="cotyledon-shape-2004",
        label="Shape of cotyledons (sesame, IPGRI descriptors)",
        descriptor="7.1.3",
        name="Shape of cotyledons",
        page="28",
        domains=["morphology", "seedling"],
        scope={
            "stage": SEEDLING_STAGE,
            "anatomy": "cotyledons",
        },
        trait_definition=(
            "Cotyledon shape classified as flat (1), cup shaped (2) or other "
            "(99, specified in descriptor 7.8 Remarks) on seedlings observed "
            "within 7 to 15 days after germination (characterization "
            "descriptor 7.1.3)."
        ),
        method_definition=(
            "At 7 to 15 days after germination, inspect seedling cotyledons "
            "and classify shape as flat (1), cup shaped (2) or other (99); "
            "specify an other shape in descriptor 7.8 Remarks and declare "
            "the shape criterion, viewing orientation, sample size and "
            "observer rule (characterization descriptor 7.1.3)."
        ),
        procedure=(
            "Within 7 to 15 days after germination, inspect cotyledons in a "
            "declared orientation and classify shape as flat (1), cup shaped "
            "(2) or other (99); for other, record the observed form in "
            "descriptor 7.8 Remarks; declare the boundary between flat and "
            "cup shaped, sample size and observer replication."
        ),
        sampling_unit=(
            "seedling cotyledons observed within 7 to 15 days after "
            "germination (sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.3 prints the heading 'Shape of cotyledons', states 1 flat, 2 cup shaped and 99 other (specify in descriptor 7.8 Remarks), and section 7.1 states observations are made within 7 to 15 days after germination; no shape definition, flat/cup boundary, viewing orientation, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,99]; 99 is an other category and must not be treated as a quantity or ordered with 1 and 2; describe the other form in descriptor 7.8 Remarks.",
            "No intermediate shape categories are printed; do not add states without a declared extension.",
            "Scope anatomy is recorded as cotyledons and stage as within 7 to 15 days after germination.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 99],
        scale_description=(
            "Source states: 1 flat; 2 cup shaped; 99 other (specify in "
            "descriptor 7.8 Remarks) (characterization descriptor 7.1.3, "
            "printed p.28)."
        ),
    ),
    dict(
        code="cotyledon-hairiness-2004",
        label="Cotyledon hairiness (sesame, IPGRI descriptors)",
        descriptor="7.1.4",
        name="Cotyledon hairiness",
        page="28",
        domains=["morphology", "seedling"],
        scope={
            "stage": SEEDLING_STAGE,
            "anatomy": "cotyledons",
        },
        trait_definition=(
            "Presence of hairs on cotyledons scored absent (0) or present (1) "
            "on seedlings observed within 7 to 15 days after germination "
            "(characterization descriptor 7.1.4)."
        ),
        method_definition=(
            "At 7 to 15 days after germination, inspect seedling cotyledons "
            "and score hairiness as absent (0) or present (1); declare the "
            "cotyledon surface and margin examined, magnification, minimum "
            "hair density for present, sample size and observer rule "
            "(characterization descriptor 7.1.4 prints only the two states)."
        ),
        procedure=(
            "Within 7 to 15 days after germination, inspect cotyledon "
            "surfaces and margins under declared lighting and magnification "
            "and score hairiness as absent (0) or present (1); declare "
            "whether hairs on either or both surfaces or only the margin "
            "qualify, sample size and observer replication."
        ),
        sampling_unit=(
            "seedling cotyledons observed within 7 to 15 days after "
            "germination (sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.4 prints the heading 'Cotyledon hairiness' and states 0 absent, 1 present; section 7.1 states observations are made within 7 to 15 days after germination, but no cotyledon surface, magnification, hair density threshold, sample size or replication is printed; declare them.",
            "Nominal binary scale [0,1]; do not treat 0/1 as a hair count, density measurement or continuous score.",
            "Distinct from stem hairiness (7.3.3), stem hair shape (7.3.4) and leaf hairiness; do not extend scoring to other organs without a declared descriptor.",
            "Scope anatomy is recorded as cotyledons and stage as within 7 to 15 days after germination.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present (characterization descriptor "
            "7.1.4, printed p.28)."
        ),
    ),
    dict(
        code="cotyledon-insertion-2004",
        label="Insertion of cotyledons (sesame, IPGRI descriptors)",
        descriptor="7.1.5",
        name="Insertion of cotyledons",
        page="28",
        domains=["morphology", "seedling"],
        scope={
            "stage": SEEDLING_STAGE,
            "anatomy": "cotyledons",
        },
        trait_definition=(
            "Cotyledon insertion classified as sessile (1) or pedicellate (2) "
            "on seedlings observed within 7 to 15 days after germination "
            "(characterization descriptor 7.1.5)."
        ),
        method_definition=(
            "At 7 to 15 days after germination, inspect the cotyledon base "
            "and classify insertion as sessile (1) or pedicellate (2); "
            "declare the petiole threshold for pedicellate, viewing "
            "orientation, sample size and observer rule (characterization "
            "descriptor 7.1.5 prints only the two states)."
        ),
        procedure=(
            "Within 7 to 15 days after germination, inspect where each "
            "cotyledon attaches to the hypocotyl or stem axis and classify "
            "insertion as sessile (1) or pedicellate (2); declare the minimum "
            "petiole length or visibility required for pedicellate, sample "
            "size and observer replication."
        ),
        sampling_unit=(
            "seedling cotyledons observed within 7 to 15 days after "
            "germination (sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.5 prints the heading 'Insertion of cotyledons' and states 1 sessile, 2 pedicellate; section 7.1 states observations are made within 7 to 15 days after germination, but no petiole threshold, viewing orientation, sample size or replication is printed; declare them.",
            "Nominal scale [1,2]; do not treat the codes as a petiole-length measurement or average them.",
            "A visible petiole length threshold separating sessile from pedicellate is not printed; declare the criterion used rather than assuming one.",
            "Scope anatomy is recorded as cotyledons and stage as within 7 to 15 days after germination.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2],
        scale_description=(
            "Source states: 1 sessile; 2 pedicellate (characterization "
            "descriptor 7.1.5, printed p.28)."
        ),
    ),
    dict(
        code="cotyledon-length-2004",
        label="Length of cotyledon (sesame, IPGRI descriptors)",
        descriptor="7.1.6",
        name="Length of cotyledon [mm]",
        page="28",
        domains=["morphology", "seedling"],
        scope={
            "stage": SEEDLING_STAGE,
            "anatomy": "cotyledon",
        },
        trait_definition=(
            "Cotyledon length in mm on seedlings observed within 7 to 15 days "
            "after germination, recorded as the mean of at least five "
            "measurements per accession per the section 7 preamble "
            "(characterization descriptor 7.1.6)."
        ),
        method_definition=(
            "Measure cotyledon length in mm on seedlings 7 to 15 days after "
            "germination and record the mean of at least five measurements "
            "per accession per the section 7 preamble; declare the sampling "
            "unit, orientation, endpoints, instrument, handling of damaged "
            "cotyledons and rounding (characterization descriptor 7.1.6 "
            "prints only the heading and unit)."
        ),
        procedure=(
            "Within 7 to 15 days after germination, measure cotyledon length "
            "in mm on at least five measurements per accession and record "
            "the mean; declare whether the five measurements come from "
            "different seedlings or repeated measurements, the cotyledon "
            "orientation, whether the petiole or base is included in the "
            "endpoints, instrument, hydration condition and rounding."
        ),
        sampling_unit=(
            "at least five measurements per accession on seedlings within 7 "
            "to 15 days after germination (whether from different seedlings "
            "is unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.6 prints only the heading 'Length of cotyledon [mm]' and unit; section 7.1 states observations are made within 7 to 15 days after germination, and the section 7 preamble says to record the mean of at least five measurements per individual accession for quantitative descriptors; no measurement orientation, endpoints (base or petiole included), instrument, handling of damaged cotyledons, whether five different seedlings are required, or rounding is printed; declare them.",
            "Continuous length in mm with definitional lower bound 0 and no maximum printed; do not convert units or interpret as area without declaration.",
            "Distinct from hypocotyl length (7.1.7), plant height at flower initiation (7.3.1) and cotyledon shape (7.1.3); do not substitute another organ or stage.",
            "Scope anatomy is recorded as cotyledon and stage as within 7 to 15 days after germination.",
        ],
        scale_type="continuous",
        unit="mm",
        scale_description=(
            "Mean cotyledon length in mm over at least five measurements per "
            "accession on seedlings within 7 to 15 days after germination "
            "(minimum 0; no maximum printed; endpoints, orientation and "
            "instrument unstated)."
        ),
    ),
    dict(
        code="hypocotyl-length-2004",
        label="Length of hypocotyl (sesame, IPGRI descriptors)",
        descriptor="7.1.7",
        name="Length of hypocotyl [mm]",
        page="28",
        domains=["morphology", "seedling"],
        scope={
            "stage": SEEDLING_STAGE,
            "anatomy": "hypocotyl",
        },
        trait_definition=(
            "Hypocotyl length in mm on seedlings observed within 7 to 15 days "
            "after germination, recorded as the mean of at least five "
            "measurements per accession per the section 7 preamble "
            "(characterization descriptor 7.1.7)."
        ),
        method_definition=(
            "Measure hypocotyl length in mm on seedlings 7 to 15 days after "
            "germination and record the mean of at least five measurements "
            "per accession per the section 7 preamble; declare the sampling "
            "unit, whether the seedling is straightened, endpoints, "
            "instrument, hydration condition and rounding (characterization "
            "descriptor 7.1.7 prints only the heading and unit)."
        ),
        procedure=(
            "Within 7 to 15 days after germination, measure hypocotyl length "
            "in mm on at least five measurements per accession and record "
            "the mean; declare whether measurements are from different "
            "seedlings, whether the root collar to cotyledon node (or "
            "another endpoint) is used, whether the hypocotyl is straightened, "
            "instrument, condition and rounding."
        ),
        sampling_unit=(
            "at least five measurements per accession on seedlings within 7 "
            "to 15 days after germination (whether from different seedlings "
            "is unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.7 prints only the heading 'Length of hypocotyl [mm]' and unit; section 7.1 states observations are made within 7 to 15 days after germination, and the section 7 preamble says to record the mean of at least five measurements per individual accession for quantitative descriptors; no endpoints (root collar or ground line to cotyledon node), straightening rule, instrument, whether five different seedlings are required, or rounding is printed; declare them.",
            "Continuous length in mm with definitional lower bound 0 and no maximum printed; do not convert units or substitute seedling height without declaration.",
            "Distinct from cotyledon length (7.1.6), post-germination plant height at flower initiation (7.3.1) and other stem dimensions; do not merge measurements across stages.",
            "Scope anatomy is recorded as hypocotyl and stage as within 7 to 15 days after germination.",
        ],
        scale_type="continuous",
        unit="mm",
        scale_description=(
            "Mean hypocotyl length in mm over at least five measurements per "
            "accession on seedlings within 7 to 15 days after germination "
            "(minimum 0; no maximum printed; endpoints, straightening and "
            "instrument unstated)."
        ),
    ),
    dict(
        code="root-system-2004",
        label="Root system (sesame, IPGRI descriptors)",
        descriptor="7.2.3",
        name="Root system",
        page="30",
        domains=["morphology", "roots"],
        scope={
            "anatomy": "root system",
        },
        trait_definition=(
            "Root system classified as shallow fibrous (1), deep thin taproot "
            "(2) or tuberous thick taproot (3) with reference to Fig. 5 "
            "(characterization descriptor 7.2.3)."
        ),
        method_definition=(
            "Classify the root system as shallow fibrous (1), deep thin "
            "taproot (2) or tuberous thick taproot (3) with reference to "
            "Fig. 5; declare plant stage, excavation and washing method, "
            "substrate and moisture conditions, depth and thickness criteria, "
            "sample size and observer rule (characterization descriptor 7.2.3 "
            "prints only the states and figure reference)."
        ),
        procedure=(
            "Expose and inspect the root system of plants at a declared "
            "stage and classify it as shallow fibrous (1), deep thin taproot "
            "(2) or tuberous thick taproot (3) using Fig. 5; declare the "
            "excavation and washing protocol, pot or field substrate and "
            "moisture status, thresholds for shallow/deep and thin/thick, "
            "sample size, replication and observer rule."
        ),
        sampling_unit=(
            "root systems of plants (plant stage, excavation method, sample "
            "size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.2.3 prints the heading 'Root system', the states 1 shallow fibrous, 2 deep thin taproot, 3 tuberous thick taproot, and '(See Fig. 5)'; no plant stage, root excavation or washing protocol, soil/substrate or pot conditions, depth or thickness thresholds, sample size, replication or boundary rules are printed; declare them.",
            "Nominal three-state scale [1,2,3]; do not treat codes as ordered depth classes or average them.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Scope anatomy is recorded as root system; distinct from aerial growth habit (7.2.2) and from biotic root-stress descriptors; do not infer root system from shoot phenotype.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 shallow fibrous; 2 deep thin taproot; "
            "3 tuberous thick taproot (characterization descriptor 7.2.3, "
            "Fig. 5, printed p.30)."
        ),
    ),
    dict(
        code="stem-hairiness-2004",
        label="Stem hairiness (sesame, IPGRI descriptors)",
        descriptor="7.3.3",
        name="Stem hairiness",
        page="30",
        domains=["morphology"],
        scope={
            "anatomy": "stem (hairiness)",
        },
        trait_definition=(
            "Stem hairiness scored on source states 0 glabrous (hair absent), "
            "3 weak or sparse, 5 medium or 7 strong or profuse with reference "
            "to Fig. 6 (characterization descriptor 7.3.3)."
        ),
        method_definition=(
            "Inspect the stem and score hairiness on source states 0 "
            "glabrous (hair absent), 3 weak or sparse, 5 medium or 7 strong "
            "or profuse with reference to Fig. 6; declare stem region and "
            "age, plant stage, lighting, magnification, sample size and "
            "observer rule (characterization descriptor 7.3.3 prints only "
            "the states and figure reference)."
        ),
        procedure=(
            "Inspect the stem at a declared region and plant stage and score "
            "hairiness as 0 glabrous (hair absent), 3 weak or sparse, 5 "
            "medium or 7 strong or profuse using Fig. 6; declare whether "
            "upper, middle or lower stem is scored, plant age, lighting, "
            "magnification, number of plants scored and observer replication."
        ),
        sampling_unit=(
            "stems at a declared region and stage (stem position, sample "
            "size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.3.3 prints the heading 'Stem hairiness', states 0 glabrous (hair absent), 3 weak or sparse, 5 medium and 7 strong or profuse, and '(See Fig. 6)' (figure printed p.31); no stem region or age, plant stage, lighting, magnification, sample size, replication or scoring thresholds are printed; declare them.",
            "Ordinal four-state source scale [0,3,5,7]; codes are not hair counts or densities, so do not interpolate missing codes (1, 2, 4, 6), convert to density without calibration, or average codes unless the analysis declares an ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from stem hair shape (7.3.4), cotyledon hairiness (7.1.4) and leaf hairiness; do not extend scoring to other organs without a declared descriptor.",
        ],
        scale_type="ordinal",
        allowed_values=[0, 3, 5, 7],
        value_meanings=[
            "0 = Glabrous (hair absent)",
            "3 = Weak or sparse",
            "5 = Medium",
            "7 = Strong or profuse",
        ],
        scale_description=(
            "Source ordinal states: 0 glabrous (hair absent); 3 weak or "
            "sparse; 5 medium; 7 strong or profuse (characterization "
            "descriptor 7.3.3, Fig. 6 printed p.31). No intermediate codes "
            "are printed."
        ),
    ),
    dict(
        code="stem-hair-shape-2004",
        label="Stem hair shape (sesame, IPGRI descriptors)",
        descriptor="7.3.4",
        name="Shape of hair",
        page="31",
        domains=["morphology"],
        scope={
            "anatomy": "stem (hair)",
        },
        trait_definition=(
            "Stem hair shape classified as short and straight (1), medium and "
            "straight (2) or long and bent (3) with reference to Fig. 7 "
            "(characterization descriptor 7.3.4)."
        ),
        method_definition=(
            "Inspect stem hairs and classify shape as short and straight (1), "
            "medium and straight (2) or long and bent (3) with reference to "
            "Fig. 7; declare stem region, plant stage, magnification, "
            "length thresholds, sample size and observer rule "
            "(characterization descriptor 7.3.4 prints only the states and "
            "figure reference)."
        ),
        procedure=(
            "Inspect hairs on the stem at a declared region and stage under "
            "declared magnification and classify shape as short and straight "
            "(1), medium and straight (2) or long and bent (3) using Fig. 7; "
            "declare length thresholds separating short, medium and long, "
            "how bent is defined, number of plants or hairs scored and "
            "observer replication."
        ),
        sampling_unit=(
            "stem hairs at a declared region and stage (stem position, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.3.4 prints the heading 'Shape of hair', states 1 short and straight, 2 medium and straight and 3 long and bent, and '(See Fig. 7)' (figure printed p.31); no stem region, plant stage, magnification, length thresholds, definition of bent, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not treat codes as length measurements or average them. The heading is shared with leaf hair shape (7.4.3, same Fig. 7), so record the organ scored; this record is scoped to stem hair under section 7.3.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from stem hairiness (7.3.3), which scores amount rather than shape; do not merge amount and shape or extend scoring to leaf hairs.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 short and straight; 2 medium and straight; "
            "3 long and bent (characterization descriptor 7.3.4, Fig. 7, "
            "printed p.31)."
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
    assert len(manifest["source_files"]) == 1, len(manifest["source_files"])
    assert manifest["source_files"] == [SOURCE_REL]
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    source_before_hash = sha(PACK / SOURCE_REL)
    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    added = []
    new_files = []
    suffix = 105
    file_number = 105

    for trait in TRAITS:
        fig = {
            "7.2.3": " + Fig. 5",
            "7.3.3": " + Fig. 6",
            "7.3.4": " + Fig. 7",
        }.get(trait["descriptor"], "")
        page_note = ""
        if trait["descriptor"] == "7.3.3":
            page_note = " (Fig. 6 printed p.31)"
        locator = (
            f"{CITATION}, characterization descriptor {trait['descriptor']} "
            f"{trait['name']}{fig}, printed p.{trait['page']}{page_note}. "
            f"PDF sha256 {SHA}."
        )
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": locator,
            "source_release": RELEASE,
        }
        scope = {"taxon": TAXON}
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

        value_domain = {"description": trait["scale_description"]}
        if trait["scale_type"] == "continuous":
            value_domain["minimum"] = 0
        else:
            value_domain["allowed_values"] = trait["allowed_values"]
            if "value_meanings" in trait:
                value_domain["value_meanings"] = trait["value_meanings"]
        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": value_domain,
        }
        if trait["scale_type"] == "continuous":
            scale_details["unit"] = trait["unit"]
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
        if trait["scale_type"] == "continuous":
            entry["unit"] = trait["unit"]
            entry["minimum"] = 0
        else:
            entry["allowed_values"] = trait["allowed_values"]
            if "value_meanings" in trait:
                entry["value_meanings"] = trait["value_meanings"]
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
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["coverage_domains"] = report["coverage_domains"] + ["seedling", "roots"]
    report["unresolved"].extend([
        "PACK-EXPAND-037 adds ten unused 2004 sesame characterization descriptors from section 7.1-7.3 (7.1.1 Leaf enations; 7.1.2 Colour of cotyledons; 7.1.3 Shape of cotyledons; 7.1.4 Cotyledon hairiness; 7.1.5 Insertion of cotyledons; 7.1.6 Length of cotyledon [mm]; 7.1.7 Length of hypocotyl [mm]; 7.2.3 Root system; 7.3.3 Stem hairiness; 7.3.4 Shape of hair) as 40 candidate records (suffixes/files 105-144); the pack now has 36 trait slugs / 144 records. Pre-existing 104 records are byte-unchanged.",
        "PACK-EXPAND-037 scale semantics: nominal scales preserve printed state lists: 7.1.1 [0,1]; 7.1.2 [1,2]; 7.1.3 [1,2,99] with 99 other (specify in descriptor 7.8 Remarks); 7.1.4 [0,1]; 7.1.5 [1,2]; 7.2.3 [1,2,3]; 7.3.4 [1,2,3]. 7.3.3 Stem hairiness is ordinal [0,3,5,7] with states 0 glabrous (hair absent), 3 weak or sparse, 5 medium and 7 strong or profuse; no intermediate codes are printed and codes must not be interpolated or treated as counts. 7.1.6 Length of cotyledon and 7.1.7 Length of hypocotyl are continuous mm with minimum 0 and no maximum printed. No unit is attached to categorical scales; code 99 is an other category, not a quantity.",
        "PACK-EXPAND-037 methods and timing not printed: section 7.1 states seedling characters are observed within 7 to 15 days after germination, and the section 7 preamble says quantitative descriptors are recorded as the mean of at least five measurements per individual accession and most observations made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified. 7.1.1-7.1.5 print only headings and states with no leaf/cotyledon detail, sample size, lighting, colour reference or observer rule; 7.1.6/7.1.7 print only headings and unit with no endpoints, orientation, whether five different seedlings are required, instrument or rounding; 7.2.3 prints only states and Fig. 5 (p.30) with no stage, excavation/substrate/depth-thickness criteria or sample rule; 7.3.3 prints only states and Fig. 6 (p.31) with no stem region, stage, lighting or magnification; 7.3.4 prints only states and Fig. 7 (p.31) with no stage, length thresholds or hair sampling. No stage is asserted for 7.2.3, 7.3.3 or 7.3.4 because none is printed; declare protocols and stage per study.",
        "PACK-EXPAND-037 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; all 104 remain byte-unchanged. PACK-EXPAND-037 records (105-144) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-037 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (no Sesamum workbook among CO_320-CO_374); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-037 remaining manual descriptors not started: 7.3.5 stem shape in cross section, 7.3.6 stem fasciation, 7.3.7 stem branching, 7.3.9 internode length, 7.3.11 secondary branches; section 7.4 leaf characters 7.4.1-7.4.22; section 7.5 inflorescence 7.5.1 and 7.5.4-7.5.22; section 7.6 capsule descriptors other than those already encoded; 7.7.1 seed coat texture, 7.7.3 seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; sections 9-14 stress, marker and cytological descriptors.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-037 (2026-12-24) added 10 candidate sesame characterization descriptors from the 2004 manual section 7.1-7.3 (7.1.1-7.1.7, 7.2.3, 7.3.3, 7.3.4); pre-existing 104 records unchanged; sesame now has 36 trait slugs / 144 records; see reports/pack-expansion-037/."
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
            "direct_to_main": True,
        },
        "crop": "sesame",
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
            "title": "Descriptors for sesame (Sesamum spp.) (2004)",
            "publisher": "International Board for Plant Genetic Resources (IPGRI)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local full-manual PDF re-verified 2026-12-24 against source 01 recorded SHA-256 (CGSPACE item 10568/72609)",
            "url": "https://hdl.handle.net/10568/72609",
            "sha_match": True,
        },
        "co_workbook": {
            "status": "absent: no local sesame workbook in tracked CO_320-CO_374 registry",
        },
        "pre_existing_metadata_note": "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; all 104 remain byte-unchanged. PACK-EXPAND-037 records (105-144) use local_code '-2004-', source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 locators; source ipgri2004.json remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-037: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
