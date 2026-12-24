#!/usr/bin/env python3
"""PACK-EXPAND-039: sesame basal/middle/top leaf dimensions, margin, glands and angle.

Adds ten unused 2004 characterization descriptors from the sesame manual
already carried as sesame source 01:

  7.4.7   Basal leaf margin
  7.4.8   Lobe incision of basal leaf
  7.4.9   Length of basal leaf [cm]
  7.4.10  Width of basal leaf [cm]
  7.4.11  Length of middle (mid-level/mid-height) leaf [cm]
  7.4.12  Width of middle (mid-level/mid-height) leaf [cm]
  7.4.13  Length of top leaf [cm]
  7.4.14  Width of top leaf [cm]
  7.4.15  Leaf glands
  7.4.16  Leaf angle to main stem

Pre-existing 184 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 185-224, 40 new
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
RUN = "PACK-EXPAND-039 sesame leaf margin, dimensions, glands and angle descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "d5f09b97bffa4424667a9466673395f322c03553"
MARKER = "PACK-EXPAND-039"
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
        code="basal-leaf-margin-2004",
        label="Basal leaf margin (sesame, IPGRI descriptors)",
        descriptor="7.4.7",
        name="Basal leaf margin",
        page="35",
        figure="Fig. 14",
        domains=["morphology"],
        scope={
            "anatomy": "basal leaf (margin)",
        },
        trait_definition=(
            "Basal leaf margin classified as entire (1), serrate (2) or "
            "dentate (3) with reference to Fig. 14 (characterization "
            "descriptor 7.4.7)."
        ),
        method_definition=(
            "Inspect the margin of basal leaves and classify it as entire (1), "
            "serrate (2) or dentate (3) with reference to Fig. 14; declare "
            "which leaves count as basal, leaf age and position, viewing "
            "magnification, whether margin teeth point forward or outward, "
            "handling of mixed margins, sample size and observer rule "
            "(characterization descriptor 7.4.7 prints only the states and "
            "figure reference)."
        ),
        procedure=(
            "Inspect the margin of declared basal leaves under declared "
            "magnification and classify it as entire (1), serrate (2) or "
            "dentate (3) using Fig. 14; declare basal-leaf selection, how "
            "serrate and dentate tooth orientation are distinguished, "
            "whether the whole margin or a sector is examined, treatment of "
            "leaves with mixed margin types, number of leaves or plants and "
            "observer replication."
        ),
        sampling_unit=(
            "basal leaves at a declared position (leaf selection, sample "
            "size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.7 prints the heading 'Basal leaf margin', states 1 entire, 2 serrate, 3 dentate, and '(See Fig. 14)' (Fig. 14 printed p.35); no definition of basal leaves, leaf age or position, magnification, tooth orientation criteria, mixed-margin rule, sample size or replication is printed; declare them.",
            "Nominal three-state scale [1,2,3]; do not rank or average codes.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from lobe incision of basal leaf (7.4.8) and basal leaf profile (7.4.6); margin type does not encode lobe depth or cross-sectional curvature.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 entire; 2 serrate; 3 dentate "
            "(characterization descriptor 7.4.7, Fig. 14, printed p.35)."
        ),
    ),
    dict(
        code="basal-leaf-lobe-incision-2004",
        label="Lobe incision of basal leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.8",
        name="Lobe incision of basal leaf",
        page="35",
        figure="Fig. 15",
        domains=["morphology"],
        scope={
            "stage": "beginning of flowering",
            "anatomy": "basal leaf (lobe incision, lower half of main stem)",
        },
        trait_definition=(
            "Lobe incision of basal leaf scored on the lower half of the main "
            "stem at beginning of flowering based on the most common state, "
            "on source states 0 absent (leaf entire), 3 weak, 5 medium or 7 "
            "strong (three or more lobes), with reference to Fig. 15 "
            "(characterization descriptor 7.4.8)."
        ),
        method_definition=(
            "At beginning of flowering inspect basal leaves on the lower half "
            "of the main stem and score lobe incision on source states 0 "
            "absent (leaf entire), 3 weak, 5 medium or 7 strong (three or "
            "more lobes) with reference to Fig. 15; declare the lower-half "
            "boundary, which leaves are graded, how the most common state is "
            "determined across leaves or plants, how lobe depth categories "
            "are separated, sample size and observer rule (characterization "
            "descriptor 7.4.8 prints only the timing, stem half, modal rule, "
            "states and figure reference)."
        ),
        procedure=(
            "At beginning of flowering inspect basal leaves on the declared "
            "lower half of the main stem and assign lobe incision as 0 absent "
            "(leaf entire), 3 weak, 5 medium or 7 strong (three or more "
            "lobes) using Fig. 15; declare how the most common state is "
            "determined (per plant or plot), how lower half is delimited, "
            "which leaf positions are inspected, how lobe number is counted, "
            "treatment of ties or mixed states, number of plants scored and "
            "observer replication."
        ),
        sampling_unit=(
            "basal leaves on the lower half of the main stem at beginning of "
            "flowering, summarised as the most common state (number of "
            "leaves or plants and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.8 prints 'Recorded on the lower half of the main stem at beginning of flowering based on the most common state. (See Fig. 15)' and states 0 absent (leaf entire), 3 weak, 5 medium, 7 strong (three or more lobes) (Fig. 15 printed p.35); no definition of lower half boundaries, leaves or plants sampled, how the most common state is computed, lobe depth thresholds for weak/medium, tie handling or observer replication is printed; declare them.",
            "Ordinal four-state source scale [0,3,5,7]; codes are ordered incision classes, not raw lobe counts or continuous depth; do not interpolate missing codes (1, 2, 4, 6), average codes without a declared ordinal treatment, or convert codes to depth measurements.",
            "Scope stage is 'beginning of flowering' and anatomy is basal leaf (lobe incision, lower half of main stem) as printed; do not substitute 50% flowering or whole-plant assessment.",
            "Distinct from basal leaf margin (7.4.7), leaf shape (7.4.5) and basal leaf profile (7.4.6); 'most common state' denotes a modal summary and must not be recorded as a mean score without declared method.",
        ],
        scale_type="ordinal",
        allowed_values=[0, 3, 5, 7],
        value_meanings=[
            "0 = Absent (leaf entire)",
            "3 = Weak",
            "5 = Medium",
            "7 = Strong (three or more lobes)",
        ],
        scale_description=(
            "Source ordinal states: 0 absent (leaf entire); 3 weak; 5 medium; "
            "7 strong (three or more lobes) (characterization descriptor "
            "7.4.8, Fig. 15 printed p.35). No intermediate codes are printed; "
            "recorded as the most common state."
        ),
    ),
    dict(
        code="basal-leaf-length-2004",
        label="Length of basal leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.9",
        name="Length of basal leaf [cm]",
        page="36",
        figure="",
        domains=["morphology"],
        scope={
            "anatomy": "basal leaf",
        },
        trait_definition=(
            "Mean length in cm of five leaves from the basal portion of the "
            "main stem (characterization descriptor 7.4.9)."
        ),
        method_definition=(
            "Measure the length in cm of five leaves from the basal portion of "
            "the main stem and record their mean as printed in descriptor "
            "7.4.9; declare the basal-portion boundary, whether the five "
            "leaves come from one plant or several plants, leaf positions "
            "and ages, length endpoints (whether petiole or lamina base is "
            "included), blade orientation or flattening, fresh or dried "
            "state, plant stage, instrument and rounding."
        ),
        procedure=(
            "Select five leaves from a declared basal portion of the main "
            "stem and measure each leaf length in cm using declared "
            "endpoints; record the mean; declare how the basal portion is "
            "delimited, whether leaves are taken from one or several plants, "
            "whether petiole or only lamina is included, treatment of curled "
            "or damaged leaves, plant stage, instrument, hydration condition "
            "and rounding."
        ),
        sampling_unit=(
            "five leaves from the basal portion of the main stem (whether "
            "from the same plant, leaf positions and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.9 prints 'Mean length of five leaves from the basal portion of the main stem'; no boundary for the basal portion, leaf positions or ages, whether five leaves come from one or multiple plants, length endpoints (petiole included or not), blade flattening, fresh or dried state, plant stage, instrument or rounding is printed; declare them.",
            "Continuous length in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from width of basal leaf (7.4.10), petiole length of basal leaf (7.4.17), middle-leaf length (7.4.11) and top-leaf length (7.4.13); do not substitute another leaf position or organ dimension.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean length in cm of five leaves from the basal portion of the "
            "main stem (characterization descriptor 7.4.9, printed p.36); "
            "continuous cm with minimum 0 and no maximum printed; basal-portion "
            "boundary, sample source, endpoints, stage and instrument "
            "unstated."
        ),
    ),
    dict(
        code="basal-leaf-width-2004",
        label="Width of basal leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.10",
        name="Width of basal leaf [cm]",
        page="36",
        figure="",
        domains=["morphology"],
        scope={
            "anatomy": "basal leaf",
        },
        trait_definition=(
            "Mean width in cm of five leaves from the basal portion of the "
            "main stem (characterization descriptor 7.4.10)."
        ),
        method_definition=(
            "Measure the width in cm of five leaves from the basal portion of "
            "the main stem and record their mean as printed in descriptor "
            "7.4.10; declare the basal-portion boundary, whether five leaves "
            "come from one or several plants, where along the blade width is "
            "measured (no widest-point wording is printed here), measurement "
            "axis, blade flattening, fresh or dried state, plant stage, "
            "instrument and rounding."
        ),
        procedure=(
            "Select five leaves from a declared basal portion of the main "
            "stem and measure each leaf width in cm perpendicular to the "
            "midrib at a declared position; record the mean; declare the "
            "basal-portion boundary, whether leaves are from one or several "
            "plants, whether width is taken at the widest point or another "
            "position, blade flattening, stage, instrument, hydration "
            "condition and rounding."
        ),
        sampling_unit=(
            "five leaves from the basal portion of the main stem (whether "
            "from the same plant, leaf positions and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.10 prints 'Mean width of five leaves from the basal portion of the main stem'; unlike 7.4.12 and 7.4.14 it does not state 'measured at the widest point', and it prints no basal-portion boundary, leaf positions, whether five leaves come from one or multiple plants, width location, blade flattening, fresh or dried state, stage, instrument or rounding; declare the width measurement position and all protocol details.",
            "Continuous width in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from length of basal leaf (7.4.9), width of middle leaf (7.4.12), width of top leaf (7.4.14) and petiole dimension descriptors; do not assume widest-point measurement from sibling descriptors without declaring it.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean width in cm of five leaves from the basal portion of the "
            "main stem (characterization descriptor 7.4.10, printed p.36); "
            "continuous cm with minimum 0 and no maximum printed; width "
            "location, basal-portion boundary, sample source, stage and "
            "instrument unstated."
        ),
    ),
    dict(
        code="middle-leaf-length-2004",
        label="Length of middle leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.11",
        name="Length of middle (mid-level/mid-height) leaf [cm]",
        page="36",
        figure="",
        domains=["morphology"],
        scope={
            "anatomy": "middle leaf",
        },
        trait_definition=(
            "Mean length in cm of five leaves from the middle portion of the "
            "main stem (characterization descriptor 7.4.11)."
        ),
        method_definition=(
            "Measure the length in cm of five leaves from the middle portion "
            "of the main stem and record their mean as printed in descriptor "
            "7.4.11; declare the middle-portion boundary, whether five leaves "
            "come from one or several plants, leaf positions, length "
            "endpoints (petiole included or not), blade flattening, fresh or "
            "dried state, plant stage, instrument and rounding."
        ),
        procedure=(
            "Select five leaves from a declared middle portion of the main "
            "stem and measure each leaf length in cm using declared "
            "endpoints; record the mean; declare how the middle portion is "
            "delimited, whether leaves come from one or several plants, "
            "whether petiole or lamina only is included, handling of curled "
            "or damaged leaves, stage, instrument, hydration condition and "
            "rounding."
        ),
        sampling_unit=(
            "five leaves from the middle portion of the main stem (whether "
            "from the same plant, leaf positions and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.11 prints 'Mean length of five leaves from the middle portion of the main stem'; the parenthetical heading equates middle, mid-level and mid-height, but no boundary for the middle portion, leaf positions or ages, whether five leaves are from one or multiple plants, length endpoints, blade flattening, fresh or dried state, stage, instrument or rounding is printed; declare them.",
            "Continuous length in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from length of basal leaf (7.4.9), length of top leaf (7.4.13) and width of middle leaf (7.4.12); do not substitute another leaf position.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean length in cm of five leaves from the middle portion of the "
            "main stem (characterization descriptor 7.4.11, printed p.36); "
            "continuous cm with minimum 0 and no maximum printed; "
            "middle-portion boundary, sample source, endpoints, stage and "
            "instrument unstated."
        ),
    ),
    dict(
        code="middle-leaf-width-2004",
        label="Width of middle leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.12",
        name="Width of middle (mid-level/mid-height) leaf [cm]",
        page="36",
        figure="",
        domains=["morphology"],
        scope={
            "anatomy": "middle leaf",
        },
        trait_definition=(
            "Mean width in cm measured at the widest point of five leaves "
            "from the middle portion of the main stem (characterization "
            "descriptor 7.4.12)."
        ),
        method_definition=(
            "Measure the width in cm at the widest point of five leaves from "
            "the middle portion of the main stem and record their mean as "
            "printed in descriptor 7.4.12; declare the middle-portion "
            "boundary, whether five leaves come from one or several plants, "
            "how widest point is identified, measurement axis perpendicular "
            "to midrib, blade flattening, fresh or dried state, plant stage, "
            "instrument and rounding."
        ),
        procedure=(
            "Select five leaves from a declared middle portion of the main "
            "stem and measure each leaf width in cm at its widest point; "
            "record the mean; declare how the middle portion is delimited, "
            "whether leaves are from one or several plants, how widest point "
            "is located and measured, blade flattening or folding, stage, "
            "instrument, hydration condition and rounding."
        ),
        sampling_unit=(
            "five leaves from the middle portion of the main stem (whether "
            "from the same plant, leaf positions and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.12 prints 'Mean width measured at the widest point of five leaves from the middle portion of the main stem'; no boundary for the middle portion, whether five leaves are from one or multiple plants, how the widest point is located, blade flattening, fresh or dried state, stage, instrument or rounding is printed; declare them.",
            "Continuous width in cm with definitional lower bound 0 and no maximum printed; the literal 'measured at the widest point' wording is preserved; the descriptor's specific mean of five leaves should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from width of basal leaf (7.4.10, no widest-point wording), width of top leaf (7.4.14) and length of middle leaf (7.4.11); do not substitute another leaf position or dimension.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean width in cm measured at the widest point of five leaves "
            "from the middle portion of the main stem (characterization "
            "descriptor 7.4.12, printed p.36); continuous cm with minimum 0 "
            "and no maximum printed; middle-portion boundary, sample source, "
            "widest-point protocol, stage and instrument unstated."
        ),
    ),
    dict(
        code="top-leaf-length-2004",
        label="Length of top leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.13",
        name="Length of top leaf [cm]",
        page="36",
        figure="",
        domains=["morphology"],
        scope={
            "anatomy": "top leaf",
        },
        trait_definition=(
            "Mean length in cm of five leaves from the top of the main stem "
            "at five cm below the apex (characterization descriptor 7.4.13)."
        ),
        method_definition=(
            "Measure the length in cm of five leaves from the top of the main "
            "stem at five cm below the apex and record their mean as printed "
            "in descriptor 7.4.13; declare whether leaves are sampled at the "
            "five-cm-below-apex position or within a top zone, whether five "
            "leaves come from one or several plants, leaf maturity, endpoints "
            "(petiole included or not), blade flattening, fresh or dried "
            "state, plant stage, instrument and rounding."
        ),
        procedure=(
            "Select five leaves from the top of the main stem at a declared "
            "position five cm below the apex and measure each leaf length in "
            "cm using declared endpoints; record the mean; declare how the "
            "five-cm position is located and whether it defines a single "
            "node or a zone, whether leaves come from one or several plants, "
            "whether petiole or lamina only is included, blade flattening, "
            "stage, instrument, hydration condition and rounding."
        ),
        sampling_unit=(
            "five leaves from the top of the main stem at five cm below the "
            "apex (whether from the same plant, leaf positions and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.13 prints 'Mean length of five leaves from the top of the main stem (five cm below the apex)'; whether 'five cm below the apex' denotes a single sampling position or a zone boundary, whether five leaves are from one or multiple plants, leaf maturity, length endpoints, blade flattening, fresh or dried state, stage, instrument or rounding is not printed; declare them and preserve the printed five-cm wording.",
            "Continuous length in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from length of basal leaf (7.4.9), length of middle leaf (7.4.11), width of top leaf (7.4.14) and plant height (7.3.1); do not substitute another leaf position or organ dimension.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean length in cm of five leaves from the top of the main stem "
            "at five cm below the apex (characterization descriptor 7.4.13, "
            "printed p.36); continuous cm with minimum 0 and no maximum "
            "printed; sample source, five-cm interpretation, endpoints, stage "
            "and instrument unstated."
        ),
    ),
    dict(
        code="top-leaf-width-2004",
        label="Width of top leaf (sesame, IPGRI descriptors)",
        descriptor="7.4.14",
        name="Width of top leaf [cm]",
        page="36",
        figure="",
        domains=["morphology"],
        scope={
            "anatomy": "top leaf",
        },
        trait_definition=(
            "Mean width in cm measured at the widest point of five leaves "
            "from the top of the main stem at five cm below the apex "
            "(characterization descriptor 7.4.14)."
        ),
        method_definition=(
            "Measure the width in cm at the widest point of five leaves from "
            "the top of the main stem at five cm below the apex and record "
            "their mean as printed in descriptor 7.4.14; declare whether "
            "five-cm-below-apex is a position or zone, whether five leaves "
            "come from one or several plants, how widest point is identified, "
            "blade flattening, fresh or dried state, plant stage, instrument "
            "and rounding."
        ),
        procedure=(
            "Select five leaves from the top of the main stem at a declared "
            "position five cm below the apex and measure each leaf width in "
            "cm at its widest point; record the mean; declare how the "
            "five-cm position is located, whether leaves come from one or "
            "several plants, how widest point is located and measured, blade "
            "flattening, stage, instrument, hydration condition and rounding."
        ),
        sampling_unit=(
            "five leaves from the top of the main stem at five cm below the "
            "apex (whether from the same plant, leaf positions and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.14 prints 'Mean width measured at the widest point of five leaves from the top of the main stem (five cm below the apex)'; whether 'five cm below the apex' denotes a single sampling position or a zone boundary, whether five leaves are from one or multiple plants, how the widest point is located, blade flattening, fresh or dried state, stage, instrument or rounding is not printed; declare them and preserve the printed five-cm and widest-point wording.",
            "Continuous width in cm with definitional lower bound 0 and no maximum printed; the descriptor's specific mean of five leaves should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from width of basal leaf (7.4.10), width of middle leaf (7.4.12), length of top leaf (7.4.13) and plant height (7.3.1); do not substitute another leaf position or dimension.",
        ],
        scale_type="continuous",
        unit="cm",
        scale_description=(
            "Mean width in cm measured at the widest point of five leaves "
            "from the top of the main stem at five cm below the apex "
            "(characterization descriptor 7.4.14, printed p.36); continuous "
            "cm with minimum 0 and no maximum printed; sample source, "
            "five-cm interpretation, widest-point protocol, stage and "
            "instrument unstated."
        ),
    ),
    dict(
        code="leaf-glands-2004",
        label="Leaf glands (sesame, IPGRI descriptors)",
        descriptor="7.4.15",
        name="Leaf glands",
        page="36",
        figure="",
        domains=["morphology"],
        scope={
            "anatomy": "leaf (glands)",
        },
        trait_definition=(
            "Leaf glands scored absent (0) or present (1) "
            "(characterization descriptor 7.4.15)."
        ),
        method_definition=(
            "Inspect leaves and score glands as absent (0) or present (1); "
            "declare leaf position and age, surface inspected, definition and "
            "minimum size or density of a gland, lighting, magnification, "
            "sample size and observer rule (characterization descriptor "
            "7.4.15 prints only the two states)."
        ),
        procedure=(
            "Inspect declared leaves under declared lighting and "
            "magnification and score glands as absent (0) or present (1); "
            "declare whether glands are assessed on lamina, veins, margins "
            "or petiole, how glands are distinguished from leaf enations, "
            "secretions or damage, number of leaves or plants scored, plant "
            "stage and observer replication."
        ),
        sampling_unit=(
            "leaves at a declared position and surface (leaf selection, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.15 prints the heading 'Leaf glands' and states 0 absent, 1 present; no definition or size threshold for a gland, leaf position or age, surface, lighting, magnification, sample size, replication or observer rule is printed; declare them.",
            "Nominal binary scale [0,1]; do not treat 0/1 as a gland count, density or severity score.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from leaf enations (7.1.1), leaf hairiness (7.4.2), leaf colour (7.4.1) and petiole hairiness (7.4.21); do not merge gland presence with enations or hairs without declared evidence.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present (characterization descriptor "
            "7.4.15, printed p.36)."
        ),
    ),
    dict(
        code="leaf-angle-main-stem-2004",
        label="Leaf angle to main stem (sesame, IPGRI descriptors)",
        descriptor="7.4.16",
        name="Leaf angle to main stem",
        page="36",
        figure="Fig. 16",
        domains=["morphology"],
        scope={
            "anatomy": "leaf angle to main stem",
        },
        trait_definition=(
            "Leaf angle to the main stem classified as acute (<90°) (1), "
            "horizontal (=90°) (2) or drooping (>90°) (3), measured on the "
            "main stem and not on branches with reference to Fig. 16 "
            "(characterization descriptor 7.4.16)."
        ),
        method_definition=(
            "Measure leaf angle on the main stem and not on branches and "
            "classify it as acute (<90°) (1), horizontal (=90°) (2) or "
            "drooping (>90°) (3) with reference to Fig. 16; declare leaf "
            "position and age, which side or leaf is measured, angle "
            "reference line (petiole/blade and stem axis), measurement "
            "instrument or visual rule, boundary handling near 90°, plant "
            "stage, sample size and observer rule (characterization "
            "descriptor 7.4.16 prints only the states, main-stem restriction "
            "and figure reference)."
        ),
        procedure=(
            "On the main stem (not branches), select leaves at a declared "
            "position and stage, measure or visually classify the angle to "
            "the stem as acute (<90°) (1), horizontal (=90°) (2) or drooping "
            "(>90°) (3) using Fig. 16; declare how the angle is defined, "
            "whether protractor or inclinometer is used, how near-90° "
            "boundaries are assigned, number of leaves or plants, whether "
            "both sides of the stem are assessed, and observer replication."
        ),
        sampling_unit=(
            "leaves on the main stem (not branches) at a declared position "
            "and stage (sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.16 prints 'Measured on the main stem and not on the branches. (See Fig. 16)' and states 1 acute (<90°), 2 horizontal (=90°), 3 drooping (>90°) (Fig. 16 printed p.36); no leaf position or age, angle reference line, instrument, near-90° boundary rule, plant stage, sample size or replication is printed; declare them.",
            "Ordinal three-class scale [1,2,3] reflecting ordered printed angle classes (<90°, =90°, >90°); do not convert codes to continuous degree values, treat the class midpoint as a measurement, or average codes unless the analysis declares an ordinal treatment; grouped threshold states are not raw angles.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Main-stem restriction is printed and must be preserved; distinct from leaf arrangement (7.4.4), stem branching (7.3.7) and petiole angle/curvature; do not measure branch leaves under this descriptor.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 2, 3],
        value_meanings=[
            "1 = Acute (<90°)",
            "2 = Horizontal (=90°)",
            "3 = Drooping (>90°)",
        ],
        scale_description=(
            "Source ordinal states: 1 acute (<90°); 2 horizontal (=90°); 3 "
            "drooping (>90°), measured on the main stem and not on branches "
            "(characterization descriptor 7.4.16, Fig. 16, printed p.36). "
            "Grouped threshold classes, not measured degrees."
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
    suffix = 185
    file_number = 185

    for trait in TRAITS:
        fig = f" + {trait['figure']}" if trait["figure"] else ""
        locator = (
            f"{CITATION}, characterization descriptor {trait['descriptor']} "
            f"{trait['name']}{fig}, printed p.{trait['page']}. "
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

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 184, report["records_candidate"]
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
        "seedling", "roots",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-039 adds ten unused 2004 sesame characterization descriptors from section 7.4 (7.4.7 Basal leaf margin; 7.4.8 Lobe incision of basal leaf; 7.4.9 Length of basal leaf [cm]; 7.4.10 Width of basal leaf [cm]; 7.4.11 Length of middle (mid-level/mid-height) leaf [cm]; 7.4.12 Width of middle (mid-level/mid-height) leaf [cm]; 7.4.13 Length of top leaf [cm]; 7.4.14 Width of top leaf [cm]; 7.4.15 Leaf glands; 7.4.16 Leaf angle to main stem) as 40 candidate records (suffixes/files 185-224); the pack now has 56 trait slugs / 224 records. Pre-existing 184 records are byte-unchanged. Existing 7.4.1-7.4.6 (including 7.4.5 leaf shape and 7.4.6 basal leaf profile) were not duplicated; section 7.4 descriptors 7.4.1-7.4.16 are now represented across PACK-EXPAND-038 and PACK-EXPAND-039, with petiole descriptors 7.4.17-7.4.22 outstanding.",
        "PACK-EXPAND-039 scale semantics: nominal scales preserve printed states: 7.4.7 [1,2,3] (entire, serrate, dentate; Fig. 14 p.35) and 7.4.15 [0,1] (absent, present). 7.4.8 Lobe incision of basal leaf is ordinal [0,3,5,7] with states 0 absent (leaf entire), 3 weak, 5 medium, 7 strong (three or more lobes) recorded as the most common state, no intermediate codes printed; do not interpolate, average codes or treat as lobe counts without declared ordinal treatment. 7.4.16 Leaf angle to main stem is ordinal [1,2,3] with printed threshold classes 1 acute (<90°), 2 horizontal (=90°), 3 drooping (>90°), measured on the main stem and not branches; grouped classes are not measured degrees and must not be converted to degree values or averaged without declared ordinal treatment. 7.4.9-7.4.14 leaf dimensions are continuous cm with minimum 0 and no maximum printed; no unit on categorical scales.",
        "PACK-EXPAND-039 methods and timing not printed/partly printed: 7.4.8 prints 'Recorded on the lower half of the main stem at beginning of flowering based on the most common state. (See Fig. 15)' (stage beginning of flowering recorded; lower-half boundary, modal computation, lobe thresholds, ties and sample rule unstated). 7.4.9 measures mean length of five leaves from the basal portion of the main stem; 7.4.10 measures mean width of five leaves from the basal portion without the widest-point wording printed for 7.4.12/7.4.14; 7.4.11 measures mean length of five leaves from the middle portion; 7.4.12 measures mean width at the widest point of five leaves from the middle portion; 7.4.13 measures mean length of five leaves from the top at five cm below the apex; 7.4.14 measures mean width at the widest point of five leaves from the top at five cm below the apex. For 7.4.9-7.4.14 no stage, portion boundaries, whether five leaves come from one or several plants, endpoints (petiole included or not), blade flattening, fresh/dried state, instrument or rounding is printed; the printed mean-of-five-leaves wording is retained and must be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession. 7.4.8 is recorded at beginning of flowering; no stage is asserted for the other nine (7.4.7 and 7.4.9-7.4.16) because none is printed (section 7 preamble notes most observations at 50% flowering unless otherwise specified). 7.4.15 prints only 0 absent/1 present with no gland definition, leaf position/surface, lighting, magnification or sample rule; 7.4.16 prints measurement on main stem not branches plus Fig. 16 (p.36) with no leaf position, angle reference, instrument, near-90° boundary rule or sample rule. Figures 14-16 were referenced by caption only at pp.35-36.",
        "PACK-EXPAND-039 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; records 145-184 (PACK-EXPAND-038) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; all 184 remain byte-unchanged. PACK-EXPAND-039 records (185-224) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-039 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (38 CO_*.xlsx workbooks; no Sesamum/sesame workbook); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-039 remaining manual descriptors not started: 7.4.17-7.4.19 petiole lengths, 7.4.20 petiole colour, 7.4.21 petiole hairiness and 7.4.22 shape of petiole hair; section 7.5 inflorescence 7.5.1 and 7.5.4-7.5.22; section 7.6 capsule descriptors other than those already encoded; 7.7.1 seed coat texture, 7.7.3 seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; sections 9-14 stress, marker and cytological descriptors.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-039 (2026-12-24) added 10 candidate sesame characterization descriptors from the 2004 manual section 7.4 (7.4.7, 7.4.8, 7.4.9, 7.4.10, 7.4.11, 7.4.12, 7.4.13, 7.4.14, 7.4.15, 7.4.16); pre-existing 184 records unchanged; sesame now has 56 trait slugs / 224 records; see reports/pack-expansion-039/."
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
        "pre_existing_metadata_note": "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-24; records 145-184 (PACK-EXPAND-038) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-24; all 184 remain byte-unchanged. PACK-EXPAND-039 records (185-224) use local_code '-2004-', source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 locators; source ipgri2004.json remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-039: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
