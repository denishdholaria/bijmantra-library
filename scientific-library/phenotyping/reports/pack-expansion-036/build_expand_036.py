#!/usr/bin/env python3
"""PACK-EXPAND-036: bambara groundnut characterization, quality, stress and ploidy descriptors.

Adds ten unused 2000 descriptors from the manual already carried as
bambara groundnut source 01:

  7.1.5   Photoperiodic reaction type
  7.2.3   Banner length [mm]
  7.2.4   Dark pigmentation on wings and banner
  7.4.2.2 Testa with pure colour with an eye pattern around hilum
  7.4.2.3 Testa with mixed colour, with or without eye pattern around hilum
  8.3.2   Fat content [% DW]
  8.3.3   Carbohydrate content [% DW]
  9.1     Reaction to low temperature
  9.2     Reaction to drought
  13.2    Ploidy level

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
PACK = PHENO / "crops" / "bambara-groundnut" / "0.1.0"
RUN = "PACK-EXPAND-036 bambara groundnut characterization, quality, stress and ploidy descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "25ca3dddb8477b391168d678a87f65a6a53f1497"
MARKER = "PACK-EXPAND-036"
NAMESPACE = "bm-bambara-wave3"
ID_PREFIX = "c3660001-0000-4000-8000-"
SOURCE_ID = "c3660000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/01-source.json"
SHA = "711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9"
CO_SHA = "94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe"
RELEASE = "2000 (revision of IBPGR/IITA/GTZ 1987)"
TAXON = "Vigna subterranea (L.) Verdc."
CITATION = (
    "Descriptors for bambara groundnut (Vigna subterranea) "
    "(IPGRI/IITA/BAMNET, 2000)"
)

TRAITS = [
    dict(
        code="photoperiodic-reaction-type-2000",
        label="Photoperiodic reaction type (bambara groundnut, descriptors 2000)",
        descriptor="7.1.5",
        name="Photoperiodic reaction type",
        locator="characterization descriptor",
        page="27",
        domains=["physiology"],
        scope={
            "anatomy": "whole plant (photoperiodic reaction)",
        },
        scale_type="nominal",
        allowed=[1, 2, 3],
        scale_description=(
            "Source states: 1 short-day; 2 day-neutral; 3 long-day "
            "(characterization descriptor 7.1.5, printed p.27). No other "
            "states or 'other' code printed."
        ),
        trait_definition=(
            "Photoperiodic reaction type classified as short-day (1), "
            "day-neutral (2) or long-day (3) (characterization descriptor "
            "7.1.5); the source prints no testing protocol, stage or timing."
        ),
        method_definition=(
            "Classify the accession's photoperiodic reaction as short-day (1), "
            "day-neutral (2) or long-day (3); declare the daylength treatment, "
            "photoperiod and induction conditions, plant stage, replication "
            "and scoring rule (characterization descriptor 7.1.5 prints only "
            "the three states)."
        ),
        procedure=(
            "Determine whether the accession responds as short-day (1), "
            "day-neutral (2) or long-day (3) to photoperiod; declare the "
            "photoperiod treatments (daylength values and duration), plant "
            "stage and age, replication, light quality and temperature "
            "conditions, scoring criterion and whether response is based on "
            "flowering or another development event (none printed for 7.1.5)."
        ),
        sampling_unit=(
            "accession response under declared photoperiod treatments "
            "(sample, stage, treatments and protocol unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.1.5 prints only the heading 'Photoperiodic reaction type' and states 1 short-day, 2 day-neutral and 3 long-day; it prints no daylength values, treatment duration, light quality, temperature, plant stage, sample size, replication, scoring event or classification rules; declare them.",
            "Nominal three-state scale [1,2,3]; do not treat state codes as linear measurements or average them as a continuous response. No 'other' code is printed.",
            "Distinct from days from sowing to first flowering (7.2.1) and days from sowing to 50% flowering (7.2.2); a flowering-time record alone does not establish photoperiodic reaction type without a declared photoperiod experiment.",
            "Scope anatomy is recorded as whole plant (photoperiodic reaction); the source prints no organ or tissue.",
        ],
    ),
    dict(
        code="banner-length-2000",
        label="Banner length (bambara groundnut, descriptors 2000)",
        descriptor="7.2.3",
        name="Banner length [mm]",
        locator="characterization descriptor",
        page="27",
        domains=["morphology"],
        scope={
            "anatomy": "flower (banner)",
        },
        scale_type="continuous",
        unit="mm",
        minimum=0,
        scale_description=(
            "Average banner length in mm over two flowers of five plants "
            "(minimum 0; no maximum printed; observation stage, endpoints and "
            "sample definition unstated)."
        ),
        trait_definition=(
            "Banner length in mm, recorded as the average length of two "
            "flowers of five plants (characterization descriptor 7.2.3)."
        ),
        method_definition=(
            "Measure banner length in mm on two flowers of five plants and "
            "record the average; declare whether two flowers are measured per "
            "plant or pooled across five plants, banner endpoints, flower age "
            "or stage, instrument, hydration and rounding (characterization "
            "descriptor 7.2.3)."
        ),
        procedure=(
            "Measure banner length in mm for two flowers of five plants and "
            "record the average; declare whether the sample is two flowers per "
            "plant (ten total) or another interpretation of the printed "
            "wording, which petal part defines banner endpoints (for example "
            "base to tip or whether claw is included), flower age and opening "
            "stage, instrument, flower hydration or moisture condition, plant "
            "selection, and rounding."
        ),
        sampling_unit=(
            "two flowers of five plants (whether two per plant or pooled and "
            "flower stage unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.2.3 prints only the heading 'Banner length [mm]' and 'Average length of two flowers of five plants'; it prints no observation stage, whether two flowers are taken per plant (ten total) or pooled across five plants, banner endpoints or included parts, instrument, hydration, selection rule or rounding; declare them.",
            "Continuous length in mm with definitional lower bound 0; the source prints no maximum or thresholds.",
            "Distinct from peduncle length (8.1.1), terminal leaflet dimensions (8.1.4/8.1.5), pod length (8.2.1) and seed length (8.2.9); do not substitute another floral dimension or infer shape without declared geometry.",
            "Section 7.2 is Flower; no explicit observation stage or timing phrase is printed for 7.2.3, so no stage is asserted.",
        ],
    ),
    dict(
        code="dark-pigmentation-wings-banner-2000",
        label="Dark pigmentation on wings and banner (bambara groundnut, descriptors 2000)",
        descriptor="7.2.4",
        name="Dark pigmentation on wings and banner",
        locator="characterization descriptor",
        page="27",
        domains=["morphology"],
        scope={
            "anatomy": "flower (wings and banner)",
        },
        scale_type="nominal",
        allowed=[0, 1],
        scale_description=(
            "Source states: 0 absent; 1 present (characterization descriptor "
            "7.2.4, printed p.27)."
        ),
        trait_definition=(
            "Dark pigmentation on wings and banner scored absent (0) or "
            "present (1) (characterization descriptor 7.2.4); the source "
            "prints no stage, timing or scoring protocol."
        ),
        method_definition=(
            "Score dark pigmentation on wings and banner as absent (0) or "
            "present (1); declare plant stage, flower age, lighting and colour "
            "reference, whether presence on either or both petal types is "
            "required, sample size and scoring timing (characterization "
            "descriptor 7.2.4 prints only the states)."
        ),
        procedure=(
            "Observe wings and banner of flowers and score dark pigmentation "
            "as absent (0) or present (1); declare whether pigmentation on "
            "either wings or banner or both qualifies for present, flower "
            "stage and age, number of plants or flowers scored, lighting, "
            "colour chart or reference, observer rule, and stage or timing of "
            "assessment."
        ),
        sampling_unit=(
            "flowers (plant sample, flower stage, number of flowers and "
            "protocol unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.2.4 prints only the heading 'Dark pigmentation on wings and banner' and states 0 absent, 1 present; it prints no plant stage or timing, flower age, lighting, colour reference, threshold for 'dark', whether either or both wings and banner must be pigmented, sample size, replication or observer rule; declare them.",
            "Nominal binary presence/absence scale [0,1]; do not treat 0/1 as a measurement or average as a continuous score.",
            "Distinct from colour of fully expanded terminal leaflet (7.1.3), pod colour (7.3.2) and the seed testa colour/pattern subgroups (7.4.2.1-7.4.2.3); do not extend to other organs without a separate declared descriptor.",
            "Anatomy is recorded as flower (wings and banner); the source prints no stage or timing.",
        ],
    ),
    dict(
        code="seed-testa-pure-colour-eye-pattern-2000",
        label="Seed testa pure colour with eye pattern around hilum (bambara groundnut, descriptors 2000)",
        descriptor="7.4.2.2",
        name="Testa with pure colour with an eye pattern around hilum",
        locator="characterization descriptor",
        page="29",
        domains=["seed", "quality"],
        scope={
            "anatomy": "seed",
        },
        scale_type="nominal",
        allowed=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 99],
        scale_description=(
            "Source states for pure-colour testa with an eye pattern around "
            "hilum (descriptor 7.4.2.2): 1 cream testa with black "
            "butterfly-like eye; 2 cream with dark red butterfly-like eye; "
            "3 cream with grey butterfly-like eye; 4 cream with black "
            "triangular eye; 5 cream with brown triangular eye; 6 cream with "
            "grey triangular eye; 7 cream with black irregular eye; 8 cream "
            "with grey double thick lines on both sides of the eye; 9 cream "
            "with brown circular eye; 10 light brown testa with grey "
            "butterfly-like eye; 11 light brownish red testa with dark brown "
            "triangular eye; 12 grey testa with black triangular eye; 99 other."
        ),
        trait_definition=(
            "Testa with pure background colour combined with an eye pattern "
            "around the hilum, classified into the 12 source states plus 99 "
            "other (characterization descriptor 7.4.2.2); the source prints no "
            "timing for this subgroup."
        ),
        method_definition=(
            "Classify seeds with pure testa colour and an eye pattern around "
            "the hilum into source states 1-12 or 99 other, treating "
            "background colour as in 7.4.2.1 and eye pattern as illustrated in "
            "Fig. 5; declare timing, colour chart, lighting, seed sample, "
            "observer replication and boundary rules (descriptor 7.4.2.2)."
        ),
        procedure=(
            "Within a declared timing, examine the seed testa background "
            "colour together with the eye pattern around the hilum and assign "
            "state 1-12 or 99 other; use the 7.4.2.1 background colour "
            "descriptions and the Fig. 5 eye pattern illustrations as "
            "reference; declare seed sample and number, seed age or moisture "
            "condition, illumination, colour chart or code used, observer "
            "replication, and rules for separating butterfly-like, triangular, "
            "irregular, double-line and circular eyes and for other (99)."
        ),
        sampling_unit=(
            "seeds with pure testa colour and an eye pattern around the hilum "
            "(timing, sample size and seed condition unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.2.2 prints only the subgroup heading, the 12 states plus 99 other, and a note that background colour follows 7.4.2.1 and eye pattern follows Fig. 5; unlike 7.4.2.1 and 7.4.2.3 it prints no 'Recorded within ...' timing line, and it prints no Munsell codes, sample size, seed age, illumination, colour chart, replication or boundary rules; declare them.",
            "Nominal 12-state scale plus 99 other; do not rank codes, average them, or collapse the subgroup into the pure/no-eye subgroup 7.4.2.1 or the mixed-colour subgroup 7.4.2.3 without a declared mapping.",
            "State combinations jointly encode testa background colour and eye pattern; do not split them into independent colour and eye variables without a declared recoding crosswalk.",
            "Distinct from 7.4.2.1 pure colour without eye pattern and 7.4.2.3 mixed colour with or without eye pattern.",
        ],
    ),
    dict(
        code="seed-testa-mixed-colour-2000",
        label="Seed testa mixed colour with or without eye pattern around hilum (bambara groundnut, descriptors 2000)",
        descriptor="7.4.2.3",
        name="Testa with mixed colour, with or without eye pattern around hilum",
        locator="characterization descriptor",
        page="30",
        domains=["seed", "quality"],
        scope={
            "stage": "within two months after harvest",
            "anatomy": "seed",
        },
        scale_type="nominal",
        allowed=list(range(1, 20)) + [99],
        scale_description=(
            "Source states for mixed-colour testa with or without an eye "
            "pattern around hilum (descriptor 7.4.2.3): 1 black small dotted "
            "spots on brown background without eye; 2 dark brown small dotted "
            "spots on cream background without eye; 3 black and grey mottles "
            "on cream background without eye; 4 black and brown mottles on "
            "cream background with grey butterfly-like eye; 5 black marbled "
            "spots on cream background with grey butterfly-like eye; 6 dark "
            "brown marbled spots on cream background with grey butterfly-like "
            "eye; 7 black rhomboid spots on cream background at the micropylar "
            "end with grey butterfly-like eye; 8 dark brown rhomboid spots on "
            "cream background at the micropylar end with grey butterfly-like "
            "eye; 9 black rhomboid spots on cream background at both "
            "micropylar and non-micropylar ends with grey butterfly-like eye; "
            "10 dark brown rhomboid spots on cream background at both "
            "micropylar and non-micropylar ends with grey butterfly-like eye; "
            "11 black stripes on cream background with black butterfly-like "
            "eye; 12 black stripes on cream background with black irregular "
            "eye; 13 brown stripes on cream background with brown "
            "butterfly-like eye; 14 brown stripes on cream background with "
            "grey butterfly-like eye; 15 brown stripes on cream background "
            "with brown irregular eye; 16 cream rhomboid on black background "
            "on both sides of hilum with grey triangular eye; 17 cream "
            "rhomboid on dark brown background on both sides of hilum with "
            "grey triangular eye; 18 black Holstein on cream background; "
            "19 dark brown Holstein on cream background; 99 other."
        ),
        trait_definition=(
            "Testa with mixed colour, with or without an eye pattern around "
            "the hilum, classified into the 19 source states plus 99 other by "
            "combining testa background colour, eye pattern and testa pattern "
            "(characterization descriptor 7.4.2.3); source records within two "
            "months."
        ),
        method_definition=(
            "Within two months, classify seeds with mixed-colour testa, with "
            "or without an eye pattern around the hilum, into states 1-19 or "
            "99 other using testa background colour (as in 7.4.2.1), eye "
            "pattern (Fig. 5) and testa pattern (Fig. 6); declare timing "
            "start, colour reference, seed sample and observer rules "
            "(descriptor 7.4.2.3)."
        ),
        procedure=(
            "Within a declared two-month window, examine seed testa background "
            "colour, eye pattern and testa pattern and assign state 1-19 or "
            "99 other; use the 7.4.2.1 background colours, Fig. 5 eye "
            "patterns and Fig. 6 testa patterns as reference; declare whether "
            "the window runs from harvest, seed age and moisture condition, "
            "sample size, illumination, colour chart or code used, observer "
            "replication, and rules separating dotted, mottled, marbled, "
            "rhomboid, striped and Holstein patterns and for other (99)."
        ),
        sampling_unit=(
            "seeds with mixed-colour testa within two months (start point, "
            "sample size and seed condition unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.4.2.3 prints the 19 states plus 99 other and 'Recorded within two months'; it prints no Munsell codes for mixed states, no definition of the two-month start point, sample size, seed age or moisture condition, illumination, colour chart, replication or boundary rules among dotted, mottled, marbled, rhomboid, striped and Holstein patterns; declare them.",
            "Scope stage follows the sibling 7.4.2.1 record's 'within two months after harvest' convention; the source line itself says only 'Recorded within two months' — declare the actual start point.",
            "Nominal 19-state scale plus 99 other; do not rank or average codes, and do not split or merge with 7.4.2.1 or 7.4.2.2 without a declared crosswalk. The subgroup combines background colour, eye pattern and testa pattern; a single component variable is not equivalent.",
            "Distinct from 7.4.2.1 pure colour without eye pattern, 7.4.2.2 pure colour with eye pattern, pod colour (7.3.2) and seed shape (7.4.1).",
        ],
    ),
    dict(
        code="fat-content-2000",
        label="Fat content (bambara groundnut, descriptors 2000)",
        descriptor="8.3.2",
        name="Fat content [% DW]",
        locator="evaluation descriptor",
        page="34",
        domains=["quality", "seed"],
        scope={
            "anatomy": "seed",
        },
        scale_type="continuous",
        unit="% DW",
        minimum=0,
        scale_description=(
            "Seed fat content in percent dry weight (% DW) (minimum 0; no "
            "maximum printed; analytical method unstated)."
        ),
        trait_definition=(
            "Fat content in percent dry weight, unit as printed [% DW] "
            "(evaluation descriptor 8.3.2); the source prints no analytical "
            "method or sample details."
        ),
        method_definition=(
            "Estimate seed fat content in % DW using a declared analytical "
            "method and sample protocol; no assay, solvent, extraction basis, "
            "conversion or stage is printed in evaluation descriptor 8.3.2."
        ),
        procedure=(
            "Estimate seed fat content in % DW using a declared analytical "
            "method and record the result; declare the seed sample and "
            "preparation, extraction or assay method (for example solvent "
            "extraction or ether extract), whether results are on a "
            "dry-weight basis and how dry weight is determined, sample size, "
            "replication and rounding (not printed for 8.3.2)."
        ),
        sampling_unit=(
            "seed sample (sampling, preparation and laboratory protocol "
            "unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.3.2 prints only the heading 'Fat content [% DW]' with no analytical method, solvent or extraction procedure, conversion factor, sample preparation, sample size, replication, particle size, moisture or dry-weight determination or observation stage; declare them.",
            "Unit is literal printed % DW (percent dry weight); continuous minimum 0 with no maximum printed. Do not substitute fresh-weight %, g/100g or another extract basis without a declared conversion.",
            "Distinct from protein content (8.3.1), carbohydrate content (8.3.3) and yield components; do not infer a standard chemical assay or reference method from the heading.",
            "No observation stage is printed; seed anatomy is the seed, and sampling timing relative to harvest or storage must be declared per study.",
        ],
    ),
    dict(
        code="carbohydrate-content-2000",
        label="Carbohydrate content (bambara groundnut, descriptors 2000)",
        descriptor="8.3.3",
        name="Carbohydrate content [% DW]",
        locator="evaluation descriptor",
        page="34",
        domains=["quality", "seed"],
        scope={
            "anatomy": "seed",
        },
        scale_type="continuous",
        unit="% DW",
        minimum=0,
        scale_description=(
            "Seed carbohydrate content in percent dry weight (% DW) "
            "(minimum 0; no maximum printed; analytical method unstated)."
        ),
        trait_definition=(
            "Carbohydrate content in percent dry weight, unit as printed "
            "[% DW] (evaluation descriptor 8.3.3); the source prints no "
            "analytical method or sample details."
        ),
        method_definition=(
            "Estimate seed carbohydrate content in % DW using a declared "
            "analytical method and sample protocol; no assay, hydrolysis, "
            "by-difference basis, conversion or stage is printed in evaluation "
            "descriptor 8.3.3."
        ),
        procedure=(
            "Estimate seed carbohydrate content in % DW using a declared "
            "analytical method and record the result; declare the seed sample "
            "and preparation, assay or computation method (for example by "
            "difference or direct carbohydrate determination), monosaccharide "
            "or available-carbohydrate basis, dry-weight determination, sample "
            "size, replication and rounding (not printed for 8.3.3)."
        ),
        sampling_unit=(
            "seed sample (sampling, preparation and laboratory protocol "
            "unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.3.3 prints only the heading 'Carbohydrate content [% DW]' with no analytical method, hydrolysis or assay procedure, whether carbohydrate is determined by difference or directly, monosaccharide basis, sample preparation, sample size, replication, dry-weight determination or observation stage; declare them.",
            "Unit is literal printed % DW (percent dry weight); continuous minimum 0 with no maximum printed. Do not substitute fresh-weight %, g/100g available carbohydrate or nitrogen-free extract without a declared conversion.",
            "Distinct from protein content (8.3.1), fat content (8.3.2) and yield components; do not infer a standard chemical assay or reference method from the heading.",
            "No observation stage is printed; seed anatomy is the seed, and sampling timing relative to harvest or storage must be declared per study.",
        ],
    ),
    dict(
        code="reaction-to-low-temperature-2000",
        label="Reaction to low temperature (bambara groundnut, descriptors 2000)",
        descriptor="9.1",
        name="Reaction to low temperature",
        locator="evaluation descriptor",
        page="34",
        domains=["abiotic-stress"],
        scope={
            "anatomy": "whole plant",
        },
        scale_type="ordinal",
        allowed=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states on the section 9 susceptibility scale: 1 very low "
            "or no visible sign of susceptibility; 3 low; 5 intermediate; "
            "7 high; 9 very high (evaluation descriptor 9.1; scale printed "
            "p.34)."
        ),
        trait_definition=(
            "Reaction to low temperature scored under artificial and/or "
            "natural conditions, which must be clearly specified, on the "
            "section 9 susceptibility scale from 1 very low or no visible sign "
            "of susceptibility to 9 very high (evaluation descriptor 9.1)."
        ),
        method_definition=(
            "Score reaction to low temperature under artificial and/or natural "
            "conditions, clearly specified, on the section 9 susceptibility "
            "scale 1 very low or no visible sign of susceptibility, 3 low, "
            "5 intermediate, 7 high or 9 very high; declare stress protocol, "
            "stage, sample and timing (evaluation descriptor 9.1)."
        ),
        procedure=(
            "Expose plants to low-temperature stress under artificial and/or "
            "natural conditions that are clearly specified and score accession "
            "reaction on the section 9 susceptibility scale: 1 very low or no "
            "visible sign of susceptibility, 3 low, 5 intermediate, 7 high or "
            "9 very high. Declare whether conditions are artificial, natural "
            "or both; stress temperature and duration, plant stage and age, "
            "plant part or whole-plant symptoms scored, sample size, "
            "replication, timing after exposure and any recovery period (none "
            "printed for 9.1)."
        ),
        sampling_unit=(
            "plants under specified artificial and/or natural low-temperature "
            "conditions (sample size, stage and scoring timing unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 9.1 prints only the heading 'Reaction to low temperature'; section 9 states that scoring is under artificial and/or natural conditions, which should be clearly specified, and prints the susceptibility scale 1 very low or no visible sign, 3 low, 5 intermediate, 7 high, 9 very high. No stress intensity or temperature, duration, plant stage, symptom or plant part, sample size, replication, scoring timing or artificial/natural protocol details are printed; declare them.",
            "Ordinal scale with printed states [1,3,5,7,9]; lower score means lower susceptibility (greater tolerance) and 9 means very high susceptibility. Do not invert, average or treat codes as interval measurements without a declared transformation. Section 9 prints 1-9 with states 1,3,5,7,9; if intermediate codes are used under the manual's general extension guidance, declare the mapping.",
            "Do not pool artificial and natural low-temperature assessments, or different stress intensities, growth stages or recovery times, without a declared design.",
            "Distinct from drought reaction (9.2) and biotic stress susceptibility (section 10); whole-plant anatomy is recorded because the source prints no specific organ.",
        ],
    ),
    dict(
        code="reaction-to-drought-2000",
        label="Reaction to drought (bambara groundnut, descriptors 2000)",
        descriptor="9.2",
        name="Reaction to drought",
        locator="evaluation descriptor",
        page="34",
        domains=["abiotic-stress"],
        scope={
            "anatomy": "whole plant",
        },
        scale_type="ordinal",
        allowed=[1, 3, 5, 7, 9],
        scale_description=(
            "Source states on the section 9 susceptibility scale: 1 very low "
            "or no visible sign of susceptibility; 3 low; 5 intermediate; "
            "7 high; 9 very high (evaluation descriptor 9.2; scale printed "
            "p.34)."
        ),
        trait_definition=(
            "Reaction to drought scored under artificial and/or natural "
            "conditions, which must be clearly specified, on the section 9 "
            "susceptibility scale from 1 very low or no visible sign of "
            "susceptibility to 9 very high (evaluation descriptor 9.2)."
        ),
        method_definition=(
            "Score reaction to drought under artificial and/or natural "
            "conditions, clearly specified, on the section 9 susceptibility "
            "scale 1 very low or no visible sign of susceptibility, 3 low, "
            "5 intermediate, 7 high or 9 very high; declare water regime, "
            "stage, sample and timing (evaluation descriptor 9.2)."
        ),
        procedure=(
            "Expose plants to drought stress under artificial and/or natural "
            "conditions that are clearly specified and score accession reaction "
            "on the section 9 susceptibility scale: 1 very low or no visible "
            "sign of susceptibility, 3 low, 5 intermediate, 7 high or 9 very "
            "high. Declare whether conditions are artificial (for example "
            "controlled soil moisture or withholding water), natural or both; "
            "soil type and water-holding capacity, irrigation or rainfall "
            "regime, stress duration and intensity, plant stage and age, "
            "symptoms or plant part scored (including wilting, leaf firing, "
            "senescence or recovery), sample size, replication and scoring "
            "timing (none printed for 9.2)."
        ),
        sampling_unit=(
            "plants under specified artificial and/or natural drought "
            "conditions (sample size, stage and scoring timing unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 9.2 prints only the heading 'Reaction to drought'; section 9 states that scoring is under artificial and/or natural conditions, which should be clearly specified, and prints the susceptibility scale 1 very low or no visible sign, 3 low, 5 intermediate, 7 high, 9 very high. No soil moisture or irrigation regime, stress intensity or duration, plant stage, symptom or plant part, sample size, replication, recovery period or scoring timing is printed; declare them.",
            "Ordinal scale with printed states [1,3,5,7,9]; lower score means lower susceptibility (greater tolerance) and 9 means very high susceptibility. Do not invert, average or treat codes as interval measurements without a declared transformation. Section 9 prints 1-9 with states 1,3,5,7,9; if intermediate codes are used under the manual's general extension guidance, declare the mapping.",
            "Do not pool artificial and natural drought assessments, or different stress durations, soil moisture regimes, growth stages or recovery times, without a declared design.",
            "Distinct from low-temperature reaction (9.1) and biotic stress susceptibility (section 10); whole-plant anatomy is recorded because the source prints no specific organ.",
        ],
    ),
    dict(
        code="ploidy-level-2000",
        label="Ploidy level (bambara groundnut, descriptors 2000)",
        descriptor="13.2",
        name="Ploidy level",
        locator="cytological descriptor",
        page="37",
        domains=["morphology"],
        scope={
            "anatomy": "chromosomes (ploidy)",
        },
        scale_type="integer",
        unit="x (ploidy level)",
        minimum=1,
        scale_description=(
            "Ploidy level in multiples of the basic chromosome set x; source "
            "gives examples 2x, 3x, 4x, etc. (minimum 1; no maximum printed; "
            "method and tissue unstated)."
        ),
        trait_definition=(
            "Ploidy level expressed as a multiple of the basic chromosome set "
            "x, with source examples 2x, 3x, 4x, etc. (cytological descriptor "
            "13.2); the source prints no assay, tissue or bounds."
        ),
        method_definition=(
            "Record ploidy level as a positive integer multiple of the basic "
            "chromosome set x (for example 2x, 3x, 4x); no cytological assay, "
            "tissue, chromosome count or stage is printed in descriptor 13.2."
        ),
        procedure=(
            "Determine and record the ploidy level of the accession as a "
            "positive integer multiple of the basic chromosome set x (for "
            "example 2x, 3x, 4x), recording the unit x; declare the cytological "
            "method and tissue, mitotic or meiotic stage, number of cells "
            "counted, reference basic chromosome number, observer replication "
            "and any confirmation method (none printed for 13.2)."
        ),
        sampling_unit=(
            "accession ploidy level (tissue, cell sample and cytological "
            "protocol unstated)"
        ),
        assumptions=[
            "Cytological descriptor 13.2 prints only the heading 'Ploidy level' and the parenthetical examples '(2x, 3x, 4x, etc.)'; it prints no cytological or molecular method, tissue, cell stage, sample size, replication, reference basic chromosome number, assay or bounds; declare them.",
            "Represented as a positive integer multiple of x with definitional minimum 1 and no stored maximum because the source gives open examples ('etc.') rather than a closed state list; no numeric bounds are printed. If nominal labels such as 2x are recorded, declare the mapping to the stored integer and unit x.",
            "Distinct from chromosome number (13.1), meiosis chromosome associations (13.3, average of 50 microspore mother cells at metaphase 1) and identified genes (section 14); do not store 2n chromosome counts or a closed diploid/tetraploid code list as ploidy level without a declared conversion.",
            "Scope anatomy is recorded as chromosomes (ploidy); the source prints no tissue, plant organ or growth stage.",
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


def scale_details(trait):
    kind = trait["scale_type"]
    domain = {"description": trait["scale_description"]}
    if kind in ("continuous", "integer"):
        domain["minimum"] = trait["minimum"]
        if "maximum" in trait:
            domain["maximum"] = trait["maximum"]
    elif kind in ("nominal", "ordinal"):
        domain["allowed_values"] = trait["allowed"]
    else:
        raise AssertionError(f"unsupported scale type: {kind}")
    details = {
        "scale_type": kind,
        "value_domain": domain,
    }
    if "unit" in trait:
        details["unit"] = trait["unit"]
    return details


def added_entry(trait, locator):
    entry = {
        "trait": trait["code"],
        "label": trait["label"],
        "descriptor": trait["descriptor"],
        "name": trait["name"],
        "locator": locator,
        "source_id": SOURCE_ID,
        "domains": trait["domains"],
        "scale_type": trait["scale_type"],
        "scope": trait["scope"],
    }
    if trait["scale_type"] in ("continuous", "integer"):
        entry["unit"] = trait["unit"]
        entry["minimum"] = trait["minimum"]
        if "maximum" in trait:
            entry["maximum"] = trait["maximum"]
    elif trait["scale_type"] in ("nominal", "ordinal"):
        entry["allowed_values"] = trait["allowed"]
    return entry


def main():
    manifest = load(PACK / "manifest.json")
    assert len(manifest["record_files"]) == 144, len(manifest["record_files"])
    assert manifest["source_files"] == [SOURCE_REL], manifest["source_files"]
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    source_before_hash = sha(PACK / SOURCE_REL)
    source_meta = load(PACK / SOURCE_REL)
    assert source_meta["id"] == SOURCE_ID
    assert SHA in source_meta["evidence_locator"]
    assert source_meta["release"] == RELEASE
    assert source_meta["licence_status"] == "unverified"
    assert source_meta["redistribution_allowed"] is False

    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 144, report["records_candidate"]
    assert report["coverage_domains"] == [
        "morphology", "phenology", "seed", "quality", "roots", "nutrient",
        "yield-components",
    ], report["coverage_domains"]
    for trait in TRAITS:
        for domain in trait["domains"]:
            if domain not in ("physiology", "abiotic-stress"):
                assert domain in report["coverage_domains"], domain

    added = []
    new_files = []
    suffix = 145
    file_number = 145

    for trait in TRAITS:
        evidence_locator = (
            f"{CITATION}, {trait['locator']} {trait['descriptor']} "
            f"{trait['name']}, printed p.{trait['page']}. "
            f"PDF sha256 {SHA}."
        )
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": evidence_locator,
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

        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            scale_details(trait),
        )
        new_files.append((f"{file_number}-{trait['code']}-scale.json", scale_rec))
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
        new_files.append((f"{file_number}-{trait['code']}-variable.json", variable_rec))
        suffix += 1
        file_number += 1

        added.append(added_entry(trait, evidence_locator))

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

    report["records_candidate"] = len(manifest["record_files"])
    for domain in ("physiology", "abiotic-stress"):
        if domain not in report["coverage_domains"]:
            report["coverage_domains"].append(domain)
    report["unresolved"].extend([
        "PACK-EXPAND-036 adds ten unused 2000 bambara groundnut descriptors (7.1.5 Photoperiodic reaction type; 7.2.3 Banner length [mm]; 7.2.4 Dark pigmentation on wings and banner; 7.4.2.2 Testa with pure colour with eye pattern around hilum; 7.4.2.3 Testa with mixed colour, with or without eye pattern around hilum; 8.3.2 Fat content [% DW]; 8.3.3 Carbohydrate content [% DW]; 9.1 Reaction to low temperature; 9.2 Reaction to drought; 13.2 Ploidy level) as 40 candidate records (suffixes/files 145-184); the pack now has 46 trait slugs / 184 records. Pre-existing 144 records are byte-unchanged.",
        "PACK-EXPAND-036 scale semantics: nominal 7.1.5 [1,2,3] and 7.2.4 [0,1]; nominal 7.4.2.2 [1-12,99] and 7.4.2.3 [1-19,99]; continuous 7.2.3 mm, 8.3.2 '% DW' and 8.3.3 '% DW' each with minimum 0 and no maximum; ordinal 9.1 and 9.2 [1,3,5,7,9] on the section 9 susceptibility scale; integer 13.2 ploidy level in unit x with minimum 1 and no maximum because the source gives examples '2x, 3x, 4x, etc.'. Do not average categorical/ordinal codes or convert % DW, mm or x silently.",
        "PACK-EXPAND-036 not-printed methods and timing: 7.1.5 prints only the three states with no photoperiod treatment, stage or protocol; 7.2.3 prints only 'Average length of two flowers of five plants' with no stage, per-plant vs pooled sample clarification, endpoints, instrument or hydration; 7.2.4 prints only 0 absent/1 present with no stage, timing, lighting, colour reference or rule for either vs both wings and banner; 7.4.2.2 prints no timing line for that subgroup and no Munsell codes or sample protocol; 7.4.2.3 prints 'Recorded within two months' without explicit 'after harvest', no Munsell codes for mixed states and no pattern boundary rules; 8.3.2/8.3.3 print only their headings with no analytical method, dry-weight determination, sample preparation or stage; 9.1/9.2 print only headings plus the section 9 susceptibility scale and requirement to specify artificial and/or natural conditions, with no stress intensity/duration, stage, symptoms, sample size or scoring timing; 13.2 prints only heading and examples '(2x, 3x, 4x, etc.)' with no assay, tissue, bounds or stage. Declare protocols per study.",
        "PACK-EXPAND-036 CO_366 lookup: local workbook scientific-library/resources/CO_366.xlsx (sha256 94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe; 163 data rows) inspected on 2026-12-24; no mapping accepted. Candidate variables found but all require human verification: 7.1.5 CO_366:0000304 PhotoReacTpe_E_1to3; 7.2.3 CO_366:0000200 BLng_M_mm (workbook Growth stage Flowering and 'Usually recorded'); 7.2.4 no matching variable (Open flower colour CO_366:0000278 is a different text-scale entity); 7.4.2.2 CO_366:0000254 EyePat_E_1to12 (scale 1-12 but only 10 categories supplied; separate eye/background components), CO_366:0000262 GColSdTta_E (text scale; seeds less than three months old), CO_366:0000266 PigArEye_E (ordinal scale with no categories) and CO_366:0000308 SdCol_E_1to9 (Harvest stage, scale 1-9 only); 7.4.2.3 CO_366:0000297 TestPat_E_1to19 (only 10 categories supplied), CO_366:0000254 and CO_366:0000308 (component or collapsed subgroup variables, not single composite states); 8.3.2 CO_366:0000024 SdFat_M_pct (unit % vs % DW; generic standard chemical method; Post-Harvest); 8.3.3 CO_366:0000312 SdCarb_Cp_pct (unit pct vs % DW; method class Computation conflicts with description 'Standard chemical method'; no stage), with CO_366:0000451 available carbohydrate g/100g as non-match; 9.1 CO_366:0000316 LTemp_E_Reac (scale class Nominal with no state list vs source ordinal 1/3/5/7/9); 9.2 CO_366:0000320 Drght_E_Reac (numerical scale with no states) and CO_366:0000069 DroSus_E_1to9 (full 1-9 categories and droughted-condition method differ from source 1/3/5/7/9 printed states and artificial and/or natural conditions); 13.2 no chromosome/ploidy variable found in workbook. All candidate-only.",
        "PACK-EXPAND-036 append-only metadata: all 144 pre-existing records, earlier lock values and source 01 remain byte-unchanged (source 01 retains its legacy release metadata; PDF SHA-256 711190... matches the 2000 manual revision). New 036 records use local_code token '-2000-', source_release '2000 (revision of IBPGR/IITA/GTZ 1987)', accessed_date 2026-12-24 and full PDF SHA-256 locators; no new source file was added. Remaining manual descriptors not started include 13.1 Chromosome number, 13.3 Meiosis chromosome associations, 13.4 Other cytological characters, section 14 Identified genes, section 10 biotic stress susceptibility, passport/management/site sections, biochemical and molecular marker sections; not started here.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-036 (2026-12-24) added 10 candidate bambara groundnut characterization, quality, abiotic-stress and ploidy descriptors (7.1.5, 7.2.3, 7.2.4, 7.4.2.2, 7.4.2.3, 8.3.2, 8.3.3, 9.1, 9.2, 13.2) from the 2000 manual; pre-existing 144 records unchanged; bambara groundnut now has 46 trait slugs / 184 records; see reports/pack-expansion-036/."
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
        "crop": "bambara-groundnut",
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
            "title": "Descriptors for bambara groundnut (Vigna subterranea)",
            "publisher": "International Plant Genetic Resources Institute (IPGRI); International Institute of Tropical Agriculture (IITA); International Bambara Groundnut Network (BAMNET)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local copy re-verified 2026-12-24 against source 01 recorded SHA-256 (CGSPACE item 10568/72704)",
            "url": "https://hdl.handle.net/10568/72704",
            "sha_match": True,
        },
        "co_workbook": {
            "path": "scientific-library/resources/CO_366.xlsx",
            "sha256": CO_SHA,
            "data_rows": 163,
        },
        "pre_existing_metadata_note": "Records 01-16 (initial pack) use source_release '2000' and short locators without a PDF SHA; records 17-64 (PACK-EXPAND-001) use source_release '2000 (revision of IBPGR/IITA/GTZ 1987)' and truncated PDF SHA locators; records 65-104 (PACK-EXPAND-022) use that same release, full PDF SHA-256 locators and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-035) use local_code '-2000-', that same release, accessed_date 2026-12-24 and full PDF SHA-256 locators; all 144 remain byte-unchanged. PACK-EXPAND-036 records (145-184) use local_code '-2000-', source_release '2000 (revision of IBPGR/IITA/GTZ 1987)', accessed_date 2026-12-24 and full PDF SHA-256 locators; source 01 remains byte-unchanged.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-036: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
