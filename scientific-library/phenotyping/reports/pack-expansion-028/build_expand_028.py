#!/usr/bin/env python3
"""PACK-EXPAND-028: remaining strawberry flower and fruit traits.

Adds the final 16 unused characteristics from the existing strawberry source 01
(UPOV TG/22/11 Strawberry, 2023-08-31), completing all 44 Table of
Characteristics:

  21  Flower: size of calyx in relation to corolla
  22  Flower: stamen
  23  Petal: shape
  24  Petal: ratio length/width
  25  Petal: color of upper side
  29  Fruit: position of maximum width
  30  Fruit: shape of apex
  31  Fruit: shape at calyx end
  33  Fruit: width of band without achenes
  34  Fruit: position of achenes
  36  Fruit: density of achenes
  37  Fruit: position of calyx attachment
  38  Fruit: attitude of sepals
  39  Fruit: diameter of calyx in relation to diameter of fruit
  41  Fruit: color of core
  44  Flowering runners

Pre-existing 112 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 113-176, 64 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "strawberry" / "0.1.0"
RUN = "PACK-EXPAND-028 remaining strawberry flower and fruit descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "b2e2aeb467035f951204e32076641c730a159b1d"
MARKER = "PACK-EXPAND-028"
NAMESPACE = "bm-strawberry-wave3"
ID_PREFIX = "c3720001-0000-4000-8000-"
SOURCE_ID = "c3720000-0000-4000-8000-000000000001"
SHA = "f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f"
RELEASE = "TG/22/11 (2023-08-31)"
CITATION = "UPOV TG/22/11 Strawberry (2023-08-31)"
TAXON = "Fragaria × ananassa (Duchesne ex Weston) Duchesne ex Rozier"


def scale_description(states, values=None):
    values = list(values) if values is not None else list(range(1, len(states) + 1))
    return "UPOV states: " + "; ".join(
        f"{value} {state}" for value, state in zip(values, states)
    ) + "."


TRAITS = [
    dict(
        code="flower-calyx-size-relative-corolla-upov22",
        label="Flower size of calyx in relation to corolla (strawberry, UPOV TG/22 char. 21)",
        characteristic="21",
        name="Flower: size of calyx in relation to corolla",
        table_page="13",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(b)"],
        stage_text="key (b)",
        explanation="Ad. 21 printed p.24",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "full flower",
            "anatomy": "flower (calyx in relation to corolla)",
        },
        trait_definition=(
            "Size of the calyx in relation to the corolla in UPOV states "
            "smaller, same size or larger (UPOV characteristic 21, QN)."
        ),
        method_definition=(
            "In full flower (key (b)), on non-terminal flowers (first flush "
            "for remontant varieties), classify the size of the calyx in "
            "relation to the corolla into UPOV states 1 smaller, 2 same size "
            "or 3 larger (TG characteristic 21; Ad. 21 printed p.24)."
        ),
        procedure=(
            "In full flower (key (b)), observe non-terminal flowers, using the "
            "first flush for remontant varieties, against Ad. 21 (printed "
            "p.24) and assign state 1 smaller, 2 same size or 3 larger."
        ),
        sampling_unit="flowers in full flower, non-terminal (VG, key (b))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert to calyx or corolla measurements, area ratios or dimensions without a declared measurement.",
            "Key (b) printed in Explanations 8.1 p.20 directs observations in full flower, excluding the terminal flower, and on the first flush of flowers for remontant varieties; char. 21 is asterisked (*) in the Table of Characteristics and Ad. 21 printed p.24 diagrams the three relations. Declare flower position, sample number, viewing conditions and scoring basis.",
            "Keep distinct from flower diameter (characteristic 19), petal arrangement (characteristic 20) and fruit calyx diameter in relation to fruit diameter (characteristic 39).",
        ],
        scale_type="ordinal",
        states=["smaller", "same size", "larger"],
    ),
    dict(
        code="flower-stamen-presence-upov22",
        label="Flower stamen (strawberry, UPOV TG/22 char. 22)",
        characteristic="22",
        name="Flower: stamen",
        table_page="13",
        upov_type="QL",
        assessment="VG",
        plus=False,
        keys=["(b)"],
        stage_text="key (b)",
        explanation="no Ad. 22 printed",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "full flower",
            "anatomy": "flower (stamen/anthers)",
        },
        trait_definition=(
            "Presence of the stamen in the flower, encoded from UPOV QL states "
            "absent (1) or present (9) (UPOV characteristic 22, QL; notes 1/9 "
            "as printed)."
        ),
        method_definition=(
            "In full flower (key (b)), on non-terminal flowers (first flush "
            "for remontant varieties), classify presence of the stamen into "
            "UPOV QL states 1 absent or 9 present (TG characteristic 22; no "
            "Ad. 22 printed)."
        ),
        procedure=(
            "In full flower (key (b)), observe non-terminal flowers, using the "
            "first flush for remontant varieties, and assign state 1 absent or "
            "9 present for stamens."
        ),
        sampling_unit="flowers in full flower, non-terminal (VG, key (b))",
        assumptions=[
            "QL states encoded exactly as printed 1 absent and 9 present (nominal); do not recode to 0/1 or collapse into other scales in pooling.",
            "Key (b) printed in Explanations 8.1 p.20 directs observations in full flower, excluding the terminal flower, and on the first flush of flowers for remontant varieties; char. 22 is asterisked (*) in the Table of Characteristics and no individual explanation Ad. 22 is printed. Declare flower position, sample number, dissection or viewing method and scoring basis.",
            "Keep distinct from stamen height relative to the receptacle (a different trait in other contexts) and from petal traits (characteristics 23-25).",
        ],
        scale_type="nominal",
        values=[1, 9],
        states=["absent", "present"],
    ),
    dict(
        code="petal-shape-upov22",
        label="Petal shape (strawberry, UPOV TG/22 char. 23)",
        characteristic="23",
        name="Petal: shape",
        table_page="13",
        upov_type="PQ",
        assessment="VG",
        plus=True,
        keys=["(b)"],
        stage_text="key (b)",
        explanation="Ad. 23 printed p.24",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "full flower",
            "anatomy": "petal (shape)",
        },
        trait_definition=(
            "Shape of the petal in UPOV states elliptic, circular, transverse "
            "elliptic or ovate (UPOV characteristic 23, PQ)."
        ),
        method_definition=(
            "In full flower (key (b)), on non-terminal flowers (first flush "
            "for remontant varieties), classify petal shape into UPOV states "
            "1 elliptic, 2 circular, 3 transverse elliptic or 4 ovate (TG "
            "characteristic 23; Ad. 23 printed p.24)."
        ),
        procedure=(
            "In full flower (key (b)), observe petals of non-terminal flowers, "
            "using the first flush for remontant varieties, against Ad. 23 "
            "(printed p.24) and assign state 1 elliptic, 2 circular, 3 "
            "transverse elliptic or 4 ovate."
        ),
        sampling_unit="petals of flowers in full flower, non-terminal (VG, key (b))",
        assumptions=[
            "PQ pseudo-qualitative states are encoded nominal 1-4 as printed; do not convert to dimensions or length/width ratios without a declared measurement.",
            "Key (b) printed in Explanations 8.1 p.20 directs observations in full flower, excluding the terminal flower, and on the first flush of flowers for remontant varieties; Ad. 23 printed p.24 diagrams the four petal shapes. Declare flower position, sample number, viewing conditions and scoring basis.",
            "Keep distinct from petal ratio length/width (characteristic 24), petal colour of upper side (characteristic 25) and petal arrangement (characteristic 20).",
        ],
        scale_type="nominal",
        states=["elliptic", "circular", "transverse elliptic", "ovate"],
    ),
    dict(
        code="petal-length-width-ratio-upov22",
        label="Petal ratio length/width (strawberry, UPOV TG/22 char. 24)",
        characteristic="24",
        name="Petal: ratio length/width",
        table_page="13",
        upov_type="QN",
        assessment="MG/VG",
        plus=False,
        keys=["(b)"],
        stage_text="key (b)",
        explanation="no Ad. 24 printed",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "full flower",
            "anatomy": "petal (length/width ratio)",
        },
        trait_definition=(
            "Petal ratio length/width in UPOV states low, medium or high "
            "(UPOV characteristic 24, QN)."
        ),
        method_definition=(
            "In full flower (key (b)), on non-terminal flowers (first flush "
            "for remontant varieties), classify petal ratio length/width into "
            "UPOV states 1 low, 2 medium or 3 high (TG characteristic 24; no "
            "Ad. 24 printed)."
        ),
        procedure=(
            "In full flower (key (b)), observe petals of non-terminal flowers, "
            "using the first flush for remontant varieties, compare petal "
            "length with width and assign state 1 low, 2 medium or 3 high; "
            "record measured length and width alongside where taken."
        ),
        sampling_unit="petals of flowers in full flower, non-terminal (MG/VG, key (b))",
        assumptions=[
            "Grouped ordinal states 1-3; the source prints no numeric ratio cut-offs; do not convert states to a numeric length/width ratio without a declared measurement.",
            "Key (b) printed in Explanations 8.1 p.20 directs observations in full flower, excluding the terminal flower, and on the first flush of flowers for remontant varieties; no individual explanation Ad. 24 is printed. Declare flower position, sample number, whether length and width were measured or visually compared and scoring basis.",
            "Keep distinct from petal shape (characteristic 23), petal colour of upper side (characteristic 25) and terminal leaflet length in relation to width (characteristic 11).",
        ],
        scale_type="ordinal",
        states=["low", "medium", "high"],
    ),
    dict(
        code="petal-upper-side-colour-upov22",
        label="Petal colour of upper side (strawberry, UPOV TG/22 char. 25)",
        characteristic="25",
        name="Petal: color of upper side",
        table_page="14",
        upov_type="PQ",
        assessment="VG",
        plus=False,
        keys=["(b)"],
        stage_text="key (b)",
        explanation="no Ad. 25 printed",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "full flower",
            "anatomy": "petal (upper side)",
        },
        trait_definition=(
            "Colour of the upper side of the petal in UPOV states greenish "
            "white, white, light pink, medium pink, dark pink or red (UPOV "
            "characteristic 25, PQ)."
        ),
        method_definition=(
            "In full flower (key (b)), on non-terminal flowers (first flush "
            "for remontant varieties), classify petal upper-side colour into "
            "UPOV states 1 greenish white, 2 white, 3 light pink, 4 medium "
            "pink, 5 dark pink or 6 red (TG characteristic 25; no Ad. 25 "
            "printed)."
        ),
        procedure=(
            "In full flower (key (b)), observe the upper side of petals on "
            "non-terminal flowers, using the first flush for remontant "
            "varieties, and assign state 1 greenish white, 2 white, 3 light "
            "pink, 4 medium pink, 5 dark pink or 6 red."
        ),
        sampling_unit="petals (upper side) of flowers in full flower, non-terminal (VG, key (b))",
        assumptions=[
            "PQ pseudo-qualitative colour states are encoded nominal 1-6 as printed; do not convert to pigment concentrations, colour-chart codes or reflectance values without a declared measurement.",
            "Key (b) printed in Explanations 8.1 p.20 directs observations in full flower, excluding the terminal flower, and on the first flush of flowers for remontant varieties; char. 25 is asterisked (*) in the Table of Characteristics and no individual explanation Ad. 25 is printed. Declare lighting, flower position, sample number and scoring basis.",
            "Keep distinct from petal shape (characteristic 23), petal ratio length/width (characteristic 24), fruit colour (characteristic 32) and fruit core colour (characteristic 41).",
        ],
        scale_type="nominal",
        states=[
            "greenish white", "white", "light pink", "medium pink",
            "dark pink", "red",
        ],
    ),
    dict(
        code="fruit-maximum-width-position-upov22",
        label="Fruit position of maximum width (strawberry, UPOV TG/22 char. 29)",
        characteristic="29",
        name="Fruit: position of maximum width",
        table_page="15",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 29 printed p.25",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (position of maximum width)",
        },
        trait_definition=(
            "Position of maximum width of the fruit in UPOV states strongly "
            "towards calyx, moderately towards calyx or at middle (UPOV "
            "characteristic 29, QN)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify fruit position of maximum width into "
            "UPOV states 1 strongly towards calyx, 2 moderately towards calyx "
            "or 3 at middle (TG characteristic 29; Ad. 29 printed p.25)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, observe fruit against Ad. 29 (printed p.25) and "
            "assign state 1 strongly towards calyx, 2 moderately towards calyx "
            "or 3 at middle."
        ),
        sampling_unit="fruits at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert to width measurements, ratios or positions in millimetres without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; Ad. 29 printed p.25 diagrams the three positions. Declare fruit sample number, orientation, viewing conditions and scoring basis.",
            "Keep distinct from fruit shape (characteristic 28), fruit shape of apex (characteristic 30) and fruit shape at calyx end (characteristic 31).",
        ],
        scale_type="ordinal",
        states=["strongly towards calyx", "moderately towards calyx", "at middle"],
    ),
    dict(
        code="fruit-apex-shape-upov22",
        label="Fruit shape of apex (strawberry, UPOV TG/22 char. 30)",
        characteristic="30",
        name="Fruit: shape of apex",
        table_page="15",
        upov_type="PQ",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 30 printed p.26",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (apex)",
        },
        trait_definition=(
            "Shape of the fruit apex in UPOV states acute, rounded, retuse, "
            "notched or truncate (UPOV characteristic 30, PQ)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify fruit apex shape into UPOV states 1 "
            "acute, 2 rounded, 3 retuse, 4 notched or 5 truncate (TG "
            "characteristic 30; Ad. 30 printed p.26)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, inspect the fruit apex against Ad. 30 (printed "
            "p.26) and assign state 1 acute, 2 rounded, 3 retuse, 4 notched or "
            "5 truncate."
        ),
        sampling_unit="fruits at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "PQ pseudo-qualitative states are encoded nominal 1-5 as printed; do not convert to angles or dimensions without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; Ad. 30 printed p.26 diagrams the five apex shapes. Declare fruit sample number, orientation, viewing conditions and scoring basis.",
            "Keep distinct from fruit shape at calyx end (characteristic 31), fruit position of maximum width (characteristic 29) and fruit shape (characteristic 28).",
        ],
        scale_type="nominal",
        states=["acute", "rounded", "retuse", "notched", "truncate"],
    ),
    dict(
        code="fruit-calyx-end-shape-upov22",
        label="Fruit shape at calyx end (strawberry, UPOV TG/22 char. 31)",
        characteristic="31",
        name="Fruit: shape at calyx end",
        table_page="15",
        upov_type="PQ",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 31 printed p.26",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (calyx end, excluding neck)",
        },
        trait_definition=(
            "Shape of the fruit at the calyx end in UPOV states obtuse, "
            "rounded, flattened or retuse (UPOV characteristic 31, PQ)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify fruit shape at the calyx end into UPOV "
            "states 1 obtuse, 2 rounded, 3 flattened or 4 retuse (TG "
            "characteristic 31; Ad. 31 printed p.26)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, inspect the calyx end of the fruit against Ad. 31 "
            "(printed p.26), excluding the neck, and assign state 1 obtuse, 2 "
            "rounded, 3 flattened or 4 retuse."
        ),
        sampling_unit="fruits at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "PQ pseudo-qualitative states are encoded nominal 1-4 as printed; do not convert to angles or dimensions without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; Ad. 31 printed p.26 diagrams the four shapes and its observations exclude the neck. Declare fruit sample number, orientation, how the neck is excluded and scoring basis.",
            "Keep distinct from fruit shape of apex (characteristic 30), fruit position of maximum width (characteristic 29) and calyx attachment position (characteristic 37).",
        ],
        scale_type="nominal",
        states=["obtuse", "rounded", "flattened", "retuse"],
    ),
    dict(
        code="fruit-band-without-achenes-width-upov22",
        label="Fruit width of band without achenes (strawberry, UPOV TG/22 char. 33)",
        characteristic="33",
        name="Fruit: width of band without achenes",
        table_page="16",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 33 printed p.26",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (band without achenes)",
        },
        trait_definition=(
            "Width of the band without achenes on the fruit in UPOV grouped "
            "states from absent or very narrow to very broad (UPOV "
            "characteristic 33, QN)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify the width of the band without achenes "
            "into UPOV states 1 absent or very narrow through 9 very broad "
            "(TG characteristic 33; Ad. 33 printed p.26)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, inspect the band without achenes against Ad. 33 "
            "(printed p.26) and assign state 1 absent or very narrow, 2 very "
            "narrow to narrow, 3 narrow, 4 narrow to medium, 5 medium, 6 "
            "medium to broad, 7 broad, 8 broad to very broad or 9 very broad; "
            "record measured band width alongside where taken."
        ),
        sampling_unit="fruits at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "Grouped ordinal states 1-9; Ad. 33 printed p.26 diagrams states 1, 3, 5, 7 and 9 only; do not convert states to millimetres or invent numeric cut-offs without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences. Declare fruit sample number, where on the fruit the band is measured or viewed, orientation and scoring basis.",
            "Keep distinct from fruit position of achenes (characteristic 34), fruit density of achenes (characteristic 36) and fruit shape (characteristic 28).",
        ],
        scale_type="ordinal",
        states=[
            "absent or very narrow", "very narrow to narrow", "narrow",
            "narrow to medium", "medium", "medium to broad", "broad",
            "broad to very broad", "very broad",
        ],
    ),
    dict(
        code="fruit-achene-position-upov22",
        label="Fruit position of achenes (strawberry, UPOV TG/22 char. 34)",
        characteristic="34",
        name="Fruit: position of achenes",
        table_page="16",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 34 printed p.27",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (achenes, central part of surface)",
        },
        trait_definition=(
            "Position of the achenes relative to the fruit surface in UPOV "
            "states strongly below surface, slightly below surface, level with "
            "surface or above surface (UPOV characteristic 34, QN)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify achene position relative to the fruit "
            "surface into UPOV states 1 strongly below surface, 2 slightly "
            "below surface, 3 level with surface or 4 above surface (TG "
            "characteristic 34; Ad. 34 printed p.27)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, observe achenes on the central part of the fruit "
            "surface against Ad. 34 (printed p.27) and assign state 1 strongly "
            "below surface, 2 slightly below surface, 3 level with surface or "
            "4 above surface."
        ),
        sampling_unit="central part of fruit surface, fruits at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "Grouped ordinal states 1-4; do not convert to protrusion depths or millimetres without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; char. 34 is asterisked (*) in the Table of Characteristics and Ad. 34 printed p.27 directs observations on the central part of the fruit surface. Declare fruit sample number, orientation, lighting, magnification if used and scoring basis.",
            "Keep distinct from fruit position of maximum width (characteristic 29), fruit width of band without achenes (characteristic 33), fruit density of achenes (characteristic 36) and fruit achene colour (characteristic 35).",
        ],
        scale_type="ordinal",
        states=[
            "strongly below surface", "slightly below surface",
            "level with surface", "above surface",
        ],
    ),
    dict(
        code="fruit-achene-density-upov22",
        label="Fruit density of achenes (strawberry, UPOV TG/22 char. 36)",
        characteristic="36",
        name="Fruit: density of achenes",
        table_page="17",
        upov_type="QN",
        assessment="MG/VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 36 printed p.27",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (achenes, central part of surface)",
        },
        trait_definition=(
            "Density of the achenes on the fruit in UPOV states sparse, medium "
            "or dense (UPOV characteristic 36, QN)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify achene density into UPOV states 1 "
            "sparse, 2 medium or 3 dense (TG characteristic 36; Ad. 36 printed "
            "p.27)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, observe achenes on the central part of the fruit "
            "surface against Ad. 36 (printed p.27), by counting within a "
            "defined area such as a 1 cm square or by visual assessment, and "
            "assign state 1 sparse, 2 medium or 3 dense."
        ),
        sampling_unit="central part of fruit surface, fruits at picking ripeness, terminal fruits excluded (MG/VG, key (d))",
        assumptions=[
            "Grouped ordinal states 1-3; the source gives a defined-area counting example (e.g. a 1 cm square) or visual assessment but no density cut-offs; do not convert states to achene counts per unit area without a declared measurement and sample area.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; Ad. 36 printed p.27 directs observations on the central part of the fruit and prints the defined-area counting or visual-assessment alternatives. Declare fruit sample number, counting area if used, lighting, magnification if used and scoring basis.",
            "Keep distinct from fruit achene position (characteristic 34), fruit width of band without achenes (characteristic 33) and fruit achene colour (characteristic 35).",
        ],
        scale_type="ordinal",
        states=["sparse", "medium", "dense"],
    ),
    dict(
        code="fruit-calyx-attachment-position-upov22",
        label="Fruit position of calyx attachment (strawberry, UPOV TG/22 char. 37)",
        characteristic="37",
        name="Fruit: position of calyx attachment",
        table_page="17",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 37 printed p.27",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (calyx attachment)",
        },
        trait_definition=(
            "Position of the calyx attachment on the fruit in UPOV states "
            "inserted, level with fruit or raised (UPOV characteristic 37, QN)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify the position of the calyx attachment "
            "into UPOV states 1 inserted, 2 level with fruit or 3 raised (TG "
            "characteristic 37; Ad. 37 printed p.27)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, inspect the calyx attachment against Ad. 37 "
            "(printed p.27) and assign state 1 inserted, 2 level with fruit or "
            "3 raised."
        ),
        sampling_unit="fruits at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert to recession or protrusion depths in millimetres without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; char. 37 is asterisked (*) in the Table of Characteristics and Ad. 37 printed p.27 diagrams the three positions. Declare fruit sample number, orientation, viewing conditions and scoring basis.",
            "Keep distinct from fruit shape at calyx end (characteristic 31), fruit attitude of sepals (characteristic 38) and fruit calyx diameter in relation to fruit diameter (characteristic 39).",
        ],
        scale_type="ordinal",
        states=["inserted", "level with fruit", "raised"],
    ),
    dict(
        code="fruit-sepal-attitude-upov22",
        label="Fruit attitude of sepals (strawberry, UPOV TG/22 char. 38)",
        characteristic="38",
        name="Fruit: attitude of sepals",
        table_page="17",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 38 printed p.27",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (sepals/calyx)",
        },
        trait_definition=(
            "Attitude of the sepals on the fruit in UPOV states upwards, "
            "outwards or downwards (UPOV characteristic 38, QN)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify the attitude of the sepals into UPOV "
            "states 1 upwards, 2 outwards or 3 downwards (TG characteristic "
            "38; Ad. 38 printed p.27)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, inspect the sepals against Ad. 38 (printed p.27) "
            "and assign state 1 upwards, 2 outwards or 3 downwards."
        ),
        sampling_unit="fruits at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert to angles or degrees without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; char. 38 is asterisked (*) in the Table of Characteristics and Ad. 38 printed p.27 diagrams the three attitudes. Declare fruit sample number, orientation, viewing conditions and scoring basis.",
            "Keep distinct from calyx attachment position (characteristic 37), calyx diameter in relation to fruit diameter (characteristic 39) and calyx size in relation to corolla (characteristic 21).",
        ],
        scale_type="ordinal",
        states=["upwards", "outwards", "downwards"],
    ),
    dict(
        code="fruit-calyx-fruit-diameter-ratio-upov22",
        label="Fruit diameter of calyx in relation to diameter of fruit (strawberry, UPOV TG/22 char. 39)",
        characteristic="39",
        name="Fruit: diameter of calyx in relation to diameter of fruit",
        table_page="17",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 39 printed p.28",
        domains=["morphology", "quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (calyx diameter in relation to fruit diameter)",
        },
        trait_definition=(
            "Diameter of the calyx in relation to the diameter of the fruit in "
            "UPOV states much smaller, slightly smaller, same size, slightly "
            "larger or much larger (UPOV characteristic 39, QN)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify the calyx diameter in relation to fruit "
            "diameter into UPOV states 1 much smaller, 2 slightly smaller, 3 "
            "same size, 4 slightly larger or 5 much larger (TG characteristic "
            "39; Ad. 39 printed p.28)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, hold the sepals flat as directed in Ad. 39 "
            "(printed p.28), compare calyx diameter with fruit diameter and "
            "assign state 1 much smaller, 2 slightly smaller, 3 same size, 4 "
            "slightly larger or 5 much larger."
        ),
        sampling_unit="fruits at picking ripeness with sepals held flat, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert to diameter measurements or ratios without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; char. 39 is asterisked (*) in the Table of Characteristics and Ad. 39 printed p.28 directs observations with the sepals held flat. Declare fruit sample number, orientation, how sepals are held and scoring basis.",
            "Keep distinct from calyx size in relation to corolla (characteristic 21), calyx attachment position (characteristic 37) and sepal attitude (characteristic 38).",
        ],
        scale_type="ordinal",
        states=[
            "much smaller", "slightly smaller", "same size", "slightly larger",
            "much larger",
        ],
    ),
    dict(
        code="fruit-core-colour-upov22",
        label="Fruit colour of core (strawberry, UPOV TG/22 char. 41)",
        characteristic="41",
        name="Fruit: color of core",
        table_page="18",
        upov_type="PQ",
        assessment="VG",
        plus=True,
        keys=["(d)"],
        stage_text="key (d)",
        explanation="Ad. 41 printed p.28 (See Ad. 40)",
        domains=["quality"],
        scope={
            "stage": "picking ripeness",
            "anatomy": "fruit (core)",
        },
        trait_definition=(
            "Colour of the fruit core in UPOV states white, light red, medium "
            "red or dark red (UPOV characteristic 41, PQ)."
        ),
        method_definition=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, classify fruit core colour into UPOV states 1 "
            "white, 2 light red, 3 medium red or 4 dark red (TG characteristic "
            "41; Ad. 41 printed p.28, which refers to Ad. 40)."
        ),
        procedure=(
            "At picking ripeness (key (d)), excluding terminal fruits of "
            "infructescences, cut the fruit, observe the core as directed in "
            "Ad. 41 (printed p.28; See Ad. 40) and assign state 1 white, 2 "
            "light red, 3 medium red or 4 dark red."
        ),
        sampling_unit="fruit core at picking ripeness, terminal fruits excluded (VG, key (d))",
        assumptions=[
            "PQ pseudo-qualitative colour states are encoded nominal 1-4 as printed; do not convert to pigment concentrations, colour-chart codes or reflectance values without a declared measurement.",
            "Key (d) printed in Explanations 8.1 p.20 directs observations at picking ripeness, excluding the terminal fruits of infructescences; char. 41 is not asterisked in the Table of Characteristics. Ad. 41 printed p.28 prints 'See Ad. 40', and Ad. 40 printed p.28 states observations should be made excluding the core; declare how the core is exposed and observed, lighting, sample number and scoring basis.",
            "Keep distinct from fruit flesh colour (characteristic 40), fruit colour (characteristic 32) and petal colour of upper side (characteristic 25).",
        ],
        scale_type="nominal",
        states=["white", "light red", "medium red", "dark red"],
    ),
    dict(
        code="flowering-runners-upov22",
        label="Flowering runners (strawberry, UPOV TG/22 char. 44)",
        characteristic="44",
        name="Flowering runners",
        table_page="19",
        upov_type="QL",
        assessment="VG",
        plus=False,
        keys=[],
        stage_text="no key printed",
        explanation="no Ad. 44 printed",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "not specified (no key printed)",
            "anatomy": "flowering runners (whole plant)",
        },
        trait_definition=(
            "Presence of flowering runners on the plant, encoded from UPOV QL "
            "states absent (1) or present (9) (UPOV characteristic 44, QL; "
            "notes 1/9 as printed)."
        ),
        method_definition=(
            "Assess flowering runners and classify presence into UPOV QL "
            "states 1 absent or 9 present (TG characteristic 44; no key "
            "printed and no Ad. 44 printed)."
        ),
        procedure=(
            "Observe the plant for flowering runners and assign state 1 absent "
            "or 9 present; declare the observation timing, plant age and "
            "sample number."
        ),
        sampling_unit="plants (VG; no key printed)",
        assumptions=[
            "QL states encoded exactly as printed 1 absent and 9 present (nominal); do not recode to 0/1 or collapse into other scales in pooling.",
            "Char. 44 prints no key in the Table of Characteristics (printed p.19) and no individual explanation Ad. 44 is printed; char. 44 is asterisked (*) in the Table of Characteristics. Declare observation timing, plant age, sample number and scoring basis rather than assuming a key stage.",
            "Keep distinct from plant number of stolons (characteristic 5), plant bearing/remontancy measures and stolon anthocyanin coloration (characteristic 6).",
        ],
        scale_type="nominal",
        values=[1, 9],
        states=["absent", "present"],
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


def build_locator(trait):
    plus = ", (+)" if trait["plus"] else ""
    type_bits = f"{trait['upov_type']}, {trait['assessment']}{plus}"
    if trait["keys"]:
        type_bits += f", key {trait['keys'][0]}"
        key_sentence = (
            f"key {trait['keys'][0]} in Explanations 8.1 printed p.20; "
        )
    else:
        key_sentence = "no key printed; "
    return (
        f"{CITATION}, Table of Characteristics characteristic "
        f"{trait['characteristic']} ({type_bits}), printed "
        f"p.{trait['table_page']}; {key_sentence}"
        f"{trait['explanation']}. PDF sha256 {SHA}."
    )


def main():
    manifest = load(PACK / "manifest.json")
    assert len(manifest["record_files"]) == 112, len(manifest["record_files"])
    assert len(manifest["source_files"]) == 1, len(manifest["source_files"])
    assert manifest["source_files"] == ["sources/01-source.json"]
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
    suffix = 113
    file_number = 113

    for trait in TRAITS:
        locator = build_locator(trait)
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

        values = list(trait.get(
            "values", range(1, len(trait["states"]) + 1)
        ))
        assert len(values) == len(trait["states"]), trait["code"]
        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": {
                "description": scale_description(trait["states"], trait.get("values")),
                "allowed_values": values,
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
            "Source-specific combination of trait, method and scale: "
            + trait["label"] + ".",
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

        added.append({
            "trait": trait["code"],
            "label": trait["label"],
            "characteristic": trait["characteristic"],
            "name": trait["name"],
            "locator": locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": trait["scale_type"],
            "allowed_values": values,
        })

    assert suffix == 177 and file_number == 177
    for name, obj in new_files:
        lowered = json.dumps(obj).lower()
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
    assert report["records_candidate"] == 112, report["records_candidate"]
    assert report["coverage_domains"] == [
        "morphology", "quality", "reproductive", "phenology",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-028 adds the final 16 unused strawberry flower and fruit characteristics from TG/22/11 (chars. 21, 22, 23, 24, 25, 29, 30, 31, 33, 34, 36, 37, 38, 39, 41, 44) as 64 candidate records (suffixes 113-176). Nine QN traits use grouped ordinal scales (chars. 21, 24, 29, 33, 34, 36, 37, 38, 39), five PQ traits use nominal scales (chars. 23, 25, 30, 31, 41) and two QL traits use nominal printed notes 1/9 (chars. 22, 44; absent=1, present=9); no numeric units, thresholds, density cut-offs or measurement ratios are printed for these grouped scales. Strawberry now has 44 trait slugs / 176 records and covers all 44 characteristics of the UPOV TG/22/11 Table of Characteristics.",
        "PACK-EXPAND-028 preserves printed conditional keys and stages: chars. 21, 22, 23, 24 and 25 use key (b) (full flower, excluding the terminal flower, and first flush of flowers for remontant varieties); chars. 29, 30, 31, 33, 34, 36, 37, 38, 39 and 41 use key (d) (picking ripeness, excluding terminal fruits of infructescences); char. 44 prints no key in the Table of Characteristics and no timing is assumed. Chars. 21, 22, 25, 34, 37, 38, 39 and 44 are asterisked (*) in the Table of Characteristics; chars. 23, 24, 29, 30, 31, 33, 36 and 41 are not. Char. 44 is the only new trait with no printed key.",
        "PACK-EXPAND-028 individual explanations: Ad. 21 p.24 diagrams the three calyx/corolla size relations; no Ad. 22 is printed; Ad. 23 p.24 diagrams the four petal shapes; no Ad. 24 or Ad. 25 is printed; Ad. 29 p.25 diagrams the three maximum-width positions; Ad. 30 p.26 diagrams the five apex shapes; Ad. 31 p.26 diagrams the four calyx-end shapes and its observations exclude the neck; Ad. 33 p.26 diagrams states 1, 3, 5, 7 and 9 only; Ad. 34 p.27 directs observations on the central part of the fruit surface; Ad. 36 p.27 directs observations on the central part of the fruit by counting in a defined area [e.g. a 1 cm square] or visual assessment; Ad. 37 p.27 diagrams the three calyx attachment positions; Ad. 38 p.27 diagrams the three sepal attitudes; Ad. 39 p.28 directs observations with the sepals held flat; Ad. 41 p.28 prints 'See Ad. 40' and Ad. 40 p.28 states observations should be made excluding the core. No Ad. 22, Ad. 24, Ad. 25 or Ad. 44 is printed.",
        "PACK-EXPAND-028 caveats: QL chars. 22 and 44 are encoded nominal with allowed values 1 and 9 exactly as printed; do not recode to 0/1 or collapse them in pooling. PQ chars. 23, 25, 30, 31 and 41 are nominal 1-N as printed; QN chars. 21, 24, 29, 33, 34, 36, 37, 38 and 39 are grouped ordinal 1-N. Do not invent numeric calyx/corolla or calyx/fruit ratios, petal length/width cut-offs, petal colour codes or pigment concentrations, band-width millimetres, achene protrusion depths, achene density counts per area, calyx attachment depths, sepal attitude angles, core colour values or flowering-runner thresholds. Char. 31 excludes the neck; char. 36 prints a 1 cm square only as a counting-area example, not a threshold; char. 41's printed cross-reference 'See Ad. 40' and Ad. 40's excluding-the-core note are retained together; declare lighting, fruit/flower position, orientation, sample number, counting area where used and scoring basis.",
        "PACK-EXPAND-028 CO_372 lookup: full local strawberry workbook CO_372.xlsx (132 variables) inspected on 2026-12-22. No mapping accepted. Candidate-related or older-version terms rejected: char 21 calyx/corolla size (CO_372:0000005 CALYXSZ 1-3 compares calyx size with fruit diameter, wrong comparator organ, not corolla); char 22 stamen (CO_372:0000095 STAMENPRES 0-1 and CO_372:0000132 STAMENPRES 1-9 plant has no stamens/stamens, observe anthers, flower/plant-development context without key (b); CO_372:0000400 stamen height 1-9 relative to receptacle is a different trait); char 34 achene position (CO_372:0000052 ACHENEPOS 1-3 sunken/even/protruding and CO_372:0000191 ACHENEPOS 1-4 UPOV TG/22/10 Rev. Strawberry 2012-03-26 with matching state names, but an older UPOV release, older 3-5 fruit method and growth-stage basis differ from TG/22/11 2023-08-31); char 37 calyx attachment position (CO_372:0000013 CALYXPOS 1-5 reversed 1 raised/necked, 3 even, 5 sunken and CO_372:0000187 CALYXPOS 1-3 UPOV TG/22/10 2012, older version and different method/stage); char 38 sepal attitude (CO_372:0000186 CALYXREFLX 1-3 UPOV TG/22/10 2012 upwards/outwards/downwards and CO_372:0000185 CALYXREFLX 1-9 not reflexed to fully reflexed, older version and method); char 39 calyx/fruit diameter (CO_372:0000005 CALYXSZ 1-3 is a coarser 3-state scale against fruit diameter using 3-5 fruit, not the printed 5-state calyx-diameter relation under key (d) context); char 41 core colour (CO_372:0000037 FRFLCOL 1-9 measures general fruit flesh colour, not core colour); char 44 flowering runners (CO_372:0000083 covers flowering weeks, CO_372:0000189 covers bearing type/remontancy, CO_372:0000345 covers weekly everbearing presence, and trait CO_372:0000104 with runner variables CO_372:0000103/CO_372:0000131/CO_372:0000382 covers runner number/count, none measures presence of flowering runners). Nearest remaining terms are incompatible: CO_372:0000009 FRSHAPE 1-9 and CO_372:0000163 FRSHAPEUPOV 1-9 are overall fruit shape, not apex shape, calyx-end shape or band without achenes; no candidate exists for petal shape, petal ratio length/width, petal upper-side colour, fruit position of maximum width, fruit apex shape, fruit calyx-end shape, fruit width of band without achenes or fruit density of achenes.",
        "PACK-EXPAND-028 legacy and prior-mission metadata: all 112 pre-existing records (Wave 3 records 01-16 with legacy short locators and source_release '2010'; PACK-EXPAND-004 records 17-64 with full PDF SHA-256 locators; PACK-EXPAND-027 records 65-112 with full PDF SHA-256 locators, accessed date 2026-12-22 and '-upov22-' tokens) and source 01 remain byte-unchanged. New 028 records use full PDF SHA-256 locators, source_release 'TG/22/11 (2023-08-31)', accessed date 2026-12-22 and local-code token '-upov22-'.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-028 (2026-12-22) added 16 candidate strawberry flower and fruit descriptors from TG/22/11 (chars. 21, 22, 23, 24, 25, 29, 30, 31, 33, 34, 36, 37, 38, 39, 41, 44); pre-existing 112 records unchanged; strawberry now has 44 trait slugs / 176 records; see reports/pack-expansion-028/."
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
        "crop": "strawberry",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 28,
        "before_trait_records": 28,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 44,
        "after_trait_records": 44,
        "before_hashes": before_hashes,
        "source_file_sha256": source_before_hash,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Strawberry TG/22/11",
            "publisher": "International Union for the Protection of New Varieties of Plants (UPOV)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local 40-page copy re-verified 2026-12-22 against source 01 recorded SHA-256; UPOV TG/22/11 URL retained in source metadata",
            "url": "https://www.upov.int/documents/d/upov/tg-documents-en-tg022.pdf",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 1-16 (Wave 3 pending-packs) use short locators without a PDF SHA and source_release '2010'; records 17-64 (PACK-EXPAND-004) and 65-112 (PACK-EXPAND-027) include full PDF SHA-256 locators and source_release 'TG/22/11 (2023-08-31)'. All 112 remain byte-unchanged. PACK-EXPAND-028 records use full SHA-256 locators, local_code token '-upov22-', accessed date 2026-12-22 and source_release 'TG/22/11 (2023-08-31)'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-028: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
