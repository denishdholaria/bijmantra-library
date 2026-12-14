#!/usr/bin/env python3
"""PACK-EXPAND-003 expansion generator (Cereals MVP wave: barley, oat, quinoa).

Usage: python3 build_expand_003.py --crop barley|oat|quinoa

Adds candidate trait->method->scale->variable sets to ONE existing pack,
continuing its ID sequence (never reusing from-1 sequencing). Existing v1
records are never modified. Manifest, record locks, pack report
(records_candidate + coverage_domains + appended validation note) and
ONTOLOGY-CROSSWALK.md (candidate appendix) are updated additively.
Per-crop evidence accumulates into EXPANSION-BASELINE.json and
CROP-EXPANSION-REPORT.md in this directory.

Concepts were extracted by direct inspection of each pack's already
SHA-verified primary source, re-fetched 2026-12-14 (PACK-HARDEN-002
SOURCE-FETCH-002.json; SHAs recomputed and MATCH):
  barley  ff632a9cafda895eb7d71ca0e7c10323a2af7300ec5b0ba9366291ad2c0ab8ee
          (corrected handle 10568/73325 bitstream; recorded handle
           10568/73338 in the old fetch resolves to an unrelated paper --
           see SOURCE-FETCH-002 barley note; pack source URL is 73325)
  oat     6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4
          (UPOV TG/20/11, 2018-10-30)
  quinoa  ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d
          (IPGRI Descriptors for quinoa and wild relatives)
Targets are bounded by each source's descriptor list, not by quota:
barley key booklet carries only 9 state-bearing descriptors (4 already
packed + 5 added here = 9 total); oat UPOV table has 22 characteristics
(4 packed + 12 added, primary-grain detail set deferred); quinoa book
carries many more (12 added by priority, remainder deferred/gaps below).
Procedures/states paraphrase the source; anything the source does not
prescribe is declared per-study. No scales are invented.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-14"
CREATED_BY = "PACK-EXPAND-003 cereals MVP expansion (agent)"

BA_SHA = "ff632a9cafda895eb7d71ca0e7c10323a2af7300ec5b0ba9366291ad2c0ab8ee"
OA_SHA = "6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4"
QU_SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha_bytes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


CONCEPTS = {
"barley": [
 dict(slug="lemma-awn-hood-2009", label="Lemma awn/hood (barley, key descriptors)",
      trait_def="Lemma awn/hood type: awnless, awnleted, awned, sessile hoods or elevated hoods.",
      method_def="Classify lemma awn/hood type into source states 1-5 (key descriptor 7.2.6).",
      procedure="Classify the lemma awn/hood as awnless (1), awnleted (2), awned (3), sessile hoods (4) or elevated hoods (5).",
      sampling="spikes/lemmas (sample count per study)", assumptions=["Observation stage beyond the descriptor heading is not prescribed in the key booklet — declare per study.", "Distinct from lemma awn BARBS (7.2.7) — do not merge awn presence/type with barb roughness."],
      scale_type="nominal", domain={"description": "Source states: 1 awnless; 2 awnleted; 3 awned; 4 sessile hoods; 5 elevated hoods.", "allowed_values": [1, 2, 3, 4, 5]},
      domains=["morphology"], locator=f"Key access and utilization descriptors for barley (2010; corrected handle 10568/73325), descriptor 7.2.6 (IPGRI 1994 numbering), printed p.1. PDF sha256 {BA_SHA}.", source=1, anatomy="lemma (awn/hood)",
      co="`CO_323:0000268` AwnTy_E_1to3 and `CO_323:0000271` AwnTy_E_1to5 (trait CO_323:0000099 Awn type) — candidates related; CO 3-state variant cannot represent hood states 4-5, CO 1to5 variant must be compared state-by-state with key 1-5"),
 dict(slug="lemma-awn-barbs-2009", label="Lemma awn barbs (barley, key descriptors)",
      trait_def="Lemma awn barb roughness: smooth (few barbs at tip), intermediate (small barbs on upper half) or rough.",
      method_def="Score lemma awn barbs into source states 3 (smooth), 5 (intermediate), 7 (rough) (key descriptor 7.2.7).",
      procedure="Score awn barb development as smooth (few barbs at tip, 3), intermediate (small barbs on upper half, 5) or rough (7).",
      sampling="awns (sample count per study)", assumptions=["Awn sample/position not prescribed in key booklet — declare per study.", "Only applicable where awns are present (cf. lemma awn/hood 7.2.6) — record awn type alongside; handling of awnless material per study, no code invented."],
      scale_type="ordinal", domain={"description": "Source states: 3 smooth (few barbs at tip); 5 intermediate (small barbs on upper half); 7 rough.", "allowed_values": [3, 5, 7]},
      domains=["morphology"], locator=f"Key descriptors for barley (corrected handle 10568/73325), descriptor 7.2.7, printed p.2. PDF sha256 {BA_SHA}.", source=1, anatomy="lemma awn barbs",
      co="`CO_323:0000264` AwnTx_E_cat (trait CO_323:0000108 Awn texture) — candidate related; CO lemma-surface-type variables (e.g. CO_323:0000446) concern the lemma surface, a different structure — not merged"),
 dict(slug="rachilla-hair-length-2009", label="Length of rachilla hairs (barley, key descriptors)",
      trait_def="Rachilla hair length class: short or long.",
      method_def="Classify rachilla hair length as short (1) or long (2) (key descriptor 7.2.12).",
      procedure="Classify rachilla hair length as short (1) or long (2) per source states.",
      sampling="rachillae (sample count per study)", assumptions=["Grain/husk basis (covered vs naked grain) not prescribed in key booklet — declare per study; do not pool covered/naked without labelling."],
      scale_type="nominal", domain={"description": "Source states: 1 short; 2 long.", "allowed_values": [1, 2]},
      domains=["morphology"], locator=f"Key descriptors for barley (corrected handle 10568/73325), descriptor 7.2.12, printed p.2. PDF sha256 {BA_SHA}.", source=1, anatomy="rachilla hairs",
      co="`CO_323:0000509` RacllHrLng_E_0to1 (trait CO_323:0000129 Rachilla hair length) — candidate related; CO coding 0-1 vs key states 1-2 — verify code alignment before any verdict"),
 dict(slug="lemma-colour-2009", label="Lemma colour (barley, key descriptors)",
      trait_def="Lemma colour: amber (normal), tan/red, purple or black/grey, or other.",
      method_def="Classify lemma colour into source states 1-4 (plus 99 other) (key descriptor 7.3.3).",
      procedure="Classify lemma colour as amber (1), tan/red (2), purple (3) or black/grey (4); record other under 99 in Notes.",
      sampling="lemmas/grains (sample count per study)", assumptions=["Colour basis (fresh/stored grain, hull retention) not prescribed — declare per study; distinct from aleurone colour (7.3.5, bran layer) — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 amber (= normal); 2 tan/red; 3 purple; 4 black/grey; 99 other (specify in Notes).", "allowed_values": [1, 2, 3, 4, 99]},
      domains=["quality", "morphology"], locator=f"Key descriptors for barley (corrected handle 10568/73325), descriptor 7.3.3, printed p.2. PDF sha256 {BA_SHA}.", source=1, anatomy="lemma",
      co="`CO_323:0000439` LemmCol_E_1to5 (trait CO_323:0000111 Lemma colour) — candidate related; CO 1to5 name vs key 1-4+99 states must be compared; CO_323:0000441 lemma pigmentation 1to3 is a different scale"),
 dict(slug="aleurone-colour-2009", label="Aleurone colour (barley, key descriptors)",
      trait_def="Aleurone colour: white or blue (trait noted in source as difficult to observe, used for market-type classification in several countries).",
      method_def="Classify aleurone colour as white (1) or blue (2) (key descriptor 7.3.5).",
      procedure="Classify aleurone colour as white or blue; record observation difficulty/basis per study (source flags this trait as difficult to observe).",
      sampling="grains (sample count and viewing basis per study)", assumptions=["Viewing preparation/instrument not prescribed in key booklet — declare per study.", "Distinct from lemma colour (7.3.3, outer lemma) — different layer; do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 blue. Source note: trait is difficult to observe; used for market type classification in several countries.", "allowed_values": [1, 2]},
      domains=["quality", "seed"], locator=f"Key descriptors for barley (corrected handle 10568/73325), descriptor 7.3.5, printed p.2. PDF sha256 {BA_SHA}.", source=1, anatomy="aleurone (grain)",
      co="no candidate found in local CO_323 workbook by 'aleurone' search (2026-12-14) — none-found (recorded, not invented)"),
],
"oat": [
 dict(slug="seed-lemma-colour-upov20", label="Seed colour of lemma (oat, UPOV TG/20/11 char. 1)",
      trait_def="Seed (lemma) colour: white, yellow, brown or black (UPOV characteristic 1, QL).",
      method_def="Classify seed lemma colour into UPOV states 1-4 at Zadoks stage 00 (dry seed) (TG/20/11 characteristic 1, VG|A).",
      procedure="At stage 00 (dry seed), visually classify lemma colour as white (1), yellow (2), brown (3) or black (4).",
      sampling="dry seeds (VG group visual assessment; sample per TG test design)", assumptions=["Stage 00 = dry seed per Zadoks key in TG/20/11 ch. 8.3.", "Lemma colour is the outer lemma/hull colour — distinct from groat colour after dehulling; do not pool with groat-colour variables."],
      scale_type="nominal", domain={"description": "UPOV states: 1 white; 2 yellow; 3 brown; 4 black.", "allowed_values": [1, 2, 3, 4]},
      domains=["quality"], locator=f"UPOV TG/20/11 Oats (2018-10-30), Table of Characteristics characteristic 1 (QL, VG|A, stage 00), printed p.9. PDF sha256 {OA_SHA}.", source=1, stage="00 (dry seed)", anatomy="seed (lemma)",
      co="`CO_350:0005053` HC_E_HCS (trait CO_350:0005414 Hull color) and `CO_350:0000183` GrCol_E_1-10 (trait CO_350:0000069 Grain color) — related only: CO_350 is an agronomic/breeding ontology without UPOV lemma-colour states; 1-10 colour scales vs UPOV 1-4 must not be merged without a reviewed mapping"),
 dict(slug="plant-growth-habit-upov20", label="Plant growth habit (oat, UPOV TG/20/11 char. 2)",
      trait_def="Plant growth habit at tillering, assessed from leaf/tiller attitude: erect to prostrate (UPOV characteristic 2, QN).",
      method_def="Visually assess growth habit from leaf/tiller angle to an imaginary vertical axis at Zadoks 25-29 into UPOV states 1, 3, 5, 7, 9 (TG characteristic 2 + Ad. 2).",
      procedure="At stages 25-29, visually assess growth habit from the attitude/angle of leaves and tillers (erect 1 to prostrate 9 per Ad. 2).",
      sampling="whole plants/plot at tillering (VG)", assumptions=["Grouped UPOV notes only — do not convert to measured angles without study measurement.", "Stage window 25-29 (tillering, Zadoks) as printed."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 erect; 3 semi-erect; 5 intermediate; 7 semi-prostrate; 9 prostrate.", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 2 (QN, VG|B, stages 25-29) + Ad. 2, printed pp.9/15. PDF sha256 {OA_SHA}.", source=1, stage="25-29 (tillering)", anatomy="whole plant (leaves/tillers)",
      co="`CO_350:0005052` GH_E_0to9 (trait CO_350:0005413 Growth habit; 0-9 rating scale) — candidate related; CO 0-9 rating vs UPOV notes 1/3/5/7/9 and tillering stage must be compared before any verdict"),
 dict(slug="lowest-leaf-sheath-hairiness-upov20", label="Lowest leaves sheath hairiness (oat, UPOV TG/20/11 char. 3)",
      trait_def="Hairiness of sheaths of the lowest leaves: absent or weak, medium or strong (UPOV characteristic 3, QN).",
      method_def="Assess lowest-leaf sheath hairiness at Zadoks 25-29 into UPOV states 1, 2, 3 (TG characteristic 3 + Ad. 3).",
      procedure="At stages 25-29, visually assess hairiness of sheaths on the lowest leaves (absent or weak 1; medium 2; strong 3).",
      sampling="lowest leaves at tillering (VG)", assumptions=["Three-state grouped scale as printed (notes 1-3, not 1/3/5/7/9) — encode verbatim."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 absent or weak; 2 medium; 3 strong.", "allowed_values": [1, 2, 3]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 3 (QN, VG|A, stages 25-29) + Ad. 3, printed pp.9/15. PDF sha256 {OA_SHA}.", source=1, stage="25-29 (tillering)", anatomy="leaf sheath (lowest leaves)",
      co="no candidate found in local CO_350 workbook by sheath/hairiness search (2026-12-14) — none-found (CO_350 trait list contains no sheath-hairiness trait)"),
 dict(slug="leaf-blade-margin-hairiness-upov20", label="Leaf blade margin hairiness (oat, UPOV TG/20/11 char. 4)",
      trait_def="Hairiness of leaf-blade margins, recorded on the leaf with strongest expression: absent/very weak to very strong (UPOV characteristic 4, QN).",
      method_def="Assess leaf-margin hairiness at Zadoks 25-60 on the strongest-expression leaf into UPOV states 1, 3, 5, 7, 9 (TG characteristic 4 + Ad. 4).",
      procedure="At stages 25-60, record margin hairiness on the leaf where strongest expression is observed (Ad. 4), assigning UPOV states 1 (absent or very weak) to 9 (very strong).",
      sampling="leaf blades, strongest-expression leaf (VG)", assumptions=["Strongest-leaf rule is source-prescribed (Ad. 4) — record leaf sampled per study.", "Distinct organ from sheath hairiness (char. 3) — do not merge."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 absent or very weak; 3 weak; 5 medium; 7 strong; 9 very strong.", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 4 (QN, VG|A, stages 25-60) + Ad. 4, printed pp.10/16. PDF sha256 {OA_SHA}.", source=1, stage="25-60", anatomy="leaf blade margin",
      co="no candidate found in local CO_350 workbook by hairiness/margin search (2026-12-14) — none-found"),
 dict(slug="recurved-flag-leaf-frequency-upov20", label="Frequency of recurved flag leaves (oat, UPOV TG/20/11 char. 5)",
      trait_def="Frequency of plants with recurved (drooping) flag leaves: absent/very low to very high (UPOV characteristic 5, QN).",
      method_def="Estimate the proportion of plants with recurved flag leaves at Zadoks 47-51 into UPOV states 1, 3, 5, 7, 9 with Ad. 5 proportions (TG characteristic 5 + Ad. 5).",
      procedure="At stages 47-51, estimate frequency of recurved flag leaves: 1 almost none (flag leaves rectilinear), 3 about 1/4 of plants, 5 about 1/2, 7 about 3/4, 9 almost all/all (Ad. 5).",
      sampling="whole plot at stages 47-51 (VG)", assumptions=["Ad. 5 proportion anchors are source-prescribed — encode grouped notes verbatim; do not replace with counted percentages without labelling.", "Counted plant proportions, if taken, are a different (continuous) variable."],
      scale_type="ordinal", domain={"description": "UPOV states (Ad. 5): 1 absent or very low (all/almost all flag leaves rectilinear); 3 low (about 1/4 of plants recurved); 5 medium (about 1/2); 7 high (about 3/4); 9 very high (almost all/all recurved).", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 5 (QN, VG|B, stages 47-51) + Ad. 5, printed pp.10/16. PDF sha256 {OA_SHA}.", source=1, stage="47-51 (flag-leaf stage)", anatomy="flag leaf",
      co="no candidate found in local CO_350 workbook by recurved/flag-leaf search (2026-12-14; flag hits are height/date/rust variables) — none-found"),
 dict(slug="stem-uppermost-node-hairiness-upov20", label="Stem uppermost node hairiness (oat, UPOV TG/20/11 char. 7)",
      trait_def="Hairiness of the uppermost stem node: absent/very weak to very strong (UPOV characteristic 7, QN).",
      method_def="Assess uppermost-node hairiness at Zadoks 60-69 into UPOV states 1, 3, 5, 7, 9 (TG characteristic 7 + Ad. 7).",
      procedure="At stages 60-69 (anthesis), visually assess hairiness of the uppermost node (absent or very weak 1 to very strong 9).",
      sampling="uppermost stem nodes (VG)", assumptions=["Node identity is the uppermost node as printed — record node basis per study."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 absent or very weak; 3 weak; 5 medium; 7 strong; 9 very strong.", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 7 (QN, VG|A, stages 60-69) + Ad. 7, printed pp.11/17. PDF sha256 {OA_SHA}.", source=1, stage="60-69 (anthesis)", anatomy="stem (uppermost node)",
      co="no candidate found in local CO_350 workbook by hairiness/node search (2026-12-14) — none-found"),
 dict(slug="flag-leaf-sheath-glaucosity-upov20", label="Flag leaf sheath glaucosity (oat, UPOV TG/20/11 char. 8)",
      trait_def="Glaucosity (wax bloom) of the flag-leaf sheath: absent or weak, medium or strong (UPOV characteristic 8, QN).",
      method_def="Assess flag-leaf sheath glaucosity at Zadoks 60-69 into UPOV states 1, 3, 5 (TG characteristic 8).",
      procedure="At stages 60-69, visually assess glaucosity of the flag-leaf sheath (absent or weak 1; medium 3; strong 5).",
      sampling="flag-leaf sheaths (VG)", assumptions=["Three-state grouped scale as printed (notes 1, 3, 5 only) — encode verbatim; do not invent weak/very-strong states.", "Distinct from glume glaucosity (char. 9) and lemma glaucosity (char. 12)."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 absent or weak; 3 medium; 5 strong.", "allowed_values": [1, 3, 5]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 8 (QN, VG|B, stages 60-69), printed p.11. PDF sha256 {OA_SHA}.", source=1, stage="60-69 (anthesis)", anatomy="flag leaf sheath",
      co="no candidate found in local CO_350 workbook by glaucosity/wax search (2026-12-14) — none-found"),
 dict(slug="glume-glaucosity-upov20", label="Glume glaucosity (oat, UPOV TG/20/11 char. 9)",
      trait_def="Glume glaucosity: absent/very weak to very strong (UPOV characteristic 9, QN).",
      method_def="Assess glume glaucosity at Zadoks 65-69 into UPOV states 1, 3, 5, 7, 9 (TG characteristic 9).",
      procedure="At stages 65-69, visually assess glume glaucosity (absent or very weak 1 to very strong 9).",
      sampling="glumes (VG)", assumptions=["Grouped UPOV notes only — do not convert to wax measurements without study measurement."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 absent or very weak; 3 weak; 5 medium; 7 strong; 9 very strong.", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 9 (QN, VG|B, stages 65-69), printed p.11. PDF sha256 {OA_SHA}.", source=1, stage="65-69 (anthesis)", anatomy="glume",
      co="no candidate found in local CO_350 workbook by glaucosity/glume search (2026-12-14) — none-found"),
 dict(slug="panicle-branch-attitude-upov20", label="Panicle branch attitude (oat, UPOV TG/20/11 char. 10)",
      trait_def="Attitude of panicle branches: erect, semi-erect, horizontal or semi-drooping (UPOV characteristic 10, QN).",
      method_def="Assess panicle branch attitude at Zadoks 70-75 into UPOV states 1-4 (TG characteristic 10 + Ad. 10).",
      procedure="At stages 70-75, visually assess branch attitude as erect (1), semi-erect (2), horizontal (3) or semi-drooping (4) per Ad. 10 figure.",
      sampling="panicles (VG)", assumptions=["Four states as printed in TG/20/11 table/Ad. 10 — no 'drooping' state 5 is listed in this edition; encode 1-4 verbatim."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 erect; 2 semi-erect; 3 horizontal; 4 semi-drooping.", "allowed_values": [1, 2, 3, 4]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 10 (QN, VG|B, stages 70-75) + Ad. 10, printed pp.11/17. PDF sha256 {OA_SHA}.", source=1, stage="70-75 (early milk)", anatomy="panicle branches",
      co="no candidate found in local CO_350 workbook by panicle-branch/attitude search (2026-12-14) — none-found"),
 dict(slug="glume-length-upov20", label="Glume length (oat, UPOV TG/20/11 char. 11)",
      trait_def="Glume length in grouped UPOV length states: very short to very long (UPOV characteristic 11, QN) — grouped classes, not a cm measurement.",
      method_def="Assess glume length at Zadoks 70-75 into grouped UPOV states 1, 3, 5, 7, 9 (TG characteristic 11, MS|A/VG|A).",
      procedure="At stages 70-75, assign glume length to the grouped state (very short 1 to very long 9); record measured mm/cm alongside where taken.",
      sampling="glumes measured/assessed (MS) or visually (VG) per TG method code", assumptions=["Grouped DUS ordinal — underlying cm measurement not the primary scale; record measured length alongside group if taken. Must not be converted to cm without study measurement."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 very short; 3 short; 5 medium; 7 long; 9 very long.", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 11 (QN, MS|A/VG|A, stages 70-75), printed p.12. PDF sha256 {OA_SHA}.", source=1, stage="70-75 (early milk)", anatomy="glume",
      co="no candidate found in local CO_350 workbook by glume-length search (2026-12-14) — none-found"),
 dict(slug="primary-grain-lemma-glaucosity-upov20", label="Primary grain lemma glaucosity (oat, UPOV TG/20/11 char. 12, A. sativa only)",
      trait_def="Glaucosity of the lemma of the primary grain: absent/very weak to very strong (UPOV characteristic 12, QN, Avena sativa only).",
      method_def="Assess primary-grain lemma glaucosity at Zadoks 70-75 (A. sativa varieties only, key (a)) into UPOV states 1, 3, 5, 7, 9, reflecting intensity and area (TG characteristic 12 + Ad. 12).",
      procedure="For Avena sativa varieties at stages 70-75, assess primary-grain lemma glaucosity reflecting intensity and area of glaucosity (Ad. 12): absent or very weak (1) to very strong (9).",
      sampling="primary grains (VG), A. sativa varieties only", assumptions=["Key (a): observed on Avena sativa L. only (TG ch. 8.1) — pack taxon also covers A. nuda; record species and do not apply this variable to A. nuda without a separate sourced method.", "Distinct from sheath (char. 8) and glume (char. 9) glaucosity — different organs.", "Part of the primary-grain detail set (chars. 12, 16-21); chars. 16-21 deferred this wave."],
      scale_type="ordinal", domain={"description": "UPOV states: 1 absent or very weak; 3 weak; 5 medium; 7 strong; 9 very strong.", "allowed_values": [1, 3, 5, 7, 9]},
      domains=["morphology"], locator=f"UPOV TG/20/11, characteristic 12 (QN, VG|A, key (a) A. sativa only, stages 70-75) + Ad. 12, printed pp.12/17; key (a) definition printed p.15. PDF sha256 {OA_SHA}.", source=1, stage="70-75 (early milk)", anatomy="primary grain lemma",
      co="no candidate found in local CO_350 workbook by glaucosity/lemma search (2026-12-14) — none-found"),
 dict(slug="seasonal-type-upov20", label="Seasonal type (oat, UPOV TG/20/11 char. 22)",
      trait_def="Seasonal type by vernalization need: winter, alternative or spring type (UPOV characteristic 22, PQ), assessed by growth stage reached in spring-sown plots.",
      method_def="Assess seasonal type on spring-sown plots by Zadoks stage reached when the latest spring type is fully mature (91/92) (TG characteristic 22 + Ad. 22).",
      procedure="Sow in springtime with example varieties; when latest spring type is fully mature (stage 91/92), classify candidate by stage reached: winter type (1, high vernalization need, stage <=45 at maximum), alternative type (2, partial need, exceeded 45 and reached <=90), spring type (3, no/very weak need, exceeded 90) per Ad. 22 definitions.",
      sampling="spring-sown plots with example varieties (VG)", assumptions=["Ad. 22 stage definitions are source-prescribed — encode PQ states 1-3 verbatim.", "Seasonal type is NOT winter hardiness (Ad. 22 explicit) — do not merge with winter-survival/hardiness variables.", "Example varieties must behave as described for candidate description (Ad. 22)."],
      scale_type="nominal", domain={"description": "UPOV states: 1 winter type (high vernalization need; stage <=45 at maximum); 2 alternative type (partial need; exceeded 45, reached <=90); 3 spring type (no/very weak need; exceeded 90). Stages at assessment when latest spring type fully mature (91/92).", "allowed_values": [1, 2, 3]},
      domains=["phenology"], locator=f"UPOV TG/20/11, characteristic 22 (PQ, VG, (+)) + Ad. 22, printed pp.14/19. PDF sha256 {OA_SHA}.", source=1, stage="spring-sown plots to stage 91/92", anatomy="whole plant",
      co="no seasonal-type candidate in local CO_350 workbook (2026-12-14); winter-survival/stress traits (e.g. CO_350:0000030 Winter survival) measure hardiness/damage, explicitly a different concept per Ad. 22 — none-found for seasonal type"),
],
"quinoa": [
 dict(slug="growth-habit-2010", label="Growth habit (quinoa, IPGRI descriptors)",
      trait_def="Growth habit (Fig. 3): simple, branched to bottom third, branched to second third, or branched with main panicle undefined.",
      method_def="Classify growth habit into source states 1-4 following Fig. 3 (descriptor 7.3).",
      procedure="Classify whole-plant growth habit as simple (1), branched to bottom third (2), branched to second third (3), or branched with main panicle undefined (4), per Fig. 3.",
      sampling="whole plants (basis per descriptor sampling rules; quantitative-descriptor rules in Characterization preamble apply where relevant)", assumptions=["Figure-based states as printed (Fig. 3) — record figure-version basis per study.", "Distinct from branching presence/number/position (7.6.1-7.6.3) — habit is the overall architecture class; branch number is a separate count."],
      scale_type="nominal", domain={"description": "Source states: 1 simple; 2 branched to bottom third; 3 branched to second third; 4 branched with main panicle undefined.", "allowed_values": [1, 2, 3, 4]},
      domains=["morphology"], locator=f"Descriptors for quinoa and wild relatives (IPGRI), characterization descriptor 7.3 + Fig. 3, printed p.28. File sha256 {QU_SHA}.", source=1, anatomy="whole plant",
      co="`CO_367:0000013` GH_E_1to7 (trait CO_367:0000014 Plant growth habit; scale listed 1-3-5-7) — candidate related; CO coding (1to7 name / 1-3-5-7 notes) vs key states 1-4 must be compared before any verdict"),
 dict(slug="main-stem-colour-2010", label="Main stem colour (quinoa, IPGRI descriptors)",
      trait_def="Predominant main-stem colour at physiological maturity: white, purple, red, pink, yellow, orange, brown, grey, black or green, or other.",
      method_def="Record predominant main-stem colour at physiological maturity into source states 1-10 (plus 99 other) (descriptor 7.5.3).",
      procedure="At physiological maturity, record the predominant colour of the main stem (states 1-10; other = 99 in descriptor 7.10 Remarks).",
      sampling="main stems at physiological maturity (basis per study)", assumptions=["Predominant-colour rule and physiological-maturity timing are source-prescribed — record basis per study.", "Distinct from striae colour (7.5.6), petiole colour (7.7.7) and leaf lamina colour (7.7.8) — different organs; do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 white; 2 purple; 3 red; 4 pink; 5 yellow; 6 orange; 7 brown; 8 grey; 9 black; 10 green; 99 other (elaborate in descriptor 7.10 Remarks).", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 99]},
      domains=["morphology"], locator=f"IPGRI Descriptors for quinoa, characterization descriptor 7.5.3 (predominant colour at physiological maturity), printed p.29. File sha256 {QU_SHA}.", source=1, stage="physiological maturity", anatomy="main stem",
      co="`CO_367:0000075` StmCol_E_4to15 (trait CO_367:0000076 Stem color) — candidate related; CO variable/scale naming (4to15 / 13-4-15) does not align transparently with key states 1-10+99 — compare state lists before any verdict"),
 dict(slug="number-of-primary-branches-2010", label="Number of primary branches (quinoa, IPGRI descriptors)",
      trait_def="Number of primary branches from the base to the second third of the plant, recorded at physiological maturity (a count).",
      method_def="Count primary branches from base to second third at physiological maturity (descriptor 7.6.2).",
      procedure="At physiological maturity, count primary branches arising from the base to the second third of the plant.",
      sampling="individual plants at physiological maturity (plant count per study)", assumptions=["Branch-position bounds (base to second third) and timing are source-prescribed — record counting rule per study.", "Raw count here — distinct from any ordinal branchiness score; do not convert to classes."],
      scale_type="integer", unit="branches per plant", domain={"description": "Count of primary branches (base to second third) per plant (minimum 0); no upper bound or grouping is given in the source.", "minimum": 0},
      domains=["morphology"], locator=f"IPGRI Descriptors for quinoa, characterization descriptor 7.6.2 (count base to second third at physiological maturity), printed p.30. File sha256 {QU_SHA}.", source=1, stage="physiological maturity", anatomy="primary branches",
      co="`CO_367:0000009` Brnch_E_1to7 (trait CO_367:0000010 Plant branchiness; 1-3-5-7 notes) — related only: CO is an ordinal branchiness score, this source descriptor is a raw branch count — do not merge; no count candidate asserted from that variable"),
 dict(slug="panicle-shape-2010", label="Panicle shape (quinoa, IPGRI descriptors)",
      trait_def="Panicle shape (Fig. 6): glomerulate, intermediate or amarantiform.",
      method_def="Classify panicle shape into source states 1-3 following Fig. 6 (descriptor 7.8.4), a minimum (discriminating) descriptor.",
      procedure="Classify panicle shape as glomerulate (1; glomerules on primary axis, globose), intermediate (2; both shapes) or amarantiform (3; glomerules on secondary axis, elongated) per source definitions/Fig. 6.",
      sampling="main panicles (basis per study)", assumptions=["Asterisked minimum descriptor in source list — figure-based states; record figure basis per study.", "Distinct from panicle colour/density/length/width (7.8.2-7.8.3, 7.8.5-7.8.7) — do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 glomerulate (glomerules inserted in primary axis, globose shape); 2 intermediate (showing both shapes); 3 amarantiform (glomerules inserted directly in secondary axis, elongated shape).", "allowed_values": [1, 2, 3]},
      domains=["morphology"], locator=f"IPGRI Descriptors for quinoa, characterization descriptor 7.8.4 + Fig. 6 (minimum descriptor), printed p.33. File sha256 {QU_SHA}.", source=1, anatomy="panicle",
      co="`CO_367:0000059` PcleShp_E_1to3 (trait CO_367:0000060 Panicle shape; scale notes listed 1-3-5) — candidate related; verify code alignment (key notes 1,2,3 vs CO scale listing 1-3-5) before any verdict"),
 dict(slug="panicle-length-2010", label="Panicle length (quinoa, IPGRI descriptors)",
      trait_def="Main panicle length in cm, from main panicle base to tip at physiological maturity, averaged over at least 10 plants.",
      method_def="Measure main-panicle length (base to tip, cm) at physiological maturity, average of at least 10 plants (descriptor 7.8.5, minimum descriptor).",
      procedure="At physiological maturity, measure from main panicle base to tip in cm on at least 10 plants and average.",
      sampling="main panicles, at least 10 plants, physiological maturity", assumptions=["Base-to-tip endpoints and >=10-plant average are source-prescribed — record per study."],
      scale_type="continuous", unit="cm", domain={"description": "Mean main-panicle length in cm (minimum 0), base to tip at physiological maturity.", "minimum": 0},
      domains=["morphology"], locator=f"IPGRI Descriptors for quinoa, characterization descriptor 7.8.5 (minimum descriptor), printed p.33. File sha256 {QU_SHA}.", source=1, stage="physiological maturity", anatomy="panicle",
      co="`CO_367:0000041` PcleLng_M_cm (trait CO_367:0000042 Panicle length; cm) — candidate exact pending review; confirm base-to-tip endpoints, maturity timing and >=10-plant basis in CO method text"),
 dict(slug="dehiscence-degree-2010", label="Dehiscence degree (quinoa, IPGRI descriptors)",
      trait_def="Grain persistence (dehiscence degree) at physiological maturity: light, regular or strong retention, observed preferably at midday.",
      method_def="Observe grain persistence in the plant at physiological maturity, preferably at midday, into source states 1 (light), 2 (regular), 3 (strong) (descriptor 7.9.1, minimum descriptor).",
      procedure="At physiological maturity (preferably midday), observe grain persistence/dehiscence degree and assign light (1), regular (2) or strong (3).",
      sampling="plants/grain at physiological maturity, preferably midday", assumptions=["State direction as printed: 1 light to 3 strong (persistence/dehiscence degree wording) — record scoring direction per study when mapping to shattering-severity variables (possible inversion).", "Midday timing preference is source-prescribed — record observation time."],
      scale_type="ordinal", domain={"description": "Source states: 1 light; 2 regular; 3 strong (grain persistence/dehiscence degree at physiological maturity).", "allowed_values": [1, 2, 3]},
      domains=["harvestability"], locator=f"IPGRI Descriptors for quinoa, characterization descriptor 7.9.1 (minimum descriptor; observe preferably at midday), printed p.34. File sha256 {QU_SHA}.", source=1, stage="physiological maturity", anatomy="grain (in panicle)",
      co="`CO_367:0000055` SdSht_E_1to7 (trait CO_367:0000056 Seed shattering; 1-3-5-7 notes) — candidate related under synonym shattering≈dehiscence; scale (1-7 notes vs key 1-3) and direction (persistence vs shattering severity) must be verified — possible inversion, do not merge blindly"),
 dict(slug="pericarp-colour-2010", label="Pericarp colour (quinoa, IPGRI descriptors)",
      trait_def="Pericarp colour: cream through yellow/coffee grades to greenish coffee or purple, or other.",
      method_def="Classify pericarp colour into source states 1-10 (plus 99 other) (descriptor 7.9.10, minimum descriptor).",
      procedure="Classify pericarp colour into the source states 1-10 (other = 99 in Remarks).",
      sampling="grains (sample count per study)", assumptions=["Distinct layers: pericarp (7.9.10) vs episperm (7.9.12, deferred) vs perigonium colour (7.9.3, deferred) — do not merge grain-layer colours.", "Perigonium handling/removal before scoring not prescribed for this descriptor — declare per study; cf. packed grain width/weight which explicitly exclude perigonium."],
      scale_type="nominal", domain={"description": "Source states: 1 cream; 2 yellow; 3 golden yellow; 4 pink; 5 red; 6 light coffee; 7 coffee; 8 dark coffee; 9 greenish coffee; 10 purple; 99 other.", "allowed_values": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 99]},
      domains=["quality", "seed"], locator=f"IPGRI Descriptors for quinoa, characterization descriptor 7.9.10 (minimum descriptor), printed p.35. File sha256 {QU_SHA}.", source=1, anatomy="grain pericarp",
      co="no candidate found in local CO_367 workbook by pericarp/seed-coat search (2026-12-14) — none-found (recorded, not invented)"),
 dict(slug="grain-shape-2010", label="Grain shape (quinoa, IPGRI descriptors)",
      trait_def="Grain shape (Fig. 7): lenticular, cylindrical, ellipsoid or conical.",
      method_def="Classify grain shape into source states 1-4 following Fig. 7 (descriptor 7.9.13).",
      procedure="Classify grain shape as lenticular (1), cylindrical (2), ellipsoid (3) or conical (4) per Fig. 7.",
      sampling="grains (sample count per study)", assumptions=["Figure-based states as printed — record figure basis per study.", "Distinct from packed grain WIDTH (7.9.4, mm measurement excl. perigonium) — shape class vs width measurement; do not merge."],
      scale_type="nominal", domain={"description": "Source states: 1 lenticular; 2 cylindrical; 3 ellipsoid; 4 conical.", "allowed_values": [1, 2, 3, 4]},
      domains=["seed", "quality"], locator=f"IPGRI Descriptors for quinoa, characterization descriptor 7.9.13 + Fig. 7, printed p.36. File sha256 {QU_SHA}.", source=1, anatomy="grain",
      co="no candidate found in local CO_367 workbook by grain-shape search (2026-12-14; 'shape' hits are panicle/stem-leaf only) — none-found"),
 dict(slug="days-to-floral-bud-formation-2010", label="Days to floral bud formation (quinoa, IPGRI descriptors)",
      trait_def="Number of days from sowing until 50% of plants have floral buds.",
      method_def="Count days from sowing until 50% of plants have floral buds (evaluation descriptor 8.3).",
      procedure="From sowing, count days until 50% of plants have floral buds.",
      sampling="plot plants (50% threshold), single sowing date", assumptions=["Day origin is sowing as stated in source — declare sowing date and observation frequency per study; do not pool with emergence-origin phenology.", "Early phenology arc member (buds 8.3 -> start flowering 8.4 -> 50% flowering 8.5); each is a separate variable."],
      scale_type="integer", unit="days", domain={"description": "Days from sowing to 50% floral-bud formation (minimum 0).", "minimum": 0},
      domains=["phenology"], locator=f"IPGRI Descriptors for quinoa, evaluation descriptor 8.3 (days from sowing to 50% with floral buds), printed p.37. File sha256 {QU_SHA}.", source=1, stage="50% floral buds", anatomy="whole plant",
      co="no candidate found in local CO_367 workbook by floral-bud/days-to-flowering search (2026-12-14) — none-found; generic maturity-stage hits in CO_367 are different events"),
 dict(slug="days-to-start-of-flowering-2010", label="Days to start of flowering (quinoa, IPGRI descriptors)",
      trait_def="Number of days from sowing until 50% of plants have started flowering (minimum discriminator).",
      method_def="Count days from sowing until 50% of plants have started flowering (evaluation descriptor 8.4, minimum descriptor).",
      procedure="From sowing, count days until 50% of plants have started flowering.",
      sampling="plot plants (50% threshold), single sowing date", assumptions=["Origin sowing and 50% threshold as printed — declare observation frequency per study.", "Distinct from days to 50% flowering (8.5, 50% of plants at 50% flowering) — do not merge the two events."],
      scale_type="integer", unit="days", domain={"description": "Days from sowing to 50% of plants started flowering (minimum 0).", "minimum": 0},
      domains=["phenology"], locator=f"IPGRI Descriptors for quinoa, evaluation descriptor 8.4 (minimum descriptor), printed p.37. File sha256 {QU_SHA}.", source=1, stage="50% plants started flowering", anatomy="whole plant",
      co="no candidate found in local CO_367 workbook by start-of-flowering search (2026-12-14) — none-found"),
 dict(slug="days-to-50pct-flowering-2010", label="Days to 50% flowering (quinoa, IPGRI descriptors)",
      trait_def="Number of days from sowing until 50% of plants have reached 50% flowering (wording as printed).",
      method_def="Count days from sowing until 50% of plants have reached 50% flowering (evaluation descriptor 8.5, minimum descriptor).",
      procedure="From sowing, count days until 50% of plants have reached 50% flowering per descriptor 8.5 wording.",
      sampling="plot plants (50% threshold), single sowing date", assumptions=["Double-50% event wording encoded as printed in source — record operational criterion per study (which 50% is judged in the field) and do not silently equate with days-to-start (8.4).", "Origin sowing as stated."],
      scale_type="integer", unit="days", domain={"description": "Days from sowing to 50% of plants at 50% flowering (minimum 0), per descriptor 8.5 wording.", "minimum": 0},
      domains=["phenology"], locator=f"IPGRI Descriptors for quinoa, evaluation descriptor 8.5 (minimum descriptor), printed p.37. File sha256 {QU_SHA}.", source=1, stage="50% plants at 50% flowering", anatomy="whole plant",
      co="no candidate found in local CO_367 workbook by 50%-flowering search (2026-12-14) — none-found"),
 dict(slug="saponin-presence-2010", label="Saponin presence (quinoa, IPGRI descriptors)",
      trait_def="Presence of saponin in seed: absent or present (binary minimum descriptor).",
      method_def="Assess saponin presence as absent (0) / present (1) (evaluation descriptor 8.10, minimum descriptor).",
      procedure="Assess saponin presence in seed (0 absent; 1 present) per descriptor 8.10.",
      sampling="seed sample (basis per study)", assumptions=["Assay/test procedure for the binary presence call is not specified under descriptor 8.10 in the book (cf. effusion foam test 8.11, deferred) — declare test, sample mass and threshold per study; do not invent a foam-score conversion.", "Binary presence here is distinct from saponin effusion grade (8.11: 0 none, 3 few, 5 intermediate, 7 many; 0.5 g in 5 ml distilled water foam test) — not encoded this wave."],
      scale_type="nominal", domain={"description": "Source states: 0 absent; 1 present.", "allowed_values": [0, 1]},
      domains=["quality", "seed"], locator=f"IPGRI Descriptors for quinoa, evaluation descriptor 8.10 (presence of saponin; minimum descriptor), printed p.37. File sha256 {QU_SHA}.", source=1, anatomy="seed",
      co="no candidate found in local CO_367 workbook by saponin/foam search (2026-12-14) — none-found"),
],
}

DROPPED = {
 "barley": "Bounded by source: the key booklet contains only 9 state-bearing descriptors (7.1.1, 7.1.3, 7.2.3, 7.2.6, 7.2.7, 7.2.12, 7.3.1, 7.3.3, 7.3.5) — 4 were packed in v1 and the remaining 5 are added here, exhausting the encodable booklet. Susceptibility to drought (9.3), yellow rust (10.2.1), powdery mildew (10.2.4), scald (10.2.5), net blotch (10.2.7) and spot blotch (10.2.8) are headings only with NO scoring states/method in the booklet — documented gaps, not encoded (no scales invented). Heading-time remains absent from the key booklet (pre-existing pack unresolved retained). Reaching 12-16 barley traits would require a companion source (e.g. full IPGRI Descriptors for Barley 1994) — new retrieval, out of scope for this wave; recommended as a Phase-B barley completion.",
 "oat": "Deferred by cap discipline (16-trait ceiling): primary-grain detail set chars. 16-21 (hairiness of lemma back for brown/black lemma varieties, hairiness of base, basal-hair length, awn frequency, lemma length, rachilla length; all key (a) Avena sativa only) — encodable UPOV candidates with Ad. 16-21 explanations, deferred not dropped. UPOV grouped states throughout must not be converted to cm/days/angles without study measurement (pack unresolved retained). Scope A. sativa + A. nuda retained; char. 12 flagged sativa-only in its record.",
 "quinoa": "Deferred candidates (encodable, cap discipline): type of growth (7.2), main stem shape (7.5.1), main stem diameter (7.5.2), pigmented axils (7.5.4), striae presence/colour (7.5.5-7.5.6), lodging % (7.5.7), branching presence/position (7.6.1/7.6.3), leaf set (7.7.1-7.7.9), male sterility (7.8.1), panicle colours (7.8.2-7.8.3), panicle width/density (7.8.6-7.8.7), perigonium/episperm/grain-thickness/hectolitre set (7.9.2-7.9.3, 7.9.5, 7.9.7, 7.9.9, 7.9.11-7.9.12), emergence vigour (8.2), end-of-flowering/milk/soft-dough days (8.6-8.8), saponin effusion foam test (8.11). Gaps (not encoded): days to 50% physiological maturity (8.9) — definition text blank in the book as printed; harvest index (8.12) — printed formula layout ambiguous (GW/BW+GW), do not encode guessed parentheses; seed protein content (8.13) — unit given but assay method unspecified (separate lab-assay decision); seed protein composition (8.14) — amino-acid name list is not a per-sample scale. Stress chapters 9-10 carry a generic 1-9 susceptibility scale in the ch. 9 introduction (1,3,5,7,9) — reaction descriptors are deferred candidates pending per-stress protocol review, not scale-less gaps. Sowing density (7.1) is a trial-management descriptor, not a variety trait — not encoded.",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crop", required=True, choices=sorted(CONCEPTS))
    a = ap.parse_args()
    pack = a.crop
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    srcs = [load(base / rel) for rel in man["source_files"]]
    existing = [load(base / rel) for rel in man["record_files"]]
    seq = max(int(r["id"].split("-")[-1]) for r in existing)
    taxon = man.get("taxon_scientific_name")
    namespace = existing[0]["namespace"]
    concepts = CONCEPTS[pack]
    before_traits = len({r["local_code"][:-len("-trait")] for r in existing if r["kind"] == "trait"})
    before_domains = sorted({d for r in existing if r["kind"] == "trait" for d in (r["details"].get("trait_domains") or [])})
    before_files = len(man["record_files"])
    new_files, added = [], []
    for c in concepts:
        src = srcs[c["source"] - 1]
        ids, files = {}, {}
        for kind in ["trait", "method", "scale", "variable"]:
            seq += 1
            seg = src["id"].split("-")[0]
            pfx = seg[:-1] + "1"
            ids[kind] = f"{pfx}-0000-4000-8000-{seq:012d}"
            files[kind] = base / "records" / f"{seq:02d}-{c['slug']}-{kind}.json"
            if files[kind].exists():
                raise SystemExit(f"refusing to overwrite {files[kind]}")

        def rec(kind, label, definition, details):
            s = {"schema_version": "0.1.0", "id": ids[kind], "version": 1, "kind": kind,
                 "namespace": namespace, "local_code": f"{c['slug']}-{kind}", "label": label,
                 "definition": definition, "status": "candidate", "origin": "bijmantra",
                 "evidence_class": "verified-primary", "source_ids": [src["id"]],
                 "provenance": {"created_by_type": "agent", "created_by": CREATED_BY, "accessed_date": DATE,
                                "evidence_locator": c["locator"],
                                "source_release": src.get("release", "")},
                 "scope": {"taxon": taxon, **({"stage": c["stage"]} if c.get("stage") else {}), **({"anatomy": c["anatomy"]} if c.get("anatomy") else {})},
                 "details": details}
            return s

        sd = {"scale_type": c["scale_type"], "value_domain": c["domain"]}
        if c.get("unit"):
            sd["unit"] = c["unit"]
        objs = [
            rec("trait", c["label"], c["trait_def"],
                {"trait_domains": c["domains"], "research_purposes": ["source-specific fingerprinting and experimental phenotyping"], "documentation_level": "D2"}),
            rec("method", c["label"] + " — method", c["method_def"],
                {"procedure": c["procedure"], "sampling_unit": c["sampling"], "assumptions": c["assumptions"]}),
            rec("scale", c["label"] + " — scale", c["trait_def"], sd),
            rec("variable", c["label"] + " — variable",
                f"Source-specific combination of trait, method and scale: {c['label']}.",
                {"trait_ref": {"id": ids["trait"], "version": 1},
                 "method_ref": {"id": ids["method"], "version": 1},
                 "scale_ref": {"id": ids["scale"], "version": 1},
                 "documentation_level": "D2", "experimental_verification": "none", "comparability": "insufficient evidence"}),
        ]
        for kind, obj in zip(["trait", "method", "scale", "variable"], objs):
            dump(files[kind], obj)
            new_files.append(f"records/{files[kind].name}")
        added.append({"trait": c["slug"], "label": c["label"], "locator": c["locator"],
                      "source_id": src["id"], "co_candidate": c.get("co"), "domains": c["domains"]})
    append_manifest(base, man, new_files)
    rep = load(base / "report.json")
    rep["records_candidate"] = len(man["record_files"])
    cov = list(rep.get("coverage_domains") or [])
    # Oat v1 coverage_domains holds a stray caveat sentence, not a domain;
    # preserve it verbatim (history) and append real domains after it.
    for c in concepts:
        for d in c["domains"]:
            if d not in cov:
                cov.append(d)
    rep["coverage_domains"] = cov
    rep["validation"]["notes"] = (rep["validation"].get("notes", "") + f" PACK-EXPAND-003 ({DATE}) added {len(concepts)} candidate traits from pack sources (v1 records unchanged); see reports/pack-expansion-003/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-003 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-003", "start_commit": "ea98c098709e1e2d5b8a3d2e728b41cec5a5df24", "crops": {}}
    reg["crops"][pack] = {"before_traits": before_traits, "before_domains": before_domains,
                          "before_records": before_files,
                          "after_traits": before_traits + len(concepts),
                          "after_domains": sorted(set(before_domains) | {d for c in concepts for d in c["domains"]}),
                          "after_records": len(man["record_files"]),
                          "added": added, "dropped_or_deferred": DROPPED.get(pack, "")}
    dump(reg_p, reg)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    if not rep_p.is_file():
        rep_p.write_text("# PACK-EXPAND-003 crop expansion report\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review.\n", encoding="utf-8")
    sec = [f"\n## {pack} (+{len(concepts)} traits: {before_traits} → {before_traits + len(concepts)})", ""]
    for c in concepts:
        sec.append(f"- **{c['label']}** — `{c['slug']}` · locator: {c['locator']} · domains: {', '.join(c['domains'])}")
    sec += ["", f"Dropped/deferred: {DROPPED.get(pack, '')}", ""]
    with open(rep_p, "a", encoding="utf-8") as fh:
        fh.write("\n".join(sec))
    print(pack, "added", len(concepts), "traits;", len(new_files), "records; seq now", seq)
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


if __name__ == "__main__":
    raise SystemExit(main())
