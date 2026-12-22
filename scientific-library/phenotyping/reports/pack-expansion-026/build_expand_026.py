#!/usr/bin/env python3
"""PACK-EXPAND-026: remaining apple fruit descriptors from UPOV TG/14/10.

Adds the final eleven unused characteristics from the existing apple source 01
(UPOV TG/14/10 Apple, 2023-10-24), completing all 51 Table of Characteristics:

  35  Fruit: area of russet around stalk attachment
  36  Fruit: area of russet on cheeks
  37  Fruit: area of russet around eye basin
  38  Fruit: number of lenticels
  40  Fruit: depth of stalk cavity
  41  Fruit: calyx eye
  42  Fruit: depth of eye basin
  43  Fruit: width of eye basin
  46  Fruit: secondary color of flesh
  47  Fruit: extent of secondary color of flesh
  48  Flesh color: distribution of pinkish or reddish coloration

Pre-existing 160 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes 161-204, 44 new records).
Candidate status only; no scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "apple" / "0.1.0"
RUN = "PACK-EXPAND-026 remaining apple fruit descriptors (agent)"
DATE = "2026-12-22"
START_COMMIT = "e3879908f92a128f20cff0bc98b6b697f2e0318c"
MARKER = "PACK-EXPAND-026"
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


TRAITS = [
    dict(
        code="fruit-russet-stalk-attachment-upov14",
        label="Fruit area of russet around stalk attachment (apple, UPOV TG/14 char. 35)",
        characteristic="35",
        name="Fruit: area of russet around stalk attachment",
        table_page="19",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 35 printed p.32 (refers to Ad. 40)",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (area of russet around stalk attachment)",
        },
        trait_definition=(
            "Area of russet around the stalk attachment in UPOV states absent "
            "or small, medium or large (UPOV characteristic 35, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "area of russet around the stalk attachment into UPOV states 1 "
            "absent or small, 2 medium or 3 large (TG characteristic 35; "
            "Ad. 35 printed p.32, referring to Ad. 40)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign the area "
            "of russet around the stalk attachment state 1 absent or small, "
            "2 medium or 3 large; treat russet as the dull brown rough finish "
            "on the skin as stated in Ad. 35 and follow the Ad. 40 section "
            "orientation for fruit regions."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not invent percentage cut-offs, dimensions or colour-chart scores.",
            "Ad. 35 refers to Ad. 40 and defines russet as a dull brown rough finish on the skin; the source prints no percent-area thresholds for the three states. Declare lighting, fruit orientation, whether fruit was sectioned, sample number and scoring basis.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from russet on cheeks (characteristic 36), russet around the eye basin (characteristic 37) and over colour (characteristics 30-34).",
        ],
        scale_type="ordinal",
        states=["absent or small", "medium", "large"],
    ),
    dict(
        code="fruit-russet-cheeks-upov14",
        label="Fruit area of russet on cheeks (apple, UPOV TG/14 char. 36)",
        characteristic="36",
        name="Fruit: area of russet on cheeks",
        table_page="19",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 36 printed p.32 (refers to Ad. 35 and Ad. 40)",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (area of russet on cheeks)",
        },
        trait_definition=(
            "Area of russet on the cheeks in UPOV states absent or small, "
            "medium or large (UPOV characteristic 36, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "area of russet on the cheeks into UPOV states 1 absent or small, "
            "2 medium or 3 large (TG characteristic 36; Ad. 36 printed p.32, "
            "referring to Ad. 35 and Ad. 40)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, observe the "
            "outer part of the fruit skin in the area between the stalk "
            "cavity and the eye basin, corresponding to the fruit outline "
            "between lines e-f and a-b in Ad. 40, and assign area of russet "
            "on the cheeks state 1 absent or small, 2 medium or 3 large."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not invent percentage cut-offs, dimensions or colour-chart scores.",
            "Ad. 36 refers to Ad. 35 (russet is a dull brown rough finish on the skin) and states observations should be made on the outer fruit skin between the stalk cavity and eye basin (Ad. 40 fruit outline between lines e-f and a-b); declare lighting, fruit orientation, sample number and scoring basis.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from russet around stalk attachment (characteristic 35), russet around the eye basin (characteristic 37) and over colour (characteristics 30-34).",
        ],
        scale_type="ordinal",
        states=["absent or small", "medium", "large"],
    ),
    dict(
        code="fruit-russet-eye-basin-upov14",
        label="Fruit area of russet around eye basin (apple, UPOV TG/14 char. 37)",
        characteristic="37",
        name="Fruit: area of russet around eye basin",
        table_page="20",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 37 printed p.32 (refers to Ad. 35 and Ad. 40)",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (area of russet around eye basin)",
        },
        trait_definition=(
            "Area of russet around the eye basin in UPOV states absent or "
            "small, medium or large (UPOV characteristic 37, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "area of russet around the eye basin into UPOV states 1 absent or "
            "small, 2 medium or 3 large (TG characteristic 37; Ad. 37 printed "
            "p.32, referring to Ad. 35 and Ad. 40)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign the area "
            "of russet around the eye basin state 1 absent or small, 2 medium "
            "or 3 large; treat russet as the dull brown rough finish on the "
            "skin per Ad. 35 and follow the Ad. 40 section orientation for "
            "fruit regions."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not invent percentage cut-offs, dimensions or colour-chart scores.",
            "Ad. 37 refers to Ad. 35 and Ad. 40; Ad. 35 defines russet as a dull brown rough finish on the skin and the source prints no percent-area thresholds for the three states. Declare lighting, fruit orientation, whether fruit was sectioned, sample number and scoring basis.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from russet around stalk attachment (characteristic 35), russet on cheeks (characteristic 36) and eye-basin depth and width (characteristics 42-43).",
        ],
        scale_type="ordinal",
        states=["absent or small", "medium", "large"],
    ),
    dict(
        code="fruit-lenticel-number-upov14",
        label="Fruit lenticel number (apple, UPOV TG/14 char. 38)",
        characteristic="38",
        name="Fruit: number of lenticels",
        table_page="20",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 38 printed p.33",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (number of lenticels)",
        },
        trait_definition=(
            "Number of lenticels on the fruit in UPOV states very few, few, "
            "medium, many or very many (UPOV characteristic 38, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify fruit "
            "lenticel number into UPOV states 1 very few, 2 few, 3 medium, "
            "4 many or 5 very many (TG characteristic 38; Ad. 38 printed p.33 "
            "directs observation in the central part of the fruit by counting "
            "in a defined area or by visual density assessment)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, observe the "
            "central part of the fruit as directed in Ad. 38, either counting "
            "lenticels in a defined area (for example 1 cm²) or visually "
            "assessing lenticel density on the skin, and assign state 1 very "
            "few, 2 few, 3 medium, 4 many or 5 very many."
        ),
        sampling_unit="ripe fruits (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert states to lenticel counts or densities per cm² without a declared measurement.",
            "Ad. 38 directs observations in the central part of the fruit, by counting in a defined area (example 1 cm²) or by visual assessment of density on the skin; declare counting or visual method, defined area, lighting, fruit orientation and sample number.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from one-year-old shoot lenticel number (characteristic 5) and do not confuse with post-harvest lenticel-rot disorder counts.",
        ],
        scale_type="ordinal",
        states=["very few", "few", "medium", "many", "very many"],
    ),
    dict(
        code="fruit-stalk-cavity-depth-upov14",
        label="Fruit stalk cavity depth (apple, UPOV TG/14 char. 40)",
        characteristic="40",
        name="Fruit: depth of stalk cavity",
        table_page="20",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 40 printed p.34",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (stalk cavity depth)",
        },
        trait_definition=(
            "Depth of the stalk cavity in UPOV states very shallow, shallow, "
            "medium, deep or very deep (UPOV characteristic 40, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "depth of the stalk cavity into UPOV states 1 very shallow, 2 "
            "shallow, 3 medium, 4 deep or 5 very deep, measuring sectioned "
            "fruits as directed in Ad. 40 (printed p.34)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, cut fruits "
            "through the central axis as accurately as possible as directed in "
            "Ad. 40, mark line e-f at the insertion of the stalk at right "
            "angles to the fruit axis, measure stalk-cavity depth from e-f to "
            "the point where the cavity curve levels out (lines e-g or f-h, "
            "using the larger side if the section is asymmetric), and assign "
            "state 1 very shallow, 2 shallow, 3 medium, 4 deep or 5 very "
            "deep; record measured depth alongside where taken."
        ),
        sampling_unit="ripe fruits (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-5; Ad. 40 diagrams the measurement lines but prints no numeric depth cut-offs or unit; declare instrument, sectioning method, sample number and measurement basis, and retain measured depths alongside where taken.",
            "Ad. 40 requires fruits to be cut through the central axis as accurately as possible using a knife or scalpel, with lines a-b and e-f at right angles to the fruit axis; e-f is marked at stalk insertion, e-g/f-h indicate stalk cavity depth, and asymmetric sections are observed on the larger side. Preserve these steps.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from eye-basin depth (characteristic 42), eye-basin width (characteristic 43), stalk length (characteristic 39) and calyx eye (characteristic 41).",
        ],
        scale_type="ordinal",
        states=["very shallow", "shallow", "medium", "deep", "very deep"],
    ),
    dict(
        code="fruit-calyx-eye-upov14",
        label="Fruit calyx eye (apple, UPOV TG/14 char. 41)",
        characteristic="41",
        name="Fruit: calyx eye",
        table_page="21",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="no Ad. 41 printed",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (calyx eye)",
        },
        trait_definition=(
            "Calyx eye of the fruit in UPOV states closed, partially open or "
            "fully open (UPOV characteristic 41, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "calyx eye into UPOV states 1 closed, 2 partially open or 3 fully "
            "open (TG characteristic 41)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, assign the calyx "
            "eye state 1 closed, 2 partially open or 3 fully open."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-3; do not convert states to opening angles or dimensions without study measurement.",
            "The source prints no individual explanation Ad. 41; declare viewing angle, lighting, sample number and how calyx-eye opening is assessed.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from crowning at the calyx end (characteristic 28) and eye-basin depth and width (characteristics 42-43).",
        ],
        scale_type="ordinal",
        states=["closed", "partially open", "fully open"],
    ),
    dict(
        code="fruit-eye-basin-depth-upov14",
        label="Fruit eye basin depth (apple, UPOV TG/14 char. 42)",
        characteristic="42",
        name="Fruit: depth of eye basin",
        table_page="21",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 42 printed p.34 (refers to Ad. 40)",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (eye basin depth)",
        },
        trait_definition=(
            "Depth of the eye basin in UPOV states very shallow, shallow, "
            "medium, deep or very deep (UPOV characteristic 42, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "depth of the eye basin into UPOV states 1 very shallow, 2 "
            "shallow, 3 medium, 4 deep or 5 very deep, measuring sectioned "
            "fruits as directed in Ad. 42 (printed p.34, referring to Ad. 40)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, cut fruits "
            "through the central axis as accurately as possible as directed in "
            "Ad. 40, mark line a-b at the base of the sepals at right angles "
            "to the fruit axis, measure eye-basin depth from a-b to the point "
            "where the basin curve levels out (lines a-c or b-d, using the "
            "larger side if the section is asymmetric), and assign state 1 "
            "very shallow, 2 shallow, 3 medium, 4 deep or 5 very deep; record "
            "measured depth alongside where taken."
        ),
        sampling_unit="ripe fruits (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-5; Ad. 40 diagrams the measurement lines but prints no numeric depth cut-offs or unit; declare instrument, sectioning method, sample number and measurement basis, and retain measured depths alongside where taken.",
            "Ad. 42 refers to Ad. 40, which requires fruits to be cut through the central axis as accurately as possible using a knife or scalpel, with line a-b at the base of the sepals and lines a-c/b-d at right angles to a-b indicating eye-basin depth; asymmetric sections are observed on the larger side.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from stalk cavity depth (characteristic 40), eye-basin width (characteristic 43) and calyx eye (characteristic 41).",
        ],
        scale_type="ordinal",
        states=["very shallow", "shallow", "medium", "deep", "very deep"],
    ),
    dict(
        code="fruit-eye-basin-width-upov14",
        label="Fruit eye basin width (apple, UPOV TG/14 char. 43)",
        characteristic="43",
        name="Fruit: width of eye basin",
        table_page="21",
        upov_type="QN",
        assessment="MG/VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 43 printed p.34 (refers to Ad. 40)",
        domains=["morphology"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit (eye basin width)",
        },
        trait_definition=(
            "Width of the eye basin in UPOV states very narrow, narrow, medium, "
            "broad or very broad (UPOV characteristic 43, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "width of the eye basin into UPOV states 1 very narrow, 2 narrow, "
            "3 medium, 4 broad or 5 very broad, measuring sectioned fruits as "
            "directed in Ad. 43 (printed p.34, referring to Ad. 40)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, cut fruits "
            "through the central axis as accurately as possible as directed in "
            "Ad. 40, mark line a-b at the base of the sepals at right angles "
            "to the fruit axis, measure eye-basin width along line a-b, and "
            "assign state 1 very narrow, 2 narrow, 3 medium, 4 broad or 5 very "
            "broad; record measured width alongside where taken."
        ),
        sampling_unit="ripe fruits (MG/VG)",
        assumptions=[
            "Grouped ordinal states 1-5; Ad. 40 diagrams the measurement lines but prints no numeric width cut-offs or unit; declare instrument, sectioning method, sample number and measurement basis, and retain measured widths alongside where taken.",
            "Ad. 43 refers to Ad. 40, where line a-b is marked at the base of the sepals at right angles to the fruit axis and identified as width of the eye basin; preserve the central-axis sectioning instruction and larger-side rule for asymmetric or irregular sections.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from eye-basin depth (characteristic 42), stalk cavity depth (characteristic 40) and calyx eye (characteristic 41).",
        ],
        scale_type="ordinal",
        states=["very narrow", "narrow", "medium", "broad", "very broad"],
    ),
    dict(
        code="fruit-flesh-secondary-colour-upov14",
        label="Fruit flesh secondary colour (apple, UPOV TG/14 char. 46)",
        characteristic="46",
        name="Fruit: secondary color of flesh",
        table_page="22",
        upov_type="PQ",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 46 printed p.35 (refers to Ad. 45)",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit flesh (secondary colour)",
        },
        trait_definition=(
            "Secondary colour of the fruit flesh in UPOV states none, white, "
            "greenish, yellowish white, yellowish, orangish, pinkish or reddish "
            "(UPOV characteristic 46, PQ)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "secondary colour of the flesh into UPOV states 1 none, 2 white, "
            "3 greenish, 4 yellowish white, 5 yellowish, 6 orangish, 7 pinkish "
            "or 8 reddish (TG characteristic 46; Ad. 46 printed p.35 refers to "
            "Ad. 45)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, determine main "
            "and secondary flesh colours using Ad. 45 (main colour has the "
            "largest surface area; secondary colour has the second largest; "
            "if the areas are too similar to decide reliably, the darker "
            "colour is treated as main) and assign secondary colour state 1 "
            "none, 2 white, 3 greenish, 4 yellowish white, 5 yellowish, 6 "
            "orangish, 7 pinkish or 8 reddish."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "PQ pseudo-qualitative states are encoded nominal 1-8 as printed; do not convert them to colour-chart codes, wavelengths or pigment concentrations.",
            "Ad. 46 refers to Ad. 45, which defines main colour as the largest surface area, secondary colour as the second largest, and treats the darker colour as main where the two areas are too similar to decide reliably. Declare lighting, colour reference/chart if any, sample number and how secondary colour is identified.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from main colour of flesh (characteristic 45), extent of secondary colour (characteristic 47) and distribution of pinkish or reddish coloration (characteristic 48).",
        ],
        scale_type="nominal",
        states=[
            "none", "white", "greenish", "yellowish white", "yellowish",
            "orangish", "pinkish", "reddish",
        ],
    ),
    dict(
        code="fruit-flesh-secondary-colour-extent-upov14",
        label="Fruit flesh secondary colour extent (apple, UPOV TG/14 char. 47)",
        characteristic="47",
        name="Fruit: extent of secondary color of flesh",
        table_page="22",
        upov_type="QN",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 47 printed p.35 (refers to Ad. 45)",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit flesh (extent of secondary colour)",
        },
        trait_definition=(
            "Extent of the secondary colour of the fruit flesh in UPOV states "
            "very small, small, medium, large or very large (UPOV "
            "characteristic 47, QN)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, classify the "
            "extent of secondary colour of the flesh into UPOV states 1 very "
            "small, 2 small, 3 medium, 4 large or 5 very large (TG "
            "characteristic 47; Ad. 47 printed p.35 refers to Ad. 45)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, determine main "
            "and secondary flesh colours using Ad. 45 and assign the extent of "
            "secondary colour state 1 very small, 2 small, 3 medium, 4 large "
            "or 5 very large; record the estimated area basis alongside where "
            "taken."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "Grouped ordinal states 1-5; do not convert states to percentage area without study measurement.",
            "Ad. 47 refers to Ad. 45 for main and secondary colour determination; declare lighting, cross-section or viewing basis, sample number and how the extent of secondary colour is estimated.",
            "The source prints no explicit exclusion for fruits lacking secondary flesh colour; declare how such fruits are handled and do not invent an extra state. Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from secondary colour itself (characteristic 46) and pinkish or reddish distribution (characteristic 48).",
        ],
        scale_type="ordinal",
        states=["very small", "small", "medium", "large", "very large"],
    ),
    dict(
        code="fruit-flesh-reddish-distribution-upov14",
        label="Fruit flesh distribution of pinkish or reddish coloration (apple, UPOV TG/14 char. 48)",
        characteristic="48",
        name="Flesh color: distribution of pinkish or reddish coloration",
        table_page="23",
        upov_type="PQ",
        assessment="VG",
        keys=["(e)"],
        key_page="key (e) printed p.26",
        stage_text="stage 89",
        explanation="Ad. 48 printed p.35",
        domains=["quality"],
        scope={
            "stage": "89 (ripe for eating)",
            "anatomy": "fruit flesh (distribution of pinkish or reddish coloration)",
        },
        trait_definition=(
            "Distribution of pinkish or reddish coloration in the fruit flesh "
            "in UPOV states none, under skin only, around core only, under "
            "skin and around core or throughout (UPOV characteristic 48, PQ)."
        ),
        method_definition=(
            "On ripe-for-eating fruits (key (e)) at stage 89, observe a fruit "
            "cross section as directed in Ad. 48 and classify the distribution "
            "of pinkish or reddish coloration into UPOV states 1 none, 2 "
            "under skin only, 3 around core only, 4 under skin and around core "
            "or 5 throughout (TG characteristic 48; Ad. 48 printed p.35)."
        ),
        procedure=(
            "On ripe-for-eating fruits (key (e)) at stage 89, observe the "
            "flesh in cross section as directed in Ad. 48 and assign "
            "distribution of pinkish or reddish coloration state 1 none, 2 "
            "under skin only, 3 around core only, 4 under skin and around core "
            "or 5 throughout."
        ),
        sampling_unit="ripe fruits (VG)",
        assumptions=[
            "PQ pseudo-qualitative states are encoded nominal 1-5 as printed; do not invent colour-chart codes, pigment concentrations or additional distribution states.",
            "Ad. 48 states observations should be made in cross section; declare lighting, section orientation, sample number and how pinkish or reddish coloration is distinguished.",
            "Key (e) requires ripe-for-eating fruits at stage 89; keep distinct from main flesh colour (characteristic 45), secondary flesh colour (characteristic 46), extent of secondary colour (characteristic 47) and post-harvest flesh browning.",
        ],
        scale_type="nominal",
        states=[
            "none", "under skin only", "around core only",
            "under skin and around core", "throughout",
        ],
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
    keys = ", key " + "/".join(trait["keys"]) if len(trait["keys"]) == 1 else (
        ", keys " + "/".join(trait["keys"])
    )
    return (
        f"{CITATION}, Table of Characteristics characteristic "
        f"{trait['characteristic']} ({trait['upov_type']}, "
        f"{trait['assessment']}{keys}, {trait['stage_text']}), printed "
        f"p.{trait['table_page']}; {trait['key_page']}; "
        f"{trait['explanation']}. PDF sha256 {SHA}."
    )


def main():
    manifest = load(PACK / "manifest.json")
    assert len(manifest["record_files"]) == 160, len(manifest["record_files"])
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
    suffix = 161
    file_number = 161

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

    assert suffix == 205 and file_number == 205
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
    assert report["records_candidate"] == 160, report["records_candidate"]
    assert report["coverage_domains"] == [
        "morphology", "quality", "reproductive", "phenology",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-026 adds the final 11 unused apple characteristics from TG/14/10 (chars. 35, 36, 37, 38, 40, 41, 42, 43, 46, 47, 48) as 44 candidate records (suffixes 161-204). Nine QN traits use grouped ordinal scales (chars. 35-38, 40-43, 47) and two PQ traits use nominal scales (chars. 46, 48); no numeric measurement units or thresholds are printed for these grouped scales. Apple now covers all 51 characteristics of the UPOV TG/14/10 Table of Characteristics (51 trait slugs / 204 records).",
        "PACK-EXPAND-026 preserves printed key (e): all 11 traits are observed on ripe-for-eating fruits at stage 89. Ad. 35/36/37 are printed p.32 (Ad. 35 refers to Ad. 40 and defines russet as a dull brown rough finish on the skin; Ad. 36 observes the outer fruit skin between stalk cavity and eye basin using Ad. 40 lines e-f and a-b; Ad. 37 refers to Ad. 35 and Ad. 40); Ad. 38 is printed p.33 (central part of the fruit, counting in a defined area such as 1 cm² or visual density assessment); Ad. 40 p.34 requires cutting fruits through the central axis with a knife or scalpel and marks the measurement lines for stalk cavity depth, eye-basin depth and eye-basin width; Ad. 42 and Ad. 43 p.34 refer to Ad. 40; no Ad. 41 is printed; Ad. 46 and Ad. 47 p.35 refer to Ad. 45 for main/secondary colour determination; Ad. 48 p.35 requires cross-section observation. No numeric depth, width, count or percentage cut-offs are printed for the grouped states.",
        "PACK-EXPAND-026 caveats: chars. 35-37 have three state areas (absent or small, medium, large) with no percentage cut-offs; char. 38 prints five density states but allows either counting in a defined area or visual density assessment; chars. 40, 42 and 43 use Ad. 40 section diagrams without a numeric unit or cut-offs and require the larger side for asymmetric/irregular sections; char. 41 prints no individual explanation and must declare viewing and scoring basis; chars. 46 and 48 are PQ colour states with no colour-chart codes or pigment concentrations; char. 47 prints no explicit exclusion for fruits lacking secondary flesh colour, so declare handling without inventing an extra state; char. 48 states observations should be made in cross section.",
        "PACK-EXPAND-026 CO_370 lookup: full local CO_370 workbook (53 variables) inspected on 2026-12-22; no compatible candidate found for russet areas around stalk attachment, cheeks or eye basin, fruit lenticel number, stalk cavity depth, calyx eye, eye-basin depth or width, secondary flesh colour, extent of secondary flesh colour, or pinkish/reddish flesh-colour distribution. Nearest terms are incompatible: CO_370:0000921 Russeting_Obser_score is a single overall russet percentage (method estimating % from total, scale %) and does not separate the three anatomical areas or match grouped states 1-3; CO_370:0000956 is a count of apples showing lenticel rot disorder, not fruit lenticel number; size-class counts CO_370:0000899-0000918 are sorter distribution counts; quality variables (firmness CO_370:0000984/0001005, starch CO_370:0000980/0001002, acidity CO_370:0000988/0001008, sugar CO_370:0001011, juiciness CO_370:0001015, eating quality CO_370:0000998 and flesh-browning count CO_370:0000971) do not measure flesh colour. No mapping accepted.",
        "PACK-EXPAND-026 legacy and prior-mission metadata: all 160 pre-existing records (Wave 3 records 01-16 with legacy short locators and source_release '2010'; PACK-EXPAND-004 records 17-64; PACK-EXPAND-024 records 65-112; PACK-EXPAND-025 records 113-160) and source 01 remain byte-unchanged. New 026 records use full PDF SHA-256 locators, source_release 'TG/14/10 (2023-10-24)', accessed date 2026-12-22 and local-code token '-upov14-'.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-026 (2026-12-22) added the final 11 candidate apple fruit descriptors from TG/14/10 (chars. 35, 36, 37, 38, 40, 41, 42, 43, 46, 47, 48); pre-existing 160 records unchanged; apple now covers all 51 characteristics; see reports/pack-expansion-026/."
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
        "before_distinct_trait_slugs": 40,
        "before_trait_records": 40,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 51,
        "after_trait_records": 51,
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
        "pre_existing_metadata_note": "Records 1-16 (Wave 3 pending-packs) use short characteristic locators without a PDF SHA and source_release '2010'; records 17-64 (PACK-EXPAND-004) include the full PDF SHA-256 and source_release 'TG/14/10 (2023-10-24)'; records 65-112 (PACK-EXPAND-024) and 113-160 (PACK-EXPAND-025) include full SHA-256 locators, '-upov14-' tokens and source_release 'TG/14/10 (2023-10-24)'. All 160 remain byte-unchanged. PACK-EXPAND-026 records use full SHA-256 locators, local_code token '-upov14-' and source_release 'TG/14/10 (2023-10-24)'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-026: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
