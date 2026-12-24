#!/usr/bin/env python3
"""PACK-EXPAND-038: sesame stem shape, branching, internode and leaf descriptors.

Adds ten unused 2004 characterization descriptors from the sesame manual
already carried as sesame source 01:

  7.3.5   Stem shape in cross section
  7.3.6   Stem fasciation
  7.3.7   Stem branching
  7.3.9   Internode length [cm]
  7.3.11  Number of secondary branches
  7.4.1   Leaf colour
  7.4.2   Leaf hairiness
  7.4.3   Shape of hair (leaf)
  7.4.4   Leaf arrangement
  7.4.6   Basal leaf profile

Pre-existing 144 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 145-184, 40 new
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
RUN = "PACK-EXPAND-038 sesame stem, branching, internode and leaf descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "8c975b5830d0166496b4cc1fa2e888b9cc3163ab"
MARKER = "PACK-EXPAND-038"
NAMESPACE = "bm-sesame-m030"
ID_PREFIX = "f0300001-0000-4000-8000-"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/ipgri2004.json"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
RELEASE = "2004"
TAXON = "Sesamum indicum L."
CITATION = "IPGRI Descriptors for sesame (Sesamum spp.) (2004)"

TRAITS = [
    dict(
        code="stem-shape-cross-section-2004",
        label="Stem shape in cross section (sesame, IPGRI descriptors)",
        descriptor="7.3.5",
        name="Stem shape in cross section",
        page="31",
        figure="Fig. 8",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "stem (cross section)",
        },
        trait_definition=(
            "Stem shape in cross section classified as round (1) or square "
            "(2) with reference to Fig. 8 (characterization descriptor 7.3.5)."
        ),
        method_definition=(
            "Inspect a stem cross section and classify shape as round (1) or "
            "square (2) with reference to Fig. 8; declare stem region and "
            "age, section height and plane, plant stage, fresh or dried "
            "state, sample size and observer rule (characterization "
            "descriptor 7.3.5 prints only the states and figure reference)."
        ),
        procedure=(
            "Inspect the stem at a declared region and stage, cut a cross "
            "section in a declared plane and classify it as round (1) or "
            "square (2) using Fig. 8; declare whether roundness is judged by "
            "outline or dimension ratio, how ridges or angles are treated, "
            "number of stems and sections, and observer replication."
        ),
        sampling_unit=(
            "stem cross sections at a declared region and stage (stem "
            "position, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.3.5 prints the heading 'Stem shape in cross section', states 1 round and 2 square, and '(See Fig. 8)' (Fig. 8 printed p.31); no stem region or age, section height or plane, plant stage, fresh or dried condition, angular tolerance, sample size, replication or observer rule is printed; declare them.",
            "Nominal two-state scale [1,2]; do not treat the codes as an ordering or a geometric measurement.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from stem fasciation (7.3.6) and stem hairiness (7.3.3); do not infer cross-section shape from gross stem outline without a declared section.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2],
        scale_description=(
            "Source states: 1 round; 2 square (characterization descriptor "
            "7.3.5, Fig. 8, printed p.31)."
        ),
    ),
    dict(
        code="stem-fasciation-2004",
        label="Stem fasciation (sesame, IPGRI descriptors)",
        descriptor="7.3.6",
        name="Stem fasciation",
        page="32",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "stem (fasciation)",
        },
        trait_definition=(
            "Stem fasciation scored absent (0) or present (1) "
            "(characterization descriptor 7.3.6)."
        ),
        method_definition=(
            "Inspect stems and score fasciation as absent (0) or present (1); "
            "declare the morphological criterion for fasciation (flattened or "
            "ribbon-like stem, fused stems, ridging), stem region and age, "
            "plant stage, sample size and observer rule (characterization "
            "descriptor 7.3.6 prints only the two states)."
        ),
        procedure=(
            "Inspect stems at a declared region and stage and score "
            "fasciation as absent (0) or present (1); declare what counts as "
            "fasciated, whether any stem or only the main stem is examined, "
            "whether affected stems are counted per plant, number of plants "
            "scored and observer replication."
        ),
        sampling_unit=(
            "stems of plants at a declared region and stage (sample size and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.3.6 prints the heading 'Stem fasciation' and states 0 absent, 1 present; no definition or threshold for fasciation, stem region, plant stage, sample size, replication or observer rule is printed; declare them.",
            "Nominal binary scale [0,1]; do not treat 0/1 as a severity score, frequency or continuous measurement.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from stem shape in cross section (7.3.5), stem branching (7.3.7) and branching pattern (7.3.8); do not merge fasciated stems with a square cross-section without declared evidence.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present (characterization descriptor "
            "7.3.6, printed p.32)."
        ),
    ),
    dict(
        code="stem-branching-2004",
        label="Stem branching (sesame, IPGRI descriptors)",
        descriptor="7.3.7",
        name="Stem branching",
        page="32",
        figure="Fig. 9",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "stem (branching arrangement)",
        },
        trait_definition=(
            "Stem branching arrangement classified as opposite (1), alternate "
            "(2), ternate (3) or mixed (4) with reference to Fig. 9 "
            "(characterization descriptor 7.3.7)."
        ),
        method_definition=(
            "Inspect branch arrangement on the stem and classify it as "
            "opposite (1), alternate (2), ternate (3) or mixed (4) with "
            "reference to Fig. 9; declare which stem region or node series "
            "is inspected, plant stage, treatment of mixed patterns, sample "
            "size and observer rule (characterization descriptor 7.3.7 "
            "prints only the states and figure reference)."
        ),
        procedure=(
            "Inspect branch positions on the stem at a declared region and "
            "stage and classify as opposite (1), alternate (2), ternate (3) "
            "or mixed (4) using Fig. 9; declare whether the main stem or a "
            "branch is graded, how many consecutive nodes are inspected, the "
            "rule for assigning mixed, whether a predominant pattern may be "
            "recorded, sample size and observer replication."
        ),
        sampling_unit=(
            "stem nodes at a declared region and stage (stem position, node "
            "count, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.3.7 prints the heading 'Stem branching', states 1 opposite, 2 alternate, 3 ternate, 4 mixed, and '(See Fig. 9)' (Fig. 9 printed p.32); no stem region, node series, plant stage, mixed rule, sample size, replication or observer rule is printed; declare them.",
            "Nominal scale [1,2,3,4]; do not rank states or average codes; 'mixed' is a distinct category, not a mixture of numeric values.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from branching pattern by position (7.3.8) and leaf arrangement (7.4.4); record branch arrangement on the stem, not leaf arrangement at nodes.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4],
        scale_description=(
            "Source states: 1 opposite; 2 alternate; 3 ternate; 4 mixed "
            "(characterization descriptor 7.3.7, Fig. 9, printed p.32)."
        ),
    ),
    dict(
        code="internode-length-2004",
        label="Internode length (sesame, IPGRI descriptors)",
        descriptor="7.3.9",
        name="Internode length [cm]",
        page="32",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "stem (internode)",
        },
        trait_definition=(
            "Mean internode length in cm, measured as an average of 10 "
            "internode distances on the same stalk with five replicate "
            "branches from the same plant (characterization descriptor "
            "7.3.9)."
        ),
        method_definition=(
            "Measure internode distances in cm and record the average of 10 "
            "internode distances on the same stalk with five replicate "
            "branches from the same plant as printed in descriptor 7.3.9; "
            "declare how the 10 distances relate to the five branches, "
            "internode endpoints (node to node), which stalk or branches, "
            "internode positions, plant stage, instrument and rounding "
            "(the descriptor prints only the heading, unit and measurement "
            "note)."
        ),
        procedure=(
            "Select a stalk and five replicate branches from the same plant, "
            "measure internode distances in cm in a declared way, and record "
            "the average of 10 internode distances on the same stalk as "
            "specified in descriptor 7.3.9; declare the internode endpoints, "
            "whether the 10 distances are per branch or pooled across "
            "branches, which branch orders and positions are sampled, plant "
            "stage, fresh or dried material, instrument, handling of missing "
            "internodes and rounding."
        ),
        sampling_unit=(
            "10 internode distances on the same stalk with five replicate "
            "branches from the same plant (which internodes, branch orders "
            "and stage are unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.3.9 prints the heading 'Internode length [cm]' and 'Measured as an average of 10 internode distances on the same stalk, with five replicate branches from the same plant'; the relation between 10 distances and five replicate branches (e.g. 10 per branch or pooled), internode endpoints, branch orders, internode positions, stage, instrument, fresh or dried state and rounding are not printed; declare them and preserve the printed wording.",
            "The section 7 preamble also states quantitative descriptors record the mean of at least five measurements per accession; the descriptor's specific 10-distance and five-branch prescription is retained and should be reconciled explicitly with the preamble in the study protocol.",
            "Continuous length in cm with definitional lower bound 0 and no maximum printed; do not convert to mm or substitute plant height (7.3.1) or stem height to first branch (8.1.3) without declaration.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Source measurement: average of 10 internode distances on the "
            "same stalk with five replicate branches from the same plant "
            "(characterization descriptor 7.3.9, printed p.32); continuous "
            "cm with minimum 0 and no maximum printed; branch mapping, "
            "endpoints, positions, stage and instrument unstated."
        ),
    ),
    dict(
        code="secondary-branch-number-2004",
        label="Number of secondary branches (sesame, IPGRI descriptors)",
        descriptor="7.3.11",
        name="Number of secondary branches",
        page="32",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "secondary branches",
        },
        trait_definition=(
            "Number of secondary branches per plant (count) "
            "(characterization descriptor 7.3.11; no sampling prescribed in "
            "the descriptor)."
        ),
        method_definition=(
            "Count secondary branches per plant; declare the definition of a "
            "secondary branch (branch arising from a primary branch and its "
            "order), whether all or sampled plants are counted, plant stage, "
            "whether branches of any length or only bearing structures "
            "qualify, and whether counts are per plant or averaged over "
            "plants (characterization descriptor 7.3.11 prints only the "
            "heading)."
        ),
        procedure=(
            "Count secondary branches on sampled plants at a declared stage; "
            "declare the primary versus secondary branch distinction, branch "
            "order counted, minimum branch length or presence criteria, "
            "whether main-stem branches are excluded, number of plants, "
            "stage, whether counts are per plant or averaged, and observer "
            "replication."
        ),
        sampling_unit=(
            "individual plants (count basis, plant number and stage unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.3.11 prints only the heading 'Number of secondary branches'; no definition of a secondary branch, plant stage, sample size, replication, count per plant versus mean, minimum branch length or observer rule is printed; declare them.",
            "Integer count scale with definitional lower bound 0, no maximum printed and unit 'secondary branches per plant'; do not confuse with number of primary branches (7.3.10) or primary plus secondary totals.",
            "The section 7 preamble says quantitative descriptors record the mean of at least five measurements per accession and most observations are made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Descriptor 7.3.11 completes the branch-count series after 7.3.10; keep branch-order definitions explicit.",
        ],
        scale_type="integer",
        unit="secondary branches per plant",
        minimum=0,
        scale_description=(
            "Secondary branches per plant (characterization descriptor "
            "7.3.11, printed p.32; integer count, minimum 0); sampling and "
            "stage unstated."
        ),
    ),
    dict(
        code="leaf-colour-2004",
        label="Leaf colour (sesame, IPGRI descriptors)",
        descriptor="7.4.1",
        name="Leaf colour",
        page="32",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "stage": "onset of flowering",
            "anatomy": "leaf (fully formed functional leaf)",
        },
        trait_definition=(
            "Leaf colour classified as green (1), green with yellowish cast "
            "(2), green with blue-gray cast (3), green with purple cast (4) "
            "or other (99, specified in descriptor 7.8 Remarks), recorded at "
            "onset of flowering on a fully formed functional leaf, not at "
            "the apex and not at physiological maturity (characterization "
            "descriptor 7.4.1)."
        ),
        method_definition=(
            "At onset of flowering inspect a fully formed functional leaf, "
            "explicitly not at the apex and not at physiological maturity, "
            "and classify leaf colour as 1 green, 2 green with yellowish "
            "cast, 3 green with blue-gray cast, 4 green with purple cast or "
            "99 other (specify in descriptor 7.8 Remarks); declare leaf "
            "position sampled, lighting, colour chart or reference, whether "
            "the upper or lower surface is viewed, cast boundary criteria, "
            "sample size and observer rule (characterization descriptor "
            "7.4.1 prints only the states and timing)."
        ),
        procedure=(
            "At onset of flowering select fully formed functional leaves "
            "(excluding the apex and not at physiological maturity) in a "
            "declared position and lighting, and classify colour as 1, 2, "
            "3, 4 or 99; for 99 record the observed colour in descriptor "
            "7.8 Remarks; declare the colour reference, surface viewed, how "
            "a colour cast is distinguished from healthy green, number of "
            "leaves or plants and observer replication."
        ),
        sampling_unit=(
            "fully formed functional leaves at onset of flowering (leaf "
            "position, number of leaves and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.1 prints 'Recorded at onset of flowering on fully formed functional leaf (not at apex and not at physiological maturity)' and states 1 green, 2 green with yellowish cast, 3 green with blue-gray cast, 4 green with purple cast, 99 other (specify in descriptor 7.8 Remarks); no leaf position or age among functional leaves, lighting, colour chart or reference, upper or lower surface, colour-cast threshold, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3,4,99]; 99 is an other category and not a quantity; do not rank or average codes.",
            "The section 7 preamble notes that only main colours are listed; no other colour casts are printed and any other colour must use 99 with descriptor 7.8 Remarks under a declared extension.",
            "Scope stage is 'onset of flowering' and anatomy is leaf (fully formed functional leaf) as printed; do not pool with physiological maturity or apex colour.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4, 99],
        scale_description=(
            "Source states: 1 green; 2 green with yellowish cast; 3 green "
            "with blue-gray cast; 4 green with purple cast; 99 other "
            "(specify in descriptor 7.8 Remarks) (characterization "
            "descriptor 7.4.1, printed p.32)."
        ),
    ),
    dict(
        code="leaf-hairiness-2004",
        label="Leaf hairiness (sesame, IPGRI descriptors)",
        descriptor="7.4.2",
        name="Leaf hairiness",
        page="33",
        figure="Fig. 10",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "leaf (ventral surface of bottom leaves)",
        },
        trait_definition=(
            "Leaf hairiness scored on source states 0 glabrous (hair absent), "
            "3 weak or sparse, 5 medium or 7 strong or profuse, recorded on "
            "the ventral surface of bottom leaves with reference to Fig. 10 "
            "(characterization descriptor 7.4.2)."
        ),
        method_definition=(
            "Inspect the ventral surface of bottom leaves and score hairiness "
            "on source states 0 glabrous (hair absent), 3 weak or sparse, 5 "
            "medium or 7 strong or profuse with reference to Fig. 10; "
            "declare which leaves count as bottom leaves, plant stage, "
            "lighting, magnification, whether hair along veins or blade is "
            "evaluated, sample size and observer rule (characterization "
            "descriptor 7.4.2 prints only the states, organ surface and "
            "figure reference)."
        ),
        procedure=(
            "Inspect the ventral surface of bottom leaves under declared "
            "lighting and magnification and score hairiness as 0 glabrous "
            "(hair absent), 3 weak or sparse, 5 medium or 7 strong or "
            "profuse using Fig. 10; declare bottom-leaf selection, plant "
            "stage, whether midrib, veins or interveinal blade is evaluated, "
            "how density categories are separated, number of leaves or "
            "plants scored and observer replication."
        ),
        sampling_unit=(
            "ventral surfaces of bottom leaves (leaf selection, sample size "
            "and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.2 prints 'Recorded on ventral surface of bottom leaves (See Fig. 10)' and states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse (Fig. 10 printed p.33); no definition of bottom leaves, plant stage, lighting, magnification, vein versus blade area, density thresholds, sample size or replication is printed; declare them.",
            "Ordinal four-state source scale [0,3,5,7]; codes are not hair counts or densities; do not interpolate missing codes (1, 2, 4, 6), convert to density without calibration, or average codes unless the analysis declares an ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from stem hairiness (7.3.3), cotyledon hairiness (7.1.4) and leaf hair shape (7.4.3); do not extend to other organs or surfaces.",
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
            "descriptor 7.4.2, Fig. 10 printed p.33). No intermediate codes "
            "are printed."
        ),
    ),
    dict(
        code="leaf-hair-shape-2004",
        label="Leaf hair shape (sesame, IPGRI descriptors)",
        descriptor="7.4.3",
        name="Shape of hair",
        page="33",
        figure="Fig. 7",
        figure_note=" (Fig. 7 printed p.31)",
        domains=["morphology"],
        scope={
            "anatomy": "leaf (hair)",
        },
        trait_definition=(
            "Leaf hair shape classified as short and straight (1), medium and "
            "straight (2) or long and bent (3) with reference to Fig. 7 "
            "(characterization descriptor 7.4.3)."
        ),
        method_definition=(
            "Inspect leaf hairs and classify shape as short and straight (1), "
            "medium and straight (2) or long and bent (3) with reference to "
            "Fig. 7; declare leaf surface and position, plant stage, "
            "magnification, length thresholds, definition of bent, sample "
            "size and observer rule (characterization descriptor 7.4.3 "
            "prints only the states and figure reference)."
        ),
        procedure=(
            "Inspect hairs on declared leaves and surfaces under declared "
            "magnification and classify shape as short and straight (1), "
            "medium and straight (2) or long and bent (3) using Fig. 7; "
            "declare leaf position and surface, length thresholds for short, "
            "medium and long, how bent is defined, number of leaves or hairs "
            "scored and observer replication."
        ),
        sampling_unit=(
            "leaf hairs at a declared leaf position and surface (sample size "
            "and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.3 shares the heading 'Shape of hair' with stem hair shape (7.3.4); it prints states 1 short and straight, 2 medium and straight, 3 long and bent and '(See Fig. 7)' (Fig. 7 printed p.31); no leaf position or surface, plant stage, magnification, length thresholds, definition of bent, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not treat codes as length measurements or average them. Because the heading is shared with 7.3.4, record the organ scored; this record is scoped to leaf hair under section 7.4.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from leaf hairiness (7.4.2), which scores amount rather than shape, and from stem hair shape (7.3.4); do not merge amount and shape or organ records.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 short and straight; 2 medium and straight; 3 "
            "long and bent (characterization descriptor 7.4.3, Fig. 7 "
            "printed p.31, heading printed p.33)."
        ),
    ),
    dict(
        code="leaf-arrangement-2004",
        label="Leaf arrangement (sesame, IPGRI descriptors)",
        descriptor="7.4.4",
        name="Leaf arrangement",
        page="33",
        figure="Fig. 11",
        figure_note="",
        domains=["morphology"],
        scope={
            "stage": "beginning of flowering",
            "anatomy": "upper half of main stem (leaf arrangement)",
        },
        trait_definition=(
            "Leaf arrangement classified as opposite (1), alternate (2), "
            "ternate (3) or mixed (4), recorded on the upper half of the main "
            "stem at beginning of flowering with reference to Fig. 11 "
            "(characterization descriptor 7.4.4)."
        ),
        method_definition=(
            "At beginning of flowering inspect the upper half of the main "
            "stem and classify leaf arrangement as opposite (1), alternate "
            "(2), ternate (3) or mixed (4) with reference to Fig. 11; "
            "declare the exact stem segment, how many consecutive nodes are "
            "inspected, mixed-pattern rule, plant stage boundary for "
            "beginning of flowering, sample size and observer rule "
            "(characterization descriptor 7.4.4 prints only the states, stem "
            "region, timing and figure reference)."
        ),
        procedure=(
            "At beginning of flowering inspect leaf positions along the "
            "upper half of the main stem and classify arrangement as "
            "opposite (1), alternate (2), ternate (3) or mixed (4) using "
            "Fig. 11; declare how the upper half is delimited, number of "
            "nodes assessed, whether a predominant pattern may be recorded, "
            "rule for mixed, number of plants and observer replication."
        ),
        sampling_unit=(
            "upper half of the main stem at beginning of flowering (node "
            "count, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.4 prints 'Recorded on the upper half of the main stem at beginning of flowering. (See Fig. 11)' and states 1 opposite, 2 alternate, 3 ternate, 4 mixed (Fig. 11 printed p.33); no exact stem segment boundaries, number of nodes, definition of beginning of flowering, mixed rule, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3,4]; do not rank or average codes; mixed is a category.",
            "Scope stage is 'beginning of flowering' and anatomy is upper half of main stem (leaf arrangement) as printed; do not substitute 50% flowering or whole-plant assessment.",
            "Distinct from stem branching (7.3.7) and branching pattern (7.3.8); record leaf arrangement at nodes on the specified stem half.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4],
        scale_description=(
            "Source states: 1 opposite; 2 alternate; 3 ternate; 4 mixed "
            "(characterization descriptor 7.4.4, Fig. 11, printed p.33)."
        ),
    ),
    dict(
        code="basal-leaf-profile-2004",
        label="Basal leaf profile (sesame, IPGRI descriptors)",
        descriptor="7.4.6",
        name="Basal leaf profile",
        page="34",
        figure="Fig. 13",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "basal leaf (blade cross-section at middle)",
        },
        trait_definition=(
            "Basal leaf profile classified from a cross-section at the middle "
            "of the leaf blade as flat (1), cup shaped (concave) (2) or "
            "reverse cup shaped (convex) (3) with reference to Fig. 13 "
            "(characterization descriptor 7.4.6)."
        ),
        method_definition=(
            "Cut or view a cross-section at the middle of the basal leaf "
            "blade and classify profile as flat (1), cup shaped (concave) "
            "(2) or reverse cup shaped (convex) (3) with reference to "
            "Fig. 13; declare which basal leaf, plane of section relative to "
            "midrib, adaxial or abaxial orientation for concavity, fresh or "
            "dried state, plant stage, sample size and observer rule "
            "(characterization descriptor 7.4.6 prints only the states, "
            "section location and figure reference)."
        ),
        procedure=(
            "Take a cross-section at the middle of the blade of a basal leaf "
            "in a declared plane and classify profile as flat (1), cup "
            "shaped (concave) (2) or reverse cup shaped (convex) (3) using "
            "Fig. 13; declare how concavity or convexity is oriented "
            "relative to the adaxial surface, whether the midrib is "
            "included, leaf hydration state, number of leaves or plants and "
            "observer replication."
        ),
        sampling_unit=(
            "basal leaf blades cross-sectioned at the middle (leaf "
            "selection, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.6 prints 'Cross-section at the middle of the leaf blade. (See Fig. 13)' and states 1 flat, 2 cup shaped (concave), 3 reverse cup shaped (convex) (Fig. 13 printed p.34); no definition of basal leaf selection, section plane relative to midrib, adaxial or abaxial orientation for concave or convex, fresh or dried state, plant stage, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not rank or average codes; concavity direction must be declared relative to a stated leaf surface.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from cotyledon shape (7.1.3), leaf shape (7.4.5) and leaf arrangement (7.4.4); do not merge two-dimensional outline shape with cross-sectional profile.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 flat; 2 cup shaped (concave); 3 reverse cup "
            "shaped (convex) (characterization descriptor 7.4.6, Fig. 13, "
            "printed p.34)."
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
    suffix = 145
    file_number = 145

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
        elif trait["scale_type"] == "integer":
            value_domain["minimum"] = trait["minimum"]
        else:
            value_domain["allowed_values"] = trait["allowed_values"]
            if "value_meanings" in trait:
                value_domain["value_meanings"] = trait["value_meanings"]
        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": value_domain,
        }
        if trait["scale_type"] in ("continuous", "integer"):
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
        elif trait["scale_type"] == "integer":
            entry["unit"] = trait["unit"]
            entry["minimum"] = trait["minimum"]
        else:
            entry["allowed_values"] = trait["allowed_values"]
            if "value_meanings" in trait:
                entry["value_meanings"] = trait["value_meanings"]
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
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
        "seedling", "roots",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-038 adds ten unused 2004 sesame characterization descriptors from section 7.3-7.4 (7.3.5 Stem shape in cross section; 7.3.6 Stem fasciation; 7.3.7 Stem branching; 7.3.9 Internode length [cm]; 7.3.11 Number of secondary branches; 7.4.1 Leaf colour; 7.4.2 Leaf hairiness; 7.4.3 Shape of hair (leaf); 7.4.4 Leaf arrangement; 7.4.6 Basal leaf profile) as 40 candidate records (suffixes/files 145-184); the pack now has 46 trait slugs / 184 records. Pre-existing 144 records are byte-unchanged. Existing 7.3.8 branching pattern (PACK-EXPAND-007), 7.3.10 number of primary branches (PACK-EXPAND-007) and 7.4.5 leaf shape (PACK-EXPAND-007) were not duplicated; section 7.3 stem descriptors are now fully represented (7.3.1-7.3.11 across Mission 030, PACK-EXPAND-007, PACK-EXPAND-037 and PACK-EXPAND-038).",
        "PACK-EXPAND-038 scale semantics: nominal scales preserve printed states: 7.3.5 [1,2]; 7.3.6 [0,1]; 7.3.7 [1,2,3,4]; 7.4.1 [1,2,3,4,99] with 99 other (specify in descriptor 7.8 Remarks); 7.4.4 [1,2,3,4]; 7.4.6 [1,2,3]. 7.4.2 Leaf hairiness is ordinal [0,3,5,7] with states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse; no intermediate codes are printed and codes must not be interpolated or treated as counts. 7.3.9 Internode length is continuous cm with minimum 0 and no maximum printed. 7.3.11 Number of secondary branches is an integer count with minimum 0, no maximum printed and unit 'secondary branches per plant' (mirroring 7.3.10 primary branches). No unit is attached to categorical scales; code 99 is an other category, not a quantity.",
        "PACK-EXPAND-038 methods and timing not printed: 7.4.1 prints 'Recorded at onset of flowering on fully formed functional leaf (not at apex and not at physiological maturity)' and 7.4.4 prints 'Recorded on the upper half of the main stem at beginning of flowering'; those two stages are recorded in scope. 7.4.2 prints 'Recorded on ventral surface of bottom leaves (See Fig. 10)' (Fig. 10 p.33) but no stage; no stage is asserted for 7.4.2. No stage is printed for 7.3.5, 7.3.6, 7.3.7, 7.3.9, 7.3.11, 7.4.3 or 7.4.6, so none is asserted; the section 7 preamble says most observations are made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified and quantitative descriptors record the mean of at least five measurements per accession. 7.3.9 prints a specific average of 10 internode distances on the same stalk with five replicate branches from the same plant but no mapping between distances and branches, endpoints, internode positions, stage, instrument or rounding; 7.3.11 prints only the heading with no branch definition or sampling; figures are referenced only: Fig. 8 p.31, Fig. 9 p.32, Fig. 10 p.33, Fig. 7 p.31 (shared with stem hair shape 7.3.4), Fig. 11 p.33 and Fig. 13 p.34; declare protocols, leaf/stem regions, thresholds, lighting, colour references, magnification and observer rules per study.",
        "PACK-EXPAND-038 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; all 144 remain byte-unchanged. PACK-EXPAND-038 records (145-184) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-038 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (38 CO_*.xlsx workbooks; no Sesamum/sesame workbook); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-038 remaining manual descriptors not started: 7.4.7 basal leaf margin, 7.4.8 lobe incision of basal leaf, 7.4.9-7.4.14 leaf dimensions, 7.4.15 leaf glands, 7.4.16 leaf angle to main stem, 7.4.17-7.4.19 petiole lengths, 7.4.20 petiole colour, 7.4.21 petiole hairiness and 7.4.22 shape of petiole hair; section 7.5 inflorescence 7.5.1 and 7.5.4-7.5.22; section 7.6 capsule descriptors other than those already encoded; 7.7.1 seed coat texture, 7.7.3 seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; sections 9-14 stress, marker and cytological descriptors.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-038 (2026-12-24) added 10 candidate sesame characterization descriptors from the 2004 manual section 7.3-7.4 (7.3.5, 7.3.6, 7.3.7, 7.3.9, 7.3.11, 7.4.1, 7.4.2, 7.4.3, 7.4.4, 7.4.6); pre-existing 144 records unchanged; sesame now has 46 trait slugs / 184 records; see reports/pack-expansion-038/."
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
        "pre_existing_metadata_note": "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-24; all 144 remain byte-unchanged. PACK-EXPAND-038 records (145-184) use local_code '-2004-', source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 locators; source ipgri2004.json remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-038: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
