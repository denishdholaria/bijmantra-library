#!/usr/bin/env python3
"""PACK-EXPAND-025: apple leaf, flower and fruit descriptors from UPOV TG/14/10.

Adds twelve unused quantitative characteristics from the existing apple
source 01 (UPOV TG/14/10 Apple, 2023-10-24):

   7  Leaf blade: length
   9  Leaf blade: ratio length/width
  11  Leaf blade: glossiness
  15  Leaf: ratio length of leaf blade / length of petiole
  16  Petiole: extent of anthocyanin coloration from base
  19  Flower: position of stigmas relative to anthers
  20  Flower: anthocyanin coloration at base of filament
  21  Young fruit: relative area of over color
  27  Fruit: ribbing
  28  Fruit: crowning at calyx end
  31  Fruit: intensity of over color
  34  Fruit: conspicuousness of stripes

Pre-existing 112 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 113-160, 48 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "apple" / "0.1.0"
RUN = "PACK-EXPAND-025 apple leaf, flower and fruit descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "868dcb81a470f221a54e10ec87ed7cbbecb768af"
MARKER = "PACK-EXPAND-025"
NAMESPACE = "bm-apple-wave3"
ID_PREFIX = "c3700001-0000-4000-8000-"
SOURCE_ID = "c3700000-0000-4000-8000-000000000001"
SHA = "905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16"
RELEASE = "TG/14/10 (2023-10-24)"
CITATION = "UPOV TG/14/10 Apple (2023-10-24)"
TAXON = "Malus domestica (Suckow) Borkh."

NINE_SHORT = [
    "very short", "very short to short", "short", "short to medium",
    "medium", "medium to long", "long", "long to very long", "very long",
]
NINE_LOW_HIGH = [
    "very low", "very low to low", "low", "low to medium", "medium",
    "medium to high", "high", "high to very high", "very high",
]
NINE_LIGHT_DARK = [
    "very light", "very light to light", "light", "light to medium",
    "medium", "medium to dark", "dark", "dark to very dark", "very dark",
]
NINE_YOUNG_AREA = [
    "absent or very small", "very small to small", "small",
    "small to medium", "medium", "medium to large", "large",
    "large to very large", "very large",
]
THREE_ABSENT_WEAK = ["absent or weak", "medium", "strong"]


def scale_description(states):
    return "UPOV states: " + "; ".join(
        f"{i} {state}" for i, state in enumerate(states, 1)
    ) + "."


TRAITS = [
    dict(
        code="leaf-blade-length-upov14",
        label="Leaf blade length (apple, UPOV TG/14 char. 7)",
        characteristic="7",
        name="Leaf blade: length",
        table_page="10",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(c)"],
        key_page="key (c) printed p.26",
        stage_text="stages 71-77",
        explanation="Ad. 7 printed p.28",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "leaf blade (length)",
        },
        trait_definition=(
            "Leaf blade length in grouped UPOV states from very short to very "
            "long (UPOV characteristic 7, QN)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third "
            "of vigorous vegetative current-season shoots (key (c)), classify "
            "leaf blade length into grouped UPOV states 1-9 from very short "
            "to very long (TG characteristic 7; Ad. 7 printed p.28)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "assign leaf blade length state 1 very short to 9 very long; "
            "record measured leaf blade length alongside where taken."
        ),
        sampling_unit="fully developed leaves from the middle third of vigorous current-season shoots (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to mm or cm without study measurement.",
            "Ad. 7 is printed at p.28 without numeric cut-offs or a measurement unit; declare leaf position, instrument, sample size and measurement basis, and retain measured lengths alongside where taken.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77; keep this trait distinct from leaf blade width (characteristic 8) and leaf blade ratio (characteristic 9).",
        ],
        scale_type="ordinal",
        states=NINE_SHORT,
    ),
    dict(
        code="leaf-blade-length-width-ratio-upov14",
        label="Leaf blade length/width ratio (apple, UPOV TG/14 char. 9)",
        characteristic="9",
        name="Leaf blade: ratio length/width",
        table_page="11",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(c)"],
        key_page="key (c) printed p.26",
        stage_text="stages 71-77",
        explanation="Ad. 9 printed p.28 (refers to Ad. 7)",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "leaf blade (length/width ratio)",
        },
        trait_definition=(
            "Leaf blade ratio of length to width in grouped UPOV states from "
            "very low to very high (UPOV characteristic 9, QN)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third "
            "of vigorous vegetative current-season shoots (key (c)), assign "
            "leaf blade length/width ratio into grouped UPOV states 1-9 from "
            "very low to very high (TG characteristic 9; Ad. 9 referring to "
            "Ad. 7)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "assign the leaf blade length/width ratio state 1 very low to 9 "
            "very high; record measured blade length, width and derived ratio "
            "alongside where taken."
        ),
        sampling_unit="fully developed leaves from the middle third of vigorous current-season shoots (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to a numeric ratio without study measurement.",
            "Ad. 9 refers to Ad. 7 without printing a separate measurement protocol; declare leaf position, instrument, sample size and calculation basis, and retain measured lengths, widths and derived ratios alongside where taken.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77; do not algebraically convert grouped length or width states to this ratio scale.",
        ],
        scale_type="ordinal",
        states=NINE_LOW_HIGH,
    ),
    dict(
        code="leaf-blade-glossiness-upov14",
        label="Leaf blade glossiness (apple, UPOV TG/14 char. 11)",
        characteristic="11",
        name="Leaf blade: glossiness",
        table_page="11",
        upov_type="QN",
        assessment="VG",
        keys=["(c)"],
        key_page="key (c) printed p.26",
        stage_text="stages 71-77",
        explanation="no Ad. 11 printed",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "leaf blade (glossiness)",
        },
        trait_definition=(
            "Leaf blade glossiness in UPOV states absent or weak, medium or "
            "strong (UPOV characteristic 11, QN)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third "
            "of vigorous vegetative current-season shoots (key (c)), classify "
            "leaf blade glossiness into UPOV states 1 absent or weak, 2 medium "
            "or 3 strong (TG characteristic 11)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "assign leaf blade glossiness state 1 absent or weak, 2 medium "
            "or 3 strong."
        ),
        sampling_unit="fully developed leaves from the middle third of vigorous current-season shoots (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not impose gloss units, reflectance scores or dimensions.",
            "The source prints no individual explanation Ad. 11; declare lighting, viewing angle, leaf position, number of leaves assessed and any reference used for glossiness.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77.",
        ],
        scale_type="ordinal",
        states=["absent or weak", "medium", "strong"],
    ),
    dict(
        code="leaf-petiole-length-ratio-upov14",
        label="Leaf blade/petiole length ratio (apple, UPOV TG/14 char. 15)",
        characteristic="15",
        name="Leaf: ratio length of leaf blade / length of petiole",
        table_page="12",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(c)"],
        key_page="key (c) printed p.26",
        stage_text="stages 71-77",
        explanation="Ad. 15 printed p.29 (refers to Ad. 7)",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "leaf (blade/petiole length ratio)",
        },
        trait_definition=(
            "Ratio of leaf blade length to petiole length in grouped UPOV "
            "states from very low to very high (UPOV characteristic 15, QN)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third "
            "of vigorous vegetative current-season shoots (key (c)), assign "
            "the ratio of leaf blade length to petiole length into grouped "
            "UPOV states 1-5 from very low to very high (TG characteristic 15; "
            "Ad. 15 referring to Ad. 7)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "assign the ratio of leaf blade length to petiole length state 1 "
            "very low, 2 low, 3 medium, 4 high or 5 very high; record measured "
            "blade and petiole lengths and derived ratio alongside where taken."
        ),
        sampling_unit="fully developed leaves from the middle third of vigorous current-season shoots (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert states to a numeric ratio without study measurement.",
            "Ad. 15 refers to Ad. 7 without printing a separate measurement protocol; declare leaf position, instrument, sample size and calculation basis, and retain measured lengths and derived ratios alongside where taken.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77; keep distinct from leaf blade length (characteristic 7) and petiole length (characteristic 14).",
        ],
        scale_type="ordinal",
        states=["very low", "low", "medium", "high", "very high"],
    ),
    dict(
        code="petiole-anthocyanin-extent-upov14",
        label="Petiole extent of anthocyanin colouration from base (apple, UPOV TG/14 char. 16)",
        characteristic="16",
        name="Petiole: extent of anthocyanin coloration from base",
        table_page="13",
        upov_type="QN",
        assessment="VG",
        keys=["(c)"],
        key_page="key (c) printed p.26",
        stage_text="stages 71-77",
        explanation="no Ad. 16 printed",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "petiole (anthocyanin coloration extent)",
        },
        trait_definition=(
            "Extent of anthocyanin colouration from the base of the petiole in "
            "UPOV states from absent or very small to very large (UPOV "
            "characteristic 16, QN)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third "
            "of vigorous vegetative current-season shoots (key (c)), classify "
            "the extent of anthocyanin colouration from the petiole base into "
            "UPOV states 1-5 from absent or very small to very large (TG "
            "characteristic 16)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "assign the extent of anthocyanin colouration from the petiole "
            "base state 1 absent or very small, 2 small, 3 medium, 4 large or "
            "5 very large."
        ),
        sampling_unit="fully developed leaves from the middle third of vigorous current-season shoots (VG)",
        assumptions=[
            "Grouped ordinal states 1-5; do not invent percentage cut-offs or pigment measurements.",
            "The source prints no individual explanation Ad. 16; declare lighting, leaf position, number of leaves assessed and how the extent from the petiole base is scored.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77; keep distinct from petiole length (characteristic 14).",
        ],
        scale_type="ordinal",
        states=["absent or very small", "small", "medium", "large", "very large"],
    ),
    dict(
        code="flower-stigma-position-upov14",
        label="Flower stigma position relative to anthers (apple, UPOV TG/14 char. 19)",
        characteristic="19",
        name="Flower: position of stigmas relative to anthers",
        table_page="13",
        upov_type="QN",
        assessment="VG",
        keys=["(d)"],
        key_page="key (d) printed p.26",
        stage_text="stages 60-65",
        explanation="Ad. 19 printed p.30",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "60-65 (second or subsequent flowers at anther dehiscence)",
            "anatomy": "flower (stigma position)",
        },
        trait_definition=(
            "Position of stigmas relative to anthers: below, same level or "
            "above (UPOV characteristic 19, QN)."
        ),
        method_definition=(
            "At stages 60-65, examine second or subsequent flowers at the start "
            "of anther dehiscence (key (d)) and classify stigma position "
            "relative to anthers into UPOV states 1 below, 2 same level or 3 "
            "above (TG characteristic 19; Ad. 19 printed p.30)."
        ),
        procedure=(
            "On second or subsequent flowers at the start of anther "
            "dehiscence (key (d)) at stages 60-65, assign stigma position "
            "state 1 below, 2 same level or 3 above relative to the anthers."
        ),
        sampling_unit="second or subsequent flowers at start of anther dehiscence (VG)",
        assumptions=[
            "Key (d) specifies second or subsequent flowers at the start of anther dehiscence; do not use first flowers or later flower stages.",
            "Ad. 19 is a three-state diagram without dimensions; declare flower position, number of flowers assessed and whether anther dehiscence was verified.",
            "States 1-3 are ordered below/same level/above as printed; do not convert them to distances without study measurement.",
        ],
        scale_type="ordinal",
        states=["below", "same level", "above"],
    ),
    dict(
        code="flower-filament-anthocyanin-upov14",
        label="Flower anthocyanin colouration at base of filament (apple, UPOV TG/14 char. 20)",
        characteristic="20",
        name="Flower: anthocyanin coloration at base of filament",
        table_page="14",
        upov_type="QN",
        assessment="VG",
        keys=["(d)"],
        key_page="key (d) printed p.26",
        stage_text="stages 65-69",
        explanation="Ad. 20 printed p.30",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "65-69 (second or subsequent flowers; Ad. 20 just after petal drop)",
            "anatomy": "flower (filament base anthocyanin coloration)",
        },
        trait_definition=(
            "Anthocyanin colouration at the base of the filament in UPOV "
            "states from absent or very weak to very strong (UPOV "
            "characteristic 20, QN)."
        ),
        method_definition=(
            "At stages 65-69, examine second or subsequent flowers under key "
            "(d), noting Ad. 20's instruction to observe just after petal drop, "
            "and classify anthocyanin colouration at the base of the filament "
            "into UPOV states 1-5 from absent or very weak to very strong (TG "
            "characteristic 20)."
        ),
        procedure=(
            "On second or subsequent flowers (key (d)) at stages 65-69, "
            "observe just after petal drop as directed in Ad. 20, and assign "
            "anthocyanin colouration at the filament base state 1 absent or "
            "very weak, 2 weak, 3 medium, 4 strong or 5 very strong."
        ),
        sampling_unit="second or subsequent flowers at stages 65-69, observed just after petal drop (VG)",
        assumptions=[
            "Key (d) specifies second or subsequent flowers at the start of anther dehiscence, whereas Ad. 20 states observations should be made just after petal drop; preserve both printed instructions, declare the timing used and do not silently reconcile them.",
            "Grouped ordinal states 1-5; do not invent pigment concentrations or colour charts.",
            "Declare flower position, number of flowers assessed, lighting and petal-drop timing; keep distinct from petal arrangement (characteristic 18).",
        ],
        scale_type="ordinal",
        states=["absent or very weak", "weak", "medium", "strong", "very strong"],
    ),
    dict(
        code="young-fruit-over-colour-area-upov14",
        label="Young fruit relative area of over colour (apple, UPOV TG/14 char. 21)",
        characteristic="21",
        name="Young fruit: relative area of over color",
        table_page="14",
        upov_type="QN",
        assessment="VG",
        keys=[],
        key_page="no key printed",
        stage_text="stages 73-74",
        explanation="no Ad. 21 printed",
        domains=["morphology", "quality"],
        scope={
            "stage": "73-74 (young fruit)",
            "anatomy": "young fruit (relative area of over colour)",
        },
        trait_definition=(
            "Relative area of over colour on young fruit in grouped UPOV "
            "states from absent or very small to very large (UPOV "
            "characteristic 21, QN)."
        ),
        method_definition=(
            "At stages 73-74 on young fruit, classify the relative area of "
            "over colour into grouped UPOV states 1-9 from absent or very "
            "small to very large (TG characteristic 21; no key is printed)."
        ),
        procedure=(
            "On young fruit at stages 73-74, assign relative area of over "
            "colour state 1 absent or very small, 2 very small to small, 3 "
            "small, 4 small to medium, 5 medium, 6 medium to large, 7 large, "
            "8 large to very large or 9 very large."
        ),
        sampling_unit="young fruit at stages 73-74 (VG)",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to percent area or dimensions without study measurement.",
            "The Table of Characteristics prints no key for characteristic 21 and no individual explanation Ad. 21; declare lighting, fruit size/stage, number of fruits and how relative over-colour area is estimated.",
            "Keep distinct from relative area of over colour on mature fruit (characteristic 32) and from young fruit size; do not algebraically map the two scales.",
        ],
        scale_type="ordinal",
        states=NINE_YOUNG_AREA,
    ),
    dict(
        code="fruit-ribbing-upov14",
        label="Fruit ribbing (apple, UPOV TG/14 char. 27)",
        characteristic="27",
        name="Fruit: ribbing",
        table_page="16",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="no Ad. 27 printed",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (ribbing)",
        },
        trait_definition=(
            "Fruit ribbing in UPOV states absent or weak, medium or strong "
            "(UPOV characteristic 27, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify fruit "
            "ribbing into UPOV states 1 absent or weak, 2 medium or 3 strong "
            "(TG characteristic 27)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign fruit "
            "ribbing state 1 absent or weak, 2 medium or 3 strong."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not invent rib counts, angles or dimensions.",
            "The source prints no individual explanation Ad. 27; declare how ribbing is observed (visual/tactile), number of fruits and fruit orientation.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from fruit shape (characteristic 26) and crowning at calyx end (characteristic 28).",
        ],
        scale_type="ordinal",
        states=THREE_ABSENT_WEAK,
    ),
    dict(
        code="fruit-calyx-crowning-upov14",
        label="Fruit crowning at calyx end (apple, UPOV TG/14 char. 28)",
        characteristic="28",
        name="Fruit: crowning at calyx end",
        table_page="17",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="no Ad. 28 printed",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (crowning at calyx end)",
        },
        trait_definition=(
            "Fruit crowning at the calyx end in UPOV states absent or weak, "
            "medium or strong (UPOV characteristic 28, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify "
            "crowning at the calyx end into UPOV states 1 absent or weak, 2 "
            "medium or 3 strong (TG characteristic 28)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign fruit "
            "crowning at the calyx end state 1 absent or weak, 2 medium or 3 "
            "strong."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not invent dimensions, angles or prominence scores.",
            "The source prints no individual explanation Ad. 28; declare viewing angle, lighting, number of fruits and how crowning at the calyx end is assessed.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from fruit ribbing (characteristic 27) and eye-basin traits (characteristics 40-43).",
        ],
        scale_type="ordinal",
        states=THREE_ABSENT_WEAK,
    ),
    dict(
        code="fruit-over-colour-intensity-upov14",
        label="Fruit intensity of over colour (apple, UPOV TG/14 char. 31)",
        characteristic="31",
        name="Fruit: intensity of over color",
        table_page="18",
        upov_type="QN",
        assessment="VG",
        keys=["(e)", "(f)"],
        key_page="keys (e)/(f) printed p.26",
        stage_text="stage 89",
        explanation="no Ad. 31 printed",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (intensity of over colour)",
        },
        trait_definition=(
            "Intensity of over colour in grouped UPOV states from very light "
            "to very dark (UPOV characteristic 31, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "intensity of over colour (second colour flush over ground colour, "
            "key (f)) into grouped UPOV states 1-9 from very light to very "
            "dark (TG characteristic 31)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign intensity "
            "of over colour state 1 very light, 2 very light to light, 3 "
            "light, 4 light to medium, 5 medium, 6 medium to dark, 7 dark, 8 "
            "dark to very dark or 9 very dark; over colour is the second "
            "colour flush over ground colour (key (f))."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Key (f) defines over colour as a second colour flush developing over ground colour; do not confuse with ground colour (characteristic 29), hue of over colour (characteristic 30) or relative area of over colour (characteristic 32).",
            "Grouped ordinal states 1-9; no absent state is printed for intensity of over colour; declare how fruits lacking over colour are handled and do not invent an extra state.",
            "The source prints no individual explanation Ad. 31 and does not specify bloom removal for this characteristic; declare lighting, viewing conditions, sample number and measurement basis.",
        ],
        scale_type="ordinal",
        states=NINE_LIGHT_DARK,
    ),
    dict(
        code="fruit-stripe-conspicuousness-upov14",
        label="Fruit conspicuousness of stripes (apple, UPOV TG/14 char. 34)",
        characteristic="34",
        name="Fruit: conspicuousness of stripes",
        table_page="19",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="no Ad. 34 printed",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (conspicuousness of stripes)",
        },
        trait_definition=(
            "Conspicuousness of stripes on the fruit in UPOV states absent or "
            "weak, medium or strong (UPOV characteristic 34, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "conspicuousness of stripes into UPOV states 1 absent or weak, 2 "
            "medium or 3 strong (TG characteristic 34)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign "
            "conspicuousness of stripes state 1 absent or weak, 2 medium or 3 "
            "strong."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not invent stripe counts, widths, contrast scores or dimensions.",
            "The source prints no individual explanation Ad. 34 and prints key (e) only for this characteristic; declare lighting, viewing conditions, number of fruits and how stripes are assessed.",
            "Keep distinct from pattern of over colour (characteristic 33) and intensity of over colour (characteristic 31); state 1 includes absent or weak stripes as printed.",
        ],
        scale_type="ordinal",
        states=THREE_ABSENT_WEAK,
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
    keys = ""
    if trait["keys"]:
        if len(trait["keys"]) == 1:
            keys = f", key {trait['keys'][0]}"
        else:
            keys = ", keys " + "/".join(trait["keys"])
    return (
        f"{CITATION}, Table of Characteristics characteristic "
        f"{trait['characteristic']} ({trait['upov_type']}, "
        f"{trait['assessment']}{keys}, {trait['stage_text']}), printed "
        f"p.{trait['table_page']}; {trait['key_page']}; "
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
        new_files.append((f"{file_number:02d}-{trait['code']}-scale.json", scale_rec))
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
        new_files.append((f"{file_number:02d}-{trait['code']}-variable.json", variable_rec))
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

    assert suffix == 161 and file_number == 161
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
        "PACK-EXPAND-025 adds 12 apple quantitative characteristics from TG/14/10 (chars. 7, 9, 11, 15, 16, 19, 20, 21, 27, 28, 31, 34) as 48 candidate records (suffixes 113-160). All 12 scales are grouped ordinal UPOV states (QN); no numeric measurement units or thresholds are printed for these grouped scales and underlying measurements should be retained per study where taken.",
        "PACK-EXPAND-025 preserves printed conditional keys and stages: chars. 7, 9, 11, 15 and 16 use key (c) on fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77; chars. 19 and 20 use key (d) on second or subsequent flowers at anther dehiscence (stages 60-65 and 65-69 respectively), while Ad. 20 directs observations just after petal drop; char. 21 prints no key and is observed on young fruit at stages 73-74; chars. 27, 28 and 34 use key (e) ripe-for-eating fruits at stage 89; char. 31 uses keys (e)/(f) at stage 89. Ad. 20 and key (d) timing must both be disclosed without silent reconciliation.",
        "PACK-EXPAND-025 prints no individual explanations Ad. 11, 16, 21, 27, 28, 31 or 34; Ad. 7 is printed at p.28 without numeric cut-offs and chars. 9 and 15 refer to Ad. 7; Ad. 19 and Ad. 20 are printed at p.30. Char. 31 has no absent/not-visible intensity state and char. 21 prints no key; declare sampling, lighting, assessment conditions and handling of fruits lacking over colour or stripes, and do not invent units, percentages, angles or extra states.",
        "PACK-EXPAND-025 CO_370 lookup: full local CO_370 workbook (53 variables) inspected on 2026-12-22; no compatible candidate found for leaf blade length, leaf ratio, glossiness, leaf/petiole ratio, petiole anthocyanin extent, stigma position, filament anthocyanin, young-fruit over-colour area, ribbing, calyx-end crowning, over-colour intensity or stripe conspicuousness. Nearest CO_370 terms are incompatible: mature-fruit sorter red-colour class distribution counts CO_370:0000868-0000896, fruit size-class counts CO_370:0000899-0000918, and flowering dates CO_370:0000924, CO_370:0000928 and CO_370:0000931; no mapping accepted.",
        "PACK-EXPAND-025 legacy and prior-mission metadata: all 112 pre-existing records (including earlier legacy short-locator records 01-16 and PACK-EXPAND-004/024 records) and source 01 remain byte-unchanged. New 025 records use full PDF SHA-256 locators, source_release 'TG/14/10 (2023-10-24)', accessed date 2026-12-22 and local-code token '-upov14-'.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-025 (2026-12-22) added 12 candidate apple leaf/flower/fruit quantitative descriptors from TG/14/10 (chars. 7, 9, 11, 15, 16, 19, 20, 21, 27, 28, 31, 34); pre-existing 112 records unchanged; see reports/pack-expansion-025/."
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
        "crop": "apple",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 28,
        "before_trait_records": 28,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 40,
        "after_trait_records": 40,
        "before_hashes": before_hashes,
        "source_file_sha256": source_before_hash,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Apple TG/14/10",
            "publisher": "International Union for the Protection of New Varieties of Plants (UPOV)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local 48-page copy re-verified 2026-12-22 against source 01 recorded SHA-256; UPOV TG/14/10 URL retained in source metadata",
            "url": "https://www.upov.int/documents/d/upov/tg-documents-en-tg014.pdf",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-16 (Wave 3 pending-packs) use short characteristic locators without a PDF SHA and source_release '2010'; records 17-64 (PACK-EXPAND-004) include the full PDF SHA-256 and locators with source_release 'TG/14/10 (2023-10-24)'; records 65-112 (PACK-EXPAND-024) include full SHA-256 locators and '-upov14-' tokens. All 112 remain byte-unchanged. PACK-EXPAND-025 records use full SHA-256 locators, local_code token '-upov14-' and source_release 'TG/14/10 (2023-10-24)'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-025: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
