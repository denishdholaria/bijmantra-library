#!/usr/bin/env python3
"""PACK-EXPAND-041: sesame section 7.5 inflorescence descriptors.

Adds ten unused 2004 characterization descriptors from the sesame manual
already carried as sesame source 01:

  7.5.1   Days to flower initiation [d]
  7.5.8   Calyx tip colour
  7.5.9   Length of calyx lobe [mm]
  7.5.10  Calyx hairiness
  7.5.11  Shape of calyx hair
  7.5.12  Corolla hairiness
  7.5.13  Shape of corolla hair
  7.5.15  Interior corolla colour
  7.5.16  Corolla interior pigmentation
  7.5.17  Lower lip colour

Pre-existing 264 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 265-304, 40 new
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
RUN = "PACK-EXPAND-041 sesame inflorescence descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "1fefb4d053fc4508e1de9c4828f224a7f0488652"
MARKER = "PACK-EXPAND-041"
NAMESPACE = "bm-sesame-m030"
ID_PREFIX = "f0300001-0000-4000-8000-"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/ipgri2004.json"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
RELEASE = "2004"
TAXON = "Sesamum indicum L."
CITATION = "IPGRI Descriptors for sesame (Sesamum spp.) (2004)"

HAIR_STATES = ["0 = Glabrous (hair absent)", "3 = Weak or sparse", "5 = Medium", "7 = Strong or profuse"]

TRAITS = [
    dict(
        code="days-to-flower-initiation-2004",
        label="Days to flower initiation (sesame, IPGRI descriptors)",
        descriptor="7.5.1",
        name="Days to flower initiation [d]",
        page="37",
        figure="",
        figure_note="",
        domains=["phenology"],
        scope={},
        trait_definition=(
            "Number of days from sowing or first irrigation to first flower "
            "initiation, printed in days [d] (characterization descriptor "
            "7.5.1)."
        ),
        method_definition=(
            "Record the number of days from sowing or first irrigation to "
            "first flower initiation as printed in descriptor 7.5.1; declare "
            "whether day zero is sowing or first irrigation, how first flower "
            "initiation is identified, which plants, row or plot are observed, "
            "observation frequency and time of day, whether the value is per "
            "plant, plot or accession, averaging basis, calendar convention "
            "and observer rule."
        ),
        procedure=(
            "Declare the day-zero origin (sowing or first irrigation), observe "
            "the declared plants, row or plot at declared intervals until "
            "first flower initiation, count elapsed days and record the value; "
            "declare how first flower initiation is recognized, sampling "
            "frame, observation frequency, whether counts are per plant, plot "
            "or accession and averaged, and observer replication."
        ),
        sampling_unit=(
            "declared plants, row or plot observed from sowing or first "
            "irrigation to first flower initiation (sample size and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.1 prints 'Days to flower initiation [d]' and 'Number of days from sowing or first irrigation to first flower initiation'; no definition of first flower initiation, sampling row or plants, observation frequency or time, per-plant versus plot or accession count, averaging basis or observer rule is printed; declare them.",
            "Continuous days with definitional lower bound 0 and no maximum printed; unit is recorded as 'days' although the printed symbol is [d], following existing sesame 7.5.2 days conventions; preserve the dual sowing/first-irrigation day-zero origin and do not silently choose one.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified and quantitative descriptors record the mean of at least five measurements per accession; the descriptor's event is first flower initiation and no separate stage key is asserted, so declare the actual observation protocol and reconcile quantitative sampling with the preamble default.",
            "Distinct from days to 50% flowering (7.5.2), number of nodes to first flower (7.5.6), flowers per leaf axil (7.5.3) and plant height at flower initiation (7.3.1); do not substitute a 50% flowering date, node count or height measurement.",
        ],
        scale_type="continuous",
        unit="days",
        scale_description=(
            "Number of days from sowing or first irrigation to first flower "
            "initiation (characterization descriptor 7.5.1, printed p.37; "
            "printed unit [d]); continuous days with minimum 0 and no maximum "
            "printed; day-zero origin, first-flower-initiation definition, "
            "sampling frame, observation timing and averaging unstated."
        ),
    ),
    dict(
        code="calyx-tip-colour-2004",
        label="Calyx tip colour (sesame, IPGRI descriptors)",
        descriptor="7.5.8",
        name="Calyx tip colour",
        page="38",
        figure="",
        figure_note="",
        domains=["reproductive", "quality"],
        scope={
            "anatomy": "calyx (tip, colour)",
        },
        trait_definition=(
            "Calyx tip colour classified as green (1), purple (2) or other "
            "(99, specified in descriptor 7.8 Remarks) (characterization "
            "descriptor 7.5.8)."
        ),
        method_definition=(
            "Observe the calyx tip and classify colour as 1 green, 2 purple or "
            "99 other (specify in descriptor 7.8 Remarks); declare how the "
            "calyx tip is delimited, flower position and age, plant stage, "
            "lighting, colour chart or reference, how purple is distinguished "
            "from green, sample size and observer rule (characterization "
            "descriptor 7.5.8 prints only the three states)."
        ),
        procedure=(
            "Select flowers at a declared position and stage, inspect the "
            "declared calyx tip region under declared lighting, classify as 1 "
            "green, 2 purple or 99 other, and for 99 record the observed "
            "colour in descriptor 7.8 Remarks; declare the tip boundary, "
            "colour reference, number of flowers or plants scored and observer "
            "replication."
        ),
        sampling_unit=(
            "calyx tips of flowers at a declared position and stage (flower "
            "selection, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.8 prints 'Calyx tip colour' and states 1 green, 2 purple, 99 other (specify in descriptor 7.8 Remarks); no definition or boundary for calyx tip, flower position or age, plant stage, lighting, colour chart or reference, colour threshold between green and purple, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,99]; 99 is an other category and not a quantity; do not rank or average codes and do not treat codes as colour measurements.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from exterior corolla colour (7.5.14), interior corolla colour (7.5.15), lower lip colour (7.5.17), calyx lobe length (7.5.9), calyx hairiness (7.5.10) and shape of calyx hair (7.5.11); record the calyx tip colour only.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 99],
        scale_description=(
            "Source states: 1 green; 2 purple; 99 other (specify in descriptor "
            "7.8 Remarks) (characterization descriptor 7.5.8, printed p.38)."
        ),
    ),
    dict(
        code="calyx-lobe-length-2004",
        label="Length of calyx lobe (sesame, IPGRI descriptors)",
        descriptor="7.5.9",
        name="Length of calyx lobe [mm]",
        page="39",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "calyx lobe",
        },
        trait_definition=(
            "Average length in mm of the calyx lobe across five fully "
            "developed flowers (characterization descriptor 7.5.9)."
        ),
        method_definition=(
            "Measure calyx lobe length in mm on five fully developed flowers "
            "and record their average as printed in descriptor 7.5.9; declare "
            "what counts as fully developed, flower position and age, whether "
            "flowers come from one or several plants, calyx lobe endpoints "
            "(base to tip), which lobe is measured if unequal, whether the "
            "calyx tube is included, fresh or dried state, plant stage, "
            "instrument and rounding."
        ),
        procedure=(
            "Select five fully developed flowers at declared positions and "
            "stage and measure each calyx lobe length in mm using declared "
            "endpoints; record the average; declare how fully developed is "
            "defined, which calyx lobe is measured when unequal, flower source, "
            "endpoints, whether calyx tube is included, treatment of damaged "
            "or split lobes, stage, instrument, hydration condition and "
            "rounding."
        ),
        sampling_unit=(
            "five fully developed flowers at a declared position and stage "
            "(whether from one or several plants, sample size and replication "
            "unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.9 prints 'Length of calyx lobe [mm]' and 'Average of five fully developed flowers'; no definition of fully developed, flower position or age, whether five flowers come from one or multiple plants, calyx lobe endpoints or which lobe if unequal, whether calyx tube is included, fresh or dried state, plant stage, instrument or rounding is printed; declare them.",
            "Continuous length in mm with definitional lower bound 0 and no maximum printed; the descriptor's specific average of five fully developed flowers is retained and should be reconciled explicitly with the section 7 preamble's mean of at least five measurements per accession in the study protocol.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from corolla length (7.5.7), length of the longest lip (7.5.18), calyx tip colour (7.5.8), calyx hairiness (7.5.10) and shape of calyx hair (7.5.11); do not substitute another floral dimension or unit.",
        ],
        scale_type="continuous",
        unit="mm",
        scale_description=(
            "Average calyx lobe length in mm of five fully developed flowers "
            "(characterization descriptor 7.5.9, printed p.39); continuous mm "
            "with minimum 0 and no maximum printed; fully-developed definition, "
            "flower position, lobe endpoints, sample source, stage and "
            "instrument unstated."
        ),
    ),
    dict(
        code="calyx-hairiness-2004",
        label="Calyx hairiness (sesame, IPGRI descriptors)",
        descriptor="7.5.10",
        name="Calyx hairiness",
        page="39",
        figure="Fig. 6 and Fig. 10",
        figure_note=" (Fig. 6 printed p.31; Fig. 10 printed p.33)",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "calyx (hairiness)",
        },
        trait_definition=(
            "Calyx hairiness scored on source states 0 glabrous (hair absent), "
            "3 weak or sparse, 5 medium or 7 strong or profuse with reference "
            "to Fig. 6 and Fig. 10 (characterization descriptor 7.5.10)."
        ),
        method_definition=(
            "Inspect the calyx and score hairiness on source states 0 glabrous "
            "(hair absent), 3 weak or sparse, 5 medium or 7 strong or profuse "
            "with reference to Fig. 6 and Fig. 10; declare flower position and "
            "age, plant stage, lighting, magnification, calyx region "
            "evaluated, density thresholds, sample size and observer rule "
            "(characterization descriptor 7.5.10 prints only the states and "
            "figure references)."
        ),
        procedure=(
            "Inspect declared calyx regions of flowers at a declared position "
            "and stage under declared lighting and magnification and score "
            "hairiness as 0 glabrous (hair absent), 3 weak or sparse, 5 medium "
            "or 7 strong or profuse using Fig. 6 and Fig. 10; declare calyx "
            "region, how density classes are separated, number of flowers or "
            "plants scored and observer replication."
        ),
        sampling_unit=(
            "calyces of flowers at a declared position and stage (region, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.10 prints 'Calyx hairiness', '(See Fig. 6 and 10)', and states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse (Fig. 6 printed p.31; Fig. 10 printed p.33; heading printed p.39); no flower position or age, plant stage, lighting, magnification, calyx region, density thresholds, sample size or replication is printed; declare them.",
            "Ordinal four-state source scale [0,3,5,7]; codes are not hair counts or densities; do not interpolate missing codes (1, 2, 4, 6), convert to density without calibration, or average codes unless the analysis declares an ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from corolla hairiness (7.5.12), shape of calyx hair (7.5.11), shape of corolla hair (7.5.13), leaf hairiness (7.4.2), stem hairiness (7.3.3) and petiole hairiness (7.4.21); do not merge organ or amount/shape records.",
        ],
        scale_type="ordinal",
        allowed_values=[0, 3, 5, 7],
        value_meanings=HAIR_STATES,
        scale_description=(
            "Source ordinal states: 0 glabrous (hair absent); 3 weak or sparse; "
            "5 medium; 7 strong or profuse (characterization descriptor 7.5.10; "
            "Fig. 6 printed p.31, Fig. 10 printed p.33, heading printed p.39). "
            "No intermediate codes are printed."
        ),
    ),
    dict(
        code="calyx-hair-shape-2004",
        label="Shape of calyx hair (sesame, IPGRI descriptors)",
        descriptor="7.5.11",
        name="Shape of calyx hair",
        page="39",
        figure="Fig. 7",
        figure_note=" (Fig. 7 printed p.31)",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "calyx (hair)",
        },
        trait_definition=(
            "Shape of calyx hair classified as short and straight (1), medium "
            "and straight (2) or long and bent (3) with reference to Fig. 7 "
            "(characterization descriptor 7.5.11)."
        ),
        method_definition=(
            "Inspect calyx hairs and classify shape as short and straight (1), "
            "medium and straight (2) or long and bent (3) with reference to "
            "Fig. 7; declare flower position and age, plant stage, calyx "
            "region, magnification, length thresholds, definition of bent, "
            "sample size and observer rule (characterization descriptor 7.5.11 "
            "prints only the states and figure reference)."
        ),
        procedure=(
            "Inspect hairs on declared calyx regions under declared "
            "magnification and classify shape as short and straight (1), "
            "medium and straight (2) or long and bent (3) using Fig. 7; "
            "declare calyx region, length thresholds for short, medium and "
            "long, how bent is defined, number of calyces or hairs scored and "
            "observer replication."
        ),
        sampling_unit=(
            "calyx hairs at a declared flower position and stage (region, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.11 prints 'Shape of calyx hair', states 1 short and straight, 2 medium and straight, 3 long and bent, and '(See Fig. 7)' (Fig. 7 printed p.31; heading printed p.39); no flower position or age, plant stage, calyx region, magnification, length thresholds, definition of bent, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not treat codes as length measurements or average them. The heading 'Shape of calyx hair' is distinct from leaf hair shape (7.4.3), stem hair shape (7.3.4), petiole hair shape (7.4.22) and shape of corolla hair (7.5.13).",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from calyx hairiness (7.5.10), which scores amount rather than shape; do not merge amount and shape or organ records.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 short and straight; 2 medium and straight; 3 "
            "long and bent (characterization descriptor 7.5.11, Fig. 7 printed "
            "p.31, heading printed p.39)."
        ),
    ),
    dict(
        code="corolla-hairiness-2004",
        label="Corolla hairiness (sesame, IPGRI descriptors)",
        descriptor="7.5.12",
        name="Corolla hairiness",
        page="39",
        figure="Fig. 6 and Fig. 10",
        figure_note=" (Fig. 6 printed p.31; Fig. 10 printed p.33)",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "corolla (hairiness)",
        },
        trait_definition=(
            "Corolla hairiness scored on source states 0 glabrous (hair "
            "absent), 3 weak or sparse, 5 medium or 7 strong or profuse with "
            "reference to Fig. 6 and Fig. 10 and printed cross-reference (4.2.8) "
            "(characterization descriptor 7.5.12)."
        ),
        method_definition=(
            "Inspect the corolla and score hairiness on source states 0 "
            "glabrous (hair absent), 3 weak or sparse, 5 medium or 7 strong or "
            "profuse with reference to Fig. 6 and Fig. 10; declare flower "
            "position and age, plant stage, corolla region or surface, "
            "lighting, magnification, density thresholds, sample size and "
            "observer rule (characterization descriptor 7.5.12 prints only the "
            "states, printed cross-reference (4.2.8) and figure references)."
        ),
        procedure=(
            "Inspect declared corolla regions of flowers at a declared "
            "position and stage under declared lighting and magnification and "
            "score hairiness as 0 glabrous (hair absent), 3 weak or sparse, 5 "
            "medium or 7 strong or profuse using Fig. 6 and Fig. 10; declare "
            "corolla region or surface, how density classes are separated, "
            "number of flowers or plants scored and observer replication."
        ),
        sampling_unit=(
            "corollas of flowers at a declared position and stage (region, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.12 prints 'Corolla hairiness', printed cross-reference '(4.2.8)', '(See Fig. 6 and 10)', and states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse (Fig. 6 printed p.31; Fig. 10 printed p.33; heading printed p.39); no flower position or age, plant stage, corolla region or surface, lighting, magnification, density thresholds, sample size or replication is printed; declare them. The printed cross-reference (4.2.8) is retained as printed only and not interpreted.",
            "Ordinal four-state source scale [0,3,5,7]; codes are not hair counts or densities; do not interpolate missing codes (1, 2, 4, 6), convert to density without calibration, or average codes unless the analysis declares an ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from calyx hairiness (7.5.10), shape of corolla hair (7.5.13), shape of calyx hair (7.5.11), leaf hairiness (7.4.2), stem hairiness (7.3.3) and petiole hairiness (7.4.21); do not merge organ or amount/shape records.",
        ],
        scale_type="ordinal",
        allowed_values=[0, 3, 5, 7],
        value_meanings=HAIR_STATES,
        scale_description=(
            "Source ordinal states: 0 glabrous (hair absent); 3 weak or sparse; "
            "5 medium; 7 strong or profuse (characterization descriptor 7.5.12; "
            "Fig. 6 printed p.31, Fig. 10 printed p.33, heading printed p.39). "
            "No intermediate codes are printed."
        ),
    ),
    dict(
        code="corolla-hair-shape-2004",
        label="Shape of corolla hair (sesame, IPGRI descriptors)",
        descriptor="7.5.13",
        name="Shape of corolla hair",
        page="39",
        figure="Fig. 7",
        figure_note=" (Fig. 7 printed p.31)",
        domains=["morphology", "reproductive"],
        scope={
            "anatomy": "corolla (hair)",
        },
        trait_definition=(
            "Shape of corolla hair classified as short and straight (1), "
            "medium and straight (2) or long and bent (3) with reference to "
            "Fig. 7 (characterization descriptor 7.5.13)."
        ),
        method_definition=(
            "Inspect corolla hairs and classify shape as short and straight "
            "(1), medium and straight (2) or long and bent (3) with reference "
            "to Fig. 7; declare flower position and age, plant stage, corolla "
            "region or surface, magnification, length thresholds, definition "
            "of bent, sample size and observer rule (characterization "
            "descriptor 7.5.13 prints only the states and figure reference)."
        ),
        procedure=(
            "Inspect hairs on declared corolla regions under declared "
            "magnification and classify shape as short and straight (1), "
            "medium and straight (2) or long and bent (3) using Fig. 7; "
            "declare corolla region or surface, length thresholds for short, "
            "medium and long, how bent is defined, number of corollas or hairs "
            "scored and observer replication."
        ),
        sampling_unit=(
            "corolla hairs at a declared flower position and stage (region, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.13 prints 'Shape of corolla hair', states 1 short and straight, 2 medium and straight, 3 long and bent, and '(See Fig. 7)' (Fig. 7 printed p.31; heading printed p.39); no flower position or age, plant stage, corolla region or surface, magnification, length thresholds, definition of bent, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not treat codes as length measurements or average them. The heading 'Shape of corolla hair' is distinct from leaf hair shape (7.4.3), stem hair shape (7.3.4), petiole hair shape (7.4.22) and shape of calyx hair (7.5.11).",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from corolla hairiness (7.5.12), which scores amount rather than shape; do not merge amount and shape or organ records.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 short and straight; 2 medium and straight; 3 "
            "long and bent (characterization descriptor 7.5.13, Fig. 7 printed "
            "p.31, heading printed p.39)."
        ),
    ),
    dict(
        code="interior-corolla-colour-2004",
        label="Interior corolla colour (sesame, IPGRI descriptors)",
        descriptor="7.5.15",
        name="Interior corolla colour",
        page="40",
        figure="",
        figure_note="",
        domains=["reproductive", "quality"],
        scope={
            "anatomy": "corolla (interior, colour)",
        },
        trait_definition=(
            "Interior corolla colour classified as 1 white, 2 white with pink "
            "shading, 3 white with deep pink shading, 4 pink, 5 light violet, "
            "6 dark violet, 7 purple, 8 red, 9 light maroon or 99 other "
            "(specify in descriptor 7.8 Remarks) (characterization descriptor "
            "7.5.15)."
        ),
        method_definition=(
            "Observe the interior corolla surface and classify colour as 1 "
            "white, 2 white with pink shading, 3 white with deep pink shading, "
            "4 pink, 5 light violet, 6 dark violet, 7 purple, 8 red, 9 light "
            "maroon or 99 other (specify in descriptor 7.8 Remarks); declare "
            "flower position and age, plant stage, interior surface or region "
            "observed, lighting, colour chart or reference, how shading and "
            "colour boundaries are judged, sample size and observer rule "
            "(characterization descriptor 7.5.15 prints only the states)."
        ),
        procedure=(
            "Select flowers at declared positions and stage, view the declared "
            "interior corolla region under declared lighting, classify colour "
            "among states 1-9 or 99 other, and for 99 record the observed "
            "colour in descriptor 7.8 Remarks; declare the interior region, "
            "colour reference, number of flowers or plants scored and observer "
            "replication."
        ),
        sampling_unit=(
            "interior corolla surfaces of flowers at a declared position and "
            "stage (region, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.15 prints 'Interior corolla colour' and states 1 white, 2 white with pink shading, 3 white with deep pink shading, 4 pink, 5 light violet, 6 dark violet, 7 purple, 8 red, 9 light maroon, 99 other (specify in descriptor 7.8 Remarks); no flower position or age, plant stage, interior region, lighting, colour chart or reference, colour or shading threshold, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3,4,5,6,7,8,9,99]; 99 is an other category and not a quantity; do not rank or average codes and do not treat codes as measured colours.",
            "State 9 is light maroon for interior corolla colour, whereas exterior corolla colour (7.5.14) prints 9 maroon; do not copy exterior states into the interior descriptor and do not interchange the two scales.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from exterior corolla colour (7.5.14), lower lip colour (7.5.17), corolla interior pigmentation (7.5.16), calyx tip colour (7.5.8) and leaf or petiole colours; record the interior corolla colour only.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4, 5, 6, 7, 8, 9, 99],
        scale_description=(
            "Source states: 1 white; 2 white with pink shading; 3 white with "
            "deep pink shading; 4 pink; 5 light violet; 6 dark violet; "
            "7 purple; 8 red; 9 light maroon; 99 other (specify in descriptor "
            "7.8 Remarks) (characterization descriptor 7.5.15, printed p.40); "
            "state 9 is light maroon, unlike exterior corolla colour 7.5.14 "
            "state 9 maroon."
        ),
    ),
    dict(
        code="corolla-interior-pigmentation-2004",
        label="Corolla interior pigmentation (sesame, IPGRI descriptors)",
        descriptor="7.5.16",
        name="Corolla interior pigmentation",
        page="40",
        figure="",
        figure_note="",
        domains=["reproductive", "quality"],
        scope={
            "anatomy": "corolla (interior, pigmentation)",
        },
        trait_definition=(
            "Corolla interior pigmentation classified as 0 absent, 1 pigmented "
            "throughout, 2 pigmentation along the lip region of corolla tube, "
            "3 pigmentation in the supra foveolate region, 4 pigmentation in "
            "the infra foveolate region or 99 other (specify in descriptor 7.8 "
            "Remarks), with source note dark violet/purple/red flakes "
            "(characterization descriptor 7.5.16)."
        ),
        method_definition=(
            "Inspect the interior corolla surface for dark violet, purple or "
            "red flakes and classify pigmentation as 0 absent, 1 pigmented "
            "throughout, 2 pigmentation along the lip region of corolla tube, "
            "3 pigmentation in the supra foveolate region, 4 pigmentation in "
            "the infra foveolate region or 99 other (specify in descriptor 7.8 "
            "Remarks); declare flower position and age, plant stage, "
            "definitions of lip region and supra and infra foveolate regions, "
            "lighting, colour reference, flake threshold, sample size and "
            "observer rule (characterization descriptor 7.5.16 prints only the "
            "state list and source note)."
        ),
        procedure=(
            "Select flowers at declared positions and stage, inspect the "
            "declared interior corolla regions under declared lighting, and "
            "classify pigmentation as 0-4 or 99 other; for 99 record "
            "observations in descriptor 7.8 Remarks; declare the lip and supra "
            "and infra foveolate boundaries, flake colour reference and size "
            "threshold, number of flowers or plants scored and observer "
            "replication."
        ),
        sampling_unit=(
            "interior corolla surfaces of flowers at a declared position and "
            "stage (region, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.16 prints 'Corolla interior pigmentation', source note '(Dark violet/purple/red flakes)', and states 0 absent, 1 pigmented throughout, 2 pigmentation along the lip region of corolla tube, 3 pigmentation in the supra foveolate region, 4 pigmentation in the infra foveolate region, 99 other (specify in descriptor 7.8 Remarks); no flower position or age, plant stage, definitions of lip or supra and infra foveolate regions, lighting, colour reference, flake size or density threshold, sample size or replication is printed; declare them.",
            "Nominal scale [0,1,2,3,4,99]: states 1-4 are pattern or location categories, not an ordered severity scale; 0 is absent and 99 is other, not a quantity; do not rank, average or interpolate codes.",
            "Descriptor 7.5.19 later defines foveola as a small V or W shaped depression in the interior middle of the corolla below the lower lip, but descriptor 7.5.16 itself prints no anatomical definition of the lip or supra and infra foveolate regions; declare the anatomical reference used and do not assume undocumented boundaries.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from exterior corolla colour (7.5.14), interior corolla colour (7.5.15), lower lip colour (7.5.17) and absence/presence of foveola (7.5.19); do not merge pigmentation pattern with background corolla colour or foveola presence.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1, 2, 3, 4, 99],
        scale_description=(
            "Source states: 0 absent; 1 pigmented throughout; 2 pigmentation "
            "along the lip region of corolla tube; 3 pigmentation in the supra "
            "foveolate region; 4 pigmentation in the infra foveolate region; "
            "99 other (specify in descriptor 7.8 Remarks); source note "
            "'(Dark violet/purple/red flakes)' (characterization descriptor "
            "7.5.16, printed p.40). Pattern and location categories, not "
            "ordered severity."
        ),
    ),
    dict(
        code="lower-lip-colour-2004",
        label="Lower lip colour (sesame, IPGRI descriptors)",
        descriptor="7.5.17",
        name="Lower lip colour",
        page="40",
        figure="",
        figure_note="",
        domains=["reproductive", "quality"],
        scope={
            "anatomy": "corolla lower lip (colour)",
        },
        trait_definition=(
            "Lower lip colour classified as 0 colourless or 1 coloured, with "
            "printed cross-reference (4.2.3) (characterization descriptor "
            "7.5.17)."
        ),
        method_definition=(
            "Observe the lower lip and classify colour as 0 colourless or 1 "
            "coloured; declare how the lower lip is delimited, flower position "
            "and age, plant stage, lighting, colour reference, threshold for "
            "coloured versus colourless, sample size and observer rule "
            "(characterization descriptor 7.5.17 prints only the states and "
            "printed cross-reference (4.2.3))."
        ),
        procedure=(
            "Select flowers at declared positions and stage, inspect the "
            "declared lower lip region under declared lighting, and classify "
            "as 0 colourless or 1 coloured; declare lower lip boundaries, "
            "colour reference, number of flowers or plants scored and observer "
            "replication."
        ),
        sampling_unit=(
            "lower lips of flowers at a declared position and stage (region, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.17 prints 'Lower lip colour', printed cross-reference '(4.2.3)', and states 0 colourless, 1 coloured; no definition or boundary of lower lip, flower position or age, plant stage, lighting, colour reference, threshold for coloured versus colourless, sample size or replication is printed; declare them. The printed cross-reference (4.2.3) is retained as printed only and not interpreted.",
            "Nominal binary scale [0,1]; 0 and 1 are colour class codes, not quantities; do not rank, average or treat as pigmentation intensity without a declared extension.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from exterior corolla colour (7.5.14), interior corolla colour (7.5.15), corolla interior pigmentation (7.5.16), calyx tip colour (7.5.8) and petiole or leaf colours; record the lower lip colour class only.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 colourless; 1 coloured (characterization "
            "descriptor 7.5.17, printed p.40); printed cross-reference (4.2.3)."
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
    assert len(manifest["record_files"]) == 264, len(manifest["record_files"])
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
    suffix = 265
    file_number = 265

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

    assert suffix == 305 and file_number == 305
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
    assert report["records_candidate"] == 264, report["records_candidate"]
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
        "seedling", "roots",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-041 adds ten unused 2004 sesame characterization descriptors from section 7.5 (7.5.1 Days to flower initiation [d]; 7.5.8 Calyx tip colour; 7.5.9 Length of calyx lobe [mm]; 7.5.10 Calyx hairiness; 7.5.11 Shape of calyx hair; 7.5.12 Corolla hairiness; 7.5.13 Shape of corolla hair; 7.5.15 Interior corolla colour; 7.5.16 Corolla interior pigmentation; 7.5.17 Lower lip colour) as 40 candidate records (suffixes/files 265-304); the pack now has 76 trait slugs / 304 records. Pre-existing 264 records are byte-unchanged. Descriptors 7.5.1 and 7.5.8-7.5.17 fill the next remaining section 7.5 inflorescence gaps after 7.5.2-7.5.7 and 7.5.14 were encoded in earlier missions (Mission 030, PACK-EXPAND-007 and PACK-EXPAND-040); 7.5.18-7.5.22 remain outstanding.",
        "PACK-EXPAND-041 scale semantics: nominal scales preserve printed states: 7.5.8 calyx tip colour [1,2,99] (green, purple, 99 other in descriptor 7.8 Remarks); 7.5.11 shape of calyx hair and 7.5.13 shape of corolla hair [1,2,3] (short and straight, medium and straight, long and bent); 7.5.15 interior corolla colour [1,2,3,4,5,6,7,8,9,99] (white, white with pink shading, white with deep pink shading, pink, light violet, dark violet, purple, red, light maroon, 99 other in descriptor 7.8 Remarks; state 9 is light maroon, unlike exterior corolla colour 7.5.14 state 9 maroon); 7.5.16 corolla interior pigmentation [0,1,2,3,4,99] (absent, pigmented throughout, along lip region of corolla tube, supra foveolate region, infra foveolate region, 99 other in descriptor 7.8 Remarks; pattern/location categories, not ordered severity); 7.5.17 lower lip colour [0,1] (colourless, coloured). Ordinal 7.5.10 calyx hairiness and 7.5.12 corolla hairiness [0,3,5,7] (glabrous, weak or sparse, medium, strong or profuse; no intermediate codes). Continuous 7.5.1 days to flower initiation in days (printed [d]) and 7.5.9 calyx lobe length in mm, each with minimum 0 and no maximum printed. No unit on categorical scales; do not interpolate, average codes or treat ordinal codes as counts without declared ordinal treatment; 99 is an other category not a quantity.",
        "PACK-EXPAND-041 methods and timing not printed/partly printed: 7.5.1 prints 'Number of days from sowing or first irrigation to first flower initiation' with no definition of first flower initiation, sampling row/plants, observation timing or averaging; 7.5.9 prints 'Average of five fully developed flowers' with no definition of fully developed, flower position/age, source plant count, calyx lobe endpoints, fresh/dried state, stage, instrument or rounding; the printed mean of five must be reconciled with the section 7 preamble's mean of at least five measurements per accession (also disclosed for 7.5.1). 7.5.8 prints only three calyx tip colour states with no tip boundary, lighting, colour reference or sampling. 7.5.10 and 7.5.12 print '(See Fig. 6 and 10)' (Fig. 6 p.31, Fig. 10 p.33) and 7.5.11 and 7.5.13 print '(See Fig. 7)' (Fig. 7 p.31), with no stage, flower position/age, organ region, lighting, magnification, density thresholds, length thresholds or definition of bent. 7.5.12 also prints printed cross-reference (4.2.8) and 7.5.17 prints printed cross-reference (4.2.3), both retained as printed only. 7.5.15 prints only the interior colour states with no interior region, lighting, colour reference or sampling; 7.5.16 prints '(Dark violet/purple/red flakes)' and states 0-4/99 with no lighting, colour reference, definition of lip or supra/infra foveolate regions, flake threshold or sampling; 7.5.17 prints only 0 colourless/1 coloured with no definition of lower lip, coloured threshold, lighting, colour reference or sampling. No stage is asserted for any of the ten 041 descriptors because none is printed.",
        "PACK-EXPAND-041 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039) and 225-264 (PACK-EXPAND-040) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; all 264 remain byte-unchanged. PACK-EXPAND-041 records (265-304) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-041 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (38 CO_*.xlsx workbooks; no Sesamum/sesame workbook); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-041 remaining manual descriptors not started: 7.5.18 length of the longest lip, 7.5.19 absence/presence of foveola, 7.5.20 anther filament colour, 7.5.21 anther connective tip gland and 7.5.22 style length; section 7.6 capsule descriptors other than those already encoded; 7.7.1 seed coat texture, 7.7.3 seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; sections 9-14 stress, marker and cytological descriptors.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-041 (2026-12-24) added 10 candidate sesame characterization descriptors from the 2004 manual section 7.5 (7.5.1, 7.5.8, 7.5.9, 7.5.10, 7.5.11, 7.5.12, 7.5.13, 7.5.15, 7.5.16, 7.5.17); pre-existing 264 records unchanged; sesame now has 76 trait slugs / 304 records; see reports/pack-expansion-041/."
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
        "before_distinct_trait_slugs": 66,
        "before_trait_records": 66,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 76,
        "after_trait_records": 76,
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
        "pre_existing_metadata_note": "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039) and 225-264 (PACK-EXPAND-040) use full SHA-256 locators, source_release '2004', accessed_date 2026-12-24 and local_code token '-2004-'; all 264 remain byte-unchanged. PACK-EXPAND-041 records (265-304) use local_code '-2004-', source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 locators; source ipgri2004.json remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-041: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
