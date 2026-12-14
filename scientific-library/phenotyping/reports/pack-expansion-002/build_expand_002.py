#!/usr/bin/env python3
"""PACK-EXPAND-002 expansion generator (Roots & tubers wave).

Usage: python3 build_expand_002.py --crop sweetpotato|potato|yam|cassava

Adds candidate trait->method->scale->variable sets to ONE existing pack,
continuing its ID sequence (never reusing from-1 sequencing). Existing v1
records are never modified. Potato additionally gains a v2 stem-pigmentation
chain completing the truncated v1 scale (predecessor-linked, same IDs).
Cassava gains Fukuda 2010 sets plus the Annex II specific-gravity
derivations (SG measured-set concept, starch derivation, DM% v2 chain) --
see build_cassava() below. Manifest, record locks, pack report
(records_candidate + validation note) and ONTOLOGY-CROSSWALK.md (candidate
appendix) are updated additively. Per-crop evidence accumulates into
reports/pack-expansion-002/EXPANSION-BASELINE.json and CROP-EXPANSION-REPORT.md.

Sweetpotato/potato/yam concepts were extracted by direct inspection of the
pack's already SHA-verified primary source, re-fetched 2026-12-14
(PACK-HARDEN-002 SOURCE-FETCH-002.json; SHAs recomputed and MATCH):
  sweetpotato 89df4cf4fcc14620ffb197775f91dea5bb9e6df54a54c09a6b20b2a45e2e0a52
  potato      fa60475b612ac9b507acf84e7bd638c9f0d57023398f224975f45a0931940975
  yam         020dda38c60933e774302dd47fe708ab72e9940a5dbd26209e51495dcec18223
  cassava key f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759
Cassava Fukuda et al. 2010 (pack source 02, sha256
314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1 per pack
locator, retrieved 2026-12-12) could NOT be re-fetched on 2026-12-14:
CGSpace item 10568/88053 is now Limited Access / metadata-only and no
mirror with matching bytes was found. Cassava encoding therefore relies
on the Lead-verified descriptor list in
research-jobs/PACK-EXPAND-002-roadmap-and-prompt.md section 2/3 plus the
pack locator SHA; every cassava locator records this re-fetch failure.
Procedures/states paraphrase the source; anything the source does not
prescribe is declared per-study. No scales are invented: where the
Lead-verified list supplies no state set for a Fukuda descriptor, the
trait is NOT encoded (see DROPPED).
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-14"
CREATED_BY = "PACK-EXPAND-002 roots & tubers expansion (agent)"

SP_SHA = "89df4cf4fcc14620ffb197775f91dea5bb9e6df54a54c09a6b20b2a45e2e0a52"
PO_SHA = "fa60475b612ac9b507acf84e7bd638c9f0d57023398f224975f45a0931940975"
YAM_SHA = "020dda38c60933e774302dd47fe708ab72e9940a5dbd26209e51495dcec18223"
CAS_KEY_SHA = "f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759"
FUK_SHA = "314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha_bytes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# concept fields as in build_expand_001.py, plus optional:
#   instruments (list), version2_of (handled separately for potato/cassava DM)
CONCEPTS = {
"sweetpotato": [
 dict(slug="twining-ability-2010", label="Twining ability (sweetpotato, key descriptors 2010)",
      trait_def="Ability of vines to climb adjacent stakes, from non-twining to very twining.",
      method_def="Assess twining ability into source states 0, 3, 5, 7, 9 (key descriptor 4.1.1).",
      procedure="Assess the vines' ability to climb adjacent stakes placed in accessions showing twining characteristics, and assign the source state (non-twining to very twining).",
      sampling="vines with adjacent stakes (basis per study)", assumptions=["Stake provision follows the source condition ('stakes placed in those accessions showing twining characteristics') — declare staking per study; sample size/timing not prescribed in source."],
      scale_type="ordinal", domain={"description": "Source states: 0 non-twining; 3 slightly twining; 5 moderately twining; 7 twining; 9 very twining.", "allowed_values": [0, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"Key access and utilization descriptors for sweet potato (2010), descriptor 4.1.1, printed p.2. PDF sha256 {SP_SHA}.", source=1, anatomy="vine",
      co="`CO_331:0000149` PtTwg_Et_0to9 (trait CO_331:0000007 Twining; scale PtTwg 5 pt.; xref Huaman1991:Def_4.1.1) — candidate exact pending review; confirm CO state list matches key states 0,3,5,7,9"),
 dict(slug="vine-internode-diameter-2010", label="Vine internode diameter (sweetpotato, key descriptors 2010)",
      trait_def="Average diameter of at least three internodes from the middle section of the vine, grouped very thin (<4 mm) to very thick (>12 mm).",
      method_def="Average the diameter of at least three middle-section vine internodes and assign the grouped source state (descriptor 4.1.4.2).",
      procedure="Measure the diameter of at least three internodes located in the middle section of the vine, average, and assign the grouped state in mm as printed in the source.",
      sampling="at least 3 internodes, middle section of the vine", assumptions=["Grouped ordinal classes as printed (3 thin 4-6 mm; 5 intermediate 7-9 mm) — the 6-7 mm boundary is as printed in the source; record measured mm alongside the group where taken.", "Distinct measurand from packed vine internode LENGTH (4.1.4.1) — do not merge."],
      scale_type="ordinal", domain={"description": "Source states: 1 very thin (<4 mm); 3 thin (4-6 mm); 5 intermediate (7-9 mm); 7 thick (10-12 mm); 9 very thick (>12 mm).", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.1.4.2, printed p.2. PDF sha256 {SP_SHA}.", source=1, anatomy="vine internode",
      co="`CO_331:0000160` VnInD_Et_1to9 (trait CO_331:0000157 Vine internode diameter; scale mm; xref Huaman1991:Def_4.1.4.2) — candidate related; CO variable is named as a 1to9 estimation while the key source prescribes grouped mm classes — compare scale categories before any verdict"),
 dict(slug="predominant-vine-colour-2010", label="Predominant vine colour (sweetpotato, key descriptors 2010)",
      trait_def="Predominant vine colour, from green through purple-spotted green to totally dark purple.",
      method_def="Classify predominant vine colour into source states 1-8 (key descriptor 4.1.5.1).",
      procedure="Classify the predominant vine colour as green, green with purple spots (few/many/dark), mostly purple/dark purple, or totally purple/dark purple.",
      sampling="vines (sample count per study)", assumptions=["Sample size and observation stage not prescribed in source — declare per study.", "Distinct from secondary vine colour (4.1.5.2, deferred) — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 green; 2 green with few purple spots; 3 green with many purple spots; 4 green with many dark purple spots; 5 mostly purple; 6 mostly dark purple; 7 totally purple; 8 totally dark purple.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8]},
      domains=["morphology"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.1.5.1, printed p.3. PDF sha256 {SP_SHA}.", source=1, anatomy="vine",
      co="no candidate found in local CO_331 workbook by 'vine colour'/'vine color'/'predominant vine' search (2026-12-14) — none-found (recorded, not invented)"),
 dict(slug="vine-tip-pubescence-2010", label="Vine tip pubescence (sweetpotato, key descriptors 2010)",
      trait_def="Degree of hairiness of immature leaves at the apex of the vines: absent, sparse, moderate or dense.",
      method_def="Score vine-tip (apex immature leaf) hairiness into source states 0, 3, 5, 7 (descriptor 4.1.6).",
      procedure="At the vine apex, assess hairiness of the immature leaves (absent, sparse, moderate or dense) and assign the source state.",
      sampling="immature leaves at vine apex (count per study)", assumptions=["Leaf count/stage detail beyond 'immature leaves at the apex' not prescribed — declare per study."],
      scale_type="ordinal", domain={"description": "Source states: 0 absent; 3 sparse; 5 moderate; 7 dense.", "allowed_values": [0, 3, 5, 7]},
      domains=["morphology"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.1.6, printed p.3. PDF sha256 {SP_SHA}.", source=1, anatomy="vine tip (immature leaf)",
      co="`CO_331:0000152` VnTipP_Et_0to9 (trait CO_331:0000016 Vine tips pubescence; scale VnTipP 4 pt.; xref Huaman1991:Def_4.1.6) — candidate exact pending review; CO name 0to9 vs key states 0,3,5,7 must be compared"),
 dict(slug="general-leaf-outline-2010", label="General leaf outline (sweetpotato, key descriptors 2010)",
      trait_def="General outline of the leaf: rounded, reniform, cordate, triangular, hastate, lobed or almost divided.",
      method_def="Classify general leaf outline into source states 1-7 (descriptor 4.1.7.1).",
      procedure="Classify the general leaf outline (rounded to almost divided) as printed in the source states.",
      sampling="leaves (sample count per study)", assumptions=["Leaf position/sample not prescribed for this descriptor in the key booklet — declare per study.", "Distinct from the deferred leaf-lobe set (4.1.7.2-4.1.7.4) — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 rounded; 2 reniform (kidney-shaped); 3 cordate (heart-shaped); 4 triangular; 5 hastate (trilobular and spear-shaped with basal lobes more or less divergent); 6 lobed; 7 almost divided.", "allowed_values": [1, 2, 3, 4, 5, 6, 7]},
      domains=["morphology"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.1.7.1, printed p.3. PDF sha256 {SP_SHA}.", source=1, anatomy="leaf",
      co="`CO_331:0000161` LfOut_Et_1to7 (trait CO_331:0000019 Leaf general outline; scale LfOut 7 pt.; xref Huaman1991:Def_4.1.7.1) — candidate exact pending review"),
 dict(slug="mature-leaf-size-2010", label="Mature leaf size (sweetpotato, key descriptors 2010)",
      trait_def="Mature leaf length from the basal lobes to the tip, averaged over at least three middle-vine leaves, grouped small (<8 cm) to very large (>25 cm).",
      method_def="Average length (basal lobes to tip) of at least three leaves from the middle section of the vine and assign the grouped source state (descriptor 4.1.8).",
      procedure="Measure length from basal lobes to tip on at least three leaves in the middle section of the vine, average, and assign the grouped state (3 small <8 cm to 9 very large >25 cm).",
      sampling="at least 3 leaves, middle section of the vine", assumptions=["Grouped ordinal classes as printed — record measured cm alongside the group where taken (cf. obsolete CO continuous variant)."],
      scale_type="ordinal", domain={"description": "Source states: 3 small (<8 cm); 5 medium (8-15 cm); 7 large (16-25 cm); 9 very large (>25 cm).", "allowed_values": [3, 5, 7, 9]},
      domains=["morphology"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.1.8, printed p.4. PDF sha256 {SP_SHA}.", source=1, anatomy="leaf",
      co="`CO_331:0000165` LfLMS_Et_3to9 (trait CO_331:0000031 Mature leaf size; scale LfLMS 4 pt.; xref Huaman1991:Def_4.1.8) — candidate; the obsolete continuous-cm variant CO_331:0001031 is a different variable and must not be merged"),
 dict(slug="abaxial-leaf-vein-pigmentation-2010", label="Abaxial leaf vein pigmentation (sweetpotato, key descriptors 2010)",
      trait_def="Most frequent distribution of anthocyanin (purple) pigmentation in the veins of the lower leaf surface, from yellow/green veins to a totally purple lower surface.",
      method_def="Classify abaxial leaf vein pigmentation into source states 1-9 by most frequent expression (descriptor 4.1.9).",
      procedure="On the lower leaf surface, describe the most frequent expression of vein anthocyanin pigmentation and assign the source state (yellow/green through purple spots to totally purple).",
      sampling="leaves, lower surface (sample count per study)", assumptions=["'Most frequent expression' rule is source-prescribed — record basis per study; sample size not prescribed."],
      scale_type="nominal", domain={"description": "Source states: 1 yellow; 2 green; 3 purple spot in base of main rib; 4 purple spots in several veins; 5 main rib partially purple; 6 main rib mostly or totally purple; 7 all veins partially purple; 8 all veins mostly or totally purple; 9 lower surface and veins totally purple.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9]},
      domains=["morphology"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.1.9, printed p.4. PDF sha256 {SP_SHA}.", source=1, anatomy="leaf (abaxial veins)",
      co="`CO_331:0000166` LfAVP_Et_1to9 (trait CO_331:0000034 Abaxial leaf vein pigmentation; scale LfAVP 9 pt.; xref Huaman1991:Def_4.1.9) — candidate exact pending review"),
 dict(slug="petiole-pigmentation-2010", label="Petiole pigmentation (sweetpotato, key descriptors 2010)",
      trait_def="Distribution of anthocyanin (purple) pigmentation in leaf petioles, most predominant colour indicated first.",
      method_def="Classify petiole pigmentation into source states 1-9 (descriptor 4.1.12).",
      procedure="Classify petiole anthocyanin distribution (green through purple-spotted/striped to totally/mostly purple); indicate the most predominant colour first per source.",
      sampling="leaf petioles (sample count per study)", assumptions=["Sample size/leaf position not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 green; 2 green with purple near stem; 3 green with purple near leaf; 4 green with purple at both ends; 5 green with purple spots throughout petiole; 6 green with purple stripes; 7 purple with green near leaf; 8 some petioles purple, some others green; 9 totally or mostly purple.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9]},
      domains=["morphology"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.1.12, printed p.5. PDF sha256 {SP_SHA}.", source=1, anatomy="petiole",
      co="`CO_331:0000169` FrPtP_Et_1to9 (trait CO_331:0000043 Petiole pigmentation; scale FrPtP 9 pt.; xref Huaman1991:Def_4.1.11) — candidate related; CO xref numbering (4.1.11) drifts from the key booklet descriptor number (4.1.12) — verify before any verdict"),
 dict(slug="storage-root-surface-defects-2010", label="Storage root surface defects (sweetpotato, key descriptors 2010)",
      trait_def="Storage root surface defect type: absent, alligator-like skin, veins, constrictions/grooves variants, or other.",
      method_def="Classify storage root surface defects into source states 0-7 (plus 99 other) (descriptor 4.2.2).",
      procedure="Classify the storage root surface defect as absent, alligator-like skin, veins, shallow/deep horizontal constrictions, shallow/deep longitudinal grooves, or deep constrictions and grooves; record other under 99 in Notes.",
      sampling="storage roots (sample count per study)", assumptions=["Root sample size/grading basis not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 alligator-like skin; 2 veins; 3 shallow horizontal constrictions; 4 deep horizontal constrictions; 5 shallow longitudinal grooves; 6 deep longitudinal grooves; 7 deep constrictions and deep grooves; 99 other (specify).", "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7, 99]},
      domains=["quality", "root-crop"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.2.2, printed p.6. PDF sha256 {SP_SHA}.", source=1, stage="harvested storage roots", anatomy="storage root surface",
      co="`CO_331:0000690` RtSDef_Et_1to9 (trait CO_331:0000423 Storage root surface primary defects; xref Huaman1991:Def_4.2.2) — candidate related; CO trait name adds 'primary' and the key states include 0 absent + 99 other — compare state lists"),
 dict(slug="storage-root-cortex-thickness-2010", label="Storage root cortex thickness (sweetpotato, key descriptors 2010)",
      trait_def="Storage root cortex thickness grouped very thin (<1 mm) to very thick (>4 mm).",
      method_def="Assess storage root cortex thickness and assign the grouped source state 1, 3, 5, 7 or 9 (descriptor 4.2.3).",
      procedure="Assess cortex thickness and assign the grouped state (very thin <1 mm to very thick >4 mm as printed); record measured mm alongside where taken.",
      sampling="storage roots (sample count and measurement position per study)", assumptions=["Measurement position/instrument not prescribed in source — declare per study."],
      scale_type="ordinal", domain={"description": "Source states: 1 very thin (<1 mm); 3 thin (1-2 mm); 5 intermediate (2-3 mm); 7 thick (3-4 mm); 9 very thick (>4 mm).", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology", "root-crop"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.2.3, printed p.6. PDF sha256 {SP_SHA}.", source=1, stage="harvested storage roots", anatomy="storage root cortex",
      co="`CO_331:0000691` RtCThk_Et_1to9 (trait CO_331:0000327 Storage root Cortex Thickness; xref Huaman1991:Def_4.2.3) — candidate exact pending review"),
 dict(slug="predominant-storage-root-skin-colour-2010", label="Predominant storage root skin colour (sweetpotato, key descriptors 2010)",
      trait_def="Predominant storage root skin colour: white, cream, yellow, orange, brownish orange, pink, red, purple-red or dark purple.",
      method_def="Classify predominant storage root skin colour into source states 1-9 (descriptor 4.2.4.1).",
      procedure="Classify the predominant skin colour of harvested storage roots into the source states 1-9.",
      sampling="harvested storage roots (sample count per study)", assumptions=["Distinct from skin-colour intensity (4.2.4.2) and secondary skin colour (4.2.4.3), both deferred — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 cream; 3 yellow; 4 orange; 5 brownish orange; 6 pink; 7 red; 8 purple-red; 9 dark purple.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9]},
      domains=["quality", "root-crop"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.2.4.1, printed p.6. PDF sha256 {SP_SHA}.", source=1, stage="harvested storage roots", anatomy="storage root skin",
      co="`CO_331:0000175` RtSknColP_Et_1to9_CIP (trait CO_331:0000049 Storage root skin predominant color; xref Gruneberg2019:Def_23) — candidate related; CO name uses 'color' and reversed word order vs the key trait name (plan trap) — compare state lists before any verdict; NCSU variant CO_331:0000780 is a different scale"),
 dict(slug="predominant-storage-root-flesh-colour-2010", label="Predominant storage root flesh colour (sweetpotato, key descriptors 2010)",
      trait_def="Predominant storage root flesh colour: white through cream/yellow/orange grades to strongly anthocyanin-pigmented.",
      method_def="Classify predominant storage root flesh colour into source states 1-9 (descriptor 4.2.5.1) on cut roots.",
      procedure="On cut harvested storage roots, classify the predominant flesh colour into the source states 1-9.",
      sampling="cut harvested storage roots (sample count per study)", assumptions=["Distinct from secondary flesh colour (4.2.5.2) and its distribution (4.2.5.3), both deferred — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 cream; 3 dark cream; 4 pale yellow; 5 dark yellow; 6 pale orange; 7 intermediate orange; 8 dark orange; 9 strongly pigmented with anthocyanins.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9]},
      domains=["quality", "root-crop"], locator=f"Key descriptors for sweet potato (2010), descriptor 4.2.5.1, printed p.7. PDF sha256 {SP_SHA}.", source=1, stage="harvested storage roots (cut)", anatomy="storage root flesh",
      co="`CO_331:0000178` RtFlsColP_Et_1to9 (trait CO_331:0000058 Storage root predominant Flesh color; xref Gruneberg2019:Def_24) — candidate related; CO name uses 'color' and reversed word order vs the key trait name (plan trap) — compare state lists before any verdict"),
],
"potato": [
 dict(slug="ploidy-level-2010", label="Ploidy level (cultivated potato, key descriptors 2010)",
      trait_def="Ploidy level as the zygotic (2n) chromosome count.",
      method_def="Count the zygotic (2n) number of chromosomes (key descriptor 3.1.2).",
      procedure="Count the zygotic (2n) chromosome number and record the count.",
      sampling="cells/chromosomes counted (tissue and count basis per study)", assumptions=["Source states only 'count of the zygotic (2n) number'; tissue, cell number and counting method are not prescribed in the key booklet — declare per study. Do not convert counts to CO visual-estimation classes."],
      scale_type="integer", unit="chromosomes (2n count)", domain={"description": "Zygotic (2n) chromosome count (minimum 0); no state list or bounds are given in the source beyond the count itself.", "minimum": 0},
      domains=["morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.1.2, printed p.1. PDF sha256 {PO_SHA}.", source=1, anatomy="chromosomes",
      co="`CO_330:0000262` Pldy_Et_1to5 (trait CO_330:0000120 Ploidy; visual estimation, 5 pt. scale) — related only / scale-method mismatch: CO classes are visual-estimation categories, the key source prescribes a 2n chromosome count — do not merge"),
 dict(slug="predominant-tuber-skin-colour-2010", label="Predominant tuber skin colour (cultivated potato, key descriptors 2010)",
      trait_def="Colour covering most of the tuber surface: white-cream, yellow, orange, brownish, pink, red, purplish-red, purple or blackish.",
      method_def="Code the predominant tuber skin colour into source states 1-9 (descriptor 3.2.1).",
      procedure="Code the colour covering most of the tuber surface into the source states 1-9.",
      sampling="tubers (sample count per study)", assumptions=["Tuber sample size not prescribed in source — declare per study.", "Distinct from skin-colour intensity (3.2.1a, deferred)."],
      scale_type="nominal", domain={"description": "Source states: 1 white-cream; 2 yellow; 3 orange; 4 brownish; 5 pink; 6 red; 7 purplish-red; 8 purple; 9 blackish.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9]},
      domains=["quality", "morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.2.1, printed p.1. PDF sha256 {PO_SHA}.", source=1, anatomy="tuber skin",
      co="`CO_330:0000249` PSknCol_Et_1to9 (trait CO_330:0000078 Predominant tuber skin color; 9 pt. scale) — candidate exact pending review; confirm CO state list matches key 1-9"),
 dict(slug="secondary-tuber-skin-colour-2010", label="Secondary tuber skin colour (cultivated potato, key descriptors 2010)",
      trait_def="Secondary colour on the tuber surface, or absent: same colour codes as predominant skin colour with 0 = absent.",
      method_def="Code the secondary tuber skin colour into source states 0-9 (descriptor 3.2.2).",
      procedure="Code any secondary surface colour (0 absent; 1 white-cream to 9 blackish as for predominant colour).",
      sampling="tubers (sample count per study)", assumptions=["Distinct from packed predominant FLESH colour and from distribution of secondary skin colour (3.2.3) — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 white-cream; 2 yellow; 3 orange; 4 brownish; 5 pink; 6 red; 7 purplish-red; 8 purple; 9 blackish.", "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]},
      domains=["quality", "morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.2.2, printed p.2. PDF sha256 {PO_SHA}.", source=1, anatomy="tuber skin",
      co="`CO_330:0000251` SknCSc_Et_0to9 (trait CO_330:0000084 Tuber skin secondary color) — candidate; CO name word order differs — confirm state alignment incl. 0 absent"),
 dict(slug="distribution-of-secondary-tuber-skin-colour-2010", label="Distribution of secondary tuber skin colour (cultivated potato, key descriptors 2010)",
      trait_def="Pattern of distribution of the secondary skin colour on the tuber surface: eyes, eyebrows, splashed, scattered, spectacled, stippled, few spots, or other.",
      method_def="Code the distribution pattern of secondary tuber skin colour into source states 0-7 (plus 99 other) (descriptor 3.2.3).",
      procedure="Code the secondary-colour distribution pattern (0 absent; eyes/eyebrows/splashed/scattered/spectacled/stippled/few spots per source definitions; 99 other in Notes).",
      sampling="tubers (sample count per study)", assumptions=["Source state 5 wording ('reminder of the tuber') read as remainder of the tuber — paraphrase only."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 eyes (confined to eyes); 2 eyebrows (in eyebrows only or includes eyes); 3 splashed (around eyes or includes eyes and eyebrows); 4 scattered (at random in one or more areas); 5 spectacled (around eyes unpigmented, remainder pigmented); 6 stippled (more or less uniform spots); 7 few spots; 99 other (specify in Notes).", "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7, 99]},
      domains=["quality", "morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.2.3, printed p.2. PDF sha256 {PO_SHA}.", source=1, anatomy="tuber skin",
      co="`CO_330:0000252` SknCScD_Et_0to7 (trait CO_330:0000087 Distribution of secondary tuber skin color) — candidate; confirm pattern definitions/state list incl. 99 handling"),
 dict(slug="secondary-tuber-flesh-colour-2010", label="Secondary tuber flesh colour (cultivated potato, key descriptors 2010)",
      trait_def="Secondary flesh colour in the tuber, or absent: white, cream, yellow-cream, yellow, red, violet or purple, or other.",
      method_def="Code the secondary tuber flesh colour into source states 0-7 (plus 99 other) (descriptor 3.2.6).",
      procedure="On cut tubers, code any secondary flesh colour (0 absent; 1 white to 7 purple; 99 other in Notes).",
      sampling="cut tubers (sample count per study)", assumptions=["Distinct from packed predominant tuber flesh colour (3.2.5) — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 white; 2 cream; 3 yellow-cream; 4 yellow; 5 red; 6 violet; 7 purple; 99 other (specify in Notes).", "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7, 99]},
      domains=["quality", "morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.2.6, printed p.3. PDF sha256 {PO_SHA}.", source=1, anatomy="tuber flesh",
      co="`CO_330:0000254` FlsCSc_Et_0to8 (trait CO_330:0000093 Tuber flesh secondary color) — candidate related; CO name 0to8 vs key 0-7+99 — compare state lists"),
 dict(slug="odd-tuber-shapes-2010", label="Odd tuber shapes (cultivated potato, key descriptors 2010)",
      trait_def="Tuber-shape variants that cannot be described under tuber outline shape: flattened, clavate, reniform, fusiform, falcate, spiral, digitate, concertina-shaped or tuberosed, or absent.",
      method_def="Code odd tuber shapes into source states 0-9 (descriptor 3.2.9).",
      procedure="Code shape variants not covered by tuber outline (shape): 0 absent; flattened/clavate/reniform/fusiform/falcate/spiral/digitate/concertina-shaped/tuberosed (1-9) per source definitions.",
      sampling="tubers (sample count per study)", assumptions=["Distinct from packed tuber outline/shape (3.2.8) — double coding (outline + odd variant) follows the source structure; record both."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 flattened (transverse length >3x breadth); 2 clavate (club-like, thickened at one end); 3 reniform (kidney-shaped); 4 fusiform (spindle-shaped); 5 falcate (sickle/horseshoe-curved); 6 spiral (long, coiled); 7 digitate (hand/fist-like); 8 concertina-shaped; 9 tuberosed (lumps/small tubers incl. pineapple/grape-cluster forms).", "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]},
      domains=["morphology", "quality"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.2.9, printed p.3. PDF sha256 {PO_SHA}.", source=1, anatomy="tuber",
      co="`CO_330:0000257` RtShp_Et_0to9 (trait CO_330:0000102 Unusual tuber shape) — candidate related under the synonym 'unusual' = 'odd'; also cited in the existing crosswalk under tuber outline — confirm state list vs key 0-9"),
 dict(slug="tuber-sprout-colour-2010", label="Tuber sprout colour (cultivated potato, key descriptors 2010)",
      trait_def="Colour covering most of the sprout surface: white-cream, yellow, pink, red, violet, purple or blackish, or other.",
      method_def="Code the predominant tuber sprout colour into source states 1-7 (plus 99 other) (descriptor 3.3.1).",
      procedure="Code the colour covering most of the sprout surface (1 white-cream to 7 blackish; 99 other in Notes).",
      sampling="sprouts (sample count and sprout stage per study)", assumptions=["Sprouting conditions/stage not prescribed in the key booklet — declare per study.", "Note: source locator in the v1 pack source file lists descriptor 3.3.1 among read descriptors; this concept was not packed in v1."],
      scale_type="nominal", domain={"description": "Source states: 1 white-cream; 2 yellow; 3 pink; 4 red; 5 violet; 6 purple; 7 blackish; 99 other (specify in Notes).", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 99]},
      domains=["morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.3.1, printed p.4. PDF sha256 {PO_SHA}.", source=1, anatomy="tuber sprout",
      co="`CO_330:0000259` PSpCol_Et_1to5 (trait CO_330:0000111 Predominant sprout color) — candidate related; CO 1to5 name vs key 1-7+99 states — compare before any verdict"),
 dict(slug="stem-wing-shape-2010", label="Stem wing shape (cultivated potato, key descriptors 2010)",
      trait_def="Presence and shape of the stem wing: absent, straight, undulate or dentate.",
      method_def="Code stem wing presence/shape into source states 0-3 (descriptor 3.3.6).",
      procedure="Code stem wing as absent (0), straight (1), undulate (2) or dentate (3).",
      sampling="stems (sample count per study)", assumptions=["Stem position/stage not prescribed in source — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 straight; 2 undulate; 3 dentate.", "allowed_values": [0, 1, 2, 3]},
      domains=["morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.3.6, printed p.4. PDF sha256 {PO_SHA}.", source=1, anatomy="stem wing",
      co="`CO_330:0000248` StWgSh_Et_0to3 (trait CO_330:0000075 Wing stem shape) — candidate; CO name reverses word order ('wing stem') — confirm states 0-3"),
 dict(slug="lateral-leaflet-numbers-2010", label="Lateral leaflet numbers (cultivated potato, key descriptors 2010)",
      trait_def="Number of lateral leaflet pairs: absent, one to six pairs, or seven or more pairs.",
      method_def="Code lateral leaflet pair number into source states 0-7 (descriptor 3.4.1a).",
      procedure="Count lateral leaflet pairs and assign the source state (0 absent; 1 one pair to 6 six pairs; 7 seven or more pairs).",
      sampling="leaves (leaf position and sample count per study)", assumptions=["Leaf position not prescribed in the key booklet for this descriptor — declare per study.", "Distinct from interjected leaflets (3.4.1b, deferred)."],
      scale_type="ordinal", domain={"description": "Source states: 0 absent; 1 one pair; 2 two pairs; 3 three pairs; 4 four pairs; 5 five pairs; 6 six pairs; 7 seven or more pairs.", "allowed_values": [0, 1, 2, 3, 4, 5, 6, 7]},
      domains=["morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.4.1a, printed p.4. PDF sha256 {PO_SHA}.", source=1, anatomy="leaf (lateral leaflets)",
      co="`CO_330:0000237` LaLfN_Et_0to8 (trait CO_330:0000042 Primary lateral leaflet number; 9 pt. scale) — candidate related; CO adds qualifier 'primary' and name suggests 0-8 vs key 0-7 pairs — compare"),
 dict(slug="flower-colour-2010", label="Flower colour (cultivated potato, key descriptors 2010)",
      trait_def="Colour present in most of the corolla: white/cream/yellow, pink, red, light blue, blue, purple or violet.",
      method_def="Code the predominant corolla colour into source states 1-7 (descriptor 3.5.4).",
      procedure="Code the colour present in most of the corolla into the source states 1-7.",
      sampling="flowers (sample count per study)", assumptions=["Flowering stage beyond flowering plants not prescribed — declare per study; flowering degree (3.5.14) is recorded at peak flowering separately."],
      scale_type="nominal", domain={"description": "Source states: 1 white/cream/yellow; 2 pink; 3 red; 4 light blue; 5 blue; 6 purple; 7 violet.", "allowed_values": [1, 2, 3, 4, 5, 6, 7]},
      domains=["morphology", "reproductive"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.5.4, printed p.5. PDF sha256 {PO_SHA}.", source=1, anatomy="flower (corolla)",
      co="`CO_330:0000682` FlwCol_obs_1-3 (trait CO_330:0000480 Flower color; De Haan farmer criteria, 3 pt.) — related only / scale mismatch vs key 1-7 corolla colours; CO_330:0000676 'identified criteria at flowering' is a different concept"),
 dict(slug="flowering-degree-2010", label="Flowering degree (cultivated potato, key descriptors 2010)",
      trait_def="Degree of flowering recorded at peak flowering: no buds, bud abortion, scarce, moderate or profuse flowering.",
      method_def="Score flowering degree at peak flowering into source states 0, 1, 3, 5, 7 (descriptor 3.5.14).",
      procedure="At peak flowering, score flowering degree as no buds (0), bud abortion (1), scarce (3), moderate (5) or profuse (7).",
      sampling="plants/plot at peak flowering (basis per study)", assumptions=["'Peak flowering' timing is source-prescribed — record assessment date/stage; basis (plant vs plot) per study."],
      scale_type="ordinal", domain={"description": "Source states: 0 no buds; 1 bud abortion; 3 scarce flowering; 5 moderate flowering; 7 profuse flowering.", "allowed_values": [0, 1, 3, 5, 7]},
      domains=["phenology", "reproductive"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.5.14, printed p.5. PDF sha256 {PO_SHA}.", source=1, stage="peak flowering", anatomy="flower",
      co="`CO_330:0000224` Flwdgr_Et_0to7 (trait CO_330:0000003 Flowering degree; 5 pt. scale) — candidate related; CO name 0to7 vs key states 0,1,3,5,7 — confirm peak-flowering timing in CO method"),
 dict(slug="plant-growth-habit-2010", label="Plant growth habit (cultivated potato, key descriptors 2010)",
      trait_def="Growth habit at the beginning of flowering: erect, semi-erect, decumbent, prostrate, semi-rosette or rosette.",
      method_def="Code plant growth habit at the beginning of flowering into source states 1-6 (descriptor 3.6.1).",
      procedure="At the beginning of flowering, code growth habit (erect; semi-erect; decumbent; prostrate; semi-rosette; rosette) per source definitions.",
      sampling="plants at beginning of flowering (basis per study)", assumptions=["Beginning-of-flowering timing is source-prescribed — record stage per study."],
      scale_type="nominal", domain={"description": "Source states: 1 erect; 2 semi-erect; 3 decumbent (stems trail but rise at apex); 4 prostrate (stems trail on ground); 5 semi-rosette; 6 rosette (most leaves at stem base close to soil surface).", "allowed_values": [1, 2, 3, 4, 5, 6]},
      domains=["morphology"], locator=f"Key descriptors for cultivated potato (2010), descriptor 3.6.1, printed p.5. PDF sha256 {PO_SHA}.", source=1, stage="beginning of flowering", anatomy="whole plant",
      co="`CO_330:0000223` PlGwht_Et_1to6 (trait CO_330:0000000 Plant growth habit; 6 pt. scale) — candidate exact pending review; confirm beginning-of-flowering stage in CO method"),
],
"yam": [
 dict(slug="vigour-1997", label="Vigour (yam, descriptors for yam 1997, mature stem)",
      trait_def="Mature-stem vigour (before senescence): low, intermediate or high.",
      method_def="Score vigour into source states 3 (low), 5 (intermediate), 7 (high) in the mature-stem (before senescence) section (descriptor 7.1.13).",
      procedure="On mature stems before senescence, score vigour as low (3), intermediate (5) or high (7).",
      sampling="plants, mature-stem stage (basis per study)", assumptions=["Section basis is 'Mature stem - before senescence' as printed — record stage per study.", "Distinct from CO emergence/crop-vigor day-duration computations — do not merge."],
      scale_type="ordinal", domain={"description": "Source states: 3 low; 5 intermediate; 7 high.", "allowed_values": [3, 5, 7]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.1.13 (mature stem, before senescence), printed p.23. PDF sha256 {YAM_SHA}.", source=1, stage="mature stem, before senescence", anatomy="whole plant",
      co="`CO_343:0000239` Plant vigor estimation 1-3 (trait CO_343:0000060 Plant Vigor; 1-3 general scale) — candidate related; CO 1-3 scale vs key states 3/5/7 and maturity stage must be compared; day-duration vigor variables CO_343:0100205/0100221 are different concepts"),
 dict(slug="twining-habit-1997", label="Twining habit (yam, descriptors for yam 1997, mature stem)",
      trait_def="Twining habit of the mature stem (before senescence): no or yes.",
      method_def="Assess twining habit as no (0) / yes (1) for mature stems (descriptor 7.1.14).",
      procedure="For mature stems, assess twining habit (0 no; 1 yes).",
      sampling="plants, mature-stem stage (basis per study)", assumptions=["Mature-stem section basis as printed — record stage per study. Distinct from packed plant type (7.1.12 dwarf/shrub-like/climbing)."],
      scale_type="nominal", domain={"description": "Source states: 0 no; 1 yes.", "allowed_values": [0, 1]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.1.14 (mature stem), printed p.23. PDF sha256 {YAM_SHA}.", source=1, stage="mature stem, before senescence", anatomy="stem",
      co="`CO_343:0000241` Twining habit estimation 0-1 (trait CO_343:0000240 Twining habit) — candidate; workbook scale name for this variable reads '1-5 scale', inconsistent with its 0-1 name — verify CO scale text before any verdict"),
 dict(slug="twining-direction-1997", label="Twining direction (yam, descriptors for yam 1997, mature stem)",
      trait_def="Twining direction of the mature stem: clockwise (climbing to the left) or anticlockwise (climbing to the right).",
      method_def="Record twining direction as clockwise (1) or anticlockwise (2) (descriptor 7.1.15).",
      procedure="For twining mature stems, record direction as clockwise/left (1) or anticlockwise/right (2) as printed.",
      sampling="twining plants, mature-stem stage (basis per study)", assumptions=["Applicability to non-twining plants is not stated in the source — record twining habit (7.1.14) alongside and declare handling of non-twiners per study; do not invent a code."],
      scale_type="nominal", domain={"description": "Source states: 1 clockwise (climbing to the left); 2 anticlockwise (climbing to the right).", "allowed_values": [1, 2]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.1.15 (mature stem), printed p.23. PDF sha256 {YAM_SHA}.", source=1, stage="mature stem, before senescence", anatomy="stem",
      co="`CO_343:0000243` Twining direction estimation 1-2 (trait CO_343:0000242 Twining direction; scale name 'rvt') — candidate related; CO scale naming is unclear in the workbook — compare state meanings before any verdict"),
 dict(slug="mature-stem-colour-1997", label="Mature stem colour (yam, descriptors for yam 1997)",
      trait_def="Mature stem colour: green, purplish green, brownish green, dark brown or purple, or other.",
      method_def="Classify mature stem colour into source states 1-5 (plus 99 other) (descriptor 7.1.18).",
      procedure="Classify mature stem colour as green, purplish green, brownish green, dark brown or purple; record other under 99 in descriptor 7.7 Notes.",
      sampling="mature stems (basis per study)", assumptions=["Mature-stem section (contrast young-stem 20-DAE descriptor set, not encoded here) — do not duplicate concepts at both stages.", "Stem position/stage detail beyond mature stem not prescribed — declare per study."],
      scale_type="nominal", domain={"description": "Source states: 1 green; 2 purplish green; 3 brownish green; 4 dark brown; 5 purple; 99 other (specify in descriptor 7.7 Notes).", "allowed_values": [1, 2, 3, 4, 5, 99]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.1.18 (mature stem), printed p.24. PDF sha256 {YAM_SHA}.", source=1, stage="mature stem", anatomy="stem",
      co="`CO_343:0000457` Stem color estimation 1-5 (trait CO_343:0000456 Stem color) — candidate related; CO trait name does not specify mature stage — confirm stage basis and 99 handling"),
 dict(slug="stem-diameter-at-15cm-1997", label="Stem diameter at 15 cm from base (yam, descriptors for yam 1997, mature stem)",
      trait_def="Mature stem diameter in cm, measured at 15 cm from the base of the plant.",
      method_def="Measure stem diameter (cm) at 15 cm from the plant base (descriptor 7.1.21).",
      procedure="Measure mature stem diameter at 15 cm from the base of the plant and record in cm.",
      sampling="individual stems at 15 cm from base (plant count per study)", assumptions=["Unit is cm as printed in the descriptor heading [cm] — do not convert to mm without recording conversion.", "Plant count/instrument not prescribed in source — declare per study."],
      scale_type="continuous", unit="cm", domain={"description": "Stem diameter at 15 cm from base in cm (minimum 0); source gives no bounds beyond the position/unit definition.", "minimum": 0},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.1.21 (mature stem; at 15 cm from base), printed p.24. PDF sha256 {YAM_SHA}.", source=1, stage="mature stem", anatomy="stem",
      co="`CO_343:0000229` Stem diameter computation in mm (trait CO_343:0000228 Stem diameter) — related only / mismatch: CO is an mm computation with no stated 15-cm position in its name, the key source is cm at 15 cm from base — do not merge without reviewer unit/position mapping"),
 dict(slug="stem-cross-section-shape-at-base-1997", label="Stem cross-section shape at base (yam, descriptors for yam 1997, mature stem)",
      trait_def="Mature stem cross-section shape at the base: square, quadrangular, octagonal or round, or other.",
      method_def="Classify stem cross-section shape at the base into source states 1-4 (plus 99 other) (descriptor 7.1.22).",
      procedure="At the stem base, classify cross-section shape as square, quadrangular, octagonal or round; record other under 99.",
      sampling="stem bases, mature stems (basis per study)", assumptions=["Distinct from tuber-flesh cross-section traits in CO — different organ (plan trap)."],
      scale_type="nominal", domain={"description": "Source states: 1 square; 2 quadrangular; 3 octagonal; 4 round; 99 other (specify in descriptor 7.7 Notes).", "allowed_values": [1, 2, 3, 4, 99]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.1.22 (mature stem, at base), printed p.24. PDF sha256 {YAM_SHA}.", source=1, stage="mature stem", anatomy="stem base",
      co="no candidate found in local CO_343 workbook for stem cross-section shape (2026-12-14); CO_343:0000436 'tuber flesh cross-section color uniformity' is a different organ/attribute — false positive, explicitly not a candidate (plan trap)"),
 dict(slug="wings-presence-mature-stem-1997", label="Wings presence on mature stem (yam, descriptors for yam 1997)",
      trait_def="Absence/presence of wings on the mature stem.",
      method_def="Assess wing absence/presence on mature stems (0 absent; 1 present) (descriptor 7.1.25).",
      procedure="Assess mature stems for wing presence (0 absent; 1 present).",
      sampling="mature stems (basis per study)", assumptions=["Young-stem wings (7.1.6, 20 DAE) are a parallel descriptor not encoded here — mature-stem concept only.", "Wing position (7.1.25.1) deferred — not merged into this presence trait."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 present.", "allowed_values": [0, 1]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.1.25 (mature stem), printed p.24. PDF sha256 {YAM_SHA}.", source=1, stage="mature stem", anatomy="stem",
      co="no candidate found in local CO_343 workbook by wing search (2026-12-14; hits are growing/establishment false positives) — none-found (recorded, not invented)"),
 dict(slug="leaf-shape-1997", label="Leaf shape (yam, descriptors for yam 1997, mature leaves)",
      trait_def="Mature leaf shape per Fig. 3: ovate, cordate variants, sagittate variants, hastate, or other.",
      method_def="Classify mature leaf shape into source states 1-7 (plus 99 other) following Fig. 3 (descriptor 7.2.22).",
      procedure="Classify mature leaf shape (ovate; cordate; cordate long; cordate broad; sagittate long; sagittate broad; hastate; 99 other) as illustrated in source Fig. 3.",
      sampling="mature leaves (basis per study)", assumptions=["Figure-based states as printed (Fig. 3) — record figure-version basis per study.", "Mature-leaves section basis as printed."],
      scale_type="nominal", domain={"description": "Source states: 1 ovate; 2 cordate; 3 cordate long; 4 cordate broad; 5 sagittate long; 6 sagittate broad; 7 hastate; 99 other (specify in descriptor 7.7 Notes).", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 99]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.2.22 (mature leaves, Fig. 3), printed p.29. PDF sha256 {YAM_SHA}.", source=1, stage="mature leaves", anatomy="leaf",
      co="`CO_343:0000226` Leaf shape estimation 1-7 (trait CO_343:0000225 Leaf shape) — candidate; confirm mature-leaf basis and Fig. 3 state alignment incl. 99 handling"),
 dict(slug="petiole-colour-young-leaf-1997", label="Petiole colour (yam, descriptors for yam 1997, young leaves)",
      trait_def="Young-leaf petiole colour pattern states 1-11 (green/purplish combinations with purple base/junction/ends, green, purple, brownish green, brown, dark brown) or other.",
      method_def="Classify young-leaf petiole colour into source states 1-11 (plus 99 other) (descriptor 7.2.6).",
      procedure="On young leaves, classify petiole colour into the source states 1-11 (all-green/purplish variants with purple base, leaf junction or both ends; green; purple; brownish green; brown; dark brown); record other under 99.",
      sampling="young leaves (basis per study)", assumptions=["Stage basis is the young-leaves section as printed (contrast mature-leaf petiole colour 7.2.37, not encoded) — record stage basis per study per plan instruction."],
      scale_type="nominal", domain={"description": "Source states: 1 all green with purple base; 2 all green with purple leaf junction; 3 all green with purple at both ends; 4 all purplish green with purple base; 5 all purplish green with purple leaf junction; 6 all purplish green with purple at both ends; 7 green; 8 purple; 9 brownish green; 10 brown; 11 dark brown; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 99]},
      domains=["morphology"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.2.6 (young leaves section), printed p.27. PDF sha256 {YAM_SHA}.", source=1, stage="young leaves", anatomy="petiole",
      co="no petiole-colour candidate found in local CO_343 workbook (2026-12-14); CO_343:0000485 is petiole LENGTH in cm, a different attribute — none-found for colour"),
 dict(slug="tuber-shape-1997", label="Tuber shape (yam, descriptors for yam 1997)",
      trait_def="Tuber shape recorded a few days after harvest: round, oval, oval-oblong, cylindrical, flattened or irregular, or other.",
      method_def="Classify tuber shape into source states 1-6 (plus 99 other) a few days after harvest (descriptor 7.6.14).",
      procedure="A few days after harvest, classify tuber shape as round, oval, oval-oblong, cylindrical, flattened or irregular; record other under 99.",
      sampling="tubers a few days after harvest (basis per study)", assumptions=["Post-harvest timing ('a few days after harvest') is source-prescribed — record harvest/assessment dates.", "Genus scope Dioscorea spp. retained — no species split."],
      scale_type="nominal", domain={"description": "Source states: 1 round; 2 oval; 3 oval-oblong; 4 cylindrical; 5 flattened; 6 irregular; 99 other (specify in descriptor 7.7 Notes).", "allowed_values": [1, 2, 3, 4, 5, 6, 99]},
      domains=["morphology", "root-crop"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.6.14 (recorded a few days after harvest), printed p.38. PDF sha256 {YAM_SHA}.", source=1, stage="a few days after harvest", anatomy="tuber",
      co="`CO_343:0000406` Tuber shape estimation 1-4 (trait CO_343:0000024 Tuber shape; 1-4 score) — candidate related; CO 1-4 vs key 1-6+99 states and post-harvest timing must be compared"),
 dict(slug="number-of-tubers-per-hill-1997", label="Number of tubers per hill class (yam, descriptors for yam 1997)",
      trait_def="Grouped number of tubers per hill at harvest: one, few (2-5), or several (>5) — grouped classes as given, not a raw count.",
      method_def="At harvest, assign tubers-per-hill group one / few (2-5) / several (>5) (descriptor 7.6.4).",
      procedure="At harvest time, assign the hill to the grouped class: 1 one; 2 few (2-5 tubers); 3 several (>5 tubers). Record the underlying count alongside where taken.",
      sampling="hills at harvest (basis per study)", assumptions=["Grouped classes encoded as given per plan — do not convert to a per-plant/per-plot count variable.", "Harvest-time recording follows the section preamble as printed."],
      scale_type="ordinal", domain={"description": "Source states: 1 one; 2 few (2-5); 3 several (>5).", "allowed_values": [1, 2, 3]},
      domains=["yield-components", "root-crop"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.6.4 (recorded at harvest time), printed p.37. PDF sha256 {YAM_SHA}.", source=1, stage="harvest", anatomy="tuber (per hill)",
      co="no direct candidate: CO_343:0000362 'Total tubers per plant' (trait CO_343:0000361; count per plant) and per-plot size-class counts are different units/groupings — related only, do not merge with the per-hill grouped class"),
 dict(slug="tuber-length-class-1997", label="Tuber length class (yam, descriptors for yam 1997)",
      trait_def="Grouped tuber length class: up to 20 cm, 21-40 cm, or 41 cm and above — grouped classes as given, not a continuous length.",
      method_def="Assign tuber length class (1: <=20 cm; 2: 21-40 cm; 3: >=41 cm) (descriptor 7.6.17).",
      procedure="Assign each assessed tuber (or the study's declared tuber basis) to the grouped length class; record measured cm alongside where taken.",
      sampling="tubers (basis per study — source does not state which tuber(s) to class)", assumptions=["Printed inequality glyphs extracted as <= / >= (text layer shows corrupted glyphs) — encode classes as <=20 / 21-40 / >=41 cm and record measured cm alongside.", "Grouped classes as given — distinct from a continuous average tuber length."],
      scale_type="ordinal", domain={"description": "Source states: 1 <=20 cm; 2 21-40 cm; 3 >=41 cm.", "allowed_values": [1, 2, 3]},
      domains=["morphology", "root-crop"], locator=f"Descriptors for Yam (IPGRI 1997), characterization descriptor 7.6.17, printed p.39. PDF sha256 {YAM_SHA}.", source=1, anatomy="tuber",
      co="`CO_343:0000405` Average tuber length measurement in cm (trait CO_343:0000404 Tuber length; continuous cm) — related only / grouping mismatch vs key grouped classes <=20 / 21-40 / >=41 cm; size-class length variables CO_343:0000399-0000403 are also continuous and different"),
],
}

DROPPED = {
 "sweetpotato": "Deferred per Lead list/cap discipline: secondary vine colour (4.1.5.2), leaf-lobe set (4.1.7.2-4.1.7.4), immature leaf colour (4.1.10.2) and mature leaf colour (4.1.10.1), petiole length (4.1.11), skin-colour intensity + secondary skin colour (4.2.4.2-3), secondary flesh colour + distribution (4.2.5.2-3), quality % headings DM/starch/carotene (6.2.x, headings only — no method/scale in booklet), boiled-root consistency/texture (6.2.9.x). Abiotic reactions (drought 7.1, flooding 7.2, heat 7.3, salinity 7.4) give conditions but NO scoring states in the booklet — documented gaps, not encoded. All biotic listings (8.x) likewise scale-less here: gaps.",
 "potato": "Deferred per Lead list: skin-colour intensity (3.2.1a), interjected leaflets (3.4.1b). Drought (5.2) states are explicitly provisional in the source ('the method of evaluating is in the process of being defined') — gap, not encoded. Soil salinity (5.a), foliar blight (6.1.1.1) and high tuber yield (7.a) are headings only — gaps. Stem-pigmentation truncation (v1 scale had only states 1-3) completed as a v2 chain in this wave (see generator); v1 records untouched.",
 "yam": "Deferred per Lead list: young-stem (20 DAE) parallel descriptor set (incl. young-stem wings 7.1.6 — mature set encoded instead; no concept duplicated at both stages), spine/hair/wing detail sets (7.1.26-7.1.40, 7.1.25.1 wing position), leaf measurement figure dimensions L1-L3/W1-W2 (need figure interpretation), flowering/sex/inflorescence and fruit sets, aerial tubers, evaluation-chapter yield traits. Genus scope Dioscorea spp. retained throughout; no species splits.",
 "cassava": "See build_cassava() docstring in generator and CROP-EXPANSION-REPORT.md: Fukuda descriptors whose state sets were not supplied in the Lead-verified list and could not be re-verified from source text on 2026-12-14 (CGSpace Limited Access) are NOT encoded with invented scales. Encoded cassava additions are limited to concepts whose states/formulas are explicitly given in the Lead-verified plan (plan sections 2-3) — see baseline register for the per-trait disposition.",
}

# Potato stem-pigmentation v2 completion (source p.4 states 1-7 + 99;
# v1 scale encoded only 1-3 and flagged truncated in pack report).
POTATO_STEM_V2 = dict(
    trait_def="Stem colour/pigmentation class from green through cream/red-brown/purple tones to purple (descriptor 3.3.4, complete state list).",
    method_def="Classify stem pigmentation into the complete source colour classes 1-7 (plus 99 other) (key descriptor 3.3.4).",
    procedure="Classify stem colour/pigmentation per the complete source classes (1 green; 2 cream with some red-brown; 3 cream with purple; 4 red-brown with some green; 5 purple with some green; 6 red-brown; 7 purple; 99 other in Notes).",
    sampling="stems (sample count per study)",
    assumptions=["V2 completes the truncated v1 scale (v1 encoded only states 1-3 from read pages) — v1 records retained untouched; v2 is predecessor-linked and must not be pooled with v1-coded data without mapping."],
    domain={"description": "Source states (complete, p.4): 1 green; 2 cream with some red-brown; 3 cream with purple; 4 red-brown with some green; 5 purple with some green; 6 red-brown; 7 purple; 99 other (specify in Notes).", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 99]},
    locator=f"Key descriptors for cultivated potato (2010), descriptor 3.3.4, printed p.4 (complete states 1-7 + 99 verified 2026-12-14). PDF sha256 {PO_SHA}.",
    co="`CO_330:0000247` MStPg_Et_1to7 (trait CO_330:0000072 Main Stem pigmentation) — candidate for the v2 complete scale; compare CO states with key 1-7+99 (99 handling) before any verdict",
)


def new_record_ids(src_id, seqs):
    seg = src_id.split("-")[0]
    pfx = seg[:-1] + "1"
    return {k: (s, f"{pfx}-0000-4000-8000-{s:012d}") for k, s in seqs.items()}


def rec(ns, src, rid, kind, slug, label, definition, details, locator=None, extra_sources=None, predecessor=None, version=1):
    s = {"schema_version": "0.1.0", "id": rid, "version": version, "kind": kind,
         "namespace": ns, "local_code": f"{slug}-{kind}", "label": label,
         "definition": definition, "status": "candidate", "origin": "bijmantra",
         "evidence_class": "verified-primary",
         "source_ids": extra_sources or [src["id"]],
         "provenance": {"created_by_type": "agent", "created_by": CREATED_BY, "accessed_date": DATE,
                        "evidence_locator": locator, "source_release": src.get("release", "")},
         "scope": {}, "details": details}
    if predecessor:
        s["predecessor"] = predecessor
    return s


def build_concepts(pack, concepts, special=None):
    """Generic trait/method/scale/variable expansion for sweetpotato/potato/yam."""
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    srcs = [load(base / rel) for rel in man["source_files"]]
    existing = [load(base / rel) for rel in man["record_files"]]
    seq = max(int(r["id"].split("-")[-1]) for r in existing)
    taxon = man.get("taxon_scientific_name")
    namespace = existing[0]["namespace"]
    before_traits = len({r["local_code"][:-len("-trait")] for r in existing if r["kind"] == "trait"})
    before_domains = sorted({d for r in existing if r["kind"] == "trait" for d in (r["details"].get("trait_domains") or [])})
    before_files = len(man["record_files"])
    new_files, added = [], []
    for c in concepts:
        src = srcs[c["source"] - 1]
        seqs = {}
        for kind in ["trait", "method", "scale", "variable"]:
            seq += 1
            seqs[kind] = seq
        ids = new_record_ids(src["id"], seqs)
        files = {}
        for kind in ["trait", "method", "scale", "variable"]:
            files[kind] = base / "records" / f"{seqs[kind]:02d}-{c['slug']}-{kind}.json"
            if files[kind].exists():
                raise SystemExit(f"refusing to overwrite {files[kind]}")

        def mk(kind, label, definition, details, scope_extra=None):
            o = rec(namespace, src, ids[kind][1], kind, c["slug"], label, definition, details, locator=c["locator"])
            scope = {"taxon": taxon}
            if c.get("stage"):
                scope["stage"] = c["stage"]
            if c.get("anatomy"):
                scope["anatomy"] = c["anatomy"]
            if scope_extra:
                scope.update(scope_extra)
            o["scope"] = scope
            return o

        sd = {"scale_type": c["scale_type"], "value_domain": c["domain"]}
        if c.get("unit"):
            sd["unit"] = c["unit"]
        md = {"procedure": c["procedure"], "sampling_unit": c["sampling"], "assumptions": c["assumptions"]}
        if c.get("instruments"):
            md["instruments"] = c["instruments"]
        objs = [
            mk("trait", c["label"], c["trait_def"],
               {"trait_domains": c["domains"], "research_purposes": ["source-specific fingerprinting and experimental phenotyping"], "documentation_level": "D2"}),
            mk("method", c["label"] + " — method", c["method_def"], md),
            mk("scale", c["label"] + " — scale", c["trait_def"], sd),
            mk("variable", c["label"] + " — variable",
               f"Source-specific combination of trait, method and scale: {c['label']}.",
               {"trait_ref": {"id": ids["trait"][1], "version": 1},
                "method_ref": {"id": ids["method"][1], "version": 1},
                "scale_ref": {"id": ids["scale"][1], "version": 1},
                "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}),
        ]
        for kind, obj in zip(["trait", "method", "scale", "variable"], objs):
            dump(files[kind], obj)
            new_files.append(f"records/{files[kind].name}")
        added.append({"trait": c["slug"], "label": c["label"], "locator": c["locator"],
                      "source_id": src["id"], "co_candidate": c.get("co"), "domains": c["domains"]})
    extra_note = ""
    if special == "potato_stem_v2":
        v2_files = build_potato_stem_v2(base, man, srcs, existing, namespace)
        new_files.extend(v2_files)
        extra_note = " Potato stem-pigmentation scale completed as v2 chain (states 1-7+99, predecessor-linked; v1 untouched)."
        added.append({"trait": "stem-pigmentation-2010 (v2 completion)", "label": "Stem pigmentation (cultivated potato) — v2 scale completion",
                      "locator": POTATO_STEM_V2["locator"], "source_id": srcs[0]["id"],
                      "co_candidate": POTATO_STEM_V2["co"], "domains": ["morphology"], "v2_completion": True})
    append_manifest(base, man, new_files)
    rep = load(base / "report.json")
    rep["records_candidate"] = len(man["record_files"])
    cov = list(rep.get("coverage_domains") or [])
    for c in concepts:
        for d in c["domains"]:
            if d not in cov:
                cov.append(d)
    rep["coverage_domains"] = cov
    rep["validation"]["notes"] = (rep["validation"].get("notes", "") + f" PACK-EXPAND-002 ({DATE}) added {len(concepts)} candidate traits from pack sources (v1 records unchanged).{extra_note} See reports/pack-expansion-002/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-002 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    if special == "potato_stem_v2":
        lines.append(f"- **Stem pigmentation v2 completion** — {POTATO_STEM_V2['co']}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-002", "start_commit": "7cbf7e8e8966f4c51d8ca711a8b6ae91b84880fb", "crops": {}}
    after_traits = before_traits + len(concepts)
    reg["crops"][pack] = {"before_traits": before_traits, "before_domains": before_domains,
                          "before_records": before_files,
                          "after_traits": after_traits,
                          "after_domains": sorted({*before_domains, *[d for c in concepts for d in c["domains"]]}),
                          "after_records": len(man["record_files"]),
                          "added": added, "dropped_or_deferred": DROPPED.get(pack, ""),
                          "v2_completions": 1 if special == "potato_stem_v2" else 0}
    dump(reg_p, reg)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    if not rep_p.is_file():
        rep_p.write_text("# PACK-EXPAND-002 crop expansion report\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review.\n", encoding="utf-8")
    sec = [f"\n## {pack} (+{len(concepts)} traits: {before_traits} → {after_traits})", ""]
    for c in concepts:
        sec.append(f"- **{c['label']}** — `{c['slug']}` · locator: {c['locator']} · domains: {', '.join(c['domains'])}")
    if special == "potato_stem_v2":
        sec.append(f"- **Stem pigmentation v2 completion** — `stem-pigmentation-2010` v2 · locator: {POTATO_STEM_V2['locator']} · domains: morphology")
    sec += ["", f"Dropped/deferred: {DROPPED.get(pack, '')}", ""]
    with open(rep_p, "a", encoding="utf-8") as fh:
        fh.write("\n".join(sec))
    print(pack, "added", len(concepts), "traits;", len(new_files), "records; seq now", seq)
    return 0


def build_potato_stem_v2(base, man, srcs, existing, namespace):
    src = srcs[0]
    taxon = man.get("taxon_scientific_name")
    v1 = {r["kind"]: r for r in existing if r["local_code"].startswith("stem-pigmentation-2010-") and r["version"] == 1}
    assert set(v1) == {"trait", "method", "scale", "variable"}, sorted(v1)
    v = POTATO_STEM_V2
    files = {}
    for kind in ["trait", "method", "scale", "variable"]:
        seq = int(v1[kind]["id"].split("-")[-1])
        files[kind] = base / "records" / f"{seq:02d}-stem-pigmentation-2010-{kind}-v2.json"
        if files[kind].exists():
            raise SystemExit(f"refusing to overwrite {files[kind]}")
    def mk2(kind, label, definition, details):
        o = rec(namespace, src, v1[kind]["id"], kind, "stem-pigmentation-2010", label, definition, details,
                locator=v["locator"], predecessor={"id": v1[kind]["id"], "version": 1}, version=2)
        o["local_code"] = v1[kind]["local_code"]
        o["scope"] = {"taxon": taxon, "anatomy": "stem"}
        o["provenance"]["source_release"] = "2010"
        return o
    objs = [
        mk2("trait", v1["trait"]["label"], v["trait_def"],
            {"trait_domains": ["morphology"], "research_purposes": ["source-specific fingerprinting and experimental phenotyping"], "documentation_level": "D2"}),
        mk2("method", v1["method"]["label"], v["method_def"],
            {"procedure": v["procedure"], "sampling_unit": v["sampling"], "assumptions": v["assumptions"]}),
        mk2("scale", v1["scale"]["label"], v["trait_def"],
            {"scale_type": "nominal", "value_domain": v["domain"]}),
        mk2("variable", v1["variable"]["label"],
            "Source-specific combination of trait, method and scale (v2 complete scale): Stem pigmentation (cultivated potato, key descriptors).",
            {"trait_ref": {"id": v1["trait"]["id"], "version": 2},
             "method_ref": {"id": v1["method"]["id"], "version": 2},
             "scale_ref": {"id": v1["scale"]["id"], "version": 2},
             "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}),
    ]
    out = []
    for kind, obj in zip(["trait", "method", "scale", "variable"], objs):
        dump(files[kind], obj)
        out.append(f"records/{files[kind].name}")
    return out


FUK_REFETCH_NOTE = ("CGSpace re-fetch attempted 2026-12-14: item 10568/88053 is Limited Access / "
                    "metadata-only and no mirror with matching bytes was found, so SHA-256 could not be "
                    "recomputed for this wave; locator SHA is the pack locator from PACK-HARDEN-002 "
                    "retrieval 2026-12-12 and descriptor/formula details are per the Lead-verified "
                    "PACK-EXPAND-002 plan sections 2-3 (source inspected by Lead). Reviewer must "
                    "re-verify against source text before any use beyond candidacy.")

CASSAVA_CONCEPTS = [
 dict(slug="leaf-retention-fukuda2010", label="Leaf retention (cassava, Fukuda et al. 2010 desc. 3 + Annex I)",
      trait_def="Leaf retention scored on the Fukuda 1-5 grading at 5-6 months after planting on 8 central plants.",
      method_def="Score leaf retention (Fukuda desc. 3 + Annex I) on 8 central plants at 5-6 MAP using the 1-5 grading.",
      procedure="At 5-6 months after planting, score leaf retention on 8 central plants using the Fukuda Annex I 1-5 grading.",
      sampling="8 central plants at 5-6 months after planting",
      assumptions=["1-5 grading, timing and 8-plant basis per Lead-verified plan (Fukuda desc. 3 + Annex I). Grade meanings are defined in source Annex I and MUST be verified from source text before use — not paraphrased here (source re-fetch failed 2026-12-14, see locator). No grade meanings are invented in this candidate.",
                   "Distinct from CO percentage-retention and 1to7/1to9 retention variables — do not merge."],
      scale_type="ordinal", domain={"description": "Fukuda 1-5 leaf-retention grading (desc. 3 + Annex I), scored at 5-6 MAP on 8 central plants. Grade meanings per source Annex I — verification pending (see method assumptions); only the sourced 1-5 range is encoded.", "allowed_values": [1, 2, 3, 4, 5]},
      domains=["morphology"], locator=f"Fukuda et al. (2010, IITA) descriptor 3 + Annex I (5-6 MAP, 8 central plants, 1-5 grading), per Lead-verified PACK-EXPAND-002 plan section 2. PDF sha256 {FUK_SHA} (pack locator). {FUK_REFETCH_NOTE}", source=2, stage="5-6 months after planting", anatomy="leaf",
      co="`CO_334:0000048` LfRet_VisSc_1to7 (trait CO_334:0000396 Leaf retention; 7 pt. scale) — related only, NOT exact: CO 1to7 grading vs Fukuda 1-5 (plan trap); CO_334:0000224 (1to9) and percentage variants CO_334:0000251-0000255 are also different scales"),
 dict(slug="plant-height-at-harvest-fukuda2010", label="Plant height at harvest (cassava, Fukuda et al. 2010 desc. 28)",
      trait_def="Plant height at harvest in cm, measured on 3 plants.",
      method_def="Measure plant height (cm) at harvest on 3 plants (Fukuda desc. 28).",
      procedure="At harvest, measure plant height in cm on 3 plants and record per the study's declared averaging rule.",
      sampling="3 plants at harvest",
      assumptions=["Averaging/reporting rule beyond the 3-plant basis is not supplied in the Lead-verified list — declare per study.", "Measurement endpoints (ground to apex definition) per study — declare; do not assume CO stem-height variants."],
      scale_type="continuous", unit="cm", domain={"description": "Plant height at harvest in cm (minimum 0), 3-plant basis per Fukuda desc. 28.", "minimum": 0},
      domains=["morphology"], locator=f"Fukuda et al. (2010, IITA) descriptor 28 (plant height at harvest, cm, 3 plants), per Lead-verified PACK-EXPAND-002 plan section 2. PDF sha256 {FUK_SHA} (pack locator). {FUK_REFETCH_NOTE}", source=2, stage="harvest", anatomy="whole plant",
      co="`CO_334:0000018` PlntH_Meas_cm (trait CO_334:0000432 Plant Height; cm) — candidate; confirm harvest timing and plant basis in CO method text. Stem-height variants CO_334:0000123 (with leaf) / CO_334:0000125 (without leaf) are different variables"),
 dict(slug="height-to-first-branching-fukuda2010", label="Height to first branching (cassava, Fukuda et al. 2010 desc. 29)",
      trait_def="Height to first branching in cm on 3 plants, with 0 recorded when there is no branching.",
      method_def="Measure height to first branching (cm) on 3 plants; record 0 = no branching (Fukuda desc. 29).",
      procedure="Measure height to first branching in cm on 3 plants; record 0 where no branching is present, per Fukuda desc. 29.",
      sampling="3 plants",
      assumptions=["0 = none is a sourced sentinel (Lead-verified plan) — 0 must never be averaged as a measured height without flagging; record branching presence alongside.", "Assessment timing beyond the Fukuda descriptor context is per study — declare."],
      scale_type="continuous", unit="cm", domain={"description": "Height to first branching in cm (minimum 0; 0 = no branching per Fukuda desc. 29 sentinel).", "minimum": 0},
      domains=["morphology"], locator=f"Fukuda et al. (2010, IITA) descriptor 29 (height to first branching, cm, 3 plants, 0 = none), per Lead-verified PACK-EXPAND-002 plan section 2. PDF sha256 {FUK_SHA} (pack locator). {FUK_REFETCH_NOTE}", source=2, anatomy="stem (first branching)",
      co="`CO_334:0000106` BrnchHt_Meas_cm (trait CO_334:0000293 Branch height; cm) — candidate related; confirm first-branching definition and 0=none handling in CO method text (CO_334:0000139 is a 0to3 visual variant, different)"),
 dict(slug="specific-gravity-fukuda2010", label="Storage root specific gravity (cassava, Fukuda et al. 2010 Annex II)",
      trait_def="Specific gravity of a 3-5 kg storage-root sample from weighings in air (Wa) and in water (Ww) in the same basket: SG = Wa / (Wa - Ww).",
      method_def="Weigh a 3-5 kg root sample in air (Wa) and in water (Ww) using the same basket and compute SG = Wa/(Wa-Ww) (Fukuda Annex II, printed p.12 per Lead-verified plan).",
      procedure="Weigh the 3-5 kg storage-root sample in air (Wa) and in water (Ww) in the same basket; compute specific gravity as SG = Wa/(Wa-Ww).",
      sampling="3-5 kg storage-root sample; same basket for both weighings",
      assumptions=["SG fraction orientation Wa/(Wa-Ww) is the physically correct form for air/water weighings (Wa = weight in air, Ww = apparent weight in water, so displaced-water weight is Wa-Ww) and is asserted in the Lead-verified plan section 3. Printed p.12 layout could NOT be re-verified on 2026-12-14 (Fukuda PDF Limited Access in CGSpace, see locator) — a reviewer MUST confirm the fraction orientation on the printed page before any use; if the printed fraction were inverted, this record must be superseded, not edited in place.",
                   "Wa = Ww (zero denominator) or either weighing missing -> SG not computable; never impute or zero-fill (see derivation notes).",
                   "Basket/balance details and root preparation beyond sample mass and same-basket condition are per-study — declare.",
                   "SG is encoded as a measured variable (computed from the two weighings in the method); Wa/Ww are method inputs, not separate trait variables in this wave."],
      instruments=["weighing scale and basket (same basket for air and water weighings) — apparatus per study"],
      scale_type="continuous", unit="ratio", domain={"description": "Specific gravity SG = Wa/(Wa-Ww) from air (Wa) and water (Ww) weighings of a 3-5 kg sample in the same basket (dimensionless ratio, minimum 0).", "minimum": 0},
      domains=["quality", "root-crop"], locator=f"Fukuda et al. (2010, IITA) Annex II, printed p.12 (3-5 kg samples weighed in air Wa and in water Ww, same basket; SG then DM%/starch formulas citing Kawano et al. 1987), per Lead-verified PACK-EXPAND-002 plan section 3. PDF sha256 {FUK_SHA} (pack locator). {FUK_REFETCH_NOTE}", source=2, stage="harvested storage roots", anatomy="storage root",
      co="`CO_334:0000163` spgrv (trait CO_334:0000447 Root Dry Matter Content; scale listed as 'g') — related only / mismatch: CO files specific gravity under the dry-matter trait with an unclear unit — compare before any verdict; air/water weight variables CO_334:0000157/0000158 are derivation inputs, different variables"),
 dict(slug="starch-content-fukuda2010", label="Storage root starch content percentage (cassava, Fukuda et al. 2010 Annex II)",
      trait_def="Storage-root starch content (%) estimated from specific gravity: starch% = 112.1 * SG - 106.4 (Fukuda Annex II).",
      method_def="Estimate starch % from the specific gravity of a 3-5 kg root sample via starch_pct = 112.1*sg - 106.4 (Fukuda Annex II derivation; SG measured by the specific-gravity method).",
      procedure="Measure SG by the Annex II air/water weighing method (see specific-gravity method), then compute starch% = 112.1*SG - 106.4 via the starch derivation record; record the SG value used.",
      sampling="3-5 kg storage-root sample (SG basis)",
      assumptions=["Computed variable (SG-derived estimate per Kawano et al. 1987 as cited in Fukuda Annex II) — must not be pooled with laboratory-assayed starch % without labelling.", "Formula coefficients per Lead-verified plan section 3; source re-fetch pending (see locator). Negative outputs from implausibly low SG inputs are invalid inputs, not negative starch contents — flag and do not report (see derivation notes)."],
      instruments=["weighing scale and basket (same basket for air and water weighings) — apparatus per study"],
      scale_type="continuous", unit="%", domain={"description": "SG-derived starch content in % (minimum 0): starch_pct = 112.1*sg - 106.4. No maximum is asserted (formula output range is study data, not a source bound).", "minimum": 0},
      domains=["quality", "root-crop"], locator=f"Fukuda et al. (2010, IITA) Annex II, printed p.12 (starch% = 112.1*SG - 106.4, ref Kawano et al. 1987 as cited there), per Lead-verified PACK-EXPAND-002 plan section 3. PDF sha256 {FUK_SHA} (pack locator). {FUK_REFETCH_NOTE}", source=2, stage="harvested storage roots", anatomy="storage root",
      co="`CO_334:0000071` StrchCt_Est_pct (trait CO_334:0000474 Starch Content; pct) — candidate related; confirm whether the CO method is SG-derived (as here) or assay-based before any verdict; gari starch CO_334:0000238 is a different product"),
]

CASSAVA_DM_V2_LOCATOR = (f"Key descriptors for cassava (Bioversity/CIAT), Evaluation section (storage root dry matter %), "
                         f"booklet locator as v1; method/formula resolved by Fukuda et al. (2010, IITA) Annex II printed p.12: "
                         f"SG from 3-5 kg air/water weighings in same basket, DM% = 158.3*SG - 142 (ref Kawano et al. 1987 as cited there). "
                         f"PDF sha256 {CAS_KEY_SHA} (key descriptors, re-verified MATCH 2026-12-14) and {FUK_SHA} (Fukuda pack locator). "
                         f"{FUK_REFETCH_NOTE}")

CASSAVA_DROPPED = ("Fukuda re-fetch failure gates the remaining Lead-listed traits: apical leaf colour (desc. 1, 3 MAP), "
  "central leaflet shape (desc. 4, 6 MAP mid-height leaf), petiole colour (desc. 5), flowering presence + date (desc. 15), "
  "branching habit (desc. 31), root shape (desc. 38) and root pulp colour (desc. 40) are NOT encoded in this wave because "
  "their Fukuda state sets/definitions could not be re-verified from source text on 2026-12-14 (CGSpace Limited Access) "
  "and encoding them would require invented scales or borrowing states from a different source under a Fukuda locator. "
  "Deferred per Lead list regardless of access: lobe number/length/width/ratio measurement set (descs. 7-10, figure/measurement "
  "set), stem colours (descs. 18-20), commercial roots >20 cm (desc. 35), peel/cortex thickness (desc. 45), CNP 1-9 score "
  "(Annex IV — distinct from packed HCN class; lab assay, separate trait decision), postharvest deterioration (Annex V, "
  "optional descriptor). NOTE for a future wave: the re-verified key-descriptors booklet (source 01) itself contains "
  "overlapping colour/shape descriptors with full state lists (storage root pulp colour p.1; colour of unexpanded apical "
  "leaves, shape of central lobe, petiole colour p.2) — those could be encoded under a key-source locator in a later wave "
  "if the program chooses; they were not encoded here to avoid misattributing key-booklet states to Fukuda descriptors. "
  "Cassava key-source SHA re-verified MATCH on 2026-12-14 (f93780e1...).")


def build_cassava():
    pack = "cassava"
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    srcs = [load(base / rel) for rel in man["source_files"]]
    key_src, fuk_src = srcs[0], srcs[1]
    assert fuk_src["id"].endswith("000000000002"), fuk_src["id"]
    existing = [load(base / rel) for rel in man["record_files"]]
    seq = max(int(r["id"].split("-")[-1]) for r in existing)
    taxon = man.get("taxon_scientific_name")
    namespace = existing[0]["namespace"]
    before_slugs = sorted({r["local_code"][:-len("-trait")] for r in existing if r["kind"] == "trait"})
    before_domains = sorted({d for r in existing if r["kind"] == "trait" for d in (r["details"].get("trait_domains") or [])})
    before_files = len(man["record_files"])
    new_files, added = [], []
    var_ids = {}  # slug -> (variable id, version)
    for c in CASSAVA_CONCEPTS:
        src = fuk_src
        seqs = {}
        for kind in ["trait", "method", "scale", "variable"]:
            seq += 1
            seqs[kind] = seq
        ids = new_record_ids(src["id"], seqs)
        var_ids[c["slug"]] = (ids["variable"][1], 1)
        files = {}
        for kind in ["trait", "method", "scale", "variable"]:
            files[kind] = base / "records" / f"{seqs[kind]:02d}-{c['slug']}-{kind}.json"
            if files[kind].exists():
                raise SystemExit(f"refusing to overwrite {files[kind]}")

        def mk(kind, label, definition, details, c=c, ids=ids):
            o = rec(namespace, fuk_src, ids[kind][1], kind, c["slug"], label, definition, details, locator=c["locator"])
            scope = {"taxon": taxon}
            if c.get("stage"):
                scope["stage"] = c["stage"]
            if c.get("anatomy"):
                scope["anatomy"] = c["anatomy"]
            o["scope"] = scope
            return o

        sd = {"scale_type": c["scale_type"], "value_domain": c["domain"]}
        if c.get("unit"):
            sd["unit"] = c["unit"]
        md = {"procedure": c["procedure"], "sampling_unit": c["sampling"], "assumptions": c["assumptions"]}
        if c.get("instruments"):
            md["instruments"] = c["instruments"]
        var_def = f"Source-specific combination of trait, method and scale: {c['label']}."
        if c["slug"] == "starch-content-fukuda2010":
            var_def = "Cassava starch-content variable (SG-derived): starch % computed from specific gravity by the Annex II derivation (starch_pct = 112.1*sg - 106.4)."
        objs = [
            mk("trait", c["label"], c["trait_def"],
               {"trait_domains": c["domains"], "research_purposes": ["source-specific fingerprinting and experimental phenotyping"], "documentation_level": "D2"}),
            mk("method", c["label"] + " — method", c["method_def"], md),
            mk("scale", c["label"] + " — scale", c["trait_def"], sd),
            mk("variable", c["label"] + " — variable", var_def,
               {"trait_ref": {"id": ids["trait"][1], "version": 1},
                "method_ref": {"id": ids["method"][1], "version": 1},
                "scale_ref": {"id": ids["scale"][1], "version": 1},
                "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}),
        ]
        for kind, obj in zip(["trait", "method", "scale", "variable"], objs):
            dump(files[kind], obj)
            new_files.append(f"records/{files[kind].name}")
        added.append({"trait": c["slug"], "label": c["label"], "locator": c["locator"],
                      "source_id": src["id"], "co_candidate": c.get("co"), "domains": c["domains"]})
    # ---- DM% v2 chain (predecessor-linked to v1 ids 1-4) ----
    v1 = {r["kind"]: r for r in existing
          if r["local_code"].startswith("storage-root-dry-matter-pct-2010-") and r["version"] == 1}
    assert set(v1) == {"trait", "method", "scale", "variable"}, sorted(v1)
    both = [key_src["id"], fuk_src["id"]]
    def mkdm(kind, label, definition, details):
        o = rec(namespace, key_src, v1[kind]["id"], kind, "storage-root-dry-matter-pct-2010", label, definition, details,
                locator=CASSAVA_DM_V2_LOCATOR, extra_sources=both,
                predecessor={"id": v1[kind]["id"], "version": 1}, version=2)
        o["local_code"] = v1[kind]["local_code"]
        o["provenance"]["source_release"] = "2010 key descriptors (trait) + Fukuda et al. 2010 Annex II (SG method/formula)"
        o["scope"] = {"taxon": taxon, "anatomy": "storage root"}
        return o
    dm_files = {}
    for kind in ["trait", "method", "scale", "variable"]:
        snum = int(v1[kind]["id"].split("-")[-1])
        dm_files[kind] = base / "records" / f"{snum:02d}-storage-root-dry-matter-pct-2010-{kind}-v2.json"
        if dm_files[kind].exists():
            raise SystemExit(f"refusing to overwrite {dm_files[kind]}")
    dm_objs = [
        mkdm("trait", v1["trait"]["label"],
             "Storage root dry matter percentage (cassava): DM% estimated from specific gravity, DM% = 158.3*SG - 142 (Fukuda et al. 2010 Annex II), resolving the generic v1 method with a sourced SG procedure. V1 records retained untouched.",
             {"trait_domains": ["quality", "root-crop"], "research_purposes": ["source-specific fingerprinting and experimental phenotyping"], "documentation_level": "D2"}),
        mkdm("method", v1["method"]["label"],
             "Measure specific gravity from 3-5 kg root-sample air/water weighings in the same basket (SG = Wa/(Wa-Ww), see specific-gravity method), then compute DM% = 158.3*SG - 142 via the DM derivation record. Fukuda Annex II sampling basis.",
             {"procedure": "Weigh a 3-5 kg storage-root sample in air (Wa) and in water (Ww) in the same basket; compute SG = Wa/(Wa-Ww); then compute DM% = 158.3*SG - 142 via the derivation record, recording the SG value used. Wa = Ww or any missing weighing/input -> not computable, never imputed.",
              "sampling_unit": "3-5 kg storage-root sample (same basket)",
              "assumptions": ["SG fraction orientation Wa/(Wa-Ww) per specific-gravity method assumptions — printed-page verification pending reviewer (source re-fetch failed 2026-12-14).",
                              "SG-derived DM% must not be pooled with oven-dry DM% (v1 generic method) without labelling; the two methods are different variables.",
                              "Negative DM% outputs from implausibly low SG inputs are invalid inputs, not negative dry matter — flag and do not report (see derivation notes)."],
              "instruments": ["weighing scale and basket (same basket for air and water weighings) — apparatus per study"]}),
        mkdm("scale", v1["scale"]["label"],
             "Storage root dry matter percentage (cassava), SG-derived: DM% = 158.3*SG - 142 (Fukuda Annex II).",
             {"scale_type": "continuous", "value_domain": {"description": "SG-derived dry matter percentage (0-100 as percentage; minimum 0, maximum 100 as in v1 scale). Formula range is study data — values outside physical SG range indicate invalid SG inputs.", "minimum": 0, "maximum": 100}, "unit": "%"}),
        mkdm("variable", v1["variable"]["label"],
             "Cassava DM% variable (v2, SG-derived): storage-root dry-matter percentage computed from specific gravity by the Annex II derivation (dm_pct = 158.3*sg - 142).",
             {"trait_ref": {"id": v1["trait"]["id"], "version": 2},
              "method_ref": {"id": v1["method"]["id"], "version": 2},
              "scale_ref": {"id": v1["scale"]["id"], "version": 2},
              "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}),
    ]
    for kind, obj in zip(["trait", "method", "scale", "variable"], dm_objs):
        dump(dm_files[kind], obj)
        new_files.append(f"records/{dm_files[kind].name}")
    added.append({"trait": "storage-root-dry-matter-pct-2010 (v2 SG chain)", "label": "Storage root dry matter percentage (cassava) — v2 SG-derived chain",
                  "locator": CASSAVA_DM_V2_LOCATOR, "source_id": both,
                  "co_candidate": "`CO_334:0000160` DMCt_Est_kg (trait CO_334:0000447 Root Dry Matter Content; 'dry matter content by specific gravity method') — candidate for the v2 SG-derived variable; scale listed as kg in workbook — compare units/formula before any verdict; CO_334:0000092 (ratio computation) is a different variant",
                  "domains": ["quality", "root-crop"], "v2_completion": True})
    # ---- derivations ----
    sg_var_id, sg_var_ver = var_ids["specific-gravity-fukuda2010"]
    deriv_specs = [
        dict(slug="storage-root-dry-matter-pct-fukuda2010", kind_label="Cassava dry-matter derivation (SG-derived, Fukuda Annex II)",
             definition="DM% = 158.3*SG - 142, where SG is the specific gravity of a 3-5 kg storage-root sample from air/water weighings in the same basket (SG = Wa/(Wa-Ww)), per Fukuda et al. 2010 Annex II (ref Kawano et al. 1987 as cited there). Output is the DM% v2 variable; v1 DM% (generic dry-weight method) is unchanged.",
             formula="158.3 * sg - 142", out_id=v1["variable"]["id"], out_ver=2,
             notes="Positive check: SG 1.10 -> DM 32.13% (158.3*1.10-142 = 32.13). Missing SG input -> not computable, never imputed or zero-filled. The formula is linear in SG (no denominator), so zero_policy records the missing/zero-input handling: SG missing or SG <= 0 -> not computable. SG inputs low enough to yield DM% <= 0 (SG <= 142/158.3 = 0.897) are physically invalid for cassava roots — flag as invalid input, do not report negative percentages. SG fraction orientation (Wa/(Wa-Ww)) verification on printed p.12 pending reviewer (source re-fetch failed 2026-12-14; see specific-gravity method). Aggregation of per-sample DM% (mean of samples vs sample-mass-weighted) is a study-level choice that MUST be recorded."),
        dict(slug="starch-content-fukuda2010", kind_label="Cassava starch derivation (SG-derived, Fukuda Annex II)",
             definition="Starch% = 112.1*SG - 106.4, where SG is the specific gravity of a 3-5 kg storage-root sample from air/water weighings in the same basket (SG = Wa/(Wa-Ww)), per Fukuda et al. 2010 Annex II (ref Kawano et al. 1987 as cited there). Output is the starch-content variable.",
             formula="112.1 * sg - 106.4", out_id=var_ids["starch-content-fukuda2010"][0], out_ver=1,
             notes="Positive check: SG 1.10 -> starch 16.91% (112.1*1.10-106.4 = 16.91). Missing SG input -> not computable, never imputed or zero-filled. The formula is linear in SG (no denominator): SG missing or SG <= 0 -> not computable. SG inputs yielding starch% <= 0 (SG <= 106.4/112.1 = 0.949) are physically invalid — flag, do not report negative percentages. SG orientation verification on printed p.12 pending reviewer (see specific-gravity method)."),
    ]
    for ds in deriv_specs:
        seq += 1
        seg = fuk_src["id"].split("-")[0]
        pfx = seg[:-1] + "1"
        did = f"{pfx}-0000-4000-8000-{seq:012d}"
        fpath = base / "records" / f"{seq:02d}-{ds['slug']}-derivation.json"
        if fpath.exists():
            raise SystemExit(f"refusing to overwrite {fpath}")
        o = rec(namespace, fuk_src, did, "derivation", ds["slug"], ds["kind_label"], ds["definition"],
                {"output_variable_ref": {"id": ds["out_id"], "version": ds["out_ver"]},
                 "expression_language": "bijmantra-arithmetic-v1",
                 "formula": ds["formula"],
                 "input_refs": [{"symbol": "sg", "variable_ref": {"id": sg_var_id, "version": sg_var_ver}}],
                 "zero_policy": "not-computable", "missing_policy": "not-computable", "notes": ds["notes"]},
                locator=(CASSAVA_DM_V2_LOCATOR if ds["slug"].startswith("storage-root-dry-matter")
                         else f"Fukuda et al. (2010, IITA) Annex II, printed p.12 (starch% = 112.1*SG - 106.4, ref Kawano et al. 1987 as cited there). PDF sha256 {FUK_SHA} (pack locator). {FUK_REFETCH_NOTE}"),
                extra_sources=both if ds["slug"].startswith("storage-root-dry-matter") else [fuk_src["id"]])
        o["provenance"]["source_release"] = "Fukuda et al. 2010 Annex II (SG method/formula)" + (" + 2010 key descriptors (DM% trait)" if ds["slug"].startswith("storage-root-dry-matter") else "")
        o["scope"] = {"taxon": taxon, "anatomy": "storage root"}
        dump(fpath, o)
        new_files.append(f"records/{fpath.name}")
        added.append({"trait": ds["slug"] + "-derivation", "label": ds["kind_label"] + f" ({ds['formula']})",
                      "locator": o["provenance"]["evidence_locator"], "source_id": o["source_ids"],
                      "co_candidate": "derivation record (no CO candidate asserted; CO SG/DM/starch variables crosswalked under their trait entries)", "domains": ["quality"]})
    append_manifest(base, man, new_files)
    rep = load(base / "report.json")
    rep["records_candidate"] = len(man["record_files"])
    cov = list(rep.get("coverage_domains") or [])
    for c in CASSAVA_CONCEPTS:
        for d in c["domains"]:
            if d not in cov:
                cov.append(d)
    rep["coverage_domains"] = cov
    rep["validation"]["notes"] = (rep["validation"].get("notes", "") + f" PACK-EXPAND-002 ({DATE}) added 5 candidate trait concepts (leaf retention, plant height at harvest, height to first branching, specific gravity, starch) + DM% v2 SG chain + 2 SG derivations from Fukuda et al. 2010 Annex II/descriptors per Lead-verified plan; remaining Fukuda colour/shape/flowering traits deferred as documented gaps because the Fukuda PDF could not be re-fetched (CGSpace Limited Access 2026-12-14) — v1/Batch-M records unchanged. See reports/pack-expansion-002/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-002 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict. CO_334 workbook (supplied snapshot) searched by name/entity; snapshot-master-3678b89 variables.tsv.gz contains IDs/classes without names locally, so snapshot-only variables could not be name-searched — recorded as a limitation.",
             ""]
    for c in CASSAVA_CONCEPTS:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append(f"- **Storage root dry matter percentage v2 (SG-derived)** — {added[5]['co_candidate'] if len(added) > 5 else 'see baseline'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-002", "start_commit": "7cbf7e8e8966f4c51d8ca711a8b6ae91b84880fb", "crops": {}}
    after_slugs = sorted({r["local_code"][:-len("-trait")] for r in [load(base / rel) for rel in man["record_files"]] if r["kind"] == "trait"})
    reg["crops"][pack] = {"before_traits": len(before_slugs), "before_trait_concepts": before_slugs,
                          "before_domains": before_domains, "before_records": before_files,
                          "after_traits": len(after_slugs), "after_trait_concepts": after_slugs,
                          "after_domains": sorted({*before_domains, *[d for c in CASSAVA_CONCEPTS for d in c["domains"]]}),
                          "after_records": len(man["record_files"]),
                          "added": added, "dropped_or_deferred": CASSAVA_DROPPED,
                          "v2_completions": 1,
                          "derivations": ["storage-root-dry-matter-pct-fukuda2010-derivation: 158.3 * sg - 142", "starch-content-fukuda2010-derivation: 112.1 * sg - 106.4"],
                          "fukuda_sha_reverified": False,
                          "fukuda_refetch_note": FUK_REFETCH_NOTE}
    dump(reg_p, reg)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    sec = [f"\n## cassava (+5 trait concepts: {len(before_slugs)} distinct trait slugs -> {len(after_slugs)}; +DM% v2 chain +2 derivations)", ""]
    for c in CASSAVA_CONCEPTS:
        sec.append(f"- **{c['label']}** — `{c['slug']}` · locator: {c['locator']} · domains: {', '.join(c['domains'])}")
    sec.append(f"- **Storage root dry matter percentage v2 (SG-derived chain)** — `storage-root-dry-matter-pct-2010` v2 · locator: {CASSAVA_DM_V2_LOCATOR}")
    sec.append("- **Derivations** — DM% `158.3 * sg - 142` (output DM v2 variable); starch `112.1 * sg - 106.4` (output starch variable). SG 1.10 -> DM 32.13%, starch 16.91% (evaluated in tests).")
    sec += ["", f"Dropped/deferred: {CASSAVA_DROPPED}", ""]
    with open(rep_p, "a", encoding="utf-8") as fh:
        fh.write("\n".join(sec))
    print(pack, "added 5 traits + DMv2 + 2 derivations;", len(new_files), "files; seq now", seq)
    return 0


def append_manifest(base, man, new_files):
    for rel in new_files:
        if rel not in man["record_files"]:
            man["record_files"].append(rel)
    dump(base / "manifest.json", man)
    locks = load(base / "record-locks.sha256.json")
    for rel in new_files:
        locks["files"][rel] = sha_bytes(base / rel)
    dump(base / "record-locks.sha256.json", locks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crop", required=True, choices=["sweetpotato", "potato", "yam", "cassava"])
    a = ap.parse_args()
    if a.crop == "cassava":
        return build_cassava()
    special = "potato_stem_v2" if a.crop == "potato" else None
    return build_concepts(a.crop, CONCEPTS[a.crop], special=special)


if __name__ == "__main__":
    raise SystemExit(main())
