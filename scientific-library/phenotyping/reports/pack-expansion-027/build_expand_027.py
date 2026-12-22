#!/usr/bin/env python3
"""PACK-EXPAND-027: strawberry stolon, leaf, petiole, stipule and petal traits.

Adds 12 unused characteristics from the existing strawberry source 01
(UPOV TG/22/11 Strawberry, 2023-08-31):

   5  Plant: number of stolons
   6  Stolon: intensity of anthocyanin coloration
   9  Leaf: rugosity
  10  Leaf: glossiness
  11  Terminal leaflet: length in relation to width
  12  Terminal leaflet: shape of base
  13  Terminal leaflet: margin
  14  Terminal leaflet: depth of incisions of margin
  15  Leaf: profile in cross-section
  17  Petiole: attitude of hairs
  18  Stipule: intensity of anthocyanin coloration
  20  Flower: arrangement of petals

Pre-existing 64 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 65-112, 48 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "strawberry" / "0.1.0"
RUN = "PACK-EXPAND-027 strawberry stolon, leaf, petiole, stipule and flower descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "5c1781a244ad2a60ce2f646ec1c7719500a869a4"
MARKER = "PACK-EXPAND-027"
NAMESPACE = "bm-strawberry-wave3"
ID_PREFIX = "c3720001-0000-4000-8000-"
SOURCE_ID = "c3720000-0000-4000-8000-000000000001"
SHA = "f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f"
RELEASE = "TG/22/11 (2023-08-31)"
CITATION = "UPOV TG/22/11 Strawberry (2023-08-31)"
TAXON = "Fragaria × ananassa (Duchesne ex Weston) Duchesne ex Rozier"


def scale_description(states):
    return "UPOV states: " + "; ".join(
        f"{i} {state}" for i, state in enumerate(states, 1)
    ) + "."


TRAITS = [
    dict(
        code="plant-stolon-number-upov22",
        label="Plant number of stolons (strawberry, UPOV TG/22 char. 5)",
        characteristic="5",
        name="Plant: number of stolons",
        table_page="9",
        upov_type="QN",
        assessment="VG",
        plus=False,
        keys=["(c)"],
        stage_text="key (c)",
        explanation="no Ad. 5 printed",
        domains=["morphology"],
        scope={
            "stage": "end of bearing (non-remontant varieties)",
            "anatomy": "stolons (whole plant)",
        },
        trait_definition=(
            "Number of stolons per plant in UPOV grouped states from absent "
            "or very few to very many (UPOV characteristic 5, QN)."
        ),
        method_definition=(
            "At the end of bearing of non-remontant varieties (key (c)), "
            "classify the number of stolons per plant into UPOV states 1 "
            "absent or very few through 9 very many (TG characteristic 5)."
        ),
        procedure=(
            "At the end of bearing of non-remontant varieties (key (c)), "
            "assess the number of stolons per plant and assign state 1 absent "
            "or very few, 2 very few to few, 3 few, 4 few to medium, 5 "
            "medium, 6 medium to many, 7 many, 8 many to very many or 9 very "
            "many; record counts alongside where taken."
        ),
        sampling_unit="whole plants at end of bearing (VG, key (c))",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to stolon counts without a declared measurement.",
            "Key (c) printed in Explanations 8.1 p.20 directs observations at the end of bearing of non-remontant varieties; the source prints no key timing for remontant varieties, so declare how those are handled. Declare plant age, sample number, counting or rating basis and whether stolons were counted directly.",
            "No individual explanation Ad. 5 is printed; keep distinct from stolon anthocyanin coloration (characteristic 6) and from stolon-derived daughter plant counts.",
        ],
        scale_type="ordinal",
        states=[
            "absent or very few", "very few to few", "few", "few to medium",
            "medium", "medium to many", "many", "many to very many",
            "very many",
        ],
    ),
    dict(
        code="stolon-anthocyanin-intensity-upov22",
        label="Stolon intensity of anthocyanin coloration (strawberry, UPOV TG/22 char. 6)",
        characteristic="6",
        name="Stolon: intensity of anthocyanin coloration",
        table_page="9",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(c)"],
        stage_text="key (c)",
        explanation="Ad. 6 printed p.20",
        domains=["morphology"],
        scope={
            "stage": "end of bearing (non-remontant varieties)",
            "anatomy": "stolons (middle third)",
        },
        trait_definition=(
            "Intensity of anthocyanin coloration on the stolon in UPOV states "
            "absent or very weak, weak, medium, strong or very strong (UPOV "
            "characteristic 6, QN)."
        ),
        method_definition=(
            "At the end of bearing of non-remontant varieties (key (c)), "
            "observe the middle third of stolons as directed in Ad. 6 (printed "
            "p.20) and classify anthocyanin coloration intensity into UPOV "
            "states 1 absent or very weak through 5 very strong (TG "
            "characteristic 6)."
        ),
        procedure=(
            "At the end of bearing of non-remontant varieties (key (c)), "
            "observe the middle third of the stolons and assign state 1 "
            "absent or very weak, 2 weak, 3 medium, 4 strong or 5 very strong."
        ),
        sampling_unit="stolons, middle third (VG, key (c))",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert states to pigment concentrations, colour-chart codes or absorbance values without a declared measurement.",
            "Key (c) printed in Explanations 8.1 p.20 applies at the end of bearing of non-remontant varieties; declare handling of remontant varieties. Ad. 6 printed p.20 states observations should be made on the middle third of the stolons; declare lighting, sample number and scoring basis.",
            "Keep distinct from plant stolon number (characteristic 5), petiole hair attitude (characteristic 17) and stipule anthocyanin coloration (characteristic 18).",
        ],
        scale_type="ordinal",
        states=[
            "absent or very weak", "weak", "medium", "strong", "very strong",
        ],
    ),
    dict(
        code="leaf-rugosity-upov22",
        label="Leaf rugosity (strawberry, UPOV TG/22 char. 9)",
        characteristic="9",
        name="Leaf: rugosity",
        table_page="10",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="Ad. 9 printed p.21",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "leaf (surface)",
        },
        trait_definition=(
            "Leaf rugosity in UPOV states absent or very weak, weak, medium, "
            "strong or very strong (UPOV characteristic 9, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify leaf rugosity into UPOV states "
            "1 absent or very weak through 5 very strong (TG characteristic "
            "9; Ad. 9 printed p.21)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, assess leaf surface rugosity against Ad. "
            "9 (printed p.21) and assign state 1 absent or very weak, 2 weak, "
            "3 medium, 4 strong or 5 very strong."
        ),
        sampling_unit="fully developed leaves (VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert states to surface-height measurements or gloss units without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening, with leaf observations on fully developed leaves. Char. 9 is asterisked (*) in the Table of Characteristics. Ad. 9 printed p.21 diagrams the five states; declare lighting, leaf position, sample number and scoring basis.",
            "Keep distinct from leaf glossiness (characteristic 10), leaf colour (characteristic 8) and leaf profile in cross-section (characteristic 15).",
        ],
        scale_type="ordinal",
        states=[
            "absent or very weak", "weak", "medium", "strong", "very strong",
        ],
    ),
    dict(
        code="leaf-glossiness-upov22",
        label="Leaf glossiness (strawberry, UPOV TG/22 char. 10)",
        characteristic="10",
        name="Leaf: glossiness",
        table_page="10",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="Ad. 10 printed p.21",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "leaf (upper side)",
        },
        trait_definition=(
            "Leaf glossiness in UPOV states absent or weak, medium or strong "
            "(UPOV characteristic 10, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on the "
            "upper side of fully developed leaves, classify leaf glossiness "
            "into UPOV states 1 absent or weak, 2 medium or 3 strong (TG "
            "characteristic 10; Ad. 10 printed p.21)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), observe "
            "the upper side of fully developed leaves as directed in Ad. 10 "
            "(printed p.21) and assign state 1 absent or weak, 2 medium or 3 "
            "strong."
        ),
        sampling_unit="fully developed leaves, upper side (VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert states to gloss units, reflectance values or surface-roughness measurements without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves; char. 10 is asterisked (*) in the Table of Characteristics and Ad. 10 printed p.21 states observations should be made on the upper side of the leaf. Declare lighting, viewing angle, sample number and scoring basis.",
            "Keep distinct from leaf rugosity (characteristic 9) and from fruit skin gloss variables, which differ in organ and scale.",
        ],
        scale_type="ordinal",
        states=["absent or weak", "medium", "strong"],
    ),
    dict(
        code="terminal-leaflet-length-width-ratio-upov22",
        label="Terminal leaflet length in relation to width (strawberry, UPOV TG/22 char. 11)",
        characteristic="11",
        name="Terminal leaflet: length in relation to width",
        table_page="10",
        upov_type="QN",
        assessment="MG/VG",
        plus=False,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="no Ad. 11 printed",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "terminal leaflet (length and width)",
        },
        trait_definition=(
            "Terminal leaflet length in relation to width in UPOV states "
            "shorter than broad, as short as broad, slightly longer than "
            "broad or much longer than broad (UPOV characteristic 11, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify terminal leaflet length in "
            "relation to width into UPOV states 1 shorter than broad, 2 as "
            "short as broad, 3 slightly longer than broad or 4 much longer "
            "than broad (TG characteristic 11)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, compare terminal leaflet length with "
            "width and assign state 1 shorter than broad, 2 as short as "
            "broad, 3 slightly longer than broad or 4 much longer than broad; "
            "record measured length and width alongside where taken."
        ),
        sampling_unit="fully developed terminal leaflets (MG/VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-4; the source prints no numeric ratio cut-offs; do not convert states to a numeric length/width ratio without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves; char. 11 is asterisked (*) in the Table of Characteristics and no individual explanation Ad. 11 is printed. Declare sample number, leaf position, whether length and width were measured or visually compared and the measurement basis where taken.",
            "Keep distinct from terminal leaflet shape of base (characteristic 12), leaf size (characteristic 7) and fruit length/width ratio (characteristic 26).",
        ],
        scale_type="ordinal",
        states=[
            "shorter than broad", "as short as broad",
            "slightly longer than broad", "much longer than broad",
        ],
    ),
    dict(
        code="terminal-leaflet-base-shape-upov22",
        label="Terminal leaflet shape of base (strawberry, UPOV TG/22 char. 12)",
        characteristic="12",
        name="Terminal leaflet: shape of base",
        table_page="10",
        upov_type="PQ",
        assessment="VG",
        plus=True,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="Ad. 12 printed p.22",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "terminal leaflet (base)",
        },
        trait_definition=(
            "Shape of the base of the terminal leaflet in UPOV states acute, "
            "obtuse or rounded (UPOV characteristic 12, PQ)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify terminal leaflet base shape "
            "into UPOV states 1 acute, 2 obtuse or 3 rounded (TG "
            "characteristic 12; Ad. 12 printed p.22)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed terminal leaflets, inspect the base against Ad. "
            "12 (printed p.22) and assign state 1 acute, 2 obtuse or 3 "
            "rounded."
        ),
        sampling_unit="fully developed terminal leaflets (VG, key (a))",
        assumptions=[
            "PQ pseudo-qualitative states are encoded nominal 1-3 as printed; do not convert to angles or dimensions without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves; Ad. 12 printed p.22 diagrams the three base shapes. Declare sample number, leaf position, viewing conditions and scoring basis.",
            "Keep distinct from terminal leaflet margin (characteristic 13), margin incision depth (characteristic 14) and leaf cross-section profile (characteristic 15).",
        ],
        scale_type="nominal",
        states=["acute", "obtuse", "rounded"],
    ),
    dict(
        code="terminal-leaflet-margin-upov22",
        label="Terminal leaflet margin (strawberry, UPOV TG/22 char. 13)",
        characteristic="13",
        name="Terminal leaflet: margin",
        table_page="11",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="Ad. 13 printed p.22",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "terminal leaflet (margin)",
        },
        trait_definition=(
            "Terminal leaflet margin type in UPOV states serrate, serrate to "
            "crenate or crenate (UPOV characteristic 13, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify terminal leaflet margin into "
            "UPOV states 1 serrate, 2 serrate to crenate or 3 crenate (TG "
            "characteristic 13; Ad. 13 printed p.22)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed terminal leaflets, inspect the margin against "
            "Ad. 13 (printed p.22) and assign state 1 serrate, 2 serrate to "
            "crenate or 3 crenate."
        ),
        sampling_unit="fully developed terminal leaflets (VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert to tooth counts, angles or dimensions without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves; Ad. 13 printed p.22 diagrams the three margin types. Declare sample number, leaf position, margin region assessed and scoring basis.",
            "Keep distinct from depth of incisions of margin (characteristic 14) and terminal leaflet base shape (characteristic 12).",
        ],
        scale_type="ordinal",
        states=["serrate", "serrate to crenate", "crenate"],
    ),
    dict(
        code="terminal-leaflet-margin-incision-depth-upov22",
        label="Terminal leaflet depth of incisions of margin (strawberry, UPOV TG/22 char. 14)",
        characteristic="14",
        name="Terminal leaflet: depth of incisions of margin",
        table_page="11",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="Ad. 14 printed p.22",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "terminal leaflet (margin incisions)",
        },
        trait_definition=(
            "Depth of incisions of the margin of the terminal leaflet in "
            "UPOV states very shallow, shallow, medium, deep or very deep "
            "(UPOV characteristic 14, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify the depth of incisions of the "
            "terminal leaflet margin into UPOV states 1 very shallow through "
            "5 very deep (TG characteristic 14; Ad. 14 printed p.22)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed terminal leaflets, inspect the margin incisions "
            "against Ad. 14 (printed p.22) and assign state 1 very shallow, "
            "2 shallow, 3 medium, 4 deep or 5 very deep; record measured "
            "incision depth alongside where taken."
        ),
        sampling_unit="fully developed terminal leaflets (VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-5; Ad. 14 printed p.22 diagrams the depth of margin incisions with arrows but prints no numeric cut-offs or unit; do not convert states to millimetres without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves. Declare sample number, leaf position, margin region assessed, measurement or visual basis and scoring conditions.",
            "Keep distinct from margin type (characteristic 13), leaf rugosity (characteristic 9) and leaf profile in cross-section (characteristic 15).",
        ],
        scale_type="ordinal",
        states=[
            "very shallow", "shallow", "medium", "deep", "very deep",
        ],
    ),
    dict(
        code="leaf-cross-section-profile-upov22",
        label="Leaf profile in cross-section (strawberry, UPOV TG/22 char. 15)",
        characteristic="15",
        name="Leaf: profile in cross-section",
        table_page="11",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="Ad. 15 printed p.22",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "leaf (cross-section profile)",
        },
        trait_definition=(
            "Leaf profile in cross-section in UPOV states concave, straight "
            "or convex (UPOV characteristic 15, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify leaf profile in cross-section "
            "into UPOV states 1 concave, 2 straight or 3 convex (TG "
            "characteristic 15; Ad. 15 printed p.22)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, view the leaf blade in cross-section "
            "against Ad. 15 (printed p.22) and assign state 1 concave, 2 "
            "straight or 3 convex."
        ),
        sampling_unit="fully developed leaves (VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert to curvature measurements or angles without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves; Ad. 15 printed p.22 diagrams the three cross-section profiles. Declare sample number, leaf position, where the cross-section is taken and viewing conditions.",
            "Keep distinct from leaf rugosity (characteristic 9), leaf glossiness (characteristic 10) and terminal leaflet shape of base (characteristic 12).",
        ],
        scale_type="ordinal",
        states=["concave", "straight", "convex"],
    ),
    dict(
        code="petiole-hair-attitude-upov22",
        label="Petiole attitude of hairs (strawberry, UPOV TG/22 char. 17)",
        characteristic="17",
        name="Petiole: attitude of hairs",
        table_page="12",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="Ad. 17 printed p.23",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "petiole (hairs)",
        },
        trait_definition=(
            "Attitude of hairs on the petiole in UPOV states adpressed, "
            "upwards, outwards or downwards (UPOV characteristic 17, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify petiole hair attitude into UPOV "
            "states 1 adpressed, 2 upwards, 3 outwards or 4 downwards (TG "
            "characteristic 17; Ad. 17 printed p.23)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), on the "
            "petiole of fully developed leaves, inspect hair direction "
            "against Ad. 17 (printed p.23) and assign state 1 adpressed, 2 "
            "upwards, 3 outwards or 4 downwards."
        ),
        sampling_unit="petioles of fully developed leaves (VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-4; Ad. 17 printed p.23 diagrams the four hair attitudes without measured angles; do not invent angle cut-offs.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves; char. 17 is asterisked (*) in the Table of Characteristics. Declare sample number, petiole region assessed, lighting, magnification if used and scoring basis.",
            "Keep distinct from leaf pubescence density (trichomes on the leaf surface, a different attribute) and from petiole length (characteristic 16).",
        ],
        scale_type="ordinal",
        states=["adpressed", "upwards", "outwards", "downwards"],
    ),
    dict(
        code="stipule-anthocyanin-intensity-upov22",
        label="Stipule intensity of anthocyanin coloration (strawberry, UPOV TG/22 char. 18)",
        characteristic="18",
        name="Stipule: intensity of anthocyanin coloration",
        table_page="12",
        upov_type="QN",
        assessment="VG",
        plus=False,
        keys=["(a)"],
        stage_text="key (a)",
        explanation="no Ad. 18 printed",
        domains=["morphology"],
        scope={
            "stage": "shortly before beginning of fruit ripening",
            "anatomy": "stipule (anthocyanin coloration)",
        },
        trait_definition=(
            "Intensity of anthocyanin coloration on the stipule in UPOV "
            "states absent or very weak, weak, medium, strong or very strong "
            "(UPOV characteristic 18, QN)."
        ),
        method_definition=(
            "Shortly before the beginning of fruit ripening (key (a)), on "
            "fully developed leaves, classify stipule anthocyanin coloration "
            "intensity into UPOV states 1 absent or very weak through 5 very "
            "strong (TG characteristic 18)."
        ),
        procedure=(
            "Shortly before the beginning of fruit ripening (key (a)), "
            "observe the stipules of fully developed leaves and assign state "
            "1 absent or very weak, 2 weak, 3 medium, 4 strong or 5 very "
            "strong."
        ),
        sampling_unit="stipules of fully developed leaves (VG, key (a))",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert states to pigment concentrations, colour-chart codes or absorbance values without a declared measurement.",
            "Key (a) printed in Explanations 8.1 p.20 directs observations shortly before the beginning of fruit ripening on fully developed leaves; no individual explanation Ad. 18 is printed. Declare lighting, stipule position, sample number and scoring basis.",
            "Keep distinct from stolon anthocyanin coloration (characteristic 6), petiole hair attitude (characteristic 17) and leaf colour of upper side (characteristic 8).",
        ],
        scale_type="ordinal",
        states=[
            "absent or very weak", "weak", "medium", "strong", "very strong",
        ],
    ),
    dict(
        code="flower-petal-arrangement-upov22",
        label="Flower arrangement of petals (strawberry, UPOV TG/22 char. 20)",
        characteristic="20",
        name="Flower: arrangement of petals",
        table_page="13",
        upov_type="QN",
        assessment="VG",
        plus=True,
        keys=["(b)"],
        stage_text="key (b)",
        explanation="Ad. 20 printed p.23",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "full flower",
            "anatomy": "flower (petals)",
        },
        trait_definition=(
            "Arrangement of petals in the flower in UPOV states free, "
            "touching or overlapping (UPOV characteristic 20, QN)."
        ),
        method_definition=(
            "In full flower (key (b)), on non-terminal flowers (first flush "
            "for remontant varieties), classify petal arrangement into UPOV "
            "states 1 free, 2 touching or 3 overlapping (TG characteristic "
            "20; Ad. 20 printed p.23)."
        ),
        procedure=(
            "In full flower (key (b)), observe petals of non-terminal "
            "flowers, using the first flush of flowers for remontant "
            "varieties, against Ad. 20 (printed p.23), and assign state 1 "
            "free, 2 touching or 3 overlapping."
        ),
        sampling_unit="flowers in full flower, non-terminal (VG, key (b))",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert to overlap areas, angles or dimensions without a declared measurement.",
            "Key (b) printed in Explanations 8.1 p.20 directs observations in full flower, excluding the terminal flower, and on the first flush of flowers for remontant varieties; char. 20 is asterisked (*) in the Table of Characteristics and Ad. 20 printed p.23 diagrams the three arrangements. Declare flower position, sample number, viewing conditions and scoring basis.",
            "Keep distinct from flower diameter (characteristic 19), flower calyx size relative to corolla (characteristic 21) and petal shape (characteristic 23).",
        ],
        scale_type="ordinal",
        states=["free", "touching", "overlapping"],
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
    return (
        f"{CITATION}, Table of Characteristics characteristic "
        f"{trait['characteristic']} ({trait['upov_type']}, "
        f"{trait['assessment']}{plus}, key {trait['keys'][0]}), printed "
        f"p.{trait['table_page']}; key {trait['keys'][0]} in Explanations "
        f"8.1 printed p.20; {trait['explanation']}. PDF sha256 {SHA}."
    )


def main():
    manifest = load(PACK / "manifest.json")
    assert len(manifest["record_files"]) == 64, len(manifest["record_files"])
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
    suffix = 65
    file_number = 65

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

        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": {
                "description": scale_description(trait["states"]),
                "allowed_values": list(range(1, len(trait["states"]) + 1)),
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
            "allowed_values": list(range(1, len(trait["states"]) + 1)),
        })

    assert suffix == 113 and file_number == 113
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
    assert report["records_candidate"] == 64, report["records_candidate"]
    assert report["coverage_domains"] == [
        "morphology", "quality", "reproductive", "phenology",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-027 adds 12 unused strawberry stolon, leaf, petiole, stipule and flower characteristics from TG/22/11 (chars. 5, 6, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20) as 48 candidate records (suffixes 65-112). Eleven QN traits use grouped ordinal scales (chars. 5, 6, 9, 10, 11, 13, 14, 15, 17, 18, 20) and one PQ trait uses a nominal scale (char. 12); no numeric measurement units, thresholds or measurement cut-offs are printed for these grouped scales. Strawberry now has 28 trait slugs / 112 records, leaving 16 TG/22/11 characteristics unused for later bounded missions.",
        "PACK-EXPAND-027 preserves printed conditional keys and stages: chars. 5 and 6 use key (c) (end of bearing of non-remontant varieties; the source prints no key timing for remontant varieties); chars. 9, 10, 11, 12, 13, 14, 15, 17 and 18 use key (a) (shortly before the beginning of fruit ripening, with leaf observations on fully developed leaves); char. 20 uses key (b) (full flower, excluding the terminal flower, and first flush of flowers for remontant varieties). Chars. 9, 10, 11, 17 and 20 are asterisked (*) in the Table of Characteristics. Char. 6 Ad. 6 p.20 directs the middle third of the stolons; char. 9 Ad. 9 p.21 diagrams five states; char. 10 Ad. 10 p.21 directs the upper side of the leaf; char. 12 and char. 13 Ad. 12/13 p.22 diagram states; char. 14 Ad. 14 p.22 diagrams depth of margin incisions with arrows but no numeric cut-offs or unit; char. 15 Ad. 15 p.22 diagrams states; char. 17 Ad. 17 p.23 diagrams hair attitudes; char. 20 Ad. 20 p.23 diagrams petal arrangements. No Ad. 5, Ad. 11 or Ad. 18 is printed.",
        "PACK-EXPAND-027 caveats: do not invent numeric stolon counts, pigment concentrations, gloss or reflectance values, leaflet ratio cut-offs, curvature angles, incision-depth units, hair-angle cut-offs or petal-overlap measurements. Char. 5 prints no Ad. 5; char. 11 prints no Ad. 11 and no numeric ratio cut-offs; char. 18 prints no Ad. 18; declare lighting, leaf/stolon/flower position, sample number and scoring basis. Char. 12 is PQ encoded nominal 1-3; chars. 5 and 6 are grouped ordinal (1-9 and 1-5 respectively); chars. 9, 10, 13, 14, 15, 17, 18 and 20 are grouped ordinal. Declare handling of remontant varieties for key (c) and key (b), and handling of terminal flowers for key (b).",
        "PACK-EXPAND-027 CO_372 lookup: full local strawberry workbook CO_372.xlsx (132 variables) inspected on 2026-12-22. No mapping accepted. For char 5 only, candidate-related variables CO_372:0000103 (1-9 RUNNERNUM scale; 1=no runners, 9=hundreds; method observe/rate runners per plant), CO_372:0000131 (1-7 RUNNERNUM scale; 1=absent or very weak, 3=few, 5=medium, 7=many) and CO_372:0000382 (count; harvest/count runners from a single crown on a single day) cover runner/stolon number but differ in scale structure, growth-stage basis and method (agronomic context, plant development) from UPOV char 5 (key (c) end of bearing, grouped plant states). Nearest terms for other traits are incompatible: CO_372:0000033 fruit skin gloss (1-9, fruit skin, harvest) is not leaf glossiness; CO_372:0000413 leaf pubescence density (trichome density on leaf surface, 1-3, image capture) is not petiole hair attitude; CO_372:0000173 flower petal number average (numerical) is not petal arrangement; CO_372:0000138/0000139 plant habit (erectness of leaves) is not leaf cross-section profile; CO_372:0000079 fruit total anthocyanin content (mg/L) is not stolon or stipule coloration; no candidate exists for leaf rugosity, terminal leaflet length/width ratio, base shape, margin type, margin incision depth, or stolon/stipule anthocyanin coloration.",
        "PACK-EXPAND-027 legacy and prior-mission metadata: all 64 pre-existing records (Wave 3 records 01-16 with legacy short locators and source_release '2010'; PACK-EXPAND-004 records 17-64 with full PDF SHA-256 locators and source_release 'TG/22/11 (2023-08-31)') and source 01 remain byte-unchanged. New 027 records use full PDF SHA-256 locators, source_release 'TG/22/11 (2023-08-31)', accessed date 2026-12-22 and local-code token '-upov22-'.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-027 (2026-12-22) added 12 candidate strawberry stolon, leaf, petiole, stipule and flower descriptors from TG/22/11 (chars. 5, 6, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20); pre-existing 64 records unchanged; strawberry now has 28 trait slugs / 112 records; see reports/pack-expansion-027/."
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
        "before_distinct_trait_slugs": 16,
        "before_trait_records": 16,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 28,
        "after_trait_records": 28,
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
        "pre_existing_metadata_note": "Records 1-16 (Wave 3 pending-packs) use short locators without a PDF SHA and source_release '2010'; records 17-64 (PACK-EXPAND-004) include full PDF SHA-256 locators and source_release 'TG/22/11 (2023-08-31)'. All 64 remain byte-unchanged. PACK-EXPAND-027 records use full SHA-256 locators, local_code token '-upov22-' and source_release 'TG/22/11 (2023-08-31)'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-027: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
