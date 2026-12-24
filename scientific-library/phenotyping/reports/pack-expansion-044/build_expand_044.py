#!/usr/bin/env python3
"""PACK-EXPAND-044: sesame remaining capsule, evaluation and stress descriptors.

Adds ten unused 2004 descriptors from the sesame manual already carried as
sesame source 01:

  7.6.16  Seeds per capsule
  7.6.17  Seed dormancy
  8.2.2   Amino acid composition [µg/g DW]
  8.2.4   Oil composition
  8.2.5   Oil stability [%]
  8.3.2   Micronutrients content
  9.1     Reaction to low temperature
  9.2     Reaction to higher temperature
  9.3     Reaction to drought
  9.4     Reaction to high soil moisture

Pre-existing 384 records and source 01 are byte-unchanged. New records
continue the pack ID and file sequence (suffixes/files 385-424, 40 new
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
RUN = "PACK-EXPAND-044 sesame capsule, evaluation and stress descriptors (agent)"
DATE = "2026-12-24"
START_COMMIT = "a6de269c4128fd09840ad91c5d26ccfc8e781c97"
MARKER = "PACK-EXPAND-044"
NAMESPACE = "bm-sesame-m030"
ID_PREFIX = "f0300001-0000-4000-8000-"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
SOURCE_REL = "sources/ipgri2004.json"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
RELEASE = "2004"
TAXON = "Sesamum indicum L."
CITATION = "IPGRI Descriptors for sesame (Sesamum spp.) (2004)"

STRESS_MEANINGS = [
    "1 = Very low or no visible sign of susceptibility",
    "3 = Low",
    "5 = Intermediate",
    "7 = High",
    "9 = Very high",
]

TRAITS = [
    dict(
        code="seeds-per-capsule-2004",
        label="Seeds per capsule (sesame, IPGRI descriptors)",
        descriptor_type="characterization",
        descriptor="7.6.16",
        name="Seeds per capsule",
        page="44",
        locator_extra="",
        domains=["yield-components", "reproductive"],
        scope={"anatomy": "capsule (seeds)"},
        trait_definition=(
            "Mean number of seeds per capsule printed as the mean number of "
            "seeds from five randomly selected capsules from five different "
            "plants taken from the middle of the main stem, with printed "
            "cross-reference (4.2.20) (characterization descriptor 7.6.16)."
        ),
        method_definition=(
            "Count seeds in five randomly selected capsules from five "
            "different plants taken from the middle of the main stem and "
            "record the mean number of seeds per capsule; declare the "
            "boundaries of the middle of the main stem, capsule maturity, "
            "random-selection method, seed-counting rule (including aborted "
            "or immature seeds), replication and rounding; the printed "
            "cross-reference (4.2.20) is retained as printed only and not "
            "interpreted."
        ),
        procedure=(
            "Select five random capsules each from a different plant from the "
            "declared middle portion of the main stem, open each capsule, "
            "count its seeds under a declared counting rule, and record the "
            "mean number of seeds per capsule; declare capsule stage or "
            "maturity, sampling frame, replication and rounding."
        ),
        sampling_unit=(
            "5 capsules from five different plants from the middle of the "
            "main stem (stage, sample size and replication unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.16 prints 'Seeds per capsule', printed cross-reference '(4.2.20)', and 'Mean number of seeds from five randomly selected capsules from five different plants taken from the middle of the main stem' (printed p.44); no plant stage or capsule maturity, definition of the middle of the main stem, random-selection method, capsule orientation, opening/counting method, treatment of aborted or immature seeds, replication or rounding is printed; declare them. The printed cross-reference (4.2.20) is retained as printed only and not interpreted.",
            "Continuous mean in seeds per capsule with definitional minimum 0 and no maximum printed; each capsule contributes an integer seed count but the five-capsule mean may be fractional, so record the mean as continuous and do not round to an integer unless declared. Reconcile the five-capsule mean with the section 7 preamble's mean of at least five measurements per accession and declare accession-level replication.",
            "No plant stage is printed for 7.6.16, so no stage is asserted (the section 7 preamble notes most observations at 50% flowering unless otherwise specified); declare capsule maturity and whether capsules are fresh or dried.",
            "Distinct from number of locules per capsule (7.6.2), capsules per plant (7.6.1), 1000-seed weight (7.7.5), seed yield per plant (8.1.7), mean capsule dimensions (7.6.8-7.6.10) and seed dormancy (7.6.17); record seeds per capsule only and do not substitute locules, carpels or seed mass.",
        ],
        scale_type="continuous",
        unit="seeds per capsule",
        scale_description=(
            "Mean number of seeds per capsule from five randomly selected "
            "capsules from five different plants taken from the middle of the "
            "main stem (characterization descriptor 7.6.16, printed p.44; "
            "printed cross-reference (4.2.20)); continuous mean in seeds per "
            "capsule with minimum 0 and no maximum printed (count-derived "
            "mean may be fractional); stage, middle-stem boundaries, random "
            "selection, seed-counting rule, sample replication and rounding "
            "unstated."
        ),
    ),
    dict(
        code="seed-dormancy-2004",
        label="Seed dormancy (sesame, IPGRI descriptors)",
        descriptor_type="characterization",
        descriptor="7.6.17",
        name="Seed dormancy",
        page="44",
        locator_extra="",
        domains=["seed", "phenology"],
        scope={
            "stage": "physiologically matured seeds/capsules",
            "anatomy": "seed (dormancy)",
        },
        trait_definition=(
            "Number of days required for germination to commence after "
            "harvest of physiologically matured seeds/capsules "
            "(characterization descriptor 7.6.17)."
        ),
        method_definition=(
            "After harvest of physiologically matured seeds/capsules, record "
            "the number of days required for germination to commence; "
            "declare the physiological-maturity criterion, harvest and seed "
            "handling, post-harvest storage conditions and duration, "
            "germination substrate, moisture, temperature, light, sample "
            "size, replication, observation interval and definition of "
            "germination commencement. No cross-reference is printed for "
            "descriptor 7.6.17."
        ),
        procedure=(
            "Harvest physiologically matured seeds/capsules, handle and store "
            "them under declared conditions, place a declared sample in a "
            "declared germination test, observe at declared intervals, and "
            "record the number of days from harvest until germination "
            "commences; declare all conditions and the germination criterion."
        ),
        sampling_unit=(
            "seeds/capsules harvested at physiological maturity (sample size, "
            "replication and germination test conditions unstated)"
        ),
        assumptions=[
            "Characterization descriptor 7.6.17 prints 'Seed dormancy' and 'Number of days required for germination to commence after harvest of physiologically matured seeds/capsules' (printed p.44), with no printed cross-reference; no definition of physiological maturity, harvest method, post-harvest handling or storage, germination substrate, moisture, temperature, light, sample size, replication, observation interval, germination-commencement criterion or dormancy-breaking treatment is printed; declare them.",
            "Continuous duration in days (unit inferred from printed phrase 'Number of days'; no bracketed unit printed) with definitional minimum 0 and no maximum printed. Time zero is harvest of physiologically matured seeds/capsules; declare the harvest date and how days are counted.",
            "The printed stage phrase 'physiologically matured seeds/capsules' is retained in scope; no separate observation stage, germination temperature or dormancy test is prescribed.",
            "Distinct from days to emergence (8.1.1), days to physiological maturity (8.1.2/13), seed germination percentage, seed viability and dormancy-class descriptors; a longer duration indicates greater dormancy under the declared test and does not by itself establish viability or dormancy mechanism.",
        ],
        scale_type="continuous",
        unit="days",
        scale_description=(
            "Number of days required for germination to commence after "
            "harvest of physiologically matured seeds/capsules "
            "(characterization descriptor 7.6.17, printed p.44; no printed "
            "cross-reference); continuous duration in days (unit inferred from "
            "printed phrase 'Number of days'; no bracketed unit printed) with "
            "minimum 0 and no maximum printed; harvest/maturity definition, "
            "storage, germination conditions, sample size, replication, "
            "observation interval and germination-commencement criterion "
            "unstated."
        ),
    ),
    dict(
        code="amino-acid-composition-2004",
        label="Amino acid composition (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="8.2.2",
        name="Amino acid composition [µg/g DW]",
        page="47",
        locator_extra="",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Amino acid composition printed as essential amino acids estimated "
            "in a seed sample by the cited FAO 1991 reference, with printed "
            "unit [µg/g DW] (evaluation descriptor 8.2.2)."
        ),
        method_definition=(
            "Estimate essential amino acids in a seed sample using the method "
            "and criteria of the cited FAO 1991 reference and report values "
            "in µg/g DW for each named amino acid; declare the specific amino "
            "acids, hydrolysis or derivatisation and analytical method, "
            "calibration, sample preparation, replication, dry-weight "
            "determination and any aggregation; no method details beyond the "
            "citation are printed and no cross-reference is printed for "
            "descriptor 8.2.2."
        ),
        procedure=(
            "Prepare a declared seed sample, determine essential amino acids "
            "by a declared analytical method citing FAO 1991, report each "
            "named amino acid separately in µg/g dry weight, and declare "
            "sample size, replication, dry-weight determination, calibration "
            "and precision."
        ),
        sampling_unit=(
            "seed sample (essential amino acids defined by cited FAO 1991; "
            "sample size, sampling and laboratory protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.2 prints 'Amino acid composition [µg/g DW]' and 'Estimate essential amino acids in seed sample [FAO 1991]' (printed p.47), with no printed cross-reference; no list of essential amino acids, hydrolysis or derivatisation, chromatographic or other analytical method, calibration, sample size, seed preparation, replication, dry-weight determination or aggregation rule is printed; declare them and retain the FAO 1991 citation as printed only without imputing its contents.",
            "Continuous values in the printed unit µg/g DW with definitional minimum 0 and no maximum printed. This is a multi-analyte composition, not one scalar: report each named amino acid separately in µg/g DW and do not sum or average across amino acids unless a declared calculation is reported alongside.",
            "No plant stage is printed, so no stage is asserted; declare seed lot, maturity, sample preparation and the dry-weight basis indicated by DW.",
            "Distinct from seed crude protein content (8.2.1), seed oil content (8.2.3), oil composition (8.2.4), oil stability (8.2.5), micronutrients content (8.3.2) and anti-nutritional factors (8.3.3); record amino acid values only and do not convert total amino acids into crude protein without a declared calculation.",
        ],
        scale_type="continuous",
        unit="µg/g DW",
        scale_description=(
            "Amino acid composition in the printed unit µg/g DW: essential "
            "amino acids estimated in a seed sample, citing FAO 1991 "
            "(evaluation descriptor 8.2.2, printed p.47; no printed "
            "cross-reference); continuous values per named amino acid with "
            "minimum 0 and no maximum printed; multi-analyte composition, "
            "specific essential amino acids, method details, sample "
            "preparation, dry-weight determination, replication and "
            "aggregation unstated."
        ),
    ),
    dict(
        code="oil-composition-2004",
        label="Oil composition (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="8.2.4",
        name="Oil composition",
        page="47",
        locator_extra="",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Oil composition printed as the ratio of oleic-linoleic fatty "
            "acids, with printed cross-reference (6.3.2) (evaluation "
            "descriptor 8.2.4)."
        ),
        method_definition=(
            "Determine the ratio of oleic-linoleic fatty acids from a seed or "
            "seed-oil sample by a declared analytical method and report the "
            "dimensionless ratio; declare the numerator/denominator order and "
            "fatty-acid convention, extraction and derivatisation, "
            "chromatographic or other method, quantification basis, sample "
            "preparation, replication and calculation; the printed "
            "cross-reference (6.3.2) is retained as printed only and not "
            "interpreted."
        ),
        procedure=(
            "Extract or measure seed oil by a declared method, quantify oleic "
            "and linoleic fatty acids on a declared basis, calculate their "
            "ratio using a declared numerator/denominator convention, and "
            "report the dimensionless ratio; declare sample preparation, "
            "method, replication, precision and basis."
        ),
        sampling_unit=(
            "seed or seed-oil sample (sample size, sampling and analytical "
            "protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.4 prints 'Oil composition', printed cross-reference '(6.3.2)', and 'Ratio of oleic-linoleic fatty acids' (printed p.47); no unit, numerator/denominator order, fatty-acid or lipid convention, extraction, derivatisation, chromatographic or other method, quantification basis, sample size, seed preparation, replication, rounding or calculation rule is printed; declare them. The printed cross-reference (6.3.2) is retained as printed only and not interpreted.",
            "Continuous dimensionless ratio with definitional minimum 0 and no maximum printed; the denominator (linoleic fatty acid if oleic:linoleic orientation is declared) must be nonzero. Preserve the printed phrase 'oleic-linoleic' and declare the numerator/denominator orientation explicitly; do not silently invert the ratio or convert it to a percentage.",
            "No plant stage is printed, so no stage is asserted; declare seed lot, maturity and whether the ratio is computed from fatty-acid mass, peak area or another quantity.",
            "Distinct from oil content (8.2.3), oil stability (8.2.5), amino acid composition (8.2.2), 1000-seed weight (7.7.5) and seed coat percentage (7.7.4); report only the declared fatty-acid ratio and do not substitute total oil content or a single fatty-acid concentration.",
        ],
        scale_type="continuous",
        unit="ratio",
        scale_description=(
            "Ratio of oleic-linoleic fatty acids printed under Oil composition "
            "(evaluation descriptor 8.2.4, printed p.47; printed "
            "cross-reference (6.3.2)); continuous dimensionless ratio recorded "
            "with repository unit label ratio because no unit is printed, "
            "with minimum 0 and no maximum printed; "
            "numerator/denominator order, fatty-acid convention, extraction "
            "and analytical method, quantification basis, sample preparation, "
            "replication and rounding unstated."
        ),
    ),
    dict(
        code="oil-stability-2004",
        label="Oil stability (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="8.2.5",
        name="Oil stability [%]",
        page="47",
        locator_extra="",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Oil stability printed as the percentage of anti-oxidants "
            "(sesamin, sesamolin, lignans), with printed unit [%] and printed "
            "cross-reference (6.3.3) (evaluation descriptor 8.2.5)."
        ),
        method_definition=(
            "Quantify the anti-oxidants (sesamin, sesamolin, lignans) in a "
            "seed or seed-oil sample by a declared method and calculate their "
            "percentage using a declared denominator; declare which compounds "
            "are included, extraction and analytical method, calibration, "
            "sample preparation, dry or fresh basis, replication and "
            "calculation; the printed cross-reference (6.3.3) is retained as "
            "printed only and not interpreted."
        ),
        procedure=(
            "Extract and quantify the declared antioxidant compounds "
            "(sesamin, sesamolin, lignans) in a seed or seed-oil sample by a "
            "declared analytical method, calculate their percentage in the "
            "declared denominator, and report the percentage; declare "
            "analytes included, method, basis, replication and precision."
        ),
        sampling_unit=(
            "seed or seed-oil sample (antioxidant analytes, sample size, "
            "sampling and analytical protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.2.5 prints 'Oil stability [%]', printed cross-reference '(6.3.3)', and 'Percentage of anti-oxidants (sesamin, sesamolin, lignans)' (printed p.47); no extraction or analytical method, calibration, sample size, seed preparation, denominator (oil or seed), dry or fresh basis, replication, rounding or calculation rule is printed; declare them. The printed cross-reference (6.3.3) is retained as printed only and not interpreted.",
            "Continuous percentage in the printed unit % with definitional minimum 0 and no maximum printed; declare whether the value is a percentage of oil, seed or another denominator and whether the listed lignans are summed; do not assume a 0-100 ceiling unless declared.",
            "The descriptor heading is 'Oil stability' but the printed definition is percentage of anti-oxidants (sesamin, sesamolin, lignans); no accelerated oxidation, shelf-life or stability assay protocol is printed. Record the antioxidant percentage only and do not present it as a direct shelf-life measurement.",
            "No plant stage is printed, so no stage is asserted; declare seed lot, maturity and basis. Distinct from oil content (8.2.3), oil composition (8.2.4), amino acid composition (8.2.2), seed crude protein content (8.2.1), micronutrients content (8.3.2) and anti-nutritional factors (8.3.3).",
        ],
        scale_type="continuous",
        unit="%",
        scale_description=(
            "Oil stability printed as the percentage of anti-oxidants "
            "(sesamin, sesamolin, lignans) in the printed unit % (evaluation "
            "descriptor 8.2.5, printed p.47; printed cross-reference (6.3.3)); "
            "continuous percentage with minimum 0 and no maximum printed; "
            "antioxidant analytes, extraction and analytical method, "
            "calibration, sample preparation, denominator, dry or fresh "
            "basis, replication and rounding unstated; no accelerated "
            "oxidation or shelf-life protocol printed."
        ),
    ),
    dict(
        code="micronutrients-content-2004",
        label="Micronutrients content (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="8.3.2",
        name="Micronutrients content",
        page="47",
        locator_extra="",
        domains=["quality", "seed"],
        scope={"anatomy": "seed"},
        trait_definition=(
            "Seed micronutrients content for elements such as manganese, zinc "
            "and copper (and other micronutrients), with no unit printed "
            "(evaluation descriptor 8.3.2)."
        ),
        method_definition=(
            "Analyze a seed sample for micronutrient concentrations by a "
            "declared analytical method and report each element separately "
            "with its declared unit and basis; declare the elements assayed, "
            "digestion or extraction, instrument and calibration, sample "
            "preparation, dry or fresh basis, replication and detection "
            "limits; no method or unit is printed and no cross-reference is "
            "printed for descriptor 8.3.2."
        ),
        procedure=(
            "Prepare a declared seed sample, determine concentrations of "
            "declared micronutrient elements (for example manganese, zinc or "
            "copper) by a declared analytical method, report each element "
            "separately with a declared concentration unit and basis, and "
            "declare sample size, preparation, calibration, replication and "
            "precision."
        ),
        sampling_unit=(
            "seed sample (elements, sample size, sampling and laboratory "
            "protocol unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 8.3.2 prints 'Micronutrients content' and '(e.g. Manganese, Zinc, Copper, etc.)' (printed p.47), with no printed cross-reference, no unit, no closed element list, no analytical method, no sample size, seed preparation, replication or detection-limit rule; declare them. The examples are illustrative only and do not restrict the elements assayed.",
            "No unit is printed; record values in the concentration unit declared by the study (for example mg/kg, µg/g or ppm) with an explicit dry or fresh basis. Scale is continuous with definitional minimum 0 and no maximum printed, but no single unit is embedded because the source prints none; do not pool or compare values across different units or bases without conversion.",
            "This is a multi-analyte profile: report each named element separately and do not sum or average across elements to create an unprinted aggregate; declare any aggregate calculation separately.",
            "No plant stage is printed, so no stage is asserted. Distinct from seed crude protein content (8.2.1), amino acid composition (8.2.2), oil content (8.2.3), oil composition (8.2.4), oil stability (8.2.5), dry matter content (8.3.1) and anti-nutritional factors (8.3.3).",
        ],
        scale_type="continuous",
        unit=None,
        scale_description=(
            "Seed micronutrients content for elements such as manganese, zinc "
            "and copper (evaluation descriptor 8.3.2, printed p.47; no printed "
            "cross-reference); continuous concentrations with minimum 0 and "
            "no maximum printed; no unit printed, so the element-specific "
            "concentration unit and dry or fresh basis must be declared; "
            "element list open, analytical method, sample preparation, "
            "replication and detection limits unstated; multi-element "
            "profile, do not pool elements or units."
        ),
    ),
    dict(
        code="reaction-to-low-temperature-2004",
        label="Reaction to low temperature (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="9.1",
        name="Reaction to low temperature",
        page="47",
        locator_extra=" (section 9 abiotic stress susceptibility scale on p.47)",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to low temperature scored under artificial and/or "
            "natural conditions on the section 9 abiotic stress susceptibility scale from 1 "
            "very low or no visible sign of susceptibility to 9 very high, "
            "with printed cross-reference (7.1) (evaluation descriptor 9.1)."
        ),
        method_definition=(
            "Expose plants to low-temperature stress under artificial and/or "
            "natural conditions that are clearly specified and score accession "
            "susceptibility on the section 9 ordinal scale 1 very low or no "
            "visible sign of susceptibility, 3 low, 5 intermediate, 7 high or "
            "9 very high; declare conditions, temperature and duration, plant "
            "stage, symptoms or plant part, sample size, replication and "
            "scoring timing; the printed cross-reference (7.1) is retained as "
            "printed only and not interpreted."
        ),
        procedure=(
            "Under declared artificial and/or natural low-temperature "
            "conditions, expose a declared sample of plants, inspect the "
            "declared plant part or whole plant for visible susceptibility "
            "symptoms, and record the section 9 ordinal score 1, 3, 5, 7 or "
            "9; declare stress intensity and duration, stage, timing, sample "
            "size, replication and observer rule."
        ),
        sampling_unit=(
            "plants under specified artificial and/or natural low-temperature "
            "conditions (stage, sample size, replication and scoring timing "
            "unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 9.1 prints 'Reaction to low temperature' with printed cross-reference '(7.1)' on printed p.47; section 9 states scoring is under artificial and/or natural conditions, which should be clearly specified, on the section 9 abiotic stress susceptibility scale and prints states 1 very low or no visible sign of susceptibility, 3 low, 5 intermediate, 7 high and 9 very high. No temperature threshold or duration, plant stage, symptom or plant part, sample size, replication, recovery period or scoring timing is printed; declare them. The printed cross-reference (7.1) is retained as printed only and not interpreted.",
            "Ordinal scale with printed states [1,3,5,7,9]; lower score means lower susceptibility (greater tolerance) and 9 means very high susceptibility. Section 9 says coded on a susceptibility scale from 1 to 9 with printed states 1,3,5,7,9; no intermediate even codes are printed and do not interpolate, invert, average or treat codes as interval measurements without a declared transformation.",
            "Do not pool artificial and natural low-temperature assessments, or different temperatures, durations, plant stages or scoring times, without a declared design; no plant stage is printed, so no stage is asserted.",
            "Distinct from reaction to higher temperature (9.2), reaction to drought (9.3), reaction to high soil moisture (9.4), lodging susceptibility (8.1.5) and biotic stress susceptibility (section 10); score low-temperature reaction only.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 3, 5, 7, 9],
        value_meanings=STRESS_MEANINGS,
        scale_description=(
            "Source states on the section 9 abiotic stress susceptibility scale: 1 very low "
            "or no visible sign of susceptibility; 3 low; 5 intermediate; 7 "
            "high; 9 very high (evaluation descriptor 9.1, printed p.47; "
            "printed cross-reference (7.1); section 9 abiotic stress susceptibility scale "
            "printed p.47). Ordinal states; lower score means lower "
            "susceptibility; no intermediate even codes printed."
        ),
    ),
    dict(
        code="reaction-to-higher-temperature-2004",
        label="Reaction to higher temperature (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="9.2",
        name="Reaction to higher temperature",
        page="47",
        locator_extra=" (section 9 abiotic stress susceptibility scale on p.47)",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to higher temperature scored under artificial and/or "
            "natural conditions on the section 9 abiotic stress susceptibility scale from 1 "
            "very low or no visible sign of susceptibility to 9 very high, "
            "with printed cross-reference (7.2) (evaluation descriptor 9.2)."
        ),
        method_definition=(
            "Expose plants to higher-temperature stress under artificial "
            "and/or natural conditions that are clearly specified and score "
            "accession susceptibility on the section 9 ordinal scale 1 very "
            "low or no visible sign of susceptibility, 3 low, 5 intermediate, "
            "7 high or 9 very high; declare conditions, temperature and "
            "duration, plant stage, symptoms or plant part, sample size, "
            "replication and scoring timing; the printed cross-reference "
            "(7.2) is retained as printed only and not interpreted."
        ),
        procedure=(
            "Under declared artificial and/or natural higher-temperature "
            "conditions, expose a declared sample of plants, inspect the "
            "declared plant part or whole plant for visible susceptibility "
            "symptoms, and record the section 9 ordinal score 1, 3, 5, 7 or "
            "9; declare stress intensity and duration, stage, timing, sample "
            "size, replication and observer rule."
        ),
        sampling_unit=(
            "plants under specified artificial and/or natural "
            "higher-temperature conditions (stage, sample size, replication "
            "and scoring timing unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 9.2 prints 'Reaction to higher temperature' with printed cross-reference '(7.2)' on printed p.47; section 9 states scoring is under artificial and/or natural conditions, which should be clearly specified, on the section 9 abiotic stress susceptibility scale and prints states 1 very low or no visible sign of susceptibility, 3 low, 5 intermediate, 7 high and 9 very high. No temperature threshold or duration, plant stage, symptom or plant part, sample size, replication, recovery period or scoring timing is printed; declare them. The printed cross-reference (7.2) is retained as printed only and not interpreted.",
            "Ordinal scale with printed states [1,3,5,7,9]; lower score means lower susceptibility (greater tolerance) and 9 means very high susceptibility. Section 9 says coded on a susceptibility scale from 1 to 9 with printed states 1,3,5,7,9; no intermediate even codes are printed and do not interpolate, invert, average or treat codes as interval measurements without a declared transformation.",
            "Do not pool artificial and natural higher-temperature assessments, or different temperatures, durations, plant stages or scoring times, without a declared design; no plant stage is printed, so no stage is asserted.",
            "Distinct from reaction to low temperature (9.1), reaction to drought (9.3), reaction to high soil moisture (9.4), lodging susceptibility (8.1.5) and biotic stress susceptibility (section 10); score higher-temperature reaction only.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 3, 5, 7, 9],
        value_meanings=STRESS_MEANINGS,
        scale_description=(
            "Source states on the section 9 abiotic stress susceptibility scale: 1 very low "
            "or no visible sign of susceptibility; 3 low; 5 intermediate; 7 "
            "high; 9 very high (evaluation descriptor 9.2, printed p.47; "
            "printed cross-reference (7.2); section 9 abiotic stress susceptibility scale "
            "printed p.47). Ordinal states; lower score means lower "
            "susceptibility; no intermediate even codes printed."
        ),
    ),
    dict(
        code="reaction-to-drought-2004",
        label="Reaction to drought (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="9.3",
        name="Reaction to drought",
        page="47",
        locator_extra=" (section 9 abiotic stress susceptibility scale on p.47)",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to drought scored under artificial and/or natural "
            "conditions on the section 9 abiotic stress susceptibility scale from 1 very low "
            "or no visible sign of susceptibility to 9 very high, with "
            "printed cross-reference (7.3) (evaluation descriptor 9.3)."
        ),
        method_definition=(
            "Expose plants to drought stress under artificial and/or natural "
            "conditions that are clearly specified and score accession "
            "susceptibility on the section 9 ordinal scale 1 very low or no "
            "visible sign of susceptibility, 3 low, 5 intermediate, 7 high or "
            "9 very high; declare conditions, soil or container water regime, "
            "stress intensity and duration, plant stage, symptoms or plant "
            "part, sample size, replication and scoring timing; the printed "
            "cross-reference (7.3) is retained as printed only and not "
            "interpreted."
        ),
        procedure=(
            "Under declared artificial and/or natural drought conditions, "
            "expose a declared sample of plants, inspect the declared plant "
            "part or whole plant for visible susceptibility symptoms, and "
            "record the section 9 ordinal score 1, 3, 5, 7 or 9; declare "
            "water regime, stress intensity and duration, stage, timing, "
            "sample size, replication and observer rule."
        ),
        sampling_unit=(
            "plants under specified artificial and/or natural drought "
            "conditions (stage, sample size, replication and scoring timing "
            "unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 9.3 prints 'Reaction to drought' with printed cross-reference '(7.3)' on printed p.47; section 9 states scoring is under artificial and/or natural conditions, which should be clearly specified, on the section 9 abiotic stress susceptibility scale and prints states 1 very low or no visible sign of susceptibility, 3 low, 5 intermediate, 7 high and 9 very high. No drought intensity, soil or container water regime, duration, plant stage, symptom or plant part, sample size, replication, recovery period or scoring timing is printed; declare them. The printed cross-reference (7.3) is retained as printed only and not interpreted.",
            "Ordinal scale with printed states [1,3,5,7,9]; lower score means lower susceptibility (greater tolerance) and 9 means very high susceptibility. Section 9 says coded on a susceptibility scale from 1 to 9 with printed states 1,3,5,7,9; no intermediate even codes are printed and do not interpolate, invert, average or treat codes as interval measurements without a declared transformation.",
            "Do not pool artificial and natural drought assessments, or different water regimes, durations, plant stages or scoring times, without a declared design; no plant stage is printed, so no stage is asserted.",
            "Distinct from reaction to high soil moisture (9.4), reaction to low temperature (9.1), reaction to higher temperature (9.2), lodging susceptibility (8.1.5) and biotic stress susceptibility (section 10); score drought reaction only.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 3, 5, 7, 9],
        value_meanings=STRESS_MEANINGS,
        scale_description=(
            "Source states on the section 9 abiotic stress susceptibility scale: 1 very low "
            "or no visible sign of susceptibility; 3 low; 5 intermediate; 7 "
            "high; 9 very high (evaluation descriptor 9.3, printed p.47; "
            "printed cross-reference (7.3); section 9 abiotic stress susceptibility scale "
            "printed p.47). Ordinal states; lower score means lower "
            "susceptibility; no intermediate even codes printed."
        ),
    ),
    dict(
        code="reaction-to-high-soil-moisture-2004",
        label="Reaction to high soil moisture (sesame, IPGRI descriptors)",
        descriptor_type="evaluation",
        descriptor="9.4",
        name="Reaction to high soil moisture",
        page="47",
        locator_extra=" (section 9 abiotic stress susceptibility scale on p.47)",
        domains=["abiotic-stress"],
        scope={"anatomy": "whole plant"},
        trait_definition=(
            "Reaction to high soil moisture scored under artificial and/or "
            "natural conditions on the section 9 abiotic stress susceptibility scale from 1 "
            "very low or no visible sign of susceptibility to 9 very high, "
            "with printed cross-reference (7.4) (evaluation descriptor 9.4)."
        ),
        method_definition=(
            "Expose plants to high soil moisture stress under artificial "
            "and/or natural conditions that are clearly specified and score "
            "accession susceptibility on the section 9 ordinal scale 1 very "
            "low or no visible sign of susceptibility, 3 low, 5 intermediate, "
            "7 high or 9 very high; declare conditions, soil moisture or "
            "water regime, stress intensity and duration, plant stage, "
            "symptoms or plant part, sample size, replication and scoring "
            "timing; the printed cross-reference (7.4) is retained as printed "
            "only and not interpreted."
        ),
        procedure=(
            "Under declared artificial and/or natural high-soil-moisture "
            "conditions, expose a declared sample of plants, inspect the "
            "declared plant part or whole plant for visible susceptibility "
            "symptoms, and record the section 9 ordinal score 1, 3, 5, 7 or "
            "9; declare water regime, stress intensity and duration, stage, "
            "timing, sample size, replication and observer rule."
        ),
        sampling_unit=(
            "plants under specified artificial and/or natural high soil "
            "moisture conditions (soil moisture level, stage, sample size, "
            "replication and scoring timing unstated)"
        ),
        assumptions=[
            "Evaluation descriptor 9.4 prints 'Reaction to high soil moisture' with printed cross-reference '(7.4)' on printed p.47; section 9 states scoring is under artificial and/or natural conditions, which should be clearly specified, on the section 9 abiotic stress susceptibility scale and prints states 1 very low or no visible sign of susceptibility, 3 low, 5 intermediate, 7 high and 9 very high. No soil moisture threshold or measurement method, duration, plant stage, symptom or plant part, sample size, replication, recovery period or scoring timing is printed; declare them. The printed cross-reference (7.4) is retained as printed only and not interpreted.",
            "Ordinal scale with printed states [1,3,5,7,9]; lower score means lower susceptibility (greater tolerance) and 9 means very high susceptibility. Section 9 says coded on a susceptibility scale from 1 to 9 with printed states 1,3,5,7,9; no intermediate even codes are printed and do not interpolate, invert, average or treat codes as interval measurements without a declared transformation.",
            "Do not pool artificial and natural high-soil-moisture assessments, or different soil moisture levels, durations, plant stages or scoring times, without a declared design; no plant stage is printed, so no stage is asserted.",
            "Distinct from reaction to drought (9.3), reaction to low temperature (9.1), reaction to higher temperature (9.2), lodging susceptibility (8.1.5) and biotic stress susceptibility (section 10); score high-soil-moisture reaction only.",
        ],
        scale_type="ordinal",
        allowed_values=[1, 3, 5, 7, 9],
        value_meanings=STRESS_MEANINGS,
        scale_description=(
            "Source states on the section 9 abiotic stress susceptibility scale: 1 very low "
            "or no visible sign of susceptibility; 3 low; 5 intermediate; 7 "
            "high; 9 very high (evaluation descriptor 9.4, printed p.47; "
            "printed cross-reference (7.4); section 9 abiotic stress susceptibility scale "
            "printed p.47). Ordinal states; lower score means lower "
            "susceptibility; no intermediate even codes printed."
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
    assert len(manifest["record_files"]) == 384, len(manifest["record_files"])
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
    suffix = 385
    file_number = 385

    for trait in TRAITS:
        locator = (
            f"{CITATION}, {trait['descriptor_type']} descriptor "
            f"{trait['descriptor']} {trait['name']}{trait['locator_extra']}, "
            f"printed p.{trait['page']}. PDF sha256 {SHA}."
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
        new_files.append((f"{file_number:03d}-{trait['code']}-trait.json", trait_rec))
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
        new_files.append((f"{file_number:03d}-{trait['code']}-method.json", method_rec))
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
        if trait["scale_type"] == "continuous" and trait.get("unit") is not None:
            scale_details["unit"] = trait["unit"]
        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            scale_details,
        )
        new_files.append((f"{file_number:03d}-{trait['code']}-scale.json", scale_rec))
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
        new_files.append((f"{file_number:03d}-{trait['code']}-variable.json", variable_rec))
        suffix += 1
        file_number += 1

        entry = {
            "trait": trait["code"],
            "label": trait["label"],
            "descriptor": trait["descriptor"],
            "name": trait["name"],
            "descriptor_type": trait["descriptor_type"],
            "locator": locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": trait["scale_type"],
        }
        if trait["scale_type"] == "continuous":
            if trait.get("unit") is not None:
                entry["unit"] = trait["unit"]
            entry["minimum"] = 0
        else:
            entry["allowed_values"] = trait["allowed_values"]
            if "value_meanings" in trait:
                entry["value_meanings"] = trait["value_meanings"]
        added.append(entry)

    assert suffix == 425 and file_number == 425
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
    assert report["records_candidate"] == 384, report["records_candidate"]
    assert report["coverage_domains"] == [
        "phenology", "morphology", "reproductive", "quality",
        "yield-components", "seed", "harvestability", "biomass",
        "seedling", "roots",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["coverage_domains"] = report["coverage_domains"] + ["abiotic-stress"]
    report["unresolved"].extend([
        "PACK-EXPAND-044 adds ten unused 2004 sesame descriptors from characterization section 7.6 and evaluation sections 8.2, 8.3 and 9 (7.6.16 Seeds per capsule; 7.6.17 Seed dormancy; 8.2.2 Amino acid composition [µg/g DW]; 8.2.4 Oil composition; 8.2.5 Oil stability [%]; 8.3.2 Micronutrients content; 9.1 Reaction to low temperature; 9.2 Reaction to higher temperature; 9.3 Reaction to drought; 9.4 Reaction to high soil moisture) as 40 candidate records (suffixes/files 385-424); the pack now has 106 trait slugs / 424 records. Pre-existing 384 records are byte-unchanged. Section 7.6 (7.6.1-7.6.17) and evaluation section 8.2 (8.2.1-8.2.5) are now fully represented; 8.3.3 Analysis of anti-nutritional factors remains outstanding, as do 9.5-9.8 stress descriptors, 9.9 remarks and sections 10-14.",
        "PACK-EXPAND-044 scale semantics: continuous 7.6.16 seeds per capsule with minimum 0 and no maximum printed (count-derived five-capsule mean may be fractional; printed cross-reference (4.2.20)); continuous 7.6.17 seed dormancy in days (repository unit label days inferred from printed phrase 'Number of days'; no bracketed unit printed) with minimum 0 and no maximum printed (no cross-reference printed); continuous 8.2.2 amino acid composition in printed µg/g DW with minimum 0 and no maximum printed (multi-analyte per named essential amino acid); continuous 8.2.4 oil composition as a dimensionless ratio recorded with repository unit label ratio because no unit is printed, with minimum 0 and no maximum printed (printed cross-reference (6.3.2)); continuous 8.2.5 oil stability in printed % with minimum 0 and no maximum printed (printed cross-reference (6.3.3)); continuous 8.3.2 micronutrients content with minimum 0 and no maximum printed and NO unit printed (element-specific unit and basis declared by study; multi-element profile; no cross-reference printed). Ordinal 9.1-9.4 reaction to low temperature, higher temperature, drought and high soil moisture preserve the section 9 abiotic stress susceptibility states [1,3,5,7,9] with meanings very low or no visible sign of susceptibility, low, intermediate, high, very high; lower score means lower susceptibility; no intermediate even codes printed; do not interpolate, average, invert or treat codes as interval measurements without declared treatment.",
        "PACK-EXPAND-044 methods and timing not printed/partly printed: 7.6.16 prints 'Mean number of seeds from five randomly selected capsules from five different plants taken from the middle of the main stem' with printed cross-reference (4.2.20) and no stage, maturity, middle-stem boundary, random-selection, seed-counting, aborted/immature seed, replication or rounding rule; reconcile the five-capsule mean with the section 7 preamble default. 7.6.17 prints 'Number of days required for germination to commence after harvest of physiologically matured seeds/capsules' with no cross-reference and no physiological-maturity, harvest, storage, germination substrate/moisture/temperature/light, sample size, replication, interval, germination-commencement or dormancy-breaking details. 8.2.2 prints 'Estimate essential amino acids in seed sample [FAO 1991]' with no printed cross-reference and no amino-acid list, analytical method, sample size, replication, dry-weight determination or aggregation details. 8.2.4 prints 'Ratio of oleic-linoleic fatty acids' with printed cross-reference (6.3.2) but no unit, numerator/denominator order, extraction or analytical method, basis or replication. 8.2.5 prints 'Percentage of anti-oxidants (sesamin, sesamolin, lignans)' with printed cross-reference (6.3.3) but no assay, denominator, basis or accelerated-stability protocol; heading Oil stability is not a shelf-life test. 8.3.2 prints only 'Micronutrients content' with illustrative examples manganese, zinc, copper, etc., no unit, no closed element list, no method or sample details and no cross-reference. 9.1-9.4 print headings with printed cross-references (7.1)-(7.4) and the shared section 9 statement that scoring is under artificial and/or natural conditions that must be clearly specified; no stress thresholds, durations, plant stage, symptoms, sample sizes, replication or scoring timing are printed. Stage is printed and retained only for 7.6.17 ('physiologically matured seeds/capsules'); no stage is asserted for the other nine 044 descriptors.",
        "PACK-EXPAND-044 legacy metadata and append-only record: records 01-16 (Mission 030) use short descriptor locators without a PDF SHA-256; records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators, accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 (PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039), 225-264 (PACK-EXPAND-040), 265-304 (PACK-EXPAND-041), 305-344 (PACK-EXPAND-042), 345-384 (PACK-EXPAND-043) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24; all 384 remain byte-unchanged. PACK-EXPAND-044 records (385-424) use full SHA-256 locators, local_code token '-2004-', source_release '2004' and accessed_date 2026-12-24. Source ipgri2004.json remains byte-unchanged.",
        "PACK-EXPAND-044 ontology crosswalk: no local sesame crop-ontology workbook exists in the tracked workbook registry (38 CO_*.xlsx workbooks; no Sesamum/sesame workbook); crosswalk entries record index absent (not searched) rather than asserting an external CO absence. No CO mapping is accepted.",
        "PACK-EXPAND-044 remaining manual descriptors not started: 8.3.3 analysis of anti-nutritional factors (printed examples only, no printed unit/states); section 9.5 reaction to soil salinity, 9.6 reaction to high soil acidity (pH, 4.5), 9.7 reaction to sunscald, 9.8 reaction to constant winds, 9.9 remarks; and sections 10-14 biotic stress susceptibility, biochemical markers, molecular markers, cytological characters and identified genes. Descriptor 7.8, 8.4, 9.9 and 10.6 remarks are not encoded as traits.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-044 (2026-12-24) added 10 candidate sesame characterization and evaluation descriptors from the 2004 manual sections 7.6, 8.2, 8.3 and 9 (7.6.16, 7.6.17, 8.2.2, 8.2.4, 8.2.5, 8.3.2, 9.1, 9.2, 9.3, 9.4); pre-existing 384 records unchanged; sesame now has 106 trait slugs / 424 records; see reports/pack-expansion-044/."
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
        "before_distinct_trait_slugs": 96,
        "before_trait_records": 96,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 106,
        "after_trait_records": 106,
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
            "status": "absent: no local sesame workbook in tracked CO_320-CO_374 registry (38 workbooks)",
        },
        "pre_existing_metadata_note": (
            "Records 01-16 (Mission 030) use short descriptor locators without a PDF SHA; "
            "records 17-64 (PACK-EXPAND-007) include the full PDF SHA-256 and locators with "
            "accessed_date 2026-12-14; records 65-104 (PACK-EXPAND-023) use full SHA-256 "
            "locators, source_release '2004' and accessed_date 2026-12-22; records 105-144 "
            "(PACK-EXPAND-037), 145-184 (PACK-EXPAND-038), 185-224 (PACK-EXPAND-039), "
            "225-264 (PACK-EXPAND-040), 265-304 (PACK-EXPAND-041), 305-344 "
            "(PACK-EXPAND-042), 345-384 (PACK-EXPAND-043) use full SHA-256 locators, "
            "source_release '2004', accessed_date 2026-12-24 and local_code token '-2004-'; "
            "all 384 remain byte-unchanged. PACK-EXPAND-044 records (385-424) use local_code "
            "'-2004-', source_release '2004', accessed_date 2026-12-24 and full PDF SHA-256 "
            "locators; source ipgri2004.json remains byte-unchanged."
        ),
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-044: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
