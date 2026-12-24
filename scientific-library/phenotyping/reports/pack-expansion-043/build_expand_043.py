#!/usr/bin/env python3
"""PACK-EXPAND-043: sesame remaining capsule and seed descriptors.

Adds ten unused 2004 characterization descriptors from the sesame manual
already carried as sesame source 01:

  7.6.9   Mean capsule width [mm]
  7.6.10  Mean capsule thickness [mm]
  7.6.11  Anthocyanin coloration of capsule
  7.6.12  Colour of dry capsules
  7.6.14  Type of capsule beak
  7.6.15  Thickness of capsule mesocarp
  7.7.1   Seed coat texture
  7.7.3   Seed shape
  7.7.4   Seed coat percentage
  7.7.5   1000-seed weight [g]

Pre-existing 344 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 345-384, 40 new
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
RUN = "PACK-EXPAND-043 sesame capsule/seed descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "8104fe720a8e3bb8401d1f39a2106f27aee3438e"
MARKER = "PACK-EXPAND-043"
NAMESPACE = "bm-sesame-m030"
ID_PREFIX = "f0300001-0000-4000-8000-"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/ipgri2004.json"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
RELEASE = "2004"
TAXON = "Sesamum indicum L."
CITATION = "IPGRI Descriptors for sesame (Sesamum spp.) (2004)"

MESOCARP_STATES = ["1 = Thin", "2 = Thick"]

TRAITS = [
    dict(
        code="mean-capsule-width-2004",
        label="Mean capsule width (sesame, IPGRI descriptors)",
        descriptor="7.6.9",
        name="Mean capsule width [mm]",
        page="43",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"stage": "physiological maturity", "anatomy": "capsule (width)"},
        trait_definition=(
            "Mean capsule width in mm printed as measured on five randomly "
            "selected capsules from the middle of the main stem, each from a "
            "different plant at physiological maturity, with printed "
            "cross-reference (4.2.13) (characterization descriptor 7.6.9)."
        ),
        method_definition=(
            "At physiological maturity, measure width in mm of five randomly "
            "selected capsules from the middle of the main stem, each from a "
            "different plant, and record the mean; declare the boundaries of "
            "the middle of the main stem, capsule orientation and width "
            "endpoints, random-selection method, instrument, rounding and "
            "replication; the printed cross-reference (4.2.13) is retained "
            "as printed only and not interpreted."
        ),
        procedure=(
            "At physiological maturity, select five capsules from the declared "
            "middle portion of the main stem, each from a different plant, "
            "measure each capsule width in mm using declared orientation and "
            "endpoints, and record the mean; declare sampling frame, "
            "replication, instrument and rounding."
        ),
        sampling_unit=(
            "5 capsules from the middle of the main stem, each from a "
            "different plant, at physiological maturity"
        ),
        assumptions=[
            "Characterization descriptor 7.6.9 prints 'Mean capsule width [mm]', printed cross-reference '(4.2.13)', and 'Measured on five randomly selected capsules from the middle of main stem, each from a different plant at physiological maturity' (printed p.43); no definition of the middle of the main stem, capsule orientation, width endpoints, random-selection method, instrument, rounding or accession-level replication beyond the five plants is printed; declare them. The printed cross-reference (4.2.13) is retained as printed only and not interpreted.",
            "Continuous width in mm with definitional lower bound 0 and no maximum printed. The printed mean is based on five capsules from five different plants, consistent with the section 7 preamble mean of at least five measurements per accession, but the accession-level plant count and plot sampling frame are not printed; reconcile and declare them.",
            "Stage physiological maturity is printed and retained in scope; the descriptor does not define the maturity criterion or whether capsules are fresh or dried at measurement.",
            "Distinct from mean capsule length (7.6.8), mean capsule thickness (7.6.10), bicarpellate capsule shape (7.6.4), thickness of capsule mesocarp (7.6.15), capsules per plant (7.6.1), carpels per capsule (7.6.3), locules per capsule (7.6.2) and capsule dehiscence (7.6.13); measure width only and do not substitute another dimension or count.",
        ],
        scale_type="continuous",
        unit="mm",
        scale_description=(
            "Mean capsule width in mm measured on five randomly selected "
            "capsules from the middle of the main stem, each from a different "
            "plant at physiological maturity (characterization descriptor "
            "7.6.9, printed p.43; printed cross-reference (4.2.13)); "
            "continuous mm with minimum 0 and no maximum printed; middle-stem "
            "boundaries, orientation, width endpoints, sample replication and "
            "instrument unstated."
        ),
    ),
    dict(
        code="mean-capsule-thickness-2004",
        label="Mean capsule thickness (sesame, IPGRI descriptors)",
        descriptor="7.6.10",
        name="Mean capsule thickness [mm]",
        page="43",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"stage": "physiological maturity", "anatomy": "capsule (thickness)"},
        trait_definition=(
            "Mean capsule thickness in mm printed as measured on five "
            "randomly selected capsules at physiological maturity, from the "
            "middle of the main stem, each from a different plant at "
            "physiological maturity (characterization descriptor 7.6.10)."
        ),
        method_definition=(
            "At physiological maturity, measure thickness in mm of five "
            "randomly selected capsules from the middle of the main stem, "
            "each from a different plant, and record the mean; declare the "
            "boundaries of the middle of the main stem, capsule orientation "
            "and thickness endpoints, random-selection method, instrument, "
            "rounding and replication; no cross-reference is printed for "
            "descriptor 7.6.10."
        ),
        procedure=(
            "At physiological maturity, select five capsules from the declared "
            "middle portion of the main stem, each from a different plant, "
            "measure each capsule thickness in mm using declared orientation "
            "and endpoints, and record the mean; declare sampling frame, "
            "replication, instrument and rounding."
        ),
        sampling_unit=(
            "5 capsules from the middle of the main stem, each from a "
            "different plant, at physiological maturity"
        ),
        assumptions=[
            "Characterization descriptor 7.6.10 prints 'Mean capsule thickness [mm]' and 'Measured on five randomly selected capsules at physiological maturity, from the middle of main stem, each from a different plant at physiological maturity' (printed p.43), repeating physiological maturity and printing no cross-reference; no definition of the middle of the main stem, capsule orientation, thickness endpoints, random-selection method, instrument, rounding or accession-level replication beyond the five plants is printed; declare them.",
            "Continuous thickness in mm with definitional lower bound 0 and no maximum printed. The printed mean is based on five capsules from five different plants, consistent with the section 7 preamble mean of at least five measurements per accession, but the accession-level plant count and plot sampling frame are not printed; reconcile and declare them.",
            "Stage physiological maturity is printed and retained in scope; the descriptor does not define the maturity criterion or whether capsules are fresh or dried at measurement.",
            "Distinct from mean capsule length (7.6.8), mean capsule width (7.6.9), bicarpellate capsule shape (7.6.4), thickness of capsule mesocarp (7.6.15), capsules per plant (7.6.1), carpels per capsule (7.6.3), locules per capsule (7.6.2) and capsule dehiscence (7.6.13); measure whole-capsule thickness only and do not substitute another dimension, layer or count.",
        ],
        scale_type="continuous",
        unit="mm",
        scale_description=(
            "Mean capsule thickness in mm measured on five randomly selected "
            "capsules at physiological maturity, from the middle of the main "
            "stem, each from a different plant at physiological maturity "
            "(characterization descriptor 7.6.10, printed p.43; no "
            "cross-reference printed); continuous mm with minimum 0 and no "
            "maximum printed; middle-stem boundaries, orientation, thickness "
            "endpoints, sample replication and instrument unstated."
        ),
    ),
    dict(
        code="anthocyanin-coloration-of-capsule-2004",
        label="Anthocyanin coloration of capsule (sesame, IPGRI descriptors)",
        descriptor="7.6.11",
        name="Anthocyanin coloration of capsule",
        page="43",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "immature stage of the capsule",
            "anatomy": "capsule (anthocyanin coloration)",
        },
        trait_definition=(
            "Anthocyanin coloration of the capsule recorded in the immature "
            "stage of the capsule as 0 absent or 1 present, with printed "
            "cross-reference (4.2.17) (characterization descriptor 7.6.11)."
        ),
        method_definition=(
            "Record anthocyanin coloration of the capsule in the printed "
            "immature stage of the capsule as 0 absent or 1 present; declare "
            "what defines the immature stage, capsule position, lighting, "
            "colour reference, threshold for anthocyanin coloration, sample "
            "size and observer rule; the printed cross-reference (4.2.17) is "
            "retained as printed only and not interpreted."
        ),
        procedure=(
            "Select capsules at the declared immature stage and positions, "
            "inspect the capsule surface under declared lighting and a "
            "declared colour reference, score anthocyanin coloration as 0 "
            "absent or 1 present, and declare stage criteria, number of "
            "capsules or plants scored and observer replication."
        ),
        sampling_unit=(
            "capsules in the printed immature stage of the capsule "
            "(position, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.11 prints 'Anthocyanin coloration of capsule', printed cross-reference '(4.2.17)', 'Recorded in immature stage of the capsule', and states 0 absent, 1 present (printed p.43); no definition of immature stage, capsule position, lighting, colour reference, threshold for anthocyanin coloration, sample size or replication is printed; declare them. The printed cross-reference (4.2.17) is retained as printed only and not interpreted.",
            "Nominal binary scale [0,1] records absence or presence of anthocyanin coloration only; 0 and 1 are class codes, not quantities or severity; do not rank, average or treat as intensity without a declared extension.",
            "The printed stage 'immature stage of the capsule' is retained in scope; the descriptor does not define how immaturity is judged or whether colour is scored on a particular capsule surface or region.",
            "Distinct from capsule colour of dry capsules (7.6.12), capsule hairiness (7.6.6), bicarpellate capsule shape (7.6.4), main stem colour (7.3.1) and leaf, petiole or flower colour descriptors; score anthocyanin coloration only and do not merge it with colour of dry capsules.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present for anthocyanin coloration of "
            "the capsule recorded in the immature stage of the capsule "
            "(characterization descriptor 7.6.11, printed p.43; printed "
            "cross-reference (4.2.17)); nominal presence/absence scale."
        ),
    ),
    dict(
        code="colour-of-dry-capsules-2004",
        label="Colour of dry capsules (sesame, IPGRI descriptors)",
        descriptor="7.6.12",
        name="Colour of dry capsules",
        page="43",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (dry colour)"},
        trait_definition=(
            "Colour of dry capsules, printed for sun-dried capsules, "
            "classified as 1 green, 2 straw/yellow, 3 brown/tan or 4 purple "
            "(characterization descriptor 7.6.12)."
        ),
        method_definition=(
            "Observe sun-dried capsules and classify dry capsule colour as 1 "
            "green, 2 straw/yellow, 3 brown/tan or 4 purple; declare the "
            "sun-drying protocol and duration, capsule maturity and "
            "post-harvest interval, lighting, colour reference, sample size "
            "and observer rule (characterization descriptor 7.6.12 prints "
            "only the states and '(Sun dried)')."
        ),
        procedure=(
            "Dry capsules under a declared sun-drying protocol, inspect them "
            "under declared lighting and colour reference, classify dry "
            "capsule colour as 1 green, 2 straw/yellow, 3 brown/tan or 4 "
            "purple, and declare drying duration, sample size and observer "
            "replication."
        ),
        sampling_unit=(
            "sun-dried capsules (drying protocol, maturity, sample size and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.12 prints 'Colour of dry capsules', '(Sun dried)', and states 1 green, 2 straw/yellow, 3 brown/tan, 4 purple (printed p.43); no sun-drying protocol or duration, capsule maturity, post-harvest interval, lighting, colour reference, colour threshold, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3,4] for colour classes; codes are labels, not an ordered maturity or severity scale; do not rank, average or infer moisture content from the states.",
            "No plant stage is printed; '(Sun dried)' is a sample condition, not a plant stage, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified).",
            "Distinct from anthocyanin coloration of capsule in the immature stage (7.6.11), capsule hairiness (7.6.6), capsule dehiscence (7.6.13), seed coat colour (7.7.2) and other colour descriptors; record dry capsule colour only and retain the sun-dried condition.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4],
        scale_description=(
            "Source states: 1 green; 2 straw/yellow; 3 brown/tan; 4 purple "
            "for dry capsules (Sun dried) (characterization descriptor "
            "7.6.12, printed p.43). Nominal colour classes, not ordered "
            "severity or moisture classes."
        ),
    ),
    dict(
        code="type-of-capsule-beak-2004",
        label="Type of capsule beak (sesame, IPGRI descriptors)",
        descriptor="7.6.14",
        name="Type of capsule beak",
        page="43",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (beak)"},
        trait_definition=(
            "Type of capsule beak classified as 1 short, 2 long, 3 curved, 4 "
            "cleft or 99 other (specified in descriptor 7.8 Remarks) "
            "(characterization descriptor 7.6.14)."
        ),
        method_definition=(
            "Inspect the capsule beak and classify type as 1 short, 2 long, 3 "
            "curved, 4 cleft or 99 other (specify in descriptor 7.8 "
            "Remarks); declare capsule position and maturity, definitions and "
            "boundaries of the beak, length thresholds for short or long and "
            "definitions of curved or cleft, orientation, lighting, sample "
            "size and observer rule (characterization descriptor 7.6.14 "
            "prints only the states and remarks instruction)."
        ),
        procedure=(
            "Select capsules at declared positions and maturity, inspect the "
            "beak under declared conditions, classify type as 1 short, 2 "
            "long, 3 curved, 4 cleft or 99 other, record any 99 description "
            "in descriptor 7.8 Remarks, and declare beak boundaries, "
            "thresholds, number of capsules scored and observer replication."
        ),
        sampling_unit=(
            "capsule beaks at declared positions and maturity (sample size "
            "and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.14 prints 'Type of capsule beak' and states 1 short, 2 long, 3 curved, 4 cleft, 99 other (specify in descriptor 7.8 Remarks) (printed p.43); no capsule position or maturity, definition or boundaries of the beak, length thresholds for short or long, definitions of curved or cleft, orientation, lighting, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3,4,99]; short and long are length words mixed with curved and cleft shape classes, so the states are not an ordered scale; do not rank or average codes, and 99 is an other category not a quantity.",
            "No plant stage is printed, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified); declare capsule position and maturity.",
            "Distinct from bicarpellate capsule shape (7.6.4), capsule arrangement (7.6.5), mean capsule length, width and thickness (7.6.8-7.6.10), capsule dehiscence (7.6.13) and thickness of capsule mesocarp (7.6.15); record beak type only and retain the other specification rule.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4, 99],
        scale_description=(
            "Source states: 1 short; 2 long; 3 curved; 4 cleft; 99 other "
            "(specify in descriptor 7.8 Remarks) (characterization descriptor "
            "7.6.14, printed p.43). Nominal mixed shape/length classes; 99 "
            "is an other category, not a quantity."
        ),
    ),
    dict(
        code="thickness-of-capsule-mesocarp-2004",
        label="Thickness of capsule mesocarp (sesame, IPGRI descriptors)",
        descriptor="7.6.15",
        name="Thickness of capsule mesocarp",
        page="43",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (mesocarp)"},
        trait_definition=(
            "Thickness of capsule mesocarp classified as 1 thin or 2 thick, "
            "with printed cross-reference (4.2.19) (characterization "
            "descriptor 7.6.15)."
        ),
        method_definition=(
            "Inspect the capsule mesocarp and classify thickness as 1 thin or "
            "2 thick; declare capsule position and maturity, mesocarp "
            "boundaries, whether thickness is judged visually or measured and "
            "any thresholds, lighting, magnification, sample size and "
            "observer rule; the printed cross-reference (4.2.19) is retained "
            "as printed only and not interpreted (characterization "
            "descriptor 7.6.15 prints only the states and cross-reference)."
        ),
        procedure=(
            "Select capsules at declared positions and maturity, expose or "
            "inspect the declared mesocarp region under declared lighting and "
            "magnification, classify thickness as 1 thin or 2 thick, and "
            "declare mesocarp boundaries, thresholds, number of capsules "
            "scored and observer replication."
        ),
        sampling_unit=(
            "capsule mesocarp of capsules at declared positions and maturity "
            "(sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.15 prints 'Thickness of capsule mesocarp', printed cross-reference '(4.2.19)', and states 1 thin, 2 thick (printed p.43); no capsule position or maturity, definition or boundaries of the mesocarp, thickness thresholds or measurement method, lighting, magnification, sample size or replication is printed; declare them. The printed cross-reference (4.2.19) is retained as printed only and not interpreted.",
            "Ordinal two-state scale [1,2] (thin, thick) reflecting ordered qualitative thickness; no intermediate classes are printed and no thresholds are given; do not average codes or convert to millimetres without a declared calibration and ordinal treatment.",
            "No plant stage is printed, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified); declare capsule position and maturity.",
            "Distinct from overall mean capsule thickness (7.6.10), which measures whole-capsule thickness in mm, bicarpellate capsule shape (7.6.4), type of capsule beak (7.6.14), capsule dehiscence (7.6.13) and capsule hairiness (7.6.6); score the mesocarp layer only.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 2],
        value_meanings=MESOCARP_STATES,
        scale_description=(
            "Source ordinal states: 1 thin; 2 thick for capsule mesocarp "
            "(characterization descriptor 7.6.15, printed p.43; printed "
            "cross-reference (4.2.19)); ordinal two-state scale with no "
            "intermediate classes or thresholds."
        ),
    ),
    dict(
        code="seed-coat-texture-2004",
        label="Seed coat texture (sesame, IPGRI descriptors)",
        descriptor="7.7.1",
        name="Seed coat texture",
        page="44",
        figure="Fig. 21",
        figure_note="",
        domains=["morphology", "seed"],
        scope={"anatomy": "seed coat (texture)"},
        trait_definition=(
            "Seed coat texture classified as 1 smooth, 2 partially rough, 3 "
            "radially rough, 4 partially radially rough, 5 reticulately rough, "
            "6 partially reticulately rough or 99 other (specified in "
            "descriptor 7.8 Remarks), with printed cross-reference (4.3.2) "
            "and reference to Fig. 21 (characterization descriptor 7.7.1)."
        ),
        method_definition=(
            "Inspect the seed coat and classify texture as 1 smooth, 2 "
            "partially rough, 3 radially rough, 4 partially radially rough, 5 "
            "reticulately rough, 6 partially reticulately rough or 99 other "
            "(specify in descriptor 7.8 Remarks) using Fig. 21; declare seed "
            "source and maturity, seed surface region, lighting, "
            "magnification, texture thresholds, sample size and observer "
            "rule; the printed cross-reference (4.3.2) is retained as printed "
            "only and not interpreted (characterization descriptor 7.7.1 "
            "prints only the states, remarks instruction and figure "
            "reference)."
        ),
        procedure=(
            "Select seeds from a declared source and maturity, inspect the "
            "declared seed coat surface under declared lighting and "
            "magnification, classify texture as states 1-6 or 99 using Fig. "
            "21, record 99 descriptions in descriptor 7.8 Remarks, and "
            "declare surface region, thresholds, number of seeds scored and "
            "observer replication."
        ),
        sampling_unit=(
            "seed coats of seeds at declared source and maturity (surface "
            "region, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.7.1 prints 'Seed coat texture', printed cross-reference '(4.3.2)', '(See Fig. 21)', and states 1 smooth, 2 partially rough, 3 radially rough, 4 partially radially rough, 5 reticulately rough, 6 partially reticulately rough, 99 other (specify in descriptor 7.8 Remarks) (Fig. 21 printed p.44); no seed source or maturity, seed surface region, lighting, magnification, texture thresholds, sample size or replication is printed; declare them. The printed cross-reference (4.3.2) is retained as printed only and not interpreted.",
            "Nominal scale [1,2,3,4,5,6,99] for texture pattern classes; partial and non-partial and radial or reticulate patterns are not one ordered severity scale; do not rank or average codes, and 99 is an other category not a quantity.",
            "No plant stage is printed, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified); declare seed source and maturity.",
            "Distinct from seed coat colour (7.7.2), seed shape (7.7.3), seed coat percentage (7.7.4), 1000-seed weight (7.7.5) and leaf, stem, petiole or flower hair-texture descriptors; score seed coat surface texture only and retain the other specification rule.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4, 5, 6, 99],
        scale_description=(
            "Source states: 1 smooth; 2 partially rough; 3 radially rough; 4 "
            "partially radially rough; 5 reticulately rough; 6 partially "
            "reticulately rough; 99 other (specify in descriptor 7.8 Remarks) "
            "(characterization descriptor 7.7.1, printed p.44; Fig. 21 printed "
            "p.44; printed cross-reference (4.3.2)). Nominal texture classes."
        ),
    ),
    dict(
        code="seed-shape-2004",
        label="Seed shape (sesame, IPGRI descriptors)",
        descriptor="7.7.3",
        name="Seed shape",
        page="45",
        figure="Fig. 22",
        figure_note="",
        domains=["morphology", "seed"],
        scope={"anatomy": "seed (shape)"},
        trait_definition=(
            "Seed shape classified as 1 oval with convex side, 2 oval with "
            "concave side, 3 elongated, 4 winged or 99 other (specified in "
            "descriptor 7.8 Remarks), with reference to Fig. 22 "
            "(characterization descriptor 7.7.3)."
        ),
        method_definition=(
            "Inspect seeds and classify shape as 1 oval with convex side, 2 "
            "oval with concave side, 3 elongated, 4 winged or 99 other "
            "(specify in descriptor 7.8 Remarks) using Fig. 22; declare seed "
            "source and maturity, orientation, lighting, magnification, shape "
            "definitions and thresholds, sample size and observer rule "
            "(characterization descriptor 7.7.3 prints only the states, "
            "remarks instruction and figure reference)."
        ),
        procedure=(
            "Select seeds from a declared source and maturity, view them in a "
            "declared orientation under declared lighting and magnification, "
            "classify shape as states 1-4 or 99 using Fig. 22, record 99 "
            "descriptions in descriptor 7.8 Remarks, and declare orientation, "
            "thresholds, number of seeds scored and observer replication."
        ),
        sampling_unit=(
            "seeds at declared source and maturity (orientation, sample size "
            "and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.7.3 prints 'Seed shape', '(See Fig. 22)', and states 1 oval with convex side, 2 oval with concave side, 3 elongated, 4 winged, 99 other (specify in descriptor 7.8 Remarks) (Fig. 22 printed p.45); no seed source or maturity, seed orientation, lighting, magnification, definitions or thresholds for oval, elongated or winged, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3,4,99] for seed shape classes; codes are not measurements or an ordered size scale; do not rank or average codes, and 99 is an other category not a quantity.",
            "No plant stage is printed, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified); declare seed source and maturity.",
            "Distinct from seed coat texture (7.7.1), seed coat colour (7.7.2), seed coat percentage (7.7.4), 1000-seed weight (7.7.5), seed shape in other taxa and bicarpellate capsule shape (7.6.4); record sesame seed shape only and retain the other specification rule.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4, 99],
        scale_description=(
            "Source states: 1 oval with convex side; 2 oval with concave side; "
            "3 elongated; 4 winged; 99 other (specify in descriptor 7.8 "
            "Remarks) (characterization descriptor 7.7.3, printed p.45; Fig. "
            "22 printed p.45). Nominal shape classes."
        ),
    ),
    dict(
        code="seed-coat-percentage-2004",
        label="Seed coat percentage (sesame, IPGRI descriptors)",
        descriptor="7.7.4",
        name="Seed coat percentage",
        page="45",
        figure="",
        figure_note="",
        domains=["seed", "quality"],
        scope={"anatomy": "seed coat (percentage)"},
        trait_definition=(
            "Seed coat percentage, printed as weight of seed coat as a "
            "percentage of seed weight on a dry weight basis, with printed "
            "cross-reference (4.3.3) (characterization descriptor 7.7.4)."
        ),
        method_definition=(
            "Determine seed coat percentage as the weight of the seed coat "
            "expressed as a percentage of seed weight on a dry weight basis; "
            "declare seed source and lot, sample size, seed coat separation "
            "method, drying method, whether seed coat and seed weights are "
            "both on the same dry-weight basis, replication, calculation and "
            "rounding; the printed cross-reference (4.3.3) is retained as "
            "printed only and not interpreted (characterization descriptor "
            "7.7.4 prints only the definition and no method)."
        ),
        procedure=(
            "Take a declared seed sample, separate seed coat and seed, "
            "determine their dry weights using a declared drying method, "
            "compute seed coat weight as a percentage of seed weight on a "
            "dry-weight basis, and record the result with the sample basis, "
            "replication and rounding; for any deviation from the printed "
            "wording declare the calculation."
        ),
        sampling_unit=(
            "seed sample for seed coat and seed dry-weight determination "
            "(sample size, seed lot, separation and drying methods unstated; "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.7.4 prints 'Seed coat percentage', printed cross-reference '(4.3.3)', and 'Weight of seed coat as a percentage of seed weight on dry weight basis' (printed p.45); no seed source or lot, sample size, seed coat separation method, drying method, replication, instrument or rounding is printed; declare them. The printed cross-reference (4.3.3) is retained as printed only and not interpreted.",
            "Continuous percentage with definitional minimum 0 and no maximum printed; the unit '%' is inferred from the printed phrase 'as a percentage' because no bracketed unit is printed. Record the dry-weight basis explicitly and do not report a fresh-weight percentage without a declared conversion.",
            "The descriptor does not state whether seed coat weight and seed weight are dried by the same method or whether the percentage denominator includes the seed coat; declare the weighing convention and calculation.",
            "No plant stage is printed, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified and quantitative descriptors record the mean of at least five measurements per accession); declare seed lot, sampling and averaging.",
            "Distinct from seed coat colour (7.7.2), seed coat texture (7.7.1), 1000-seed weight (7.7.5), seed yield per plant (8.1.7), seed crude protein content (8.2.1), oil content (8.2.3) and seed dry matter content (8.3.1); record seed coat proportion only and do not derive it from another trait without a declared formula.",
        ],
        scale_type="continuous",
        unit="%",
        scale_description=(
            "Seed coat percentage in percent: weight of seed coat as a "
            "percentage of seed weight on a dry-weight basis (characterization "
            "descriptor 7.7.4, printed p.45; printed cross-reference (4.3.3)); "
            "continuous % (unit inferred from the printed phrase 'as a "
            "percentage'; no bracketed unit printed) with minimum 0 and no "
            "maximum printed."
        ),
    ),
    dict(
        code="1000-seed-weight-2004",
        label="1000-seed weight (sesame, IPGRI descriptors)",
        descriptor="7.7.5",
        name="1000-seed weight [g]",
        page="45",
        figure="",
        figure_note="",
        domains=["seed", "yield-components"],
        scope={"anatomy": "seed (1000-seed weight)"},
        trait_definition=(
            "1000-seed weight in g, printed as weight in grams of 1000 random "
            "seeds taken from the bulk harvest, with printed cross-reference "
            "(4.3.4) (characterization descriptor 7.7.5)."
        ),
        method_definition=(
            "Take 1000 random seeds from the bulk harvest, weigh them in "
            "grams and record the 1000-seed weight; declare the bulk harvest "
            "or seed lot, random-sampling method, seed cleaning, moisture or "
            "dry-weight basis, replicate thousand-seed samples and averaging, "
            "instrument and rounding; the printed cross-reference (4.3.4) is "
            "retained as printed only and not interpreted (characterization "
            "descriptor 7.7.5 prints only the definition and no method)."
        ),
        procedure=(
            "Draw 1000 random seeds from the declared bulk harvest, weigh them "
            "in grams on a declared instrument, record the sample weight and "
            "any replicate sample basis, and declare seed lot, random-sampling "
            "method, cleaning, moisture basis and rounding."
        ),
        sampling_unit=(
            "1000 random seeds taken from the bulk harvest (seed lot, "
            "random-sampling method, replication and moisture basis unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.7.5 prints '1000-seed weight [g]', printed cross-reference '(4.3.4)', and 'Weight in grams of 1000 random seeds taken from the bulk harvest' (printed p.45); no definition of the bulk harvest or seed lot, random-sampling method, seed cleaning, moisture or dry-weight basis, replicate samples or averaging, instrument or rounding is printed; declare them. The printed cross-reference (4.3.4) is retained as printed only and not interpreted.",
            "Continuous weight in g with definitional minimum 0 and no maximum printed; one printed sample of 1000 random seeds defines the measurement basis; if replicates or multiple thousand-seed samples are averaged, declare the number and averaging method and reconcile with the section 7 preamble mean of at least five measurements per accession.",
            "No plant stage is printed, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified); 'taken from the bulk harvest' is a sample source, not a plant stage.",
            "Distinct from seed yield per plant (8.1.7), biomass yield per plant (8.1.6), seed coat percentage (7.7.4), seed coat texture (7.7.1), seed shape (7.7.3) and seed quality chemistry; record 1000-seed weight only and do not substitute seed yield or seed number.",
        ],
        scale_type="continuous",
        unit="g",
        scale_description=(
            "1000-seed weight in g: weight in grams of 1000 random seeds "
            "taken from the bulk harvest (characterization descriptor 7.7.5, "
            "printed p.45; printed cross-reference (4.3.4)); continuous g "
            "with minimum 0 and no maximum printed; seed lot, random-sampling "
            "method, moisture basis, replication and instrument unstated."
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
    assert len(manifest["record_files"]) == 344, len(manifest["record_files"])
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
    suffix = 345
    file_number = 345

    for trait in TRAITS:
        fig = f" + {trait['figure']}" if trait["figure"] else ""
        locator = (
            f"{CITATION}, characterization descriptor {trait['descriptor']} "
            f"{trait['name']}{fig}, printed p.{trait['page']}"
            f"{trait['figure_note']}. PDF sha256 {SHA}."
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

    assert suffix == 385 and file_number == 385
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
    assert report["records_candidate"] == 344, report["records_candidate"]
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
        "seedling", "roots",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-043 adds ten unused 2004 sesame characterization descriptors from sections 7.6-7.7 (7.6.9 Mean capsule width [mm]; 7.6.10 Mean capsule thickness [mm]; 7.6.11 Anthocyanin coloration of capsule; 7.6.12 Colour of dry capsules; 7.6.14 Type of capsule beak; 7.6.15 Thickness of capsule mesocarp; 7.7.1 Seed coat texture; 7.7.3 Seed shape; 7.7.4 Seed coat percentage; 7.7.5 1000-seed weight [g]) as 40 candidate records (suffixes/files 345-384); the pack now has 96 trait slugs / 384 records. Pre-existing 344 records are byte-unchanged. Descriptors 7.6.9-7.6.12, 7.6.14 and 7.6.15 extend capsule characters after 7.6.1-7.6.8 and 7.6.13; 7.6.16 Seeds per capsule and 7.6.17 Seed dormancy remain outstanding. Section 7.7 is now fully represented across PACK-EXPAND-007 (7.7.2) and PACK-EXPAND-043 (7.7.1, 7.7.3, 7.7.4, 7.7.5).",
        "PACK-EXPAND-043 scale semantics: continuous 7.6.9 mean capsule width and 7.6.10 mean capsule thickness in mm with minimum 0 and no maximum printed (7.6.9 prints cross-reference (4.2.13); 7.6.10 prints no cross-reference). Nominal scales preserve printed states: 7.6.11 anthocyanin coloration of capsule [0,1] (absent, present; printed cross-reference (4.2.17)); 7.6.12 colour of dry capsules [1,2,3,4] (green, straw/yellow, brown/tan, purple; Sun dried); 7.6.14 type of capsule beak [1,2,3,4,99] (short, long, curved, cleft, 99 other in descriptor 7.8 Remarks; mixed shape/length classes not an ordered scale); 7.7.1 seed coat texture [1,2,3,4,5,6,99] (smooth, partially rough, radially rough, partially radially rough, reticulately rough, partially reticulately rough, 99 other in descriptor 7.8 Remarks); 7.7.3 seed shape [1,2,3,4,99] (oval with convex side, oval with concave side, elongated, winged, 99 other in descriptor 7.8 Remarks). Ordinal 7.6.15 thickness of capsule mesocarp [1,2] (thin, thick; printed cross-reference (4.2.19)) with no intermediate classes or thresholds. Continuous 7.7.4 seed coat percentage in % (unit inferred from printed 'as a percentage'; no bracketed unit printed) on a dry-weight basis and 7.7.5 1000-seed weight in g, each with minimum 0 and no maximum printed (7.7.5 prints cross-reference (4.3.4)). No unit on categorical scales; do not interpolate, average codes or convert ordinal codes or classes to measurements, counts or severity without declared ordinal treatment/calibration; 99 is an other category not a quantity.",
        "PACK-EXPAND-043 methods and timing not printed/partly printed: 7.6.9 prints cross-reference (4.2.13) and 'Measured on five randomly selected capsules from the middle of main stem, each from a different plant at physiological maturity'; 7.6.10 prints 'Measured on five randomly selected capsules at physiological maturity, from the middle of main stem, each from a different plant at physiological maturity' (repeating physiological maturity and printing no cross-reference); neither defines middle of the main stem, orientation, width/thickness endpoints, random selection, instrument, rounding or accession-level replication; the printed five-capsule mean must be reconciled with the section 7 preamble's mean of at least five measurements per accession. 7.6.11 prints cross-reference (4.2.17), 'Recorded in immature stage of the capsule' and 0/1 with no definition of immature stage, capsule position, lighting, colour reference, anthocyanin threshold or sampling. 7.6.12 prints '(Sun dried)' and four colours with no drying protocol or duration, maturity, post-harvest interval, lighting, colour reference or sampling; '(Sun dried)' is a condition not a plant stage. 7.6.14 prints 1 short/2 long/3 curved/4 cleft/99 other (specify in descriptor 7.8 Remarks) with no beak boundaries, thresholds, orientation, lighting or sampling. 7.6.15 prints cross-reference (4.2.19) and thin/thick with no mesocarp boundaries, thresholds, lighting, magnification or sampling. 7.7.1 prints cross-reference (4.3.2), '(See Fig. 21)' (p.44) and six texture states plus 99 other with no seed source/maturity, surface region, lighting, magnification, thresholds or sampling. 7.7.3 prints '(See Fig. 22)' (p.45) and four shape states plus 99 other with no maturity, orientation, lighting, magnification, thresholds or sampling. 7.7.4 prints cross-reference (4.3.3) and 'Weight of seed coat as a percentage of seed weight on dry weight basis' with no sample size, seed lot, separation, drying method, replication, instrument or rounding; no bracketed unit is printed. 7.7.5 prints cross-reference (4.3.4) and 'Weight in grams of 1000 random seeds taken from the bulk harvest' with no bulk-harvest definition, random-sampling method, cleaning, moisture basis, replication, instrument or rounding. Stages are printed and retained for 7.6.9 and 7.6.10 (physiological maturity) and 7.6.11 (immature stage of the capsule); no stage is asserted for the other seven 043 descriptors because none is printed ('(Sun dried)' and 'taken from the bulk harvest' are sample conditions/sources, not stages; the section 7 preamble notes most observations at 50% flowering unless otherwise specified).",
        "PACK-EXPAND-043 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039), 225-264 (PACK-EXPAND-040), 265-304 (PACK-EXPAND-041), 305-344 (PACK-EXPAND-042) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; all 344 remain byte-unchanged. PACK-EXPAND-043 records (345-384) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-043 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (38 CO_*.xlsx workbooks; no Sesamum/sesame workbook); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-043 remaining manual descriptors not started: 7.6.16 seeds per capsule and 7.6.17 seed dormancy; evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; sections 9-14 stress, marker and cytological descriptors.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-043 (2026-12-24) added 10 candidate sesame characterization descriptors from the 2004 manual sections 7.6-7.7 (7.6.9, 7.6.10, 7.6.11, 7.6.12, 7.6.14, 7.6.15, 7.7.1, 7.7.3, 7.7.4, 7.7.5); pre-existing 344 records unchanged; sesame now has 96 trait slugs / 384 records; see reports/pack-expansion-043/."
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
        "before_distinct_trait_slugs": 86,
        "before_trait_records": 86,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 96,
        "after_trait_records": 96,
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
        "pre_existing_metadata_note": (
            "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; "
            "records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with "
            "accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 "
            "locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 "
            "(PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039), "
            "225-264 (PACK-EXPAND-040), 265-304 (PACK-EXPAND-041), 305-344 "
            "(PACK-EXPAND-042) use full SHA-256 locators, source_release '2004', "
            "accessed_date 2026-12-24 and local_code token '-2004-'; all 344 remain "
            "byte-unchanged. PACK-EXPAND-043 records (345-384) use local_code '-2004-', "
            "source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 "
            "locators; source ipgri2004.json remains byte-unchanged."
        ),
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-043: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
