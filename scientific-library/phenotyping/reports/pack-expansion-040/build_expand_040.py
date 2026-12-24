#!/usr/bin/env python3
"""PACK-EXPAND-040: sesame petiole and inflorescence descriptors.

Adds ten unused 2004 characterization descriptors from the sesame manual
already carried as sesame source 01:

  7.4.17  Petiole length of basal leaf [cm]
  7.4.18  Petiole length at middle (mid-level/mid-height) leaf [cm]
  7.4.19  Petiole length of top leaf [cm]
  7.4.20  Petiole colour
  7.4.21  Petiole hairiness
  7.4.22  Shape of petiole hair
  7.5.4   Extra-floral nectary development
  7.5.5   Extra-floral nectar colour
  7.5.6   Number of nodes to first flower
  7.5.7   Corolla length [mm]

Pre-existing 224 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 225-264, 40 new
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
RUN = "PACK-EXPAND-040 sesame petiole and inflorescence descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "d21a06cb4a92c1d51b68fd6bd338f14a50d38788"
MARKER = "PACK-EXPAND-040"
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
        code="basal-leaf-petiole-length-2004",
        label="Petiole length of basal leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.17",
        name="Petiole length of basal leaf [cm]",
        page="37",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "basal leaf petiole",
        },
        trait_definition=(
            "Mean petiole length in cm of five leaves from the basal portion "
            "of the main stem (characterization descriptor 7.4.17)."
        ),
        method_definition=(
            "Measure petiole length in cm for five leaves from the basal "
            "portion of the main stem and record their mean as printed in "
            "descriptor 7.4.17; declare the basal-portion boundary, whether "
            "five leaves come from one or several plants, leaf positions and "
            "ages, petiole endpoints (stem attachment to blade junction), "
            "whether the petiole or lamina base is included, fresh or dried "
            "state, plant stage, instrument and rounding."
        ),
        procedure=(
            "Select five leaves from a declared basal portion of the main "
            "stem and measure each petiole length in cm using declared "
            "endpoints; record the mean; declare how the basal portion is "
            "delimited, whether leaves come from one or several plants, leaf "
            "positions and ages, petiole endpoint definition, handling of "
            "curved petioles, stage, instrument, hydration condition and "
            "rounding."
        ),
        sampling_unit=(
            "five leaves from the basal portion of the main stem (whether "
            "from the same plant, leaf positions and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.17 prints 'Petiole length of basal leaf [cm]' and 'Mean of five leaves from the basal portion of the main stem'; no basal-portion boundary, leaf positions or ages, whether five leaves come from one or multiple plants, petiole endpoints, fresh or dried state, plant stage, instrument or rounding is printed; declare them.",
            "Continuous petiole length in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from petiole length at middle leaf (7.4.18), petiole length of top leaf (7.4.19) and basal leaf blade length (7.4.9); do not substitute leaf blade length or another leaf position.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean petiole length in cm of five leaves from the basal portion "
            "of the main stem (characterization descriptor 7.4.17, printed "
            "p.37); continuous cm with minimum 0 and no maximum printed; "
            "basal-portion boundary, leaf positions, petiole endpoints, "
            "sample source, stage and instrument unstated."
        ),
    ),
    dict(
        code="middle-leaf-petiole-length-2004",
        label="Petiole length at middle leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.18",
        name="Petiole length at middle (mid-level/mid-height) leaf [cm]",
        page="37",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "middle leaf petiole",
        },
        trait_definition=(
            "Mean petiole length in cm of five leaves from the middle portion "
            "of the main stem (characterization descriptor 7.4.18)."
        ),
        method_definition=(
            "Measure petiole length in cm for five leaves from the middle "
            "portion of the main stem and record their mean as printed in "
            "descriptor 7.4.18; declare the middle-portion boundary, whether "
            "five leaves come from one or several plants, leaf positions and "
            "ages, petiole endpoints, fresh or dried state, plant stage, "
            "instrument and rounding."
        ),
        procedure=(
            "Select five leaves from a declared middle portion of the main "
            "stem and measure each petiole length in cm using declared "
            "endpoints; record the mean; declare how the middle portion is "
            "delimited, whether leaves come from one or several plants, leaf "
            "positions and ages, petiole endpoint definition, handling of "
            "curved petioles, stage, instrument, hydration condition and "
            "rounding."
        ),
        sampling_unit=(
            "five leaves from the middle portion of the main stem (whether "
            "from the same plant, leaf positions and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.18 prints 'Petiole length at middle (mid-level/mid-height) leaf [cm]' and 'Mean of five leaves from the middle portion of the main stem'; the parenthetical equates middle, mid-level and mid-height but no boundary for the middle portion, leaf positions or ages, whether five leaves come from one or multiple plants, petiole endpoints, fresh or dried state, plant stage, instrument or rounding is printed; declare them.",
            "Continuous petiole length in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from petiole length of basal leaf (7.4.17), petiole length of top leaf (7.4.19) and middle leaf blade length (7.4.11); do not substitute leaf blade length or another leaf position.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean petiole length in cm of five leaves from the middle portion "
            "of the main stem (characterization descriptor 7.4.18, printed "
            "p.37); continuous cm with minimum 0 and no maximum printed; "
            "middle-portion boundary, leaf positions, petiole endpoints, "
            "sample source, stage and instrument unstated."
        ),
    ),
    dict(
        code="top-leaf-petiole-length-2004",
        label="Petiole length of top leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.19",
        name="Petiole length of top leaf [cm]",
        page="37",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "top leaf petiole",
        },
        trait_definition=(
            "Mean petiole length in cm of five leaves from the top of the "
            "main stem at five cm below the apex (characterization descriptor "
            "7.4.19)."
        ),
        method_definition=(
            "Measure petiole length in cm for five leaves from the top of the "
            "main stem at five cm below the apex and record their mean as "
            "printed in descriptor 7.4.19; declare whether five cm below the "
            "apex is a single position or zone boundary, whether five leaves "
            "come from one or several plants, leaf positions and ages, "
            "petiole endpoints, fresh or dried state, plant stage, instrument "
            "and rounding."
        ),
        procedure=(
            "Select five leaves from the top of the main stem at a declared "
            "position five cm below the apex and measure each petiole length "
            "in cm using declared endpoints; record the mean; declare how the "
            "five-cm position is located, whether it denotes a single node or "
            "a zone, whether leaves come from one or several plants, petiole "
            "endpoint definition, handling of curved petioles, stage, "
            "instrument, hydration condition and rounding."
        ),
        sampling_unit=(
            "five leaves from the top of the main stem at five cm below the "
            "apex (whether from the same plant, leaf positions and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.19 prints 'Petiole length of top leaf [cm]' and 'Mean of five leaves from the top of the main stem (five cm below the apex)'; whether five cm below the apex denotes a single sampling position or a zone boundary, whether five leaves come from one or multiple plants, leaf positions or maturity, petiole endpoints, fresh or dried state, plant stage, instrument or rounding is not printed; declare them and preserve the printed five-cm wording.",
            "Continuous petiole length in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from petiole length of basal leaf (7.4.17), petiole length at middle leaf (7.4.18) and top leaf blade length (7.4.13); do not substitute leaf blade length or another leaf position.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean petiole length in cm of five leaves from the top of the "
            "main stem at five cm below the apex (characterization descriptor "
            "7.4.19, printed p.37); continuous cm with minimum 0 and no "
            "maximum printed; five-cm interpretation, leaf positions, petiole "
            "endpoints, sample source, stage and instrument unstated."
        ),
    ),
    dict(
        code="petiole-colour-2004",
        label="Petiole colour (sesame, IPGRI descriptors)",
        descriptor="7.4.20",
        name="Petiole colour",
        page="37",
        figure="",
        figure_note="",
        domains=["morphology"],
        scope={
            "anatomy": "petiole (colour, fully-formed mature leaves)",
        },
        trait_definition=(
            "Petiole colour classified as green (1), greenish purple (2), "
            "purple (3), pink (4) or other (99, specified in descriptor 7.8 "
            "Remarks), observed on fully-formed, mature leaves "
            "(characterization descriptor 7.4.20)."
        ),
        method_definition=(
            "Observe petiole colour on fully-formed, mature leaves and "
            "classify as 1 green, 2 greenish purple, 3 purple, 4 pink or 99 "
            "other (specify in descriptor 7.8 Remarks); declare leaf position "
            "and age within the fully-formed mature condition, lighting, "
            "colour chart or reference, how colour boundaries are judged, "
            "sample size and observer rule (characterization descriptor "
            "7.4.20 prints only the leaf condition and states)."
        ),
        procedure=(
            "Select fully-formed, mature leaves at declared positions and "
            "classify petiole colour as 1 green, 2 greenish purple, 3 purple, "
            "4 pink or 99 other; for 99 record the observed colour in "
            "descriptor 7.8 Remarks; declare the colour reference, viewing "
            "conditions, how purple or pink shading is distinguished from "
            "green, number of petioles or plants and observer replication."
        ),
        sampling_unit=(
            "petioles of fully-formed, mature leaves (leaf position, sample "
            "size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.20 prints 'Observed on fully-formed, mature, leaves' and states 1 green, 2 greenish purple, 3 purple, 4 pink, 99 other (specify in descriptor 7.8 Remarks); no leaf position or age beyond the fully-formed mature condition, separate plant stage, lighting, colour chart or reference, viewing surface, colour-shading threshold, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3,4,99]; 99 is an other category and not a quantity; do not rank or average codes.",
            "The section 7 preamble notes that only main colours are listed; no other colours are printed and any other colour must use 99 with descriptor 7.8 Remarks under a declared extension.",
            "No stage key is asserted because no separate plant stage is printed beyond the leaf condition 'fully-formed, mature, leaves'; the section 7 preamble says most observations are made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified, so declare the actual sampling stage and reconcile the mature-leaf condition with it.",
            "Distinct from leaf colour (7.4.1), which is recorded on a fully formed functional leaf at onset of flowering, and from main stem colour; record the petiole organ only.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4, 99],
        scale_description=(
            "Source states: 1 green; 2 greenish purple; 3 purple; 4 pink; 99 "
            "other (specify in descriptor 7.8 Remarks), observed on "
            "fully-formed, mature leaves (characterization descriptor 7.4.20, "
            "printed p.37)."
        ),
    ),
    dict(
        code="petiole-hairiness-2004",
        label="Petiole hairiness (sesame, IPGRI descriptors)",
        descriptor="7.4.21",
        name="Petiole hairiness",
        page="37",
        figure="Fig. 6 and Fig. 10",
        figure_note=" (Fig. 6 printed p.31; Fig. 10 printed p.33)",
        domains=["morphology"],
        scope={
            "anatomy": "petiole (hairiness)",
        },
        trait_definition=(
            "Petiole hairiness scored on source states 0 glabrous (hair "
            "absent), 3 weak or sparse, 5 medium or 7 strong or profuse with "
            "reference to Fig. 6 and Fig. 10 (characterization descriptor "
            "7.4.21)."
        ),
        method_definition=(
            "Inspect petioles and score hairiness on source states 0 glabrous "
            "(hair absent), 3 weak or sparse, 5 medium or 7 strong or profuse "
            "with reference to Fig. 6 and Fig. 10; declare leaf position and "
            "age, plant stage, lighting, magnification, petiole surface or "
            "margin area evaluated, density thresholds, sample size and "
            "observer rule (characterization descriptor 7.4.21 prints only "
            "the states and figure references)."
        ),
        procedure=(
            "Inspect petioles under declared lighting and magnification and "
            "score hairiness as 0 glabrous (hair absent), 3 weak or sparse, 5 "
            "medium or 7 strong or profuse using Fig. 6 and Fig. 10; declare "
            "leaf position and age, plant stage, whether all surfaces or "
            "margins of the petiole are evaluated, how density categories are "
            "separated, number of petioles or plants scored and observer "
            "replication."
        ),
        sampling_unit=(
            "petioles at a declared leaf position and stage (leaf selection, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.21 prints 'Petiole hairiness', '(See Fig. 6 and 10)', and states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse (Fig. 6 printed p.31; Fig. 10 printed p.33); no leaf position or age, plant stage, lighting, magnification, petiole surface or margin area, density thresholds, sample size or replication is printed; declare them.",
            "Ordinal four-state source scale [0,3,5,7]; codes are not hair counts or densities; do not interpolate missing codes (1, 2, 4, 6), convert to density without calibration, or average codes unless the analysis declares an ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from leaf hairiness (7.4.2), stem hairiness (7.3.3), petiole hair shape (7.4.22) and leaf hair shape (7.4.3); do not merge organ or amount/shape records.",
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
            "descriptor 7.4.21; Fig. 6 printed p.31, Fig. 10 printed p.33, "
            "heading printed p.37). No intermediate codes are printed."
        ),
    ),
    dict(
        code="petiole-hair-shape-2004",
        label="Shape of petiole hair (sesame, IPGRI descriptors)",
        descriptor="7.4.22",
        name="Shape of petiole hair",
        page="37",
        figure="Fig. 7",
        figure_note=" (Fig. 7 printed p.31)",
        domains=["morphology"],
        scope={
            "anatomy": "petiole (hair)",
        },
        trait_definition=(
            "Shape of petiole hair classified as short and straight (1), "
            "medium and straight (2) or long and bent (3) with reference to "
            "Fig. 7 (characterization descriptor 7.4.22)."
        ),
        method_definition=(
            "Inspect petiole hairs and classify shape as short and straight "
            "(1), medium and straight (2) or long and bent (3) with reference "
            "to Fig. 7; declare leaf position and age, plant stage, "
            "magnification, length thresholds, definition of bent, sample "
            "size and observer rule (characterization descriptor 7.4.22 "
            "prints only the states and figure reference)."
        ),
        procedure=(
            "Inspect hairs on declared petioles under declared magnification "
            "and classify shape as short and straight (1), medium and "
            "straight (2) or long and bent (3) using Fig. 7; declare leaf "
            "position and age, plant stage, length thresholds for short, "
            "medium and long, how bent is defined, number of petioles or "
            "hairs scored and observer replication."
        ),
        sampling_unit=(
            "petiole hairs at a declared leaf position and stage (sample "
            "size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.22 prints 'Shape of petiole hair', states 1 short and straight, 2 medium and straight, 3 long and bent, and '(See Fig. 7)' (Fig. 7 printed p.31); no leaf position or age, plant stage, magnification, length thresholds, definition of bent, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not treat codes as length measurements or average them. The heading 'Shape of petiole hair' is distinct from leaf hair shape (7.4.3) and stem hair shape (7.3.4).",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from petiole hairiness (7.4.21), which scores amount rather than shape, and from leaf hairiness (7.4.2); do not merge amount and shape or organ records.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 short and straight; 2 medium and straight; 3 "
            "long and bent (characterization descriptor 7.4.22, Fig. 7 "
            "printed p.31, heading printed p.37)."
        ),
    ),
    dict(
        code="extra-floral-nectary-development-2004",
        label="Extra-floral nectary development (sesame, IPGRI descriptors)",
        descriptor="7.5.4",
        name="Extra-floral nectary development",
        page="38",
        figure="Fig. 17",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "extra-floral nectary (development)",
        },
        trait_definition=(
            "Extra-floral nectary development scored on source states 1 "
            "rudimentary, 2 small, 3 medium or 4 large with reference to "
            "Fig. 17 (characterization descriptor 7.5.4)."
        ),
        method_definition=(
            "Inspect extra-floral nectaries and score development on source "
            "states 1 rudimentary, 2 small, 3 medium or 4 large with "
            "reference to Fig. 17; declare which organs or positions are "
            "inspected, plant stage, lighting, magnification, size-class "
            "thresholds, sample size and observer rule (characterization "
            "descriptor 7.5.4 prints only the states, printed cross-reference "
            "and figure reference)."
        ),
        procedure=(
            "Inspect extra-floral nectaries on declared organs or positions "
            "under declared lighting and magnification and score development "
            "as 1 rudimentary, 2 small, 3 medium or 4 large using Fig. 17; "
            "declare nectary location, plant stage, how size classes are "
            "separated, number of nectaries or plants scored and observer "
            "replication."
        ),
        sampling_unit=(
            "extra-floral nectaries at a declared organ or position and stage "
            "(sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.4 prints 'Extra-floral nectary development', '(4.2.7)', '(See Fig. 17)', and states 1 rudimentary, 2 small, 3 medium, 4 large (Fig. 17 printed p.38); no nectary location or organ, plant stage, lighting, magnification, size thresholds, sample size or replication is printed; declare them. The printed cross-reference (4.2.7) is retained as printed only and not interpreted.",
            "Ordinal four-state source scale [1,2,3,4] reflecting ordered development or size classes; codes are not linear measurements, counts or equal intervals; do not average codes or infer dimensions from Fig. 17 without declared calibration and ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from extra-floral nectar colour (7.5.5) and leaf glands (7.4.15); record nectary development rather than gland presence or colour.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 2, 3, 4],
        value_meanings=[
            "1 = Rudimentary",
            "2 = Small",
            "3 = Medium",
            "4 = Large",
        ],
        scale_description=(
            "Source ordinal states: 1 rudimentary; 2 small; 3 medium; 4 large "
            "(characterization descriptor 7.5.4, Fig. 17, printed p.38). "
            "Ordered development or size classes, not linear measurements."
        ),
    ),
    dict(
        code="extra-floral-nectar-colour-2004",
        label="Extra-floral nectar colour (sesame, IPGRI descriptors)",
        descriptor="7.5.5",
        name="Extra-floral nectar colour",
        page="38",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "extra-floral nectar (colour)",
        },
        trait_definition=(
            "Extra-floral nectar colour classified as light yellow (1), yellow "
            "(2) or purple (3) (characterization descriptor 7.5.5)."
        ),
        method_definition=(
            "Observe extra-floral nectar and classify colour as light yellow "
            "(1), yellow (2) or purple (3); declare nectary location and "
            "organ, plant stage, whether nectar is present or at a declared "
            "secretion stage, lighting, colour reference, sample size and "
            "observer rule (characterization descriptor 7.5.5 prints only the "
            "three states)."
        ),
        procedure=(
            "Inspect extra-floral nectaries at declared organs or positions "
            "and classify nectar colour as light yellow (1), yellow (2) or "
            "purple (3); declare nectary location, plant stage, whether "
            "nectar is visible or sampled, lighting, colour reference, "
            "number of nectaries or plants and observer replication."
        ),
        sampling_unit=(
            "extra-floral nectar at a declared nectary location and stage "
            "(sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.5 prints the heading 'Extra-floral nectar colour' and states 1 light yellow, 2 yellow, 3 purple; no nectary location or organ, plant stage, nectar presence or secretion stage, lighting, colour reference, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not rank or average codes or treat them as a colour measurement.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from extra-floral nectary development (7.5.4), petiole colour (7.4.20), leaf colour (7.4.1) and corolla colours; do not record other colours under the three printed states without a declared extension.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 light yellow; 2 yellow; 3 purple "
            "(characterization descriptor 7.5.5, printed p.38)."
        ),
    ),
    dict(
        code="nodes-to-first-flower-2004",
        label="Number of nodes to first flower (sesame, IPGRI descriptors)",
        descriptor="7.5.6",
        name="Number of nodes to first flower",
        page="38",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "main stem (nodes to first flower)",
        },
        trait_definition=(
            "Number of nodes on the main stem to the first flower, recorded "
            "as an integer count (characterization descriptor 7.5.6)."
        ),
        method_definition=(
            "Count nodes on the main stem to the first flower and record the "
            "count; declare starting node (base, cotyledonary node or first "
            "true leaf), node-counting convention, how the first flower is "
            "identified, whether branches are excluded, plant stage, whether "
            "counts are per plant or averaged, sample size and observer rule "
            "(characterization descriptor 7.5.6 prints only the heading, "
            "printed cross-reference and main-stem scope)."
        ),
        procedure=(
            "Count nodes along the main stem from a declared starting point "
            "to the first flower at a declared stage; record the count; "
            "declare starting node, which structures count as nodes, how the "
            "first flower is identified, whether branches are excluded, "
            "number of plants, whether counts are per plant or averaged, and "
            "observer replication."
        ),
        sampling_unit=(
            "main stems at a declared stage (starting node, sample size and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.6 prints 'Number of nodes to first flower', '(4.2.10)', and 'Observed on the main stem'; no starting node, node-counting rule, first-flower definition, plant stage, sample size, per-plant versus averaged count, replication or observer rule is printed; declare them. The printed cross-reference (4.2.10) is retained as printed only and not interpreted.",
            "Integer count scale with definitional lower bound 0 and no maximum printed; unit is recorded as 'nodes' although no unit is printed; do not confuse nodes with days to first flower or with flower counts.",
            "The section 7 preamble says quantitative descriptors record the mean of at least five measurements per accession and most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage and averaging basis must be declared.",
            "Distinct from days to 50% flowering (7.5.2), flowers per leaf axil (7.5.3), number of primary branches (7.3.10) and number of secondary branches (7.3.11); count nodes on the main stem only.",
        ],
        scale_type="integer",
        unit="nodes",
        minimum=0,
        scale_description=(
            "Number of nodes on the main stem to first flower "
            "(characterization descriptor 7.5.6, printed p.38; integer count, "
            "minimum 0, no maximum printed); unit recorded as nodes with no "
            "unit printed; first-flower definition, starting node, stage and "
            "sampling unstated."
        ),
    ),
    dict(
        code="corolla-length-2004",
        label="Corolla length (sesame, IPGRI descriptors)",
        descriptor="7.5.7",
        name="Corolla length [mm]",
        page="38",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "corolla",
        },
        trait_definition=(
            "Mean corolla length in mm across five fully developed flowers "
            "(characterization descriptor 7.5.7)."
        ),
        method_definition=(
            "Measure corolla length in mm on five fully developed flowers and "
            "record their average as printed in descriptor 7.5.7; declare "
            "flower position and age, whether flowers come from one or "
            "several plants, corolla endpoints (base of corolla tube to lobe "
            "tip or longest lip), whether the calyx is included, fresh or "
            "dried state, plant stage, instrument and rounding."
        ),
        procedure=(
            "Select five fully developed flowers in a declared position and "
            "stage and measure each corolla length in mm using declared "
            "endpoints; record the average; declare flower position and age, "
            "whether flowers come from one or several plants, how fully "
            "developed is defined, whether corolla tube, lobes or longest lip "
            "define endpoints, treatment of closed or damaged flowers, stage, "
            "instrument, hydration condition and rounding."
        ),
        sampling_unit=(
            "five fully developed flowers (flower position, whether from the "
            "same plant, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.7 prints 'Corolla length [mm]' and 'Average of five fully developed flowers'; no definition of fully developed, flower position or age, whether five flowers come from one or multiple plants, corolla endpoints (tube base to lobe tip or longest lip), calyx inclusion, fresh or dried state, plant stage, instrument or rounding is printed; declare them.",
            "Continuous length in mm with definitional lower bound 0 and no maximum printed; the descriptor's specific average of five fully developed flowers is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from exterior corolla colour (7.5.14), interior corolla colour (7.5.15), length of the longest lip (7.5.18) and calyx lobe length (7.5.9); do not substitute another floral dimension or unit.",
        ],
        scale_type="continuous",
        unit="mm",
        scale_description=(
            "Average corolla length in mm of five fully developed flowers "
            "(characterization descriptor 7.5.7, printed p.38); continuous "
            "mm with minimum 0 and no maximum printed; fully-developed "
            "definition, flower position, endpoints, sample source, stage and "
            "instrument unstated."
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
    suffix = 225
    file_number = 225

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

    assert suffix == 265 and file_number == 265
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
    assert report["records_candidate"] == 224, report["records_candidate"]
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
        "seedling", "roots",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-040 adds ten unused 2004 sesame characterization descriptors from sections 7.4-7.5 (7.4.17 Petiole length of basal leaf [cm]; 7.4.18 Petiole length at middle (mid-level/mid-height) leaf [cm]; 7.4.19 Petiole length of top leaf [cm]; 7.4.20 Petiole colour; 7.4.21 Petiole hairiness; 7.4.22 Shape of petiole hair; 7.5.4 Extra-floral nectary development; 7.5.5 Extra-floral nectar colour; 7.5.6 Number of nodes to first flower; 7.5.7 Corolla length [mm]) as 40 candidate records (suffixes/files 225-264); the pack now has 66 trait slugs / 264 records. Pre-existing 224 records are byte-unchanged. Descriptor 7.4.17-7.4.22 complete the section 7.4 leaf and petiole descriptors after 7.4.1-7.4.16 (encoded in PACK-EXPAND-007, PACK-EXPAND-038 and PACK-EXPAND-039); 7.5.2 and 7.5.3 were previously encoded and 7.5.1 remains not started; none was duplicated.",
        "PACK-EXPAND-040 scale semantics: nominal [1,2,3] for 7.4.22 shape of petiole hair, [1,2,3] for 7.5.5 extra-floral nectar colour and [1,2,3,4,99] for 7.4.20 petiole colour with 99 other (specify in descriptor 7.8 Remarks); ordinal [0,3,5,7] for 7.4.21 petiole hairiness (glabrous, weak or sparse, medium, strong or profuse; no intermediate codes) and ordinal [1,2,3,4] for 7.5.4 extra-floral nectary development (rudimentary, small, medium, large; ordered development or size classes); continuous cm for 7.4.17-7.4.19 petiole lengths and continuous mm for 7.5.7 corolla length with minimum 0 and no maximum printed; integer count for 7.5.6 nodes to first flower with minimum 0 and unit 'nodes' recorded although no unit is printed. No unit on categorical scales; do not interpolate, average codes or treat ordinal codes as linear measurements without declared ordinal treatment; 99 is an other category not a quantity.",
        "PACK-EXPAND-040 methods and timing not printed/partly printed: 7.4.20 prints 'Observed on fully-formed, mature, leaves' and 7.5.6 prints 'Observed on the main stem'; neither is a plant stage and no separate stage is asserted (section 7 preamble notes most observations at 50% flowering unless otherwise specified). 7.4.17-7.4.19 print means of five leaves from the basal portion of the main stem, middle portion of the main stem, or top of the main stem at five cm below the apex, with no stage, portion boundaries, sample plant count, leaf positions/ages, petiole endpoints, fresh/dried state, instrument or rounding. 7.4.21 prints 'Petiole hairiness' with Fig. 6 (p.31) and Fig. 10 (p.33) but no stage, leaf position/age, lighting, magnification, density thresholds or sampling. 7.4.22 prints Fig. 7 (p.31) but no stage, magnification, length thresholds or definition of bent. 7.5.4 prints Fig. 17 (p.38) with 1 rudimentary-4 large and printed cross-reference (4.2.7) but no nectary location/organ, stage, lighting, magnification, size thresholds or sampling. 7.5.5 prints only three nectar colours with no nectary location/organ, stage, nectar presence/secretion stage, lighting or colour reference. 7.5.6 prints printed cross-reference (4.2.10) and main-stem scope but no starting node, node-counting rule, first-flower definition, stage, sample size, averaging basis or observer rule. 7.5.7 prints 'Average of five fully developed flowers' with no definition of fully developed, flower position/age, sample plant count, corolla endpoints, calyx inclusion, fresh/dried state, stage, instrument or rounding; the printed five-leaf/five-flower means are retained and must be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession. No stage is asserted for any of the ten 040 descriptors because none is printed.",
        "PACK-EXPAND-040 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038) and 185-224 (PACK-EXPAND-039) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; all 224 remain byte-unchanged. PACK-EXPAND-040 records (225-264) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-040 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (38 CO_*.xlsx workbooks; no Sesamum/sesame workbook); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-040 remaining manual descriptors not started: 7.5.1 days to flower initiation; 7.5.8 calyx tip colour, 7.5.9 length of calyx lobe, 7.5.10 calyx hairiness, 7.5.11 shape of calyx hair, 7.5.12 corolla hairiness, 7.5.13 shape of corolla hair, 7.5.15 interior corolla colour, 7.5.16 corolla interior pigmentation, 7.5.17 lower lip colour, 7.5.18 length of the longest lip, 7.5.19 absence/presence of foveola, 7.5.20 anther filament colour, 7.5.21 anther connective tip gland and 7.5.22 style length (7.5.2, 7.5.3 and 7.5.14 already encoded); section 7.6 capsule descriptors other than those already encoded; 7.7.1 seed coat texture, 7.7.3 seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; sections 9-14 stress, marker and cytological descriptors.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-040 (2026-12-24) added 10 candidate sesame characterization descriptors from the 2004 manual sections 7.4-7.5 (7.4.17, 7.4.18, 7.4.19, 7.4.20, 7.4.21, 7.4.22, 7.5.4, 7.5.5, 7.5.6, 7.5.7); pre-existing 224 records unchanged; sesame now has 66 trait slugs / 264 records; see reports/pack-expansion-040/."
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
        "before_distinct_trait_slugs": 56,
        "before_trait_records": 56,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 66,
        "after_trait_records": 66,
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
        "pre_existing_metadata_note": "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038) and 185-224 (PACK-EXPAND-039) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-24; all 224 remain byte-unchanged. PACK-EXPAND-040 records (225-264) use local_code '-2004-', source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 locators; source ipgri2004.json remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-040: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
