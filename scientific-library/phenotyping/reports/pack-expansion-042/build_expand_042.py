#!/usr/bin/env python3
"""PACK-EXPAND-042: sesame remaining inflorescence and capsule descriptors.

Adds ten unused 2004 characterization descriptors from the sesame manual
already carried as sesame source 01:

  7.5.18  Length of the longest lip [mm]
  7.5.19  Absence/presence of foveola
  7.5.20  Anther filament colour
  7.5.21  Anther connective tip gland
  7.5.22  Style length
  7.6.3   Number of carpels per capsule
  7.6.4   Bicarpellate capsule shape
  7.6.5   Capsule arrangement
  7.6.6   Capsule hairiness
  7.6.7   Shape of capsule hair

Pre-existing 304 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 305-344, 40 new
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
RUN = "PACK-EXPAND-042 sesame inflorescence/capsule descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "cbb633323b3b9b2dea5dbda0aa8ec93c01accdc0"
MARKER = "PACK-EXPAND-042"
NAMESPACE = "bm-sesame-m030"
ID_PREFIX = "f0300001-0000-4000-8000-"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/ipgri2004.json"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
RELEASE = "2004"
TAXON = "Sesamum indicum L."
CITATION = "IPGRI Descriptors for sesame (Sesamum spp.) (2004)"

HAIR_STATES = [
    "0 = Glabrous (hair absent)",
    "3 = Weak or sparse",
    "5 = Medium",
    "7 = Strong or profuse",
]
STYLE_STATES = [
    "1 = Short (stigma terminating below the position of anthers)",
    "2 = Medium (stigma position at anther's level)",
    "3 = Long (stigma protruding outside the position of anthers)",
]

TRAITS = [
    dict(
        code="length-of-longest-lip-2004",
        label="Length of the longest lip (sesame, IPGRI descriptors)",
        descriptor="7.5.18",
        name="Length of the longest lip [mm]",
        page="40",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "corolla (longest lip)"},
        trait_definition=(
            "Length of the longest corolla lip measured in mm, printed as "
            "'Length of the longest lip measured in mm' (characterization "
            "descriptor 7.5.18)."
        ),
        method_definition=(
            "Measure the longest lip of the corolla in mm as printed in "
            "descriptor 7.5.18; declare flower position and age, how the "
            "longest lip is identified when lips differ, lip endpoints, "
            "whether the corolla tube is included, fresh or dried state, "
            "plant stage, sample size and averaging, instrument and rounding."
        ),
        procedure=(
            "Select flowers at declared positions and stage, identify the "
            "longest lip, measure it in mm using declared endpoints and "
            "record the value; declare flower source, how the longest lip is "
            "identified, whether the tube is included, hydration condition, "
            "number of flowers measured, averaging basis, instrument and "
            "rounding."
        ),
        sampling_unit=(
            "longest corolla lips of flowers at a declared position and "
            "stage (sample size, averaging and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.18 prints 'Length of the longest lip [mm]' and 'Length of the longest lip measured in mm' (printed p.40); no flower position or age, rule for choosing the longest lip when lips differ, lip endpoints, whether the corolla tube is included, fresh or dried state, plant stage, sample size, averaging basis, instrument or rounding is printed; declare them.",
            "Continuous length in mm with definitional lower bound 0 and no maximum printed. The section 7 preamble says quantitative descriptors record the mean of at least five measurements per accession; disclose the actual sampling and averaging basis and reconcile it with the preamble default (also noted for 7.5.7 and 7.5.9).",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from overall corolla length (7.5.7), length of calyx lobe (7.5.9), style length (7.5.22) and lower lip colour (7.5.17); measure the longest corolla lip only and do not substitute another floral dimension or unit.",
        ],
        scale_type="continuous",
        unit="mm",
        scale_description=(
            "Longest corolla lip length in mm (characterization descriptor "
            "7.5.18, printed p.40); continuous mm with minimum 0 and no "
            "maximum printed; flower position, lip endpoints, sample size, "
            "averaging, stage and instrument unstated."
        ),
    ),
    dict(
        code="foveola-absence-presence-2004",
        label="Absence/presence of foveola (sesame, IPGRI descriptors)",
        descriptor="7.5.19",
        name="Absence/presence of foveola",
        page="40",
        figure="Fig. 18",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "corolla (interior foveola)"},
        trait_definition=(
            "Absence (0) or presence (1) of a foveola, the small V- or "
            "W-shaped depression in the interior middle of the corolla below "
            "the lower lip, with reference to Fig. 18 (characterization "
            "descriptor 7.5.19)."
        ),
        method_definition=(
            "Inspect the interior middle of the corolla below the lower lip "
            "and record 0 absent or 1 present for the foveola using Fig. 18; "
            "declare flower position and age, plant stage, lighting, "
            "magnification, how the V- or W-shaped depression is delimited "
            "and distinguished from other folds, any depth or size threshold, "
            "sample size and observer rule."
        ),
        procedure=(
            "Select flowers at declared positions and stage, inspect the "
            "declared interior region below the lower lip under declared "
            "lighting and magnification, classify the foveola as 0 absent or "
            "1 present using Fig. 18, and declare region boundaries, "
            "thresholds, number of flowers or plants scored and observer "
            "replication."
        ),
        sampling_unit=(
            "interior middle corolla region below the lower lip of flowers "
            "at a declared position and stage (sample size and replication "
            "unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.19 prints 'Absence/presence of foveola', 'Small V or W shaped depression in the interior middle of the corolla below the lower lip', '(See Fig. 18)' and states 0 absent, 1 present (Fig. 18 printed p.40); no flower position or age, plant stage, lighting, magnification, size or depth threshold distinguishing a foveola from another fold, sample size or replication is printed; declare them.",
            "Nominal binary scale [0,1] records presence or absence only; 0 and 1 are class codes, not quantities or severity; do not rank, average or interpolate codes and do not infer depth or area from Fig. 18 without declared calibration.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from corolla interior pigmentation (7.5.16), which records pigmentation pattern including supra/infra foveolate regions but not foveola presence, and from lower lip colour (7.5.17), interior corolla colour (7.5.15) and calyx tip colour (7.5.8); do not merge foveola presence with pigmentation or colour.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present for the small V- or W-shaped "
            "depression in the interior middle of the corolla below the lower "
            "lip (characterization descriptor 7.5.19, printed p.40; Fig. 18 "
            "printed p.40); nominal presence/absence scale."
        ),
    ),
    dict(
        code="anther-filament-colour-2004",
        label="Anther filament colour (sesame, IPGRI descriptors)",
        descriptor="7.5.20",
        name="Anther filament colour",
        page="41",
        figure="",
        figure_note="",
        domains=["reproductive", "quality"],
        scope={"anatomy": "anther filament (colour)"},
        trait_definition=(
            "Anther filament colour classified as 1 white, 2 white with "
            "violet dots, or 99 other (specified in descriptor 7.8 Remarks) "
            "(characterization descriptor 7.5.20)."
        ),
        method_definition=(
            "Observe the anther filament and classify colour as 1 white, 2 "
            "white with violet dots, or 99 other (specify in descriptor 7.8 "
            "Remarks); declare flower position and age, plant stage, lighting, "
            "colour chart or reference, how violet dots are identified or "
            "thresholded, sample size and observer rule (characterization "
            "descriptor 7.5.20 prints only the three states)."
        ),
        procedure=(
            "Select flowers at declared positions and stage, inspect the "
            "anther filament under declared lighting, classify colour as 1 "
            "white, 2 white with violet dots or 99 other, and for 99 record "
            "the observed colour in descriptor 7.8 Remarks; declare colour "
            "reference, dot threshold, number of flowers or plants scored and "
            "observer replication."
        ),
        sampling_unit=(
            "anther filaments of flowers at a declared position and stage "
            "(sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.20 prints 'Anther filament colour' and states 1 white, 2 white with violet dots, 99 other (specify in descriptor 7.8 Remarks) (printed p.41); no flower position or age, plant stage, lighting, colour chart or reference, threshold for presence of violet dots, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,99]; 99 is an other category and not a quantity; do not rank or average codes and do not treat codes as measured colours.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from anther connective tip gland (7.5.21), exterior corolla colour (7.5.14), interior corolla colour (7.5.15), lower lip colour (7.5.17), calyx tip colour (7.5.8) and style length (7.5.22); record anther filament colour only and retain the other-colour specification rule.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 99],
        scale_description=(
            "Source states: 1 white; 2 white with violet dots; 99 other "
            "(specify in descriptor 7.8 Remarks) (characterization descriptor "
            "7.5.20, printed p.41)."
        ),
    ),
    dict(
        code="anther-connective-tip-gland-2004",
        label="Anther connective tip gland (sesame, IPGRI descriptors)",
        descriptor="7.5.21",
        name="Anther connective tip gland",
        page="41",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "anther connective tip (gland)"},
        trait_definition=(
            "Absence (0) or presence (1) of an anther connective tip gland "
            "(characterization descriptor 7.5.21)."
        ),
        method_definition=(
            "Inspect the anther connective tip and score 0 absent or 1 "
            "present; declare flower position and age, plant stage, lighting, "
            "magnification, how the connective tip and gland are delimited "
            "and distinguished from surrounding anther tissue, sample size "
            "and observer rule (characterization descriptor 7.5.21 prints "
            "only the two states)."
        ),
        procedure=(
            "Select flowers at declared positions and stage, inspect the "
            "declared anther connective tip under declared lighting and "
            "magnification, classify the gland as 0 absent or 1 present, and "
            "declare tip boundaries, tissue distinction criteria, number of "
            "flowers or plants scored and observer replication."
        ),
        sampling_unit=(
            "anther connective tips of flowers at a declared position and "
            "stage (sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.21 prints 'Anther connective tip gland' and states 0 absent, 1 present (printed p.41); no flower position or age, plant stage, lighting, magnification, definition or boundary of the connective tip or gland, criteria for distinguishing a gland from surrounding anther tissue, sample size or replication is printed; declare them.",
            "Nominal binary scale [0,1] records absence or presence only; 0 and 1 are class codes, not quantities or counts; do not rank, average or treat as number of glands without a declared extension.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from anther filament colour (7.5.20), extra-floral nectary development (7.5.4), leaf glands (7.4.15) and style length (7.5.22); inspect the anther connective tip only and do not merge gland presence with filament colour or nectary development.",
        ],
        scale_type="nominal",
        allowed_values=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present for an anther connective tip "
            "gland (characterization descriptor 7.5.21, printed p.41); "
            "nominal presence/absence scale."
        ),
    ),
    dict(
        code="style-length-2004",
        label="Style length (sesame, IPGRI descriptors)",
        descriptor="7.5.22",
        name="Style length",
        page="41",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "style (stigma position relative to anthers)"},
        trait_definition=(
            "Style length class based on stigma position relative to anthers: "
            "1 short (stigma terminating below the position of anthers), 2 "
            "medium (stigma at anther level), or 3 long (stigma protruding "
            "outside the position of anthers), with printed cross-reference "
            "(4.2.6) (characterization descriptor 7.5.22)."
        ),
        method_definition=(
            "Inspect the style and stigma position relative to the anthers "
            "and classify 1 short (stigma terminating below the position of "
            "anthers), 2 medium (stigma at anther level) or 3 long (stigma "
            "protruding outside the position of anthers); declare flower "
            "position and age, plant stage, its own flower's anthers as "
            "reference, how anther level is judged, sample size and observer "
            "rule; the printed cross-reference (4.2.6) is retained as printed "
            "only and not interpreted."
        ),
        procedure=(
            "Select flowers at declared positions and stage, compare the "
            "stigma position with the anthers of the same flower, classify "
            "style length as 1 short, 2 medium or 3 long per the printed "
            "definitions, and declare reference anthers, judgement criteria, "
            "number of flowers or plants scored and observer replication."
        ),
        sampling_unit=(
            "styles of flowers at a declared position and stage (sample size "
            "and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.5.22 prints 'Style length', printed cross-reference '(4.2.6)', and states 1 short (stigma terminating below the position of anthers), 2 medium (stigma position at anther's level), 3 long (stigma protruding outside the position of anthers) (printed p.41); no flower position or age, plant stage, how anther level is judged, sample size or replication is printed; declare them. The printed cross-reference (4.2.6) is retained as printed only and not interpreted.",
            "Ordinal three-state scale [1,2,3] reflecting ordered relative stigma position; codes are not millimetre measurements and intervals are not equal; do not treat codes as measured style length, average them or convert to mm without declared calibration and ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from corolla length (7.5.7), length of the longest lip (7.5.18), anther filament colour (7.5.20), anther connective tip gland (7.5.21) and calyx lobe length (7.5.9); record the printed style-length class only, not a millimetre measurement.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 2, 3],
        value_meanings=STYLE_STATES,
        scale_description=(
            "Source ordinal states: 1 short (stigma terminating below the "
            "position of anthers); 2 medium (stigma position at anther's "
            "level); 3 long (stigma protruding outside the position of "
            "anthers) (characterization descriptor 7.5.22, printed p.41; "
            "printed cross-reference (4.2.6)). Ordered positional classes, "
            "not mm measurements."
        ),
    ),
    dict(
        code="carpels-per-capsule-2004",
        label="Number of carpels per capsule (sesame, IPGRI descriptors)",
        descriptor="7.6.3",
        name="Number of carpels per capsule",
        page="41",
        figure="",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (carpels)"},
        trait_definition=(
            "Number of carpels per capsule classified as 1 bicarpellate or 2 "
            "tetracarpellate, with printed cross-reference (4.2.15) "
            "(characterization descriptor 7.6.3)."
        ),
        method_definition=(
            "Examine capsules and classify carpel number as 1 bicarpellate or "
            "2 tetracarpellate; declare capsule position on the plant, "
            "stage/maturity, how carpels are observed or counted (for example "
            "external sutures, cross-section or dehiscence), sample size and "
            "observer rule; the printed cross-reference (4.2.15) is retained "
            "as printed only and not interpreted."
        ),
        procedure=(
            "Select capsules at declared positions and maturity, examine the "
            "declared carpel features under declared conditions, classify as "
            "1 bicarpellate or 2 tetracarpellate, and declare capsule source, "
            "counting or sectioning method, number of capsules scored and "
            "observer replication."
        ),
        sampling_unit=(
            "capsules at a declared position and maturity (sample size and "
            "replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.3 prints 'Number of carpels per capsule', printed cross-reference '(4.2.15)', and states 1 bicarpellate, 2 tetracarpellate (printed p.41); no capsule position, plant stage/maturity, method for observing or counting carpels, sample size or replication is printed; declare them. The printed cross-reference (4.2.15) is retained as printed only and not interpreted.",
            "Nominal scale [1,2]: 1 bicarpellate and 2 tetracarpellate are class labels, not direct numeric carpel counts; do not average codes or treat codes as counts without a declared mapping, and note that bicarpellate corresponds to two carpels and tetracarpellate to four in the printed state meanings.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual capsule maturity must be declared.",
            "Distinct from number of locules per capsule (7.6.2), bicarpellate capsule shape (7.6.4), capsule arrangement (7.6.5), capsule dehiscence at ripening (7.6.13) and capsule length (7.6.8); do not substitute locule counts or shape classes for carpel number, and apply the bicarpellate shape descriptor (7.6.4) only to bicarpellate capsules.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2],
        scale_description=(
            "Source states: 1 bicarpellate; 2 tetracarpellate (characterization "
            "descriptor 7.6.3, printed p.41; printed cross-reference (4.2.15)). "
            "Nominal carpel class scale; codes are class labels, not numeric "
            "carpel counts."
        ),
    ),
    dict(
        code="bicarpellate-capsule-shape-2004",
        label="Bicarpellate capsule shape (sesame, IPGRI descriptors)",
        descriptor="7.6.4",
        name="Bicarpellate capsule shape",
        page="42",
        figure="Fig. 19",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (bicarpellate, shape)"},
        trait_definition=(
            "Shape of a bicarpellate capsule from the middle of the main stem "
            "classified as 1 tapered at apex, 2 narrow oblong, 3 broad oblong "
            "or 4 square, with reference to Fig. 19 (characterization "
            "descriptor 7.6.4)."
        ),
        method_definition=(
            "Select a bicarpellate capsule from the middle of the main stem "
            "and classify shape as 1 tapered at apex, 2 narrow oblong, 3 "
            "broad oblong or 4 square using Fig. 19; declare plant stage and "
            "capsule maturity, definition of the middle of the main stem, how "
            "bicarpellary is confirmed, capsule orientation, lighting, any "
            "size or proportion thresholds separating states, sample size and "
            "observer rule; the printed cross-reference (4.2.14) is retained "
            "as printed only and not interpreted (characterization "
            "descriptor 7.6.4 prints only states, cross-reference, scope and "
            "figure reference)."
        ),
        procedure=(
            "Select capsules from the declared middle portion of the main "
            "stem, confirm bicarpellate status, view in the declared "
            "orientation and lighting, classify shape as 1 tapered at apex, "
            "2 narrow oblong, 3 broad oblong or 4 square using Fig. 19, and "
            "declare stem boundaries, orientation, sample size and observer "
            "replication."
        ),
        sampling_unit=(
            "bicarpellate capsules from the middle of the main stem at a "
            "declared stage or maturity (sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.4 prints 'Bicarpellate capsule shape', printed cross-reference '(4.2.14)', scope 'Capsule from the middle of main stem', '(See Fig. 19)', and states 1 tapered at apex, 2 narrow oblong, 3 broad oblong, 4 square (Fig. 19 printed p.42); no plant stage or capsule maturity, definition of middle of the main stem, method for confirming bicarpellary, orientation, lighting, dimensional or proportional thresholds separating states, sample size or replication is printed; declare them. The printed cross-reference (4.2.14) is retained as printed only and not interpreted.",
            "Nominal scale [1,2,3,4] describing shape classes; codes are not an ordered size scale, measurements or equal intervals; do not rank, average or convert codes to dimensions without a declared extension.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage and capsule maturity must be declared.",
            "Applies to bicarpellate capsules from the middle of the main stem only; do not apply to tetracarpellate capsules or infer carpel number from shape without independent confirmation.",
            "Distinct from number of carpels per capsule (7.6.3), capsule arrangement (7.6.5), capsule hairiness (7.6.6), shape of capsule hair (7.6.7), number of locules per capsule (7.6.2), mean capsule length (7.6.8), mean capsule width (7.6.9) and mean capsule thickness (7.6.10); record the printed shape class only.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3, 4],
        scale_description=(
            "Source states: 1 tapered at apex; 2 narrow oblong; 3 broad oblong; "
            "4 square for a bicarpellate capsule from the middle of the main "
            "stem (characterization descriptor 7.6.4, printed p.42; Fig. 19 "
            "printed p.42; printed cross-reference (4.2.14)). Nominal shape "
            "classes, not an ordered size scale."
        ),
    ),
    dict(
        code="capsule-arrangement-2004",
        label="Capsule arrangement (sesame, IPGRI descriptors)",
        descriptor="7.6.5",
        name="Capsule arrangement",
        page="42",
        figure="Fig. 20",
        figure_note="",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (arrangement)"},
        trait_definition=(
            "Capsule arrangement classified as 1 monocapsular or 2 "
            "multicapsular, with the number of capsules per node recorded in "
            "descriptor 7.8 Remarks for multicapsular, with reference to Fig. "
            "20 (characterization descriptor 7.6.5)."
        ),
        method_definition=(
            "Inspect capsules at nodes and classify arrangement as 1 "
            "monocapsular or 2 multicapsular using Fig. 20; for multicapsular "
            "also record the number of capsules per node in descriptor 7.8 "
            "Remarks; declare plant stage, node position or stem portion "
            "observed, counting rule for capsules per node, sample size and "
            "observer rule (characterization descriptor 7.6.5 prints only the "
            "states, the recording instruction and figure reference)."
        ),
        procedure=(
            "Select nodes at declared positions and stage, inspect capsule "
            "arrangement under declared conditions using Fig. 20, classify as "
            "1 monocapsular or 2 multicapsular, record the number of capsules "
            "per node in descriptor 7.8 Remarks for multicapsular, and declare "
            "node boundaries, number of nodes scored and observer replication."
        ),
        sampling_unit=(
            "nodes with capsules at a declared position and stage (sample "
            "size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.5 prints 'Capsule arrangement', '(See Fig. 20)', and states 1 monocapsular, 2 multicapsular (record the number of capsules per node in descriptor 7.8 Remarks) (Fig. 20 printed p.42); no plant stage, node position or stem portion, capsule counting rule, sample size or replication is printed; declare them.",
            "Nominal binary scale [1,2] for arrangement class; codes are not quantities or ordered classes; do not average codes. For multicapsular records the printed instruction requires recording the number of capsules per node in descriptor 7.8 Remarks; do not store that count as a numeric value of this nominal scale without a declared extension.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from number of capsules per plant (7.6.1), number of carpels per capsule (7.6.3), bicarpellate capsule shape (7.6.4), capsule dehiscence (7.6.13) and capsule length (7.6.8); do not merge arrangement class with capsule counts.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2],
        scale_description=(
            "Source states: 1 monocapsular; 2 multicapsular (record the number "
            "of capsules per node in descriptor 7.8 Remarks) "
            "(characterization descriptor 7.6.5, printed p.42; Fig. 20 printed "
            "p.42). Nominal arrangement classes."
        ),
    ),
    dict(
        code="capsule-hairiness-2004",
        label="Capsule hairiness (sesame, IPGRI descriptors)",
        descriptor="7.6.6",
        name="Capsule hairiness",
        page="42",
        figure="Fig. 6 and Fig. 10",
        figure_note=" (Fig. 6 printed p.31; Fig. 10 printed p.33)",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (hairiness)"},
        trait_definition=(
            "Capsule hairiness scored on source states 0 glabrous (hair "
            "absent), 3 weak or sparse, 5 medium or 7 strong or profuse, with "
            "reference to Fig. 6 and Fig. 10 and printed cross-reference "
            "(4.2.16) (characterization descriptor 7.6.6)."
        ),
        method_definition=(
            "Inspect the capsule surface and score hairiness on source states "
            "0 glabrous (hair absent), 3 weak or sparse, 5 medium or 7 strong "
            "or profuse with reference to Fig. 6 and Fig. 10; declare capsule "
            "position and maturity, plant stage, lighting, magnification, "
            "capsule surface or region evaluated, density thresholds, sample "
            "size and observer rule; printed cross-reference (4.2.16) is "
            "retained as printed only and not interpreted."
        ),
        procedure=(
            "Inspect declared capsule regions at declared positions and "
            "maturity under declared lighting and magnification, score "
            "hairiness as 0 glabrous (hair absent), 3 weak or sparse, 5 "
            "medium or 7 strong or profuse using Fig. 6 and Fig. 10, and "
            "declare region boundaries, density thresholds, number of "
            "capsules or plants scored and observer replication."
        ),
        sampling_unit=(
            "capsules at a declared position and maturity (surface region, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.6 prints 'Capsule hairiness', printed cross-reference '(4.2.16)', '(See Fig. 6 and 10)', and states 0 glabrous (hair absent), 3 weak or sparse, 5 medium, 7 strong or profuse (Fig. 6 printed p.31; Fig. 10 printed p.33; heading printed p.42); no capsule position or maturity, plant stage, lighting, magnification, capsule surface or region, density thresholds, sample size or replication is printed; declare them. The printed cross-reference (4.2.16) is retained as printed only and not interpreted.",
            "Ordinal four-state source scale [0,3,5,7]; codes are not hair counts or densities; do not interpolate missing codes (1, 2, 4, 6), convert to density without calibration, or average codes unless the analysis declares an ordinal treatment.",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from shape of capsule hair (7.6.7), stem hairiness (7.3.3), leaf hairiness (7.4.2), petiole hairiness (7.4.21), calyx hairiness (7.5.10) and corolla hairiness (7.5.12); do not merge organ or amount/shape records.",
        ],
        scale_type="ordinal",
        allowed_values=[0, 3, 5, 7],
        value_meanings=HAIR_STATES,
        scale_description=(
            "Source ordinal states: 0 glabrous (hair absent); 3 weak or "
            "sparse; 5 medium; 7 strong or profuse (characterization "
            "descriptor 7.6.6; Fig. 6 printed p.31, Fig. 10 printed p.33, "
            "heading printed p.42). No intermediate codes are printed."
        ),
    ),
    dict(
        code="capsule-hair-shape-2004",
        label="Shape of capsule hair (sesame, IPGRI descriptors)",
        descriptor="7.6.7",
        name="Shape of capsule hair",
        page="43",
        figure="Fig. 7",
        figure_note=" (Fig. 7 printed p.31)",
        domains=["morphology", "reproductive"],
        scope={"anatomy": "capsule (hair)"},
        trait_definition=(
            "Shape of capsule hair classified as 1 short and straight, 2 "
            "medium and straight or 3 long and bent, with reference to Fig. 7 "
            "(characterization descriptor 7.6.7)."
        ),
        method_definition=(
            "Inspect capsule hairs under declared magnification and classify "
            "shape as 1 short and straight, 2 medium and straight or 3 long "
            "and bent with reference to Fig. 7; declare capsule position and "
            "maturity, plant stage, capsule surface or region, magnification, "
            "length thresholds for short/medium/long, definition of bent, "
            "sample size and observer rule (characterization descriptor 7.6.7 "
            "prints only the states and figure reference)."
        ),
        procedure=(
            "Inspect hairs on declared capsule regions at declared positions "
            "and maturity under declared magnification, classify shape as 1 "
            "short and straight, 2 medium and straight or 3 long and bent "
            "using Fig. 7, and declare region, length thresholds, definition "
            "of bent, number of capsules or hairs scored and observer "
            "replication."
        ),
        sampling_unit=(
            "capsule hairs at a declared position and maturity (region, "
            "sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.7 prints 'Shape of capsule hair', '(See Fig. 7)', and states 1 short and straight, 2 medium and straight, 3 long and bent (Fig. 7 printed p.31; heading printed p.43); no capsule position or maturity, plant stage, capsule surface or region, magnification, length thresholds for short/medium/long, definition of bent, sample size or replication is printed; declare them.",
            "Nominal scale [1,2,3]; do not treat codes as length measurements or average them. The heading 'Shape of capsule hair' is distinct from leaf hair shape (7.4.3), stem hair shape (7.3.4), petiole hair shape (7.4.22), shape of calyx hair (7.5.11) and shape of corolla hair (7.5.13).",
            "The section 7 preamble says most observations should be made at maximum vegetative growth stage (at 50% flowering) unless otherwise specified; the descriptor prints no stage, so no stage is asserted and the actual stage must be declared.",
            "Distinct from capsule hairiness (7.6.6), which scores amount rather than shape; do not merge amount and shape or organ records.",
        ],
        scale_type="nominal",
        allowed_values=[1, 2, 3],
        scale_description=(
            "Source states: 1 short and straight; 2 medium and straight; 3 "
            "long and bent (characterization descriptor 7.6.7, Fig. 7 printed "
            "p.31, heading printed p.43)."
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
    assert len(manifest["record_files"]) == 304, len(manifest["record_files"])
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
    suffix = 305
    file_number = 305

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

    assert suffix == 345 and file_number == 345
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
    assert report["records_candidate"] == 304, report["records_candidate"]
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
        "seedling", "roots",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-042 adds ten unused 2004 sesame characterization descriptors from sections 7.5-7.6 (7.5.18 Length of the longest lip [mm]; 7.5.19 Absence/presence of foveola; 7.5.20 Anther filament colour; 7.5.21 Anther connective tip gland; 7.5.22 Style length; 7.6.3 Number of carpels per capsule; 7.6.4 Bicarpellate capsule shape; 7.6.5 Capsule arrangement; 7.6.6 Capsule hairiness; 7.6.7 Shape of capsule hair) as 40 candidate records (suffixes/files 305-344); the pack now has 86 trait slugs / 344 records. Pre-existing 304 records are byte-unchanged. Descriptor 7.5.22 completes section 7.5 (7.5.1-7.5.22 represented across Mission 030, PACK-EXPAND-007, PACK-EXPAND-040 and PACK-EXPAND-041); 7.6.3-7.6.7 extend the capsule characters after 7.6.1, 7.6.2, 7.6.8 and 7.6.13 were encoded in earlier missions; 7.6.9-7.6.12, 7.6.14 and 7.6.15 remain outstanding.",
        "PACK-EXPAND-042 scale semantics: nominal scales preserve printed states: 7.5.19 absence/presence of foveola [0,1] (absent, present), 7.5.20 anther filament colour [1,2,99] (1 white, 2 white with violet dots, 99 other in descriptor 7.8 Remarks), 7.5.21 anther connective tip gland [0,1] (absent, present), 7.6.3 number of carpels per capsule [1,2] (bicarpellate, tetracarpellate; class labels, not numeric carpel counts), 7.6.4 bicarpellate capsule shape [1,2,3,4] (tapered at apex, narrow oblong, broad oblong, square; shape classes, not an ordered size scale), 7.6.5 capsule arrangement [1,2] (monocapsular, multicapsular; record number of capsules per node in descriptor 7.8 Remarks), 7.6.7 shape of capsule hair [1,2,3] (short and straight, medium and straight, long and bent). Ordinal 7.5.22 style length [1,2,3] (short: stigma terminating below the position of anthers; medium: stigma position at anther's level; long: stigma protruding outside the position of anthers) as ordered positional classes, not mm measurements; ordinal 7.6.6 capsule hairiness [0,3,5,7] (glabrous, weak or sparse, medium, strong or profuse; no intermediate codes). Continuous 7.5.18 length of the longest lip in mm with minimum 0 and no maximum printed. No unit on categorical scales; do not interpolate, average codes or convert ordinal codes to linear measurements or counts without declared ordinal treatment/calibration; 99 is an other category not a quantity.",
        "PACK-EXPAND-042 methods and timing not printed/partly printed: 7.5.18 prints 'Length of the longest lip measured in mm' with no flower position/age, rule for choosing the longest lip, endpoints, tube inclusion, fresh/dried state, stage, sample size/averaging, instrument or rounding; the section 7 preamble's mean of at least five measurements per accession is disclosed in assumptions and must be reconciled. 7.5.19 prints the foveola definition ('Small V or W shaped depression in the interior middle of the corolla below the lower lip') and '(See Fig. 18)' with no flower position/age, stage, lighting, magnification, threshold distinguishing a foveola from other folds, sampling or replication. 7.5.20 prints only three anther filament colour states with no flower position/age, stage, lighting, colour reference or violet-dot threshold. 7.5.21 prints only 0 absent/1 present for the anther connective tip gland with no tip/gland boundary, tissue distinction, lighting, magnification or sampling. 7.5.22 prints printed cross-reference (4.2.6) and three relative stigma-position classes with no flower position/age, stage, how anther level is judged, sampling or replication; cross-reference retained as printed only. 7.6.3 prints printed cross-reference (4.2.15) and bicarpellate/tetracarpellate states with no capsule position, maturity, carpel-observation method or sampling; cross-reference retained as printed only. 7.6.4 prints printed cross-reference (4.2.14), 'Capsule from the middle of main stem', '(See Fig. 19)' and four shapes with no stage/maturity, middle-stem definition, bicarpellary confirmation, orientation, lighting, dimensional/proportion thresholds or sampling; cross-reference retained as printed only. 7.6.5 prints '(See Fig. 20)' and two arrangement classes with the instruction to record multicapsular capsules per node in descriptor 7.8 Remarks, but no stage, node position/counting rule or sampling. 7.6.6 prints printed cross-reference (4.2.16), '(See Fig. 6 and 10)' (Fig. 6 p.31, Fig. 10 p.33) and ordinal [0,3,5,7] with no position/maturity, stage, region, lighting, magnification, thresholds or sampling; cross-reference retained as printed only. 7.6.7 prints '(See Fig. 7)' (Fig. 7 p.31) and nominal [1,2,3] with no position/maturity, stage, region, magnification, length thresholds, definition of bent or sampling. No stage is asserted for any of the ten 042 descriptors because none is printed.",
        "PACK-EXPAND-042 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039), 225-264 (PACK-EXPAND-040), 265-304 (PACK-EXPAND-041) and 305-344 (PACK-EXPAND-042) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; all 304 remain byte-unchanged. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-042 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (38 CO_*.xlsx workbooks; no Sesamum/sesame workbook); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-042 remaining manual descriptors not started: 7.6.9 mean capsule width, 7.6.10 mean capsule thickness, 7.6.11 anthocyanin coloration of capsule, 7.6.12 colour of dry capsules, 7.6.14 type of capsule beak and 7.6.15 thickness of capsule mesocarp; 7.7.1 seed coat texture, 7.7.3 seed shape, 7.7.4 seed coat percentage and 7.7.5 1000-seed weight; evaluation 8.2.2 amino acid composition, 8.2.4 oil composition, 8.2.5 oil stability, 8.3.2 micronutrients content and 8.3.3 anti-nutritional factors; sections 9-14 stress, marker and cytological descriptors.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-042 (2026-12-24) added 10 candidate sesame characterization descriptors from the 2004 manual sections 7.5-7.6 (7.5.18, 7.5.19, 7.5.20, 7.5.21, 7.5.22, 7.6.3, 7.6.4, 7.6.5, 7.6.6, 7.6.7); pre-existing 304 records unchanged; sesame now has 86 trait slugs / 344 records; see reports/pack-expansion-042/."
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
        "before_distinct_trait_slugs": 76,
        "before_trait_records": 76,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 86,
        "after_trait_records": 86,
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
        "pre_existing_metadata_note": "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039), 225-264 (PACK-EXPAND-040) and 265-304 (PACK-EXPAND-041) use full SHA-256 locators, source_release '2004', accessed_date 2026-12-24 and local_code token '-2004-'; all 304 remain byte-unchanged. PACK-EXPAND-042 records (305-344) use local_code '-2004-', source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 locators; source ipgri2004.json remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-042: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
