#!/usr/bin/env python3
"""PACK-EXPAND-024: apple characterization descriptors from UPOV TG/14/10.

Adds twelve unused characterization descriptors from the existing apple
source 01 (UPOV TG/14/10 Apple, 2023-10-24):

   3  Tree: habit
   4  One-year-old shoot: length of internode
   8  Leaf blade: width
  12  Leaf blade: incisions of margin
  13  Leaf blade: shape in cross-section
  14  Petiole: length
  18  Flower: arrangement of petals
  25  Fruit: ratio height/diameter
  30  Fruit: hue of over color
  33  Fruit: pattern of over color
  44  Fruit: firmness of flesh
  51  Time of eating maturity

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
PACK = PHENO / "crops" / "apple" / "0.1.0"
RUN = "PACK-EXPAND-024 apple characterization descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "562d658a2f55250183583b0e225cd15fa4355268"
MARKER = "PACK-EXPAND-024"
NAMESPACE = "bm-apple-wave3"
ID_PREFIX = "c3700001-0000-4000-8000-"
SOURCE_ID = "c3700000-0000-4000-8000-000000000001"
SHA = "905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16"
RELEASE = "TG/14/10 (2023-10-24)"
CITATION = "UPOV TG/14/10 Apple (2023-10-24)"
TAXON = "Malus domestica (Suckow) Borkh."


def scale_description(states):
    return "UPOV states: " + "; ".join(
        f"{i} {state}" for i, state in enumerate(states, 1)
    ) + "."


NINE_9_SHORT = [
    "very short", "very short to short", "short", "short to medium",
    "medium", "medium to long", "long", "long to very long", "very long",
]
NINE_9_WIDTH = [
    "very narrow", "very narrow to narrow", "narrow", "narrow to medium",
    "medium", "medium to broad", "broad", "broad to very broad", "very broad",
]
NINE_9_RATIO = [
    "very low", "very low to low", "low", "low to medium",
    "medium", "medium to high", "high", "high to very high", "very high",
]
TIMING_13 = [
    "extremely early", "extremely early to very early", "very early",
    "very early to early", "early", "early to medium", "medium",
    "medium to late", "late", "late to very late", "very late",
    "very late to extremely late", "extremely late",
]

TRAITS = [
    dict(
        code="tree-habit-upov14",
        label="Tree habit (apple, UPOV TG/14 char. 3)",
        characteristic="3",
        name="Tree: habit",
        table_page="8",
        upov_type="PQ",
        assessment="VG",
        keys=["(a)"],
        stage_text="stage 00",
        explanation="key (a) printed p.26; Ad. 3 printed p.27",
        domains=["morphology"],
        scope={
            "stage": "00 (after at least one satisfactory crop; ramified tree type only)",
            "anatomy": "tree (habit)",
        },
        trait_definition=(
            "Tree habit for trees with ramified tree type (characteristic 2): "
            "upright, upright to spreading, spreading, drooping or weeping "
            "(UPOV characteristic 3, PQ)."
        ),
        method_definition=(
            "Assess tree habit at stage 00 after at least one satisfactory crop "
            "(key (a)) on trees with ramified tree type, into UPOV states 1-5 "
            "(TG characteristic 3)."
        ),
        procedure=(
            "Restrict to varieties with ramified tree type (characteristic 2); "
            "after at least one satisfactory crop (key (a)), assign tree habit "
            "state 1 upright, 2 upright to spreading, 3 spreading, 4 drooping "
            "or 5 weeping (stage 00; Ad. 3)."
        ),
        sampling_unit="ramified trees after at least one satisfactory crop (VG)",
        assumptions=[
            "Only applies to varieties with ramified tree type (characteristic 2); columnar varieties are out of scope for this characteristic as printed (Ad. 3).",
            "PQ pseudo-qualitative states are encoded nominal as printed; do not convert habit states to branch angles or dimensions without a declared measurement.",
            "Key (a) requires observations after at least one satisfactory crop; declare tree age, rootstock, training system and number of trees assessed.",
        ],
        scale_type="nominal",
        states=[
            "upright", "upright to spreading", "spreading", "drooping",
            "weeping",
        ],
    ),
    dict(
        code="shoot-internode-length-upov14",
        label="One-year-old shoot internode length (apple, UPOV TG/14 char. 4)",
        characteristic="4",
        name="One-year-old shoot: length of internode",
        table_page="9",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(b)"],
        stage_text="stage 00",
        explanation="key (b) printed p.26; Ad. 4 printed p.27",
        domains=["morphology"],
        scope={
            "stage": "00 (middle third of dormant lateral shoots, after at least one satisfactory crop)",
            "anatomy": "one-year-old shoot (internode)",
        },
        trait_definition=(
            "Length of the internode on one-year-old shoots in grouped UPOV "
            "states from very short to very long (UPOV characteristic 4, QN)."
        ),
        method_definition=(
            "At stage 00 in the middle third of lateral dormant one-year-old "
            "shoots in winter, after at least one satisfactory crop (key (b)), "
            "measure internode length with a vernier caliper gauge (Ad. 4) and "
            "assign grouped UPOV states 1-9 (TG characteristic 4)."
        ),
        procedure=(
            "At stage 00 in winter after at least one satisfactory crop, "
            "observe the middle third of lateral dormant one-year-old shoots "
            "(key (b)), measure internode length with a vernier caliper gauge "
            "(Ad. 4), and assign grouped state 1 very short to 9 very long."
        ),
        sampling_unit="middle third of lateral dormant one-year-old shoots (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to mm without study measurement.",
            "Ad. 4 specifies a vernier caliper gauge for observations; retain measured internode length and caliper precision alongside the state where taken.",
            "Key (b) restricts observations to the middle third of lateral dormant shoots in winter after at least one satisfactory crop; declare shoot selection, number of shoots and tree age.",
        ],
        scale_type="ordinal",
        states=NINE_9_SHORT,
    ),
    dict(
        code="leaf-blade-width-upov14",
        label="Leaf blade width (apple, UPOV TG/14 char. 8)",
        characteristic="8",
        name="Leaf blade: width",
        table_page="10",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(c)"],
        stage_text="stages 71-77",
        explanation="key (c) printed p.26; Ad. 8 printed p.28 (refers to Ad. 7)",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "leaf blade",
        },
        trait_definition=(
            "Leaf blade width in grouped UPOV states from very narrow to very "
            "broad (UPOV characteristic 8, QN)."
        ),
        method_definition=(
            "At stages 71-77, assess width on fully developed leaves from the "
            "middle third of vigorous vegetative current-season shoots "
            "(key (c), Ad. 8 referring to Ad. 7) into grouped UPOV states 1-9 "
            "(TG characteristic 8)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, assign "
            "leaf blade width state 1 very narrow to 9 very broad; record "
            "measured width alongside where taken."
        ),
        sampling_unit="fully developed leaves from the middle third of vigorous current-season shoots (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to mm or cm without study measurement.",
            "Ad. 8 refers to Ad. 7 without printing a separate measurement protocol; declare leaf sampling position, number of leaves and instrument, and retain measured width alongside where taken.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77.",
        ],
        scale_type="ordinal",
        states=NINE_9_WIDTH,
    ),
    dict(
        code="leaf-margin-incisions-upov14",
        label="Leaf blade margin incisions (apple, UPOV TG/14 char. 12)",
        characteristic="12",
        name="Leaf blade: incisions of margin",
        table_page="11",
        upov_type="QN",
        assessment="VG",
        keys=["(c)"],
        stage_text="stages 71-77",
        explanation="key (c) printed p.26; Ad. 12 printed p.28",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "leaf blade margin (distal half)",
        },
        trait_definition=(
            "Predominant type of incision on the distal half of the leaf blade "
            "margin: crenate, crenate to serrate or serrate (UPOV "
            "characteristic 12, QN)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third of "
            "vigorous vegetative current-season shoots (key (c)), observe the "
            "predominant margin incision type in the distal half (Ad. 12) and "
            "assign UPOV state 1 crenate, 2 crenate to serrate or 3 serrate "
            "(TG characteristic 12)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "examine the distal half of the leaf blade margin, determine the "
            "predominant incision type (Ad. 12), and assign state 1 crenate, "
            "2 crenate to serrate or 3 serrate."
        ),
        sampling_unit="fully developed leaves, distal half of blade margin (VG)",
        assumptions=[
            "Ad. 12 restricts observation to the predominant incision type at the distal half; declare how mixed or intermediate margins are handled rather than inventing additional states.",
            "Grouped ordinal states 1-3; do not derive tooth counts, dimensions or serration indices from the state.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77.",
        ],
        scale_type="ordinal",
        states=["crenate", "crenate to serrate", "serrate"],
    ),
    dict(
        code="leaf-blade-cross-section-upov14",
        label="Leaf blade shape in cross-section (apple, UPOV TG/14 char. 13)",
        characteristic="13",
        name="Leaf blade: shape in cross-section",
        table_page="12",
        upov_type="PQ",
        assessment="VG",
        keys=["(c)"],
        stage_text="stages 71-77",
        explanation="key (c) printed p.26; Ad. 13 printed p.29",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "leaf blade (cross-section)",
        },
        trait_definition=(
            "Leaf blade shape in cross-section: v-shaped, concave, flat with "
            "reflexed margins, flat or convex (UPOV characteristic 13, PQ)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third of "
            "vigorous vegetative current-season shoots (key (c)), classify leaf "
            "blade cross-section into UPOV states 1-5 (TG characteristic 13, "
            "Ad. 13)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "examine the blade cross-section and assign state 1 v-shaped, "
            "2 concave, 3 flat with reflexed margins, 4 flat or 5 convex "
            "(Ad. 13)."
        ),
        sampling_unit="fully developed leaves, blade cross-section (VG)",
        assumptions=[
            "PQ pseudo-qualitative states are encoded nominal as printed; do not impose numerical angles, curvature scores or dimensions.",
            "State 3 ('flat with reflexed margins') is distinct from state 4 ('flat'); preserve the printed distinction and Ad. 13 diagram definitions.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77; declare leaf sectioning method and sample size.",
        ],
        scale_type="nominal",
        states=[
            "v-shaped", "concave", "flat with reflexed margins", "flat",
            "convex",
        ],
    ),
    dict(
        code="petiole-length-upov14",
        label="Petiole length (apple, UPOV TG/14 char. 14)",
        characteristic="14",
        name="Petiole: length",
        table_page="12",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(c)"],
        stage_text="stages 71-77",
        explanation="key (c) printed p.26; Ad. 14 printed p.29 (refers to Ad. 7)",
        domains=["morphology"],
        scope={
            "stage": "71-77",
            "anatomy": "petiole",
        },
        trait_definition=(
            "Petiole length in grouped UPOV states from very short to very "
            "long (UPOV characteristic 14, QN)."
        ),
        method_definition=(
            "At stages 71-77 on fully developed leaves from the middle third of "
            "vigorous vegetative current-season shoots (key (c), Ad. 14 "
            "referring to Ad. 7), assign petiole length into grouped UPOV "
            "states 1-9 (TG characteristic 14)."
        ),
        procedure=(
            "On fully developed leaves from the middle third of vigorous "
            "vegetative current-season shoots (key (c)) at stages 71-77, "
            "assign petiole length state 1 very short to 9 very long; record "
            "measured petiole length alongside where taken."
        ),
        sampling_unit="fully developed leaves, petiole (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to mm or cm without study measurement.",
            "Ad. 14 refers to Ad. 7 without printing a separate petiole measurement protocol; declare leaf sampling position, number of leaves and instrument, and retain measured petiole length alongside where taken.",
            "Key (c) restricts observations to fully developed leaves from the middle third of vigorous vegetative current-season shoots at stages 71-77.",
        ],
        scale_type="ordinal",
        states=NINE_9_SHORT,
    ),
    dict(
        code="flower-petal-arrangement-upov14",
        label="Flower petal arrangement (apple, UPOV TG/14 char. 18)",
        characteristic="18",
        name="Flower: arrangement of petals",
        table_page="13",
        upov_type="QN",
        assessment="VG",
        keys=["(d)"],
        stage_text="stages 60-65",
        explanation="key (d) printed p.26; Ad. 18 printed p.29",
        domains=["morphology", "reproductive"],
        scope={
            "stage": "60-65 (second or subsequent flowers at anther dehiscence)",
            "anatomy": "flower (petals)",
        },
        trait_definition=(
            "Arrangement of petals: free, intermediate or overlapping (UPOV "
            "characteristic 18, QN)."
        ),
        method_definition=(
            "At stages 60-65, examine second or subsequent flowers at the start "
            "of anther dehiscence (key (d)) and assign petal arrangement state "
            "1 free, 2 intermediate or 3 overlapping (TG characteristic 18, "
            "Ad. 18)."
        ),
        procedure=(
            "On second or subsequent flowers at the start of anther dehiscence "
            "(key (d)) at stages 60-65, assign petal arrangement state 1 free, "
            "2 intermediate or 3 overlapping (Ad. 18)."
        ),
        sampling_unit="second or subsequent flowers at start of anther dehiscence (VG)",
        assumptions=[
            "Key (d) specifies second or subsequent flowers at the start of anther dehiscence; do not use first flowers or later flower stages.",
            "State 2 ('intermediate') is a printed source category between free and overlapping; preserve states 1-3 as ordinal without inventing overlap percentages.",
            "Declare flower position, number of flowers assessed and whether anther dehiscence was verified.",
        ],
        scale_type="ordinal",
        states=["free", "intermediate", "overlapping"],
    ),
    dict(
        code="fruit-height-diameter-ratio-upov14",
        label="Fruit height/diameter ratio (apple, UPOV TG/14 char. 25)",
        characteristic="25",
        name="Fruit: ratio height/diameter",
        table_page="16",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(e)"],
        stage_text="stage 89",
        explanation="key (e) printed p.26; no Ad. 25 printed",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (height/diameter ratio)",
        },
        trait_definition=(
            "Fruit ratio of height to diameter in grouped UPOV states from "
            "very low to very high (UPOV characteristic 25, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign fruit "
            "height/diameter ratio into grouped UPOV states 1-9 from very low "
            "to very high (TG characteristic 25); retain measured height and "
            "diameter alongside where taken."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign the "
            "height/diameter ratio state 1 very low to 9 very high; record "
            "measured fruit height and diameter and the derived ratio alongside "
            "where taken."
        ),
        sampling_unit="ripe fruits (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-9; do not convert states to a numeric ratio without study measurement.",
            "The source prints no individual explanation Ad. 25; declare how height and diameter are measured, number of fruits and orientation, and retain measurements alongside where taken.",
            "Keep the ratio state distinct from fruit height (characteristic 23) and fruit diameter (characteristic 24) states; no algebraic conversion between grouped scales is defined.",
        ],
        scale_type="ordinal",
        states=NINE_9_RATIO,
    ),
    dict(
        code="fruit-over-colour-hue-upov14",
        label="Fruit hue of over colour (apple, UPOV TG/14 char. 30)",
        characteristic="30",
        name="Fruit: hue of over color",
        table_page="17",
        upov_type="PQ",
        assessment="VG",
        keys=["(e)", "(f)"],
        stage_text="stage 89",
        explanation="keys (e)/(f) printed p.26; Ad. 30 printed p.32",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (over colour hue)",
        },
        trait_definition=(
            "Hue of over colour (second/flush colour over ground colour) after "
            "removing bloom: orange red, pink red, red, purple red or brown red "
            "(UPOV characteristic 30, PQ)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, remove bloom "
            "(Ad. 30) and classify hue of over colour (second/flush colour, "
            "key (f)) into UPOV states 1-5 (TG characteristic 30)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, remove bloom "
            "(Ad. 30), then classify over-colour hue as state 1 orange red, "
            "2 pink red, 3 red, 4 purple red or 5 brown red; over colour is "
            "the second colour flush over ground colour (key (f))."
        ),
        sampling_unit="ripe fruits, bloom removed (VG)",
        assumptions=[
            "Key (f) defines over colour as a second colour flush developing over ground colour; do not confuse with ground colour (characteristic 29).",
            "Ad. 30 requires observations after removing bloom; declare bloom removal method, lighting and sample number.",
            "The source prints no 'absent' or 'not visible' state for hue of over colour; declare how fruits lacking over colour are handled and do not invent an extra state.",
        ],
        scale_type="nominal",
        states=["orange red", "pink red", "red", "purple red", "brown red"],
    ),
    dict(
        code="fruit-over-colour-pattern-upov14",
        label="Fruit pattern of over colour (apple, UPOV TG/14 char. 33)",
        characteristic="33",
        name="Fruit: pattern of over color",
        table_page="19",
        upov_type="PQ",
        assessment="VG",
        keys=["(e)", "(f)"],
        stage_text="stage 89",
        explanation="keys (e)/(f) printed p.26; Ad. 33 printed p.32",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (over colour pattern)",
        },
        trait_definition=(
            "Pattern of over colour (second/flush colour over ground colour): "
            "only solid flush, solid flush with stripes, only stripes, flushed "
            "and mottled, flushed striped and mottled, or marbled (UPOV "
            "characteristic 33, PQ)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify pattern "
            "of over colour (key (f)) into UPOV states 1-6 (TG characteristic "
            "33, Ad. 33)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify "
            "over-colour pattern into state 1 only solid flush, 2 solid flush "
            "with stripes, 3 only stripes, 4 flushed and mottled, 5 flushed, "
            "striped and mottled or 6 marbled (Ad. 33); over colour is the "
            "second colour flush over ground colour (key (f))."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Key (f) defines over colour as a second colour flush over ground colour; do not confuse pattern of over colour with hue (characteristic 30) or relative area (characteristic 32).",
            "The source diagram for state 3 prints 'only stripes (no flush)'; keep the printed table state label and do not merge it with state 2 or 5.",
            "No absent state is printed for pattern of over colour; declare how fruits lacking over colour are handled and do not invent an extra state.",
        ],
        scale_type="nominal",
        states=[
            "only solid flush", "solid flush with stripes", "only stripes",
            "flushed and mottled", "flushed, striped and mottled", "marbled",
        ],
    ),
    dict(
        code="fruit-flesh-firmness-upov14",
        label="Fruit flesh firmness (apple, UPOV TG/14 char. 44)",
        characteristic="44",
        name="Fruit: firmness of flesh",
        table_page="21",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(e)"],
        stage_text="stage 89",
        explanation="key (e) printed p.26; Ad. 44 printed p.34",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit flesh",
        },
        trait_definition=(
            "Firmness of fruit flesh in grouped UPOV states from very soft to "
            "very firm (UPOV characteristic 44, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assess flesh "
            "firmness into grouped UPOV states 1-5; measurements may be made "
            "using a penetrometer (Ad. 44, TG characteristic 44)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign flesh "
            "firmness state 1 very soft, 2 soft, 3 medium, 4 firm or 5 very "
            "firm; where a penetrometer is used (Ad. 44), record instrument, "
            "probe, settings and replicate readings alongside."
        ),
        sampling_unit="ripe fruits, flesh (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert states to kg/cm2, N or other force units without study measurement.",
            "Ad. 44 states observations can be made by measuring with a penetrometer but prints no probe size, speed, sampling location, replication or unit; declare all of these and retain readings alongside where taken.",
            "Keep distinct from quantitative fruit-firmness variables in other systems (for example kg/cm2 averages) and do not equate grouped state 3 with a numeric value.",
        ],
        scale_type="ordinal",
        states=["very soft", "soft", "medium", "firm", "very firm"],
    ),
    dict(
        code="time-of-eating-maturity-upov14",
        label="Time of eating maturity (apple, UPOV TG/14 char. 51)",
        characteristic="51",
        name="Time of eating maturity",
        table_page="25",
        upov_type="QN",
        assessment="MG/VG",
        keys=[],
        stage_text="no stage printed",
        explanation="Ad. 51 printed p.35",
        domains=["phenology"],
        scope={
            "anatomy": "fruit (eating maturity)",
        },
        trait_definition=(
            "Time of eating maturity in grouped UPOV timing states from "
            "extremely early to extremely late (UPOV characteristic 51, QN)."
        ),
        method_definition=(
            "Assign time of eating maturity into grouped UPOV states 1-13 from "
            "extremely early to extremely late (TG characteristic 51, MG/VG); "
            "maturity is reached when the fruit is ripe for eating with optimum "
            "flavour and aroma and can be reached on trees or in cold chambers "
            "(Ad. 51)."
        ),
        procedure=(
            "Assign eating-maturity state 1 extremely early to 13 extremely "
            "late; evaluate when fruit is ripe for eating with optimum "
            "flavour and aroma, whether on trees or in cold chambers, and "
            "may assess starch degradation as described in Ad. 51; record "
            "actual dates and basis alongside where taken."
        ),
        sampling_unit="fruits, on trees or in cold chambers (MG/VG timing basis)",
        assumptions=[
            "13-state grouped ordinal timing scale as printed (notes 1-13); encode verbatim and do not convert states to days.",
            "Ad. 51 states eating maturity can be reached on trees or in cold chambers and can be determined by assessing starch degradation; declare the location, storage conditions and criterion used.",
            "The Table of Characteristics prints no BBCH stage code for characteristic 51; declare the observation timing. Keep distinct from time for harvest (characteristic 50) and time of beginning of flowering (characteristic 49).",
        ],
        scale_type="ordinal",
        states=TIMING_13,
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
        f"p.{trait['table_page']}; {trait['explanation']}. PDF sha256 {SHA}."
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
        "PACK-EXPAND-024 adds 12 apple characteristics from TG/14/10 (chars. 3, 4, 8, 12, 13, 14, 18, 25, 30, 33, 44, 51) as 48 candidate records (suffixes 65-112). All 12 scales are grouped ordinal or nominal UPOV states; no numeric cm/mm/g/days/N thresholds are printed and underlying MG/VG measurements should be retained per study where taken.",
        "PACK-EXPAND-024 characteristic 3 Tree: habit (PQ) is restricted to varieties with ramified tree type (characteristic 2), and key (a) requires at least one satisfactory crop; columnar varieties are out of scope for that characteristic. PQ states (chars. 3, 13, 30, 33) are encoded nominal and QN states (chars. 4, 8, 12, 14, 18, 25, 44, 51) ordinal exactly as printed.",
        "PACK-EXPAND-024 methods preserve printed caveats: char. 4 uses a vernier caliper in the middle third of lateral dormant one-year-old shoots (key (b), Ad. 4); chars. 8 and 14 refer to Ad. 7 without a separate protocol; char. 12 observes predominant incision type at the distal half; char. 13 keeps 'flat with reflexed margins' distinct from 'flat'; char. 18 uses second or subsequent flowers at anther dehiscence (key (d)); char. 25 prints no Ad. 25; char. 30 requires removing bloom (Ad. 30) and using over colour (key (f)); char. 33 diagram labels state 3 'only stripes (no flush)'; char. 44 may use a penetrometer (Ad. 44) but prints no probe/force unit; char. 51 allows eating maturity on trees or in cold chambers, can use starch degradation (Ad. 51), and prints no BBCH stage code — declare protocols, sampling and stage per study.",
        "PACK-EXPAND-024 characteristics 30 and 33 print no 'absent' state for over-colour hue or pattern; declare how fruits lacking over colour are handled and do not invent an extra state. Do not convert grouped UPOV states to measured quantities or equate them with CO_370 quantitative variables.",
        "PACK-EXPAND-024 CO_370 lookup: full local CO_370 workbook (53 variables) inspected on 2026-12-22; no compatible tree-habit, internode, leaf-dimension/margin/cross-section, petiole, petal-arrangement, height/diameter-ratio, over-colour hue/pattern or eating-maturity candidate found. Nearest CO_370 terms are incompatible: sorter red-colour class counts and fruit-size class counts (distribution counts), quantitative flesh firmness kg/cm2 variables (CO_370:0000984, CO_370:0001005; different scale/unit), and flowering/harvest dates, GDD maturity index, starch and eating-quality scores (different scale/trait). No mapping accepted.",
        "PACK-EXPAND-024 legacy metadata limits: records 01-16 (Wave 3 pending-packs) use short locators and source_release '2010'; records 17-64 (PACK-EXPAND-004) use full PDF SHA-256 locators and source_release 'TG/14/10 (2023-10-24)'. All 64 pre-existing records and source 01 remain byte-unchanged. New 024 records use the full SHA-256 locator, source_release 'TG/14/10 (2023-10-24)', accessed date 2026-12-22 and local-code token '-upov14-'.",
        "PACK-EXPAND-024 operational supersession: pre-existing record 18 (tree-type method, PACK-EXPAND-004) notes that tree habit (char. 3) was deferred. That earlier record remains byte-unchanged; char. 3 is now supplied as a candidate at suffixes 65-68 and the earlier deferred note is operationally superseded by this addition without editing the prior file.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-024 (2026-12-22) added 12 candidate apple characterization descriptors from TG/14/10 (chars. 3, 4, 8, 12, 13, 14, 18, 25, 30, 33, 44, 51); pre-existing 64 records unchanged; see reports/pack-expansion-024/."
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
            "title": "Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Apple TG/14/10",
            "publisher": "International Union for the Protection of New Varieties of Plants (UPOV)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local 48-page copy re-verified 2026-12-22 against UPOV TG/14/10 URL and recorded SHA-256",
            "url": "https://www.upov.int/documents/d/upov/tg-documents-en-tg014.pdf",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 01-16 (Wave 3 pending-packs) use short characteristic locators without a PDF SHA and source_release '2010'; records 17-64 (PACK-EXPAND-004) include the full PDF SHA-256 and locators with source_release 'TG/14/10 (2023-10-24)'. All 64 remain byte-unchanged. PACK-EXPAND-024 records use full SHA-256 locators, local_code token '-upov14-' and source_release 'TG/14/10 (2023-10-24)'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-024: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
