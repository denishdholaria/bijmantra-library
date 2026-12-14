#!/usr/bin/env python3
"""PACK-EXPAND-004 expansion generator (Fruit & perennial wave).

Usage: python3 build_expand_004.py --crop apple|strawberry|banana|grape|blueberry|coconut|woody-plant

Adds candidate trait->method->scale->variable sets to ONE existing pack,
continuing its ID sequence. Existing v1 records are never modified.
Manifest, record locks, pack report (records_candidate + coverage_domains +
appended validation note) and ONTOLOGY-CROSSWALK.md (candidate appendix)
are updated additively. Per-crop evidence accumulates into
EXPANSION-BASELINE.json and CROP-EXPANSION-REPORT.md in this directory.

Concepts were extracted by direct inspection of each pack's already
SHA-verified primary source, re-fetched 2026-12-14 (PACK-HARDEN-002
SOURCE-FETCH-002.json; SHAs recomputed and MATCH):
  apple      905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16 (UPOV TG/14/10)
  strawberry f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f (UPOV TG/22/11)
  banana     5b68698213a27ea724afdef292835b452251d57013a99545e7f41dd559719a10 (key descriptors)
  grape      9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a (IPGRI 1997)
  blueberry  d5cffe152aea7970154f76be2a11652ff11ab94be79bf8296b74d3ef23db7f9d (CO_371 TD v1.0 csv)
  coconut    066333c7cc7653b8f381396b369fda5bf3585b0a618d93868cf369a17211be11 (key descriptors)
  woody-plant 396ca1e2e66667104b3be308f50ce97b03551856d2b869d80fd5dbcbd9756296
             (local CO_357.xlsx workbook; portal URL re-fetch yields the
              HTML landing page sha bd63e6f0... as recorded in
              SOURCE-FETCH-002 — pack locator SHA is the workbook's)
Targets are bounded by each source: banana key booklet exhausts at 13
traits (4+9); strawberry UPOV table and grape manual carry more
(deferred sets documented). Blueberry/woody sources ARE the CO
TD/workbook itself, so their crosswalk entries cite the source variable
rows themselves (identity noted, no external mapping claimed).
Procedures/states paraphrase the source; anything not prescribed is
declared per-study. No scales are invented.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
DATE = "2026-12-14"
CREATED_BY = "PACK-EXPAND-004 fruit & perennial expansion (agent)"

AP_SHA = "905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16"
ST_SHA = "f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f"
BA_SHA = "5b68698213a27ea724afdef292835b452251d57013a99545e7f41dd559719a10"
GR_SHA = "9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a"
BL_SHA = "d5cffe152aea7970154f76be2a11652ff11ab94be79bf8296b74d3ef23db7f9d"
CO_SHA = "066333c7cc7653b8f381396b369fda5bf3585b0a618d93868cf369a17211be11"
WO_SHA = "396ca1e2e66667104b3be308f50ce97b03551856d2b869d80fd5dbcbd9756296"
BL_TAG = "CO_371 TD v1.0 (tag commit 3541a8d724ff6dbbfc3ccf36bfcba6237774bf0f)"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(p, obj):
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha_bytes(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def C(slug, label, trait_def, method_def, procedure, sampling, assumptions, scale_type, domain, domains, locator, stage=None, anatomy=None, unit=None, co=None):
    return dict(slug=slug, label=label, trait_def=trait_def, method_def=method_def, procedure=procedure,
                sampling=sampling, assumptions=assumptions, scale_type=scale_type, domain=domain,
                domains=domains, locator=locator, stage=stage, anatomy=anatomy, unit=unit, co=co)


def ORD(vals, desc):
    return {"description": desc, "allowed_values": vals}


CONCEPTS = {
# ---------------- apple (UPOV TG/14/10; keys: (a) after >=1 satisfactory crop;
# (b) middle third lateral dormant shoots in winter after crop; (c) fully
# developed leaves middle third vigorous current-season shoots; (d) second/
# subsequent flowers at start of anther dehiscence; (e) fruits ripe for eating;
# (f) over colour = second colour flush over ground colour) ----------------
"apple": [
 C("tree-type-upov14", "Tree type (apple, UPOV TG/14 char. 2)",
   "Tree type: columnar or ramified (UPOV characteristic 2, QL).",
   "Classify tree type as columnar (1) or ramified (2) at stage 00, after at least one satisfactory crop (key (a)) (TG characteristic 2).",
   "Classify tree type as columnar or ramified by visual assessment (VG) at stage 00.",
   "whole trees (VG), after at least one satisfactory crop",
   ["Key (a) condition (after at least one satisfactory crop) as printed — record crop history per study.", "Tree habit (char. 3, only for ramified varieties) is conditional on this type and is deferred — do not apply habit states to columnar varieties."],
   "nominal", ORD([1, 2], "UPOV states: 1 columnar; 2 ramified."), ["morphology"],
   f"UPOV TG/14/10 Apple (2023-10-24), Table of Characteristics characteristic 2 (QL, VG, key (a), stage 00), printed p.8; key (a) printed p.26 (Explanations 8.1). PDF sha256 {AP_SHA}.", stage="00 (after at least one satisfactory crop)", anatomy="tree",
   co="no candidate found in local CO_370 workbook (53 variables; tree-type search 0 hits, 2026-12-14) — none-found. CO_370 has no tree-type/vigor/fruit-dimension traits (see PACK-HARDEN-002 correction in crosswalk)"),
 C("shoot-lenticel-number-upov14", "One-year-old shoot lenticel number (apple, UPOV TG/14 char. 5)",
   "Number of lenticels on one-year-old shoots: few, medium or many (UPOV characteristic 5, QN).",
   "Assess lenticel number on one-year-old shoots (middle third of lateral dormant shoots in winter, key (b)) into UPOV states 1-3 (TG characteristic 5).",
   "In winter, on middle-third lateral dormant one-year-old shoots, assess lenticel number as few (1), medium (2) or many (3).",
   "one-year-old shoots, middle third of lateral dormant shoots (MG/VG)",
   ["Key (b) organ/position/timing as printed — record shoot basis per study.", "Grouped notes only — binocular counts if taken are a different (continuous) variable. Distinct from fruit lenticels (char. 38, deferred)."],
   "ordinal", ORD([1, 2, 3], "UPOV states: 1 few; 2 medium; 3 many."), ["morphology"],
   f"UPOV TG/14/10, characteristic 5 (QN, MG/VG, key (b), stage 00), printed p.9; key (b) printed p.26. PDF sha256 {AP_SHA}.", stage="dormant season (winter)", anatomy="one-year-old shoot (lenticels)",
   co="CO_370:0000956 is number of apples showing lenticel ROT (a fruit-rot count) — different organ/phenomenon, explicitly not a candidate for shoot lenticel number; otherwise none-found in CO_370 (2026-12-14)"),
 C("leaf-blade-attitude-upov14", "Leaf blade attitude to shoot (apple, UPOV TG/14 char. 6)",
   "Leaf blade attitude in relation to the shoot: upwards to downwards (UPOV characteristic 6, QN).",
   "Assess leaf-blade attitude on fully developed leaves from the middle third of vigorous current-season shoots (key (c)) at stages 71-77 into UPOV states 1-4 (TG characteristic 6).",
   "On fully developed middle-third leaves of vigorous current-season shoots (key (c)), assess blade attitude as upwards (1), upwards to outwards (2), outwards (3) or downwards (4).",
   "fully developed leaves, middle third of vigorous shoots (VG)", ["Key (c) leaf basis/stage window 71-77 as printed — record per study."],
   "ordinal", ORD([1, 2, 3, 4], "UPOV states: 1 upwards; 2 upwards to outwards; 3 outwards; 4 downwards."), ["morphology"],
   f"UPOV TG/14/10, characteristic 6 (QN, VG, key (c), stages 71-77), printed p.9; key (c) printed p.26. PDF sha256 {AP_SHA}.", stage="71-77", anatomy="leaf blade",
   co="no candidate found in local CO_370 workbook by leaf-attitude search (2026-12-14) — none-found"),
 C("leaf-blade-colour-upov14", "Leaf blade colour (apple, UPOV TG/14 char. 10)",
   "Leaf blade colour: light green through dark green to purple-red grades (UPOV characteristic 10, PQ).",
   "Classify leaf-blade colour on fully developed middle-third leaves (key (c)) at stages 71-77 into UPOV states 1-8 (TG characteristic 10).",
   "On fully developed middle-third leaves (key (c)), classify blade colour (light green 1 to dark purple red 8) as printed.",
   "fully developed leaves, middle third of vigorous shoots (VG)", ["Key (c) basis as printed.", "PQ pseudo-qualitative states encode verbatim; colour-chart use per study must be declared."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8], "UPOV states: 1 light green; 2 light to medium green; 3 medium green; 4 medium to dark green; 5 dark green; 6 light purple red; 7 medium purple red; 8 dark purple red."), ["morphology"],
   f"UPOV TG/14/10, characteristic 10 (PQ, VG, key (c), stages 71-77), printed p.11; key (c) printed p.26. PDF sha256 {AP_SHA}.", stage="71-77", anatomy="leaf blade",
   co="no candidate found in local CO_370 workbook by leaf-colour search (2026-12-14) — none-found"),
 C("flower-diameter-upov14", "Flower diameter (apple, UPOV TG/14 char. 17)",
   "Flower diameter in grouped UPOV states: very small to very large (UPOV characteristic 17, QN) — grouped classes, not a mm measurement.",
   "Assess flower diameter on second/subsequent flowers at start of anther dehiscence (key (d)) at stages 60-65 into grouped UPOV states 1-5 (TG characteristic 17).",
   "On second or subsequent flowers at start of anther dehiscence (key (d)), assign diameter group (very small 1 to very large 5); record measured diameter alongside where taken.",
   "flowers (second/subsequent, at anther dehiscence) (MG/VG)", ["Key (d) flower basis as printed — terminal/first flowers excluded.", "Grouped ordinal — do not convert to mm without study measurement."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 very small; 2 small; 3 medium; 4 large; 5 very large."), ["morphology", "reproductive"],
   f"UPOV TG/14/10, characteristic 17 (QN, MG/VG, key (d), stages 60-65), printed p.13; key (d) printed p.26. PDF sha256 {AP_SHA}.", stage="60-65 (anther dehiscence)", anatomy="flower",
   co="no candidate found in local CO_370 workbook by flower-diameter search (2026-12-14) — none-found"),
 C("fruit-shape-upov14", "Fruit shape (apple, UPOV TG/14 char. 26)",
   "Fruit shape: flat globose conic, oblate, circular, elliptic, square, oblong, ovate, conic, conic waisted or obconic (UPOV characteristic 26, PQ).",
   "Classify fruit shape on ripe-for-eating fruits (key (e)) at stage 89 into UPOV states 1-10 (TG characteristic 26).",
   "On fruits ripe for eating (key (e), stage 89), classify shape into UPOV states 1-10 as printed.",
   "ripe fruits (VG), excluding study basis per TG design", ["Key (e) ripeness basis as printed — fruit states are variety descriptions at eating ripeness, not harvest measurements (pack unresolved retained)."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "UPOV states: 1 flat globose conic; 2 oblate; 3 circular; 4 elliptic; 5 square; 6 oblong; 7 ovate; 8 conic; 9 conic waisted; 10 obconic."), ["morphology", "quality"],
   f"UPOV TG/14/10, characteristic 26 (PQ, VG, key (e), stage 89), printed p.16; key (e) printed p.26. PDF sha256 {AP_SHA}.", stage="89 (ripe for eating)", anatomy="fruit",
   co="no candidate found in local CO_370 workbook by fruit-shape search (2026-12-14) — none-found (CO_370 fruit size-class counts are incompatible per PACK-HARDEN-002 correction)"),
 C("fruit-ground-colour-upov14", "Fruit ground colour (apple, UPOV TG/14 char. 29)",
   "Fruit ground colour (background colour under over colour): not visible, whitish yellow, yellow, whitish green, yellow green or green (UPOV characteristic 29, PQ).",
   "Classify ground colour on ripe fruits (key (e)) at stage 89 into UPOV states 1-6 (TG characteristic 29).",
   "On ripe-for-eating fruits (key (e)), classify ground (background) colour into UPOV states 1-6, including 'not visible' (1) where over colour covers it.",
   "ripe fruits (VG)", ["Key (f): over colour is a second colour (flush) over ground colour — ground colour 'not visible' is a sourced state, not missing data.", "Distinct from hue/intensity/pattern of over colour (chars. 30-33, deferred)."],
   "nominal", ORD([1, 2, 3, 4, 5, 6], "UPOV states: 1 not visible; 2 whitish yellow; 3 yellow; 4 whitish green; 5 yellow green; 6 green."), ["quality"],
   f"UPOV TG/14/10, characteristic 29 (PQ, VG, key (e), stage 89), printed p.17; keys (e)/(f) printed p.26. PDF sha256 {AP_SHA}.", stage="89 (ripe for eating)", anatomy="fruit (ground colour)",
   co="no candidate found in local CO_370 workbook by ground-colour search (2026-12-14) — none-found"),
 C("fruit-over-colour-area-upov14", "Fruit relative area of over colour (apple, UPOV TG/14 char. 32)",
   "Relative area of over (second/flush) colour on fruit: absent/very small to very large (UPOV characteristic 32, QN).",
   "Assess relative area of over colour on ripe fruits (keys (e),(f)) at stage 89 into UPOV states 1-9 (TG characteristic 32).",
   "On ripe fruits (key (e)), assess the relative area covered by over colour (key (f)) from absent or very small (1) to very large (9).",
   "ripe fruits (VG)", ["Grouped ordinal as printed — do not convert to % cover without study measurement.", "Over colour defined in key (f) as second colour flush over ground colour."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 absent or very small; 2 very small to small; 3 small; 4 small to medium; 5 medium; 6 medium to large; 7 large; 8 large to very large; 9 very large."), ["quality"],
   f"UPOV TG/14/10, characteristic 32 (QN, VG, keys (e),(f), stage 89), printed p.18; keys printed p.26. PDF sha256 {AP_SHA}.", stage="89 (ripe for eating)", anatomy="fruit (over colour)",
   co="no candidate found in local CO_370 workbook by over-colour search (2026-12-14) — none-found"),
 C("fruit-stalk-length-upov14", "Fruit stalk length (apple, UPOV TG/14 char. 39)",
   "Fruit stalk (peduncle) length in grouped UPOV states: very short to very long (UPOV characteristic 39, QN) — grouped classes, not a mm measurement.",
   "Assess stalk length on ripe fruits (key (e)) at stage 89 into grouped UPOV states 1-5 (TG characteristic 39).",
   "On ripe-for-eating fruits (key (e)), assign stalk length group (very short 1 to very long 5); record measured length alongside where taken.",
   "ripe fruits (MG/VG)", ["Grouped ordinal — do not convert to mm without study measurement."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 very short; 2 short; 3 medium; 4 long; 5 very long."), ["morphology"],
   f"UPOV TG/14/10, characteristic 39 (QN, MG/VG, key (e), stage 89), printed p.20; key (e) printed p.26. PDF sha256 {AP_SHA}.", stage="89 (ripe for eating)", anatomy="fruit stalk",
   co="no candidate found in local CO_370 workbook by stalk-length search (2026-12-14) — none-found"),
 C("fruit-flesh-main-colour-upov14", "Fruit flesh main colour (apple, UPOV TG/14 char. 45)",
   "Main colour of flesh: white, greenish, yellowish white, yellowish, orangish, pinkish or reddish (UPOV characteristic 45, PQ).",
   "Classify main flesh colour on ripe fruits (key (e)) at stage 89 into UPOV states 1-7 (TG characteristic 45).",
   "On ripe-for-eating fruits cut to expose flesh (key (e)), classify main flesh colour into UPOV states 1-7.",
   "ripe fruits, cut flesh (VG)", ["Distinct from secondary flesh colour (char. 46) and pinkish distribution (char. 48), both deferred."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7], "UPOV states: 1 white; 2 greenish; 3 yellowish white; 4 yellowish; 5 orangish; 6 pinkish; 7 reddish."), ["quality"],
   f"UPOV TG/14/10, characteristic 45 (PQ, VG, key (e), stage 89), printed p.22; key (e) printed p.26. PDF sha256 {AP_SHA}.", stage="89 (ripe for eating)", anatomy="fruit flesh",
   co="no candidate found in local CO_370 workbook by flesh-colour search (2026-12-14) — none-found"),
 C("time-of-beginning-of-flowering-upov14", "Time of beginning of flowering (apple, UPOV TG/14 char. 49)",
   "Time of beginning of flowering in grouped UPOV timing states: very early to very late (UPOV characteristic 49, QN).",
   "Assess time of beginning of flowering into grouped UPOV states 1-9 (TG characteristic 49, MG/VG).",
   "Record beginning-of-flowering timing state (very early 1 to very late 9) per TG examination; record actual dates alongside where taken.",
   "whole trees/plot (MG/VG timing basis per TG)", ["Grouped ordinal timing notes — underlying dates retained per study if taken; do not convert notes to days.", "See Ad. 49 explanation in TG ch. 8.2 for the beginning-of-flowering criterion as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very early; 2 very early to early; 3 early; 4 early to medium; 5 medium; 6 medium to late; 7 late; 8 late to very late; 9 very late."), ["phenology"],
   f"UPOV TG/14/10, characteristic 49 (QN, MG/VG, (+)), printed p.23; Ad. 49 in Explanations ch. 8.2. PDF sha256 {AP_SHA}.", anatomy="whole tree (flowering)",
   co="no candidate found in local CO_370 workbook by flowering-time search (2026-12-14) — none-found"),
 C("time-for-harvest-upov14", "Time for harvest (apple, UPOV TG/14 char. 50)",
   "Time for harvest (picking ripeness) in grouped UPOV timing states: extremely early to extremely late (UPOV characteristic 50, QN).",
   "Assess time for harvest into grouped UPOV states 1-13 (TG characteristic 50, MG/VG).",
   "Record harvest-time state (extremely early 1 to extremely late 13) per TG examination; record actual dates/basis alongside where taken.",
   "whole trees/plot (MG/VG timing basis per TG)", ["13-state grouped scale as printed (notes 1-13) — encode verbatim; do not convert to days.", "Distinct from time of eating maturity (char. 51, deferred) and beginning of flowering (char. 49, packed here)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], "UPOV states: 1 extremely early; 2 extremely early to very early; 3 very early; 4 very early to early; 5 early; 6 early to medium; 7 medium; 8 medium to late; 9 late; 10 late to very late; 11 very late; 12 very late to extremely late; 13 extremely late."), ["phenology"],
   f"UPOV TG/14/10, characteristic 50 (QN, MG/VG, (+)), printed p.24. PDF sha256 {AP_SHA}.", anatomy="whole tree (harvest)",
   co="no candidate found in local CO_370 workbook by harvest-time search (2026-12-14) — none-found"),
],
# ---------------- strawberry (UPOV TG/22/11; keys: (a) shortly before fruit
# ripening, leaf fully-developed; (b) full flower, not terminal flower,
# remontant first flush; (d) picking ripeness excl. terminal fruits) -------
"strawberry": [
 C("plant-foliage-density-upov22", "Plant foliage density (strawberry, UPOV TG/22 char. 2)",
   "Density of foliage: very sparse to very dense (UPOV characteristic 2, QN).",
   "Assess foliage density shortly before fruit ripening (key (a)) into UPOV states 1-5 (TG characteristic 2).",
   "Shortly before beginning of fruit ripening (key (a)), visually assess foliage density (very sparse 1 to very dense 5).",
   "whole plants (VG), key (a) timing", ["Key (a) timing as printed — record stage per study."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 very sparse; 2 sparse; 3 medium; 4 dense; 5 very dense."), ["morphology"],
   f"UPOV TG/22/11 Strawberry (2023-08-31), characteristic 2 (QN, VG, key (a)), printed p.8; key (a) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="shortly before fruit ripening", anatomy="foliage (whole plant)",
   co="no candidate found in local CO_372 workbook by foliage-density search (2026-12-14; truss-exposure variables are a different concept) — none-found"),
 C("inflorescence-position-upov22", "Inflorescence position relative to foliage (strawberry, UPOV TG/22 char. 4)",
   "Position of inflorescence in relation to foliage: strongly below to strongly above (UPOV characteristic 4, QN).",
   "Assess inflorescence position in full flower (key (b), non-terminal flowers) into UPOV states 1-5 (TG characteristic 4).",
   "In full flower (key (b)), assess inflorescence position relative to foliage (strongly below 1 to strongly above 5).",
   "inflorescences in full flower (VG, key (b))", ["Key (b): not terminal flower; remontant varieties on first flush — record basis per study."],
   "ordinal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 strongly below; 2 slightly below; 3 same level; 4 slightly above; 5 strongly above."), ["morphology", "reproductive"],
   f"UPOV TG/22/11, characteristic 4 (QN, VG, key (b)), printed p.8; key (b) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="full flower", anatomy="inflorescence",
   co="no candidate found in local CO_372 workbook by inflorescence-position search (2026-12-14) — none-found"),
 C("leaf-size-upov22", "Leaf size (strawberry, UPOV TG/22 char. 7)",
   "Leaf size in grouped UPOV states: very small to very large (UPOV characteristic 7, QN) — grouped classes, not a cm measurement.",
   "Assess leaf size on fully developed leaves shortly before fruit ripening (key (a)) into grouped UPOV states 1-9 (TG characteristic 7).",
   "On fully developed leaves (key (a)), assign size group (very small 1 to very large 9); record measured size alongside where taken.",
   "fully developed leaves (MG/VG, key (a))", ["Grouped ordinal — do not convert to cm without study measurement.", "Key (a) leaf basis as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very small; 2 very small to small; 3 small; 4 small to medium; 5 medium; 6 medium to large; 7 large; 8 large to very large; 9 very large."), ["morphology"],
   f"UPOV TG/22/11, characteristic 7 (QN, MG/VG, key (a)), printed p.9; key (a) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="shortly before fruit ripening (fully developed leaves)", anatomy="leaf",
   co="no candidate found in local CO_372 workbook by leaf-size search (2026-12-14) — none-found"),
 C("leaf-upper-colour-upov22", "Leaf colour of upper side (strawberry, UPOV TG/22 char. 8)",
   "Colour of upper leaf side: yellow green, light green, medium green, dark green or blue green (UPOV characteristic 8, PQ).",
   "Classify upper-side leaf colour on fully developed leaves (key (a)) into UPOV states 1-5 (TG characteristic 8).",
   "On fully developed leaves (key (a)), classify upper-side colour (yellow green 1 to blue green 5).",
   "fully developed leaves, upper side (VG)", ["Colour-chart basis per study must be declared.", "Distinct from anthocyanin pigmentation traits (stolon char. 6, stipule char. 18, deferred)."],
   "nominal", ORD([1, 2, 3, 4, 5], "UPOV states: 1 yellow green; 2 light green; 3 medium green; 4 dark green; 5 blue green."), ["morphology"],
   f"UPOV TG/22/11, characteristic 8 (PQ, VG, key (a)), printed p.10; key (a) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="shortly before fruit ripening (fully developed leaves)", anatomy="leaf (upper side)",
   co="no candidate found in local CO_372 workbook by leaf-colour search (2026-12-14) — none-found"),
 C("petiole-length-upov22", "Petiole length (strawberry, UPOV TG/22 char. 16)",
   "Petiole length in grouped UPOV states: very short to very long (UPOV characteristic 16, QN) — grouped classes, not a cm measurement.",
   "Assess petiole length shortly before fruit ripening (key (a)) into grouped UPOV states 1-9 (TG characteristic 16).",
   "At key (a) timing, assign petiole length group (very short 1 to very long 9); record measured length alongside where taken.",
   "petioles (MG/VG, key (a))", ["Grouped ordinal — do not convert to cm without study measurement."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very short; 2 very short to short; 3 short; 4 short to medium; 5 medium; 6 medium to long; 7 long; 8 long to very long; 9 very long."), ["morphology"],
   f"UPOV TG/22/11, characteristic 16 (QN, MG/VG, key (a)), printed p.11; key (a) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="shortly before fruit ripening", anatomy="petiole",
   co="no candidate found in local CO_372 workbook by petiole search (2026-12-14) — none-found"),
 C("flower-diameter-upov22", "Flower diameter (strawberry, UPOV TG/22 char. 19)",
   "Flower diameter in grouped UPOV states: very small to very large (UPOV characteristic 19, QN) — grouped classes, not a cm measurement.",
   "Assess flower diameter in full flower (key (b), non-terminal flowers) into grouped UPOV states 1-9 (TG characteristic 19).",
   "In full flower (key (b)), assign diameter group (very small 1 to very large 9) on non-terminal flowers; record measured diameter alongside where taken.",
   "flowers in full flower, non-terminal (MG/VG, key (b))", ["Grouped ordinal — CO cm-measurement variable (below) is a different variable; do not merge.", "Key (b) flower basis as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very small; 2 very small to small; 3 small; 4 small to medium; 5 medium; 6 medium to large; 7 large; 8 large to very large; 9 very large."), ["morphology", "reproductive"],
   f"UPOV TG/22/11, characteristic 19 (QN, MG/VG, key (b)), printed p.12; key (b) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="full flower", anatomy="flower",
   co="`CO_372:0000175` FLDIA_1-9 UPOV scale (trait CO_372:0000222 Flower diameter) — candidate for the grouped UPOV variable; CO_372:0000174 cm measurement is a different (continuous) variable — do not merge"),
 C("fruit-shape-upov22", "Fruit shape (strawberry, UPOV TG/22 char. 28)",
   "Fruit shape: reniform, conic, cordate, ovate, oblong, rhombic, oblate, circular or wedged (UPOV characteristic 28, PQ).",
   "Classify fruit shape at picking ripeness excluding terminal fruits (key (d)) into UPOV states 1-9 (TG characteristic 28).",
   "At picking ripeness (key (d), terminal fruits excluded), classify shape into UPOV states 1-9 as printed.",
   "fruits at picking ripeness, terminal excluded (VG, key (d))", ["Key (d) basis as printed — record basis per study.", "Distinct from packed fruit length/width ratio (char. 26) and fruit size (char. 27)."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 reniform; 2 conic; 3 cordate; 4 ovate; 5 oblong; 6 rhombic; 7 oblate; 8 circular; 9 wedged."), ["morphology", "quality"],
   f"UPOV TG/22/11, characteristic 28 (PQ, VG, key (d)), printed p.15; key (d) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="picking ripeness", anatomy="fruit",
   co="`CO_372:0000163` FRSHAPE UPOV 1-9 scale (trait CO_372:0000010 Fruit shape) — candidate; CO_372:0000009 (RB 1-9) is a different scale variant and CO_372:0000162 is shape UNIFORMITY — do not merge"),
 C("fruit-colour-upov22", "Fruit colour (strawberry, UPOV TG/22 char. 32)",
   "Fruit colour: pinkish white through orange/red grades to blackish red (UPOV characteristic 32, PQ).",
   "Classify fruit colour at picking ripeness (key (d)) into UPOV states 1-10 (TG characteristic 32).",
   "At picking ripeness (key (d)), classify fruit colour (pinkish white 1 to blackish red 10) as printed.",
   "fruits at picking ripeness (VG, key (d))", ["External/skin colour of fruit as printed — distinct from achene colour (char. 35) and flesh colour (char. 40), packed separately here."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "UPOV states: 1 pinkish white; 2 yellowish white; 3 light orange; 4 medium orange; 5 orange red; 6 pink; 7 light red; 8 medium red; 9 dark red; 10 blackish red."), ["quality"],
   f"UPOV TG/22/11, characteristic 32 (PQ, VG, key (d)), printed p.16; key (d) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="picking ripeness", anatomy="fruit",
   co="`CO_372:0000133` SKINCOL 1-10 UPOV scale (trait CO_372:0000030 Skin color) — candidate related; CO_372:0000029 (1-9) is a different scale variant — compare state lists before any verdict"),
 C("fruit-achene-colour-upov22", "Fruit achene colour (strawberry, UPOV TG/22 char. 35)",
   "Colour of achenes: greenish, yellow or red (UPOV characteristic 35, PQ).",
   "Classify achene colour at picking ripeness (key (d)) into UPOV states 1-3 (TG characteristic 35).",
   "At picking ripeness (key (d)), classify achene colour as greenish (1), yellow (2) or red (3).",
   "achenes on ripe fruits (VG, key (d))", ["Three-state scale as printed — encode verbatim. Distinct from achene position/density (chars. 34/36, deferred)."],
   "nominal", ORD([1, 2, 3], "UPOV states: 1 greenish; 2 yellow; 3 red."), ["quality"],
   f"UPOV TG/22/11, characteristic 35 (PQ, VG, key (d)), printed p.17; key (d) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="picking ripeness", anatomy="fruit achenes",
   co="`CO_372:0000192` ACHENECOL 1-3 UPOV scale (trait CO_372:0000057 Achene color) — candidate; CO_372:0000056 (1-9) is a different scale variant — do not merge"),
 C("fruit-flesh-colour-upov22", "Fruit flesh colour (strawberry, UPOV TG/22 char. 40)",
   "Colour of flesh: whitish, light pink, orange red, light red, medium red or dark red (UPOV characteristic 40, PQ).",
   "Classify flesh colour at picking ripeness (key (d)) into UPOV states 1-6 (TG characteristic 40).",
   "At picking ripeness (key (d)), cut fruit and classify flesh colour (whitish 1 to dark red 6).",
   "ripe fruits, cut flesh (VG, key (d))", ["Internal flesh colour — distinct from external fruit colour (char. 32) and core colour (char. 41, deferred)."],
   "nominal", ORD([1, 2, 3, 4, 5, 6], "UPOV states: 1 whitish; 2 light pink; 3 orange red; 4 light red; 5 medium red; 6 dark red."), ["quality"],
   f"UPOV TG/22/11, characteristic 40 (PQ, VG, key (d)), printed p.18; key (d) in Explanations 8.1. PDF sha256 {ST_SHA}.", stage="picking ripeness", anatomy="fruit flesh",
   co="`CO_372:0000037` FRFLCOL 1-9 scale (trait CO_372:0000038 Fruit flesh color) — candidate related; CO 1-9 scale vs UPOV 1-6 states must be compared state-by-state"),
 C("time-of-beginning-of-flowering-upov22", "Time of beginning of flowering (strawberry, UPOV TG/22 char. 42)",
   "Time of beginning of flowering in grouped UPOV timing states: very early to very late (UPOV characteristic 42, QN).",
   "Assess time of beginning of flowering into grouped UPOV states 1-9 (TG characteristic 42, MG).",
   "Record beginning-of-flowering timing state (very early 1 to very late 9) per TG examination; record actual dates alongside where taken.",
   "whole plants/plot (MG timing basis per TG)", ["Grouped ordinal notes — do not convert to days/dates without study records.", "See Ad. 42 explanation in TG ch. 8.2 for criterion as printed."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very early; 2 very early to early; 3 early; 4 early to medium; 5 medium; 6 medium to late; 7 late; 8 late to very late; 9 very late."), ["phenology"],
   f"UPOV TG/22/11, characteristic 42 (QN, MG, (+)), printed p.18; Ad. 42 in Explanations ch. 8.2. PDF sha256 {ST_SHA}.", anatomy="whole plant (flowering)",
   co="`CO_372:0000177` FLDATE1REL 1-9 UPOV scale (trait CO_372:0000224 Flower date first relative) — candidate related (relative UPOV timing); date variables CO_372:0000178/0000376 are different scale kinds — do not merge"),
 C("time-of-beginning-of-fruit-ripening-upov22", "Time of beginning of fruit ripening (strawberry, UPOV TG/22 char. 43)",
   "Time of beginning of fruit ripening in grouped UPOV timing states: very early to very late (UPOV characteristic 43, QN).",
   "Assess time of beginning of fruit ripening into grouped UPOV states 1-9 (TG characteristic 43, MG).",
   "Record beginning-of-ripening timing state (very early 1 to very late 9) per TG examination; record actual dates alongside where taken.",
   "whole plants/plot (MG timing basis per TG)", ["Grouped ordinal notes only — do not convert to days.", "Picks up the phenology arc after packed chars. 26/27 (fruit descriptors) and char. 42 (flowering, packed here)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "UPOV states: 1 very early; 2 very early to early; 3 early; 4 early to medium; 5 medium; 6 medium to late; 7 late; 8 late to very late; 9 very late."), ["phenology"],
   f"UPOV TG/22/11, characteristic 43 (QN, MG, (+)), printed p.19; Ad. 43 in Explanations ch. 8.2. PDF sha256 {ST_SHA}.", anatomy="whole plant (fruit ripening)",
   co="no direct candidate in local CO_372 workbook by ripening-time search (2026-12-14; CO_372:0000378 fruit-ripening RATIO trait is a different measurand) — none-found for the UPOV timing notes"),
],
# ---------------- banana (key descriptors 2010, 1996 numbering) ------------
"banana": [
 C("peduncle-hairiness-2010", "Peduncle hairiness (banana, key descriptors)",
   "Peduncle hairiness: hairless, slightly hairy, very hairy with short hairs (velvet touch), or very hairy with long hairs (>2 mm).",
   "Classify peduncle hairiness into source states 1-4 (descriptor 6.4.5).",
   "Classify peduncle hairiness as hairless (1), slightly hairy (2), very hairy short hairs like velvet touch (3), or very hairy long hairs >2 mm (4).",
   "peduncles (sample count per study)", ["Hair-length threshold >2 mm is source-prescribed for state 4 — record basis per study.", "Genus Musa spp. scope retained (banana/plantain as in source)."],
   "ordinal", ORD([1, 2, 3, 4], "Source states: 1 hairless; 2 slightly hairy; 3 very hairy, short hairs (similar to velvet touch); 4 very hairy, long hairs (>2 mm)."), ["morphology"],
   f"Key access and utilization descriptors for banana (2010, based on IPGRI/CIRAD/INIBAP 1996), descriptor 6.4.5, printed p.1. PDF sha256 {BA_SHA}.", anatomy="peduncle",
   co="no candidate found in local CO_325 workbook by peduncle-hairiness/hairiness search (2026-12-14; peduncle hits are height/weight variables) — none-found"),
 C("bunch-position-2010", "Bunch position (banana, key descriptors)",
   "Bunch position/attitude: hanging vertically, slightly angled, hanging at 45 degrees, horizontal or erect.",
   "Classify bunch position into source states 1-5 (descriptor 6.4.6).",
   "Classify bunch position as hanging vertically (1), slightly angled (2), hanging at angle 45 degrees (3), horizontal (4) or erect (5).",
   "bunches (sample count per study)", ["Angle state 3 is 45 degrees as printed — record basis per study.", "Distinct from bunch shape (6.4.7) — position vs form; do not merge."],
   "ordinal", ORD([1, 2, 3, 4, 5], "Source states: 1 hanging vertically; 2 slightly angled; 3 hanging at angle 45 degrees; 4 horizontal; 5 erect."), ["morphology"],
   f"Key descriptors for banana (2010), descriptor 6.4.6, printed p.1. PDF sha256 {BA_SHA}.", anatomy="bunch",
   co="`CO_325:0000439` BnchPst_Estm_1to5 (trait CO_325:0000438 Bunch position) — candidate exact pending review; confirm CO state meanings match key 1-5"),
 C("bunch-shape-2010", "Bunch shape (banana, key descriptors)",
   "Bunch shape: cylindrical forms, truncated cone, asymmetric/curved-axis or spiral variants.",
   "Classify bunch shape into source states 1-6 (descriptor 6.4.7).",
   "Classify bunch shape (cylindrical length >= twice diameter 1; truncated cone 2; asymmetric nearly straight axis 3; curved axis 4; spiral 5; cylindrical length < twice diameter 6) as printed.",
   "bunches (sample count per study)", ["Length/diameter ratio threshold (twice diameter) is source-prescribed for cylindrical states — record measured ratio basis per study where taken."],
   "nominal", ORD([1, 2, 3, 4, 5, 6], "Source states: 1 cylindrical with bunch length >= twice its diameter; 2 truncated cone shape; 3 asymmetric - bunch axis nearly straight; 4 with a curve in the bunch axis; 5 spiral; 6 cylindrical with bunch length < twice its diameter."), ["morphology"],
   f"Key descriptors for banana (2010), descriptor 6.4.7, printed p.2. PDF sha256 {BA_SHA}.", anatomy="bunch",
   co="`CO_325:0000441` BnchShp_Estm_1to5 (trait CO_325:0000440 Bunch shape; 1to5 scale) — candidate related; CO 5-category scale vs key 6 states (two cylindrical ratio classes) must be compared state-by-state"),
 C("fruits-on-second-hand-2010", "Number of fruits on second hand, grouped (banana, key descriptors)",
   "Grouped fruit count on the second hand: <=12, 13-16 or >=17 fruits — grouped classes as given, not a raw count.",
   "Count fruits on the second hand and assign the grouped source class (descriptor 6.7.2).",
   "Count fruits on the second hand and assign grouped state (1 <=12; 2 13-16; 3 >=17); record raw count alongside where taken.",
   "second hand of bunch (basis per study)", ["Grouped classes encoded as given — raw count is a different variable (cf. CO mid-hand count, different hand).", "Second-hand identification per source descriptor — record counting rule per study."],
   "ordinal", ORD([1, 2, 3], "Source states: 1 <=12; 2 13-16; 3 >=17 (fruits on second hand, grouped)."), ["yield-components"],
   f"Key descriptors for banana (2010), descriptor 6.7.2, printed p.2. PDF sha256 {BA_SHA}.", anatomy="bunch (second hand)",
   co="no direct candidate: CO_325:0000481 is fruits on the MID hand (different hand) and CO_325:0000325 is average fingers per hand — related only, do not merge with the second-hand grouped class"),
 C("general-fruit-shape-2010", "General fruit shape (banana, key descriptors)",
   "General fruit shape: rounded, slender, gourd shaped, or other.",
   "Classify general fruit shape into source states 1-3 (plus 99 other) (descriptor 6.7.4b).",
   "Classify general fruit shape as rounded (1; length and breadth almost equal), slender (2; length > six times breadth), gourd shaped (3; length <= six times breadth); record other under 99 in Notes.",
   "fruits (sample count per study)", ["Length/breadth ratio thresholds are source-prescribed (six times) — record measured ratio basis per study where taken.", "Distinct from fruit apex (6.7.6) and curve-shape variables — do not merge."],
   "nominal", ORD([1, 2, 3, 99], "Source states: 1 rounded (length and breadth almost equal); 2 slender (length > six times breadth); 3 gourd shaped (length <= six times breadth); 99 other (specify in Notes)."), ["morphology", "quality"],
   f"Key descriptors for banana (2010), descriptor 6.7.4b, printed p.2. PDF sha256 {BA_SHA}.", anatomy="fruit",
   co="CO_325:0000486/0000487 are fruit CURVE shape (trait CO_325:0000485) — related only, different attribute (curve vs general outline/ratio classes); no general-shape candidate asserted from those variables"),
 C("fruit-apex-2010", "Fruit apex (banana, key descriptors)",
   "Fruit apex form: pointed, lengthily pointed, blunt-tipped, bottle-necked or rounded.",
   "Classify fruit apex into source states 1-5 (descriptor 6.7.6).",
   "Classify fruit apex as pointed (1), lengthily pointed (2), blunt-tipped (3), bottle-necked (4) or rounded (5) as printed.",
   "fruits (sample count per study)", ["Apex state wording ('lengthily pointed') as printed in source — paraphrased verbatim in scale description."],
   "nominal", ORD([1, 2, 3, 4, 5], "Source states: 1 pointed; 2 lengthily pointed; 3 blunt-tipped; 4 bottle-necked; 5 rounded."), ["morphology"],
   f"Key descriptors for banana (2010), descriptor 6.7.6, printed p.2. PDF sha256 {BA_SHA}.", anatomy="fruit apex",
   co="`CO_325:0000489` FrtApxPt_Est_1to5 (trait CO_325:0000488 Fruit apex point) — candidate exact pending review; confirm state meanings match key 1-5"),
 C("floral-relicts-at-apex-2010", "Remains of flower relicts at fruit apex (banana, key descriptors)",
   "Flower remains at fruit apex: none, persistent style, prominent style base, or persistent style and staminode.",
   "Classify remains of flower relicts at fruit apex into source states 1-4 (descriptor 6.7.7).",
   "Classify apex relicts as without any floral relicts (1), persistent style (2), base of style prominent (3), or persistent style and staminode (4).",
   "fruits (sample count per study)", ["Distinct from fruit apex FORM (6.7.6) — relicts present/absent structure vs apex shape; record both per source structure."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 without any floral relicts; 2 persistent style; 3 base of the style prominent; 4 persistent style and staminode."), ["morphology", "quality"],
   f"Key descriptors for banana (2010), descriptor 6.7.7, printed p.2. PDF sha256 {BA_SHA}.", anatomy="fruit apex (floral relicts)",
   co="`CO_325:0000491` FrtApxFlwRlt_Est_1to4 (trait CO_325:0000490 Remains of flower relicts at fruit apex) — candidate; 1to3 variant CO_325:0000492 is a coarser scale — prefer 1to4 alignment check"),
 C("predominant-taste-2010", "Predominant taste (banana, key descriptors)",
   "Predominant taste: astringent, mild/tasteless, sweet, sugary, sweet-and-acidic, or other.",
   "Classify predominant taste into source states 1-5 (plus 99 other) (descriptor 6.7.22).",
   "Classify predominant taste as astringent like cooking banana (1), mild/slightly tasty or tasteless (2), sweet like Cavendish (3), sugary like Pisang Mas (4), or sweet and acidic apple-like (5); record other under 99.",
   "fruits (tasting basis/sample per study)", ["Tasting-panel basis, ripeness stage and sample size are not prescribed in key booklet — declare per study; do not pool ripeness stages.", "Example cultivar names in source states (Cavendish, Pisang Mas) are varietal references in the source text, not scoring rules."],
   "nominal", ORD([1, 2, 3, 4, 5, 99], "Source states: 1 astringent (like cooking banana); 2 mild, slightly tasty or tasteless; 3 sweet (like Cavendish); 4 sugary (like 'Pisang Mas'); 5 sweet and acidic (apple like); 99 other (specify in Notes)."), ["quality"],
   f"Key descriptors for banana (2010), descriptor 6.7.22, printed p.2. PDF sha256 {BA_SHA}.", anatomy="fruit (pulp taste)",
   co="no candidate asserted: CO_325 pulp-taste variables (smashed/unsmashed acceptability scores, sweetness/sourness scales) measure acceptability/chemistry-style attributes, not the key predominant-taste classes — related only (2026-12-14)"),
 C("number-of-hands-2010", "Number of hands (banana, key descriptors)",
   "Number of hands per bunch (count).",
   "Count hands per bunch (descriptor 7.10).",
   "Count the number of hands on the bunch and record the count.",
   "individual bunches (basis per study)", ["Source gives descriptor name/number only (no sampling/unit detail in key booklet) — bunch basis (primary/mattoon crop, plant count) must be declared per study.", "Raw count here — distinct from packed bunch weight and from grouped fruits-on-second-hand (packed here separately)."],
   "integer", {"description": "Number of hands per bunch (minimum 0); count as recorded per study basis.", "minimum": 0}, ["yield-components"],
   f"Key descriptors for banana (2010), descriptor 7.10, printed p.3. PDF sha256 {BA_SHA}.", unit="hands per bunch", anatomy="bunch (hands)",
   co="`CO_325:0000170` BnchHndNum_Ct_Hnd (trait CO_325:0000036 Number of hands in bunch; count) and CO_325:0000479 whole-bunch variant — candidates; confirm hand-counting rule (incl. incomplete hands) in CO method text"),
],
# ---------------- grape (IPGRI Descriptors for Grapevine 1997) -------------
"grape": [
 C("young-shoot-tip-form-1997", "Young shoot tip form (grapevine, IPGRI descriptors)",
   "Form of young shoot tip: closed to fully open (descriptor 6.1.1, BBCH 53-69).",
   "Classify young shoot tip form into source states 1-5 (descriptor 6.1.1, stages 53-69; observations on 10 plants/parts per manual preamble).",
   "At BBCH 53-69, classify shoot tip form as closed (1), slightly open (2), half-open (3), wide open (4) or fully open (5), per Fig. 3.",
   "young shoot tips, 10 plants/parts (manual preamble), BBCH 53-69", ["Stage window [53-69] and 10-plant preamble are source-prescribed — record per study.", "Figure-based states (Fig. 3) — record figure basis."],
   "ordinal", ORD([1, 2, 3, 4, 5], "Source states: 1 closed; 2 slightly open; 3 half-open; 4 wide open; 5 fully open."), ["morphology"],
   f"Descriptors for Grapevine (IPGRI/UPOV/OIV 1997), characterization descriptor 6.1.1 [53-69], printed p.21. PDF sha256 {GR_SHA}.", stage="BBCH 53-69", anatomy="young shoot tip",
   co="no candidate found in local CO_356 workbook by tip-form search (2026-12-14) — none-found"),
 C("young-shoot-tip-anthocyanin-1997", "Young shoot tip anthocyanin colouration (grapevine, IPGRI descriptors)",
   "Anthocyanin colouration of young shoot tip: absent to very strong (descriptor 6.1.2, BBCH 53-69).",
   "Score anthocyanin colouration of shoot tip into source states 0, 1, 3, 5, 7, 9 (descriptor 6.1.2).",
   "At BBCH 53-69, score tip anthocyanin as absent (0), very weak (1), weak (3), medium (5), strong (7) or very strong (9).",
   "young shoot tips, 10 plants/parts, BBCH 53-69", ["Grouped notes as printed — do not invent intermediate grades."],
   "ordinal", ORD([0, 1, 3, 5, 7, 9], "Source states: 0 absent; 1 very weak; 3 weak; 5 medium; 7 strong; 9 very strong."), ["morphology"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.1.2 [53-69], printed p.22. PDF sha256 {GR_SHA}.", stage="BBCH 53-69", anatomy="young shoot tip",
   co="no candidate found in local CO_356 workbook by tip-anthocyanin search (2026-12-14) — none-found"),
 C("shoot-attitude-1997", "Shoot attitude (grapevine, IPGRI descriptors)",
   "Shoot attitude (habit) before tying: erect to drooping (descriptor 6.1.5, BBCH 60-69).",
   "Classify shoot attitude before tying into source states 1, 3, 5, 7, 9 (descriptor 6.1.5).",
   "Before tying at BBCH 60-69, classify shoot attitude as erect (1), semi-erect (3), horizontal (5), semi-drooping (7) or drooping (9), per Fig. 4.",
   "shoots before tying, 10 plants/parts, BBCH 60-69; shoot observations in middle third per manual preamble", ["Before-tying condition and stage window are source-prescribed — record training/tying status per study."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 erect; 3 semi-erect; 5 horizontal; 7 semi-drooping; 9 drooping."), ["morphology"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.1.5 [60-69], printed p.22. PDF sha256 {GR_SHA}.", stage="BBCH 60-69, before tying", anatomy="shoot",
   co="no candidate found in local CO_356 workbook by shoot-attitude search (2026-12-14) — none-found"),
 C("young-leaf-upper-colour-1997", "Young leaf upper surface colour (grapevine, IPGRI descriptors)",
   "Colour of upper surface of young (first 4 distal unfolded) leaves: green to reddish variants, or other (descriptor 6.1.16, BBCH 53-69).",
   "Classify young-leaf upper-surface colour into source states 1-7 (plus 99 other) on first 4 distal unfolded leaves (descriptor 6.1.16).",
   "Recorded on the first 4 distal unfolded leaves at BBCH 53-69, classify upper-surface colour (green 1 to reddish 7; other = 99 in descriptor 6.3 Notes) per Fig. 6.",
   "young leaves (first 4 distal unfolded), BBCH 53-69", ["Leaf-selection rule is source-prescribed — record leaves sampled per study.", "Distinct from mature-leaf colour traits — do not merge stages."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 99], "Source states: 1 green; 2 green with bronze spots; 3 yellow; 4 yellow with bronze spots; 5 copper yellow; 6 copper; 7 reddish; 99 other (specify in descriptor 6.3 Notes)."), ["morphology"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.1.16 [53-69], printed p.25. PDF sha256 {GR_SHA}.", stage="BBCH 53-69", anatomy="young leaf (upper surface)",
   co="no candidate found in local CO_356 workbook by young-leaf-colour search (2026-12-14) — none-found"),
 C("mature-leaf-blade-size-1997", "Mature leaf blade size (grapevine, IPGRI descriptors)",
   "Size of mature leaf blade: very small to very large, recorded on mature leaves above the cluster in the medium third of the shoot (descriptor 6.1.21, BBCH 75-81).",
   "Score mature-leaf blade size into source states 1, 3, 5, 7, 9 on leaves above the cluster in the medium third (descriptor 6.1.21).",
   "At BBCH 75-81, score blade size (very small 1 to very large 9) on mature leaves above the cluster within the medium third of the shoot.",
   "mature leaves above cluster, medium third of shoot, BBCH 75-81 (10-plant preamble)", ["Leaf position/stage are source-prescribed (manual preamble: mature leaves on middle third just above raceme) — record per study.", "Grouped notes — underlying cm measurement not the primary scale."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very small; 3 small; 5 medium; 7 large; 9 very large."), ["morphology"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.1.21 [75-81], printed p.26. PDF sha256 {GR_SHA}.", stage="BBCH 75-81", anatomy="mature leaf blade",
   co="no blade-size candidate asserted: CO_356:1000147 (MORPHO_OIV_077) is size of TEETH in relation to blade size, a different trait (2026-12-14) — none-found for blade size itself"),
 C("mature-leaf-blade-shape-1997", "Mature leaf blade shape (grapevine, IPGRI descriptors)",
   "Shape of mature leaf blade: cordate, wedge-shaped, pentagonal, circular, reniform or other (descriptor 6.1.22, BBCH 75-81).",
   "Classify mature-leaf blade shape into source states 1-5 (plus 99 other) per Fig. 7 (descriptor 6.1.22).",
   "At BBCH 75-81 on mature leaves (medium third, above cluster), classify blade shape as cordate (1), wedge-shaped (2), pentagonal (3), circular (4), reniform (5); record other under 99.",
   "mature leaves, medium third above cluster, BBCH 75-81", ["Figure-based states (Fig. 7) — record leaf basis per study.", "Distinct from lobe number (6.1.23, deferred) — overall outline vs sinus/lobe count."],
   "nominal", ORD([1, 2, 3, 4, 5, 99], "Source states: 1 cordate; 2 wedge-shaped; 3 pentagonal; 4 circular; 5 reniform; 99 other (specify in descriptor 6.3 Notes)."), ["morphology"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.1.22 [75-81] + Fig. 7, printed p.26. PDF sha256 {GR_SHA}.", stage="BBCH 75-81", anatomy="mature leaf blade",
   co="no candidate found in local CO_356 workbook by blade-shape search (2026-12-14) — none-found"),
 C("berry-shape-1997", "Berry shape (grapevine, IPGRI descriptors)",
   "Berry shape: oblong, narrow elliptic, elliptic, round, oblate, ovate, obtuse-ovate, obovate or arched (descriptor 6.2.6, stage 89).",
   "Classify berry shape into source states 1-9 per Fig. 19 at stage 89 (descriptor 6.2.6).",
   "At stage 89, classify berry shape (oblong 1 to arched 9) per source definitions/Fig. 19.",
   "berries at stage 89 (basis per manual preamble: 10 plants/parts)", ["Figure-based states — record figure basis per study.", "Distinct from packed berry SIZE (6.2.5, grouped) — shape vs size."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "Source states: 1 oblong; 2 narrow elliptic; 3 elliptic; 4 round; 5 oblate; 6 ovate; 7 obtuse-ovate; 8 obovate; 9 arched."), ["morphology", "quality"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.2.6 [89] + Fig. 19, printed p.36. PDF sha256 {GR_SHA}.", stage="89", anatomy="berry",
   co="`CO_356:1000029` MORPHO_OIV_223 (trait CO_356:2000016 Berry: shape; scale S1_10) — candidate related; CO 1-10 scale vs key 1-9 states must be compared state-by-state"),
 C("berry-skin-colour-1997", "Berry skin colour without bloom (grapevine, IPGRI descriptors)",
   "Berry skin colour (without bloom), light-dependent on sun-exposed berries: green-yellow to blue-black, or other (descriptor 6.2.8, stage 89).",
   "Classify berry skin colour (bloom excluded, sun-exposed berries) into source states 1-6 (plus 99 other) at stage 89 (descriptor 6.2.8).",
   "At stage 89, on berries exposed directly to sun, classify skin colour (bloom removed/not counted) as green-yellow (1), rose (2), red (3), red-grey (4), dark red-violet (5) or blue-black (6); record other under 99.",
   "sun-exposed berries at stage 89, bloom excluded", ["Light-dependence and bloom exclusion are source-prescribed — record exposure/bloom handling per study; shaded-berry colours are a different observation.", "Distinct from flesh anthocyanin (6.2.9, deferred)."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 99], "Source states: 1 green-yellow; 2 rose; 3 red; 4 red-grey; 5 dark red-violet; 6 blue-black; 99 other (specify in descriptor 6.3 Notes)."), ["quality"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.2.8 [89] (light-dependent, sun-exposed berries), printed p.36. PDF sha256 {GR_SHA}.", stage="89", anatomy="berry skin",
   co="no candidate found in local CO_356 workbook by skin-colour search (2026-12-14) — none-found"),
 C("berry-particular-flavour-1997", "Berry particular flavour (grapevine, IPGRI descriptors)",
   "Particular flavour of berry: none, muscat, foxy, or other special flavour (descriptor 6.2.12, stage 89).",
   "Classify particular flavour into source states 0, 1, 2 (plus 99 other special flavour) at stage 89 (descriptor 6.2.12).",
   "At stage 89, classify particular flavour as none (0), muscat (1), foxy (2), or other special flavour (99).",
   "berries at stage 89 (tasting basis per study)", ["Tasting basis/sample not prescribed beyond descriptor — declare per study.", "States as printed include 99 other special flavour with its own OIV/UPOV code in source — encoded as 99."],
   "nominal", ORD([0, 1, 2, 99], "Source states: 0 none; 1 muscat; 2 foxy; 99 other special flavour."), ["quality"],
   f"IPGRI Descriptors for Grapevine (1997), characterization descriptor 6.2.12 [89], printed p.37. PDF sha256 {GR_SHA}.", stage="89", anatomy="berry",
   co="no candidate found in local CO_356 workbook by flavour search (2026-12-14) — none-found"),
 C("time-of-bud-burst-1997", "Time of bud burst (grapevine, IPGRI descriptors, fruit varieties)",
   "Time of bud burst for fruit-production varieties: very early to very late (evaluation descriptor 7.1.1, BBCH 5-9).",
   "Score time of bud burst into source states 1, 3, 5, 7, 9 at BBCH 5-9 for fruit varieties (evaluation descriptor 7.1.1).",
   "At BBCH 5-9, score bud-burst timing (very early 1 to very late 9) for varieties grown for fruit production.",
   "whole vines at bud burst, BBCH 5-9", ["Fruit-variety scope is source-prescribed (descriptor 7.1.1; non-fruit descriptor 7.1.2 is a parallel descriptor not encoded) — record variety use/scope per study; do not pool uses without labelling.", "Grouped timing notes — record actual dates alongside where taken."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very early; 3 early; 5 medium; 7 late; 9 very late."), ["phenology"],
   f"IPGRI Descriptors for Grapevine (1997), evaluation descriptor 7.1.1 [5-9] (only varieties for fruit production), printed p.39. PDF sha256 {GR_SHA}.", stage="BBCH 5-9 (bud burst)", anatomy="whole vine (buds)",
   co="`CO_356:1000226` BUDB_OIV (trait CO_356:2000000 Budbreak; S1_9_by2) — candidate related; confirm fruit-variety scope and BBCH window in CO method text"),
 C("time-of-berry-ripening-veraison-1997", "Time of berry ripening (veraison) (grapevine, IPGRI descriptors)",
   "Time of berry ripening (veraison): very early to very late, defined by ~3-4% berry dry matter / acid maximum passed / ~50% berries softening and colouring (evaluation descriptor 7.1.4, stage 81).",
   "Score veraison timing into source states 1, 3, 5, 7, 9 at stage 81 (evaluation descriptor 7.1.4).",
   "At stage 81 (veraison: about 50% of berries start getting soft and changing colour, if any; dry matter about 3-4%, acid maximum passed), score timing very early (1) to very late (9).",
   "whole vines/berries at veraison (stage 81)", ["Veraison criterion is source-defined (softening/colour change, dry-matter/acid context) — record criterion applied per study.", "Grouped timing notes — record dates alongside where taken."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very early; 3 early; 5 medium; 7 late; 9 very late. Veraison definition as in descriptor text (stage 81)."), ["phenology"],
   f"IPGRI Descriptors for Grapevine (1997), evaluation descriptor 7.1.4 [81] (veraison definition in descriptor text), printed p.39. PDF sha256 {GR_SHA}.", stage="81 (veraison)", anatomy="berry / whole vine",
   co="`CO_356:1000227` VER_OIV (trait CO_356:2000002 Veraison; S1_9_by2) — candidate related; CO_356:1000006 relative-week variant is a different scale — prefer OIV alignment check"),
 C("single-berry-weight-1997", "Single berry weight, grouped (grapevine, IPGRI descriptors)",
   "Mean single-berry weight in grouped source classes (very low <1 g to very high >12 g), from 100 berries from central bunch parts of 10 bunches (evaluation descriptor 7.1.15, stage 89).",
   "Compute mean berry weight from 100 berries from central parts of 10 bunches and assign grouped source state (evaluation descriptor 7.1.15).",
   "At stage 89, weigh 100 berries taken from central part of bunch of 10 bunches, compute mean, and assign grouped state as printed (1 very low <1 g; 3 low 1.7-2.3 g; 5 medium 3-5 g; 7 high 7-9 g; 9 very high >12 g); record measured mean alongside.",
   "100 berries from central bunch parts, 10 bunches, stage 89", ["Grouped classes as printed (gaps between printed gram ranges retained verbatim — do not interpolate); record measured mean g alongside group.", "Distinct from packed berry SIZE (6.2.5 visual grouped) — weight measurement/grouping vs size class."],
   "ordinal", ORD([1, 3, 5, 7, 9], "Source states: 1 very low (<1 g); 3 low (1.7-2.3 g); 5 medium (3-5 g); 7 high (7-9 g); 9 very high (>12 g) — mean of 100 berries from central bunch parts of 10 bunches."), ["quality", "yield-components"],
   f"IPGRI Descriptors for Grapevine (1997), evaluation descriptor 7.1.15 [89] (mean of 100 berries, central bunch parts, 10 bunches), printed p.42. PDF sha256 {GR_SHA}.", stage="89", anatomy="berry",
   co="`CO_356:1000030` SBER_W_OIV (trait CO_356:2000144 Single berry weight; S1_9_by2) — candidate related; confirm 100-berry/10-bunch basis and grouped ranges in CO method text"),
],
# ---------------- blueberry (CO_371 TD v1.0 is the source itself) ----------
"blueberry": [
 C("bud-size-uniformity-td", "Bud size uniformity (blueberry, CO_371 TD v1.0)",
   "Uniformity of flower bud size on a 1-5 scale (buds uniformly sized to substantial size difference) (CO_371:0000007 BUDSZ).",
   "Visually survey bud-size uniformity on the TD 1-5 scale (CO_371:0000007, method CO_371:0000368).",
   "Visually survey flower bud size uniformity and assign TD state 1 (uniformly sized buds) to 5 (substantial difference between smallest and largest buds).",
   "flower buds (visual survey; sample per TD context)", ["TD scale categories as printed in TD row — encoded verbatim.", "Source is the CO_371 TD itself; crosswalk cites the source variable row (identity noted)."],
   "ordinal", ORD([1, 2, 3, 4, 5], "TD categories: 1 uniformly sized buds; 2 80% uniformly sized buds; 3 50% uniformly sized buds; 4 20% uniformly sized buds; 5 substantial difference between smallest and largest buds."), ["morphology"],
   f"{BL_TAG}, variable CO_371:0000007 BUDSZ (trait CO_371:0000185 Bud size; method CO_371:0000368 Uniformity of bud size; scale CO_371:0000530 1-5 bud size scale). File sha256 {BL_SHA}.", anatomy="flower bud",
   co="source variable itself: CO_371:0000007 BUDSZ (pack definition paraphrases this TD row; no external mapping claimed)"),
 C("flower-colour-td", "Flower colour (blueberry, CO_371 TD v1.0)",
   "Observed colour of blooms on the TD 0-9 colour scale (CO_371:0000001 FC).",
   "Record flower colour using the available list on the TD 0-9 colour scale (CO_371:0000001, method CO_371:0000432).",
   "Record observed bloom colour from the available list (TD method description) on the 0-9 colour scale.",
   "blooms/flowers (visual observation; basis per TD context)", ["TD row lists scale class nominal 0-9 but does NOT enumerate category meanings in the TD file — meanings MUST be verified from the TD colour list before use; only the sourced 0-9 range is encoded here.", "Source is the CO_371 TD itself (identity noted in crosswalk)."],
   "nominal", ORD([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "TD 0-9 color scale (scale CO_371:0000523, nominal). Category meanings are not listed in the TD row — see method assumptions; do not invent colour names per code."), ["morphology", "reproductive"],
   f"{BL_TAG}, variable CO_371:0000001 FC (trait CO_371:0000179 Flower color; method CO_371:0000432 Observed color of blooms; scale CO_371:0000523 0-9 color scale). File sha256 {BL_SHA}.", anatomy="flower (bloom)",
   co="source variable itself: CO_371:0000001 FC (identity noted; category list verification pending as flagged in record)"),
 C("fruit-bloom-amount-td", "Fruit bloom amount (blueberry, CO_371 TD v1.0)",
   "Amount of bloom (waxy silvery-white substance) on fruit, rub-off scale 1-9 (CO_371:0000023 BLOOM).",
   "Visually survey amount of fruit bloom on the TD 1-9 scale (CO_371:0000023, method CO_371:0000340).",
   "Visually survey bloom amount on fruit and assign TD state 1 (rubs off easily) to 9 (stays on) per printed categories.",
   "fruits (visual survey)", ["Scale direction as printed (1 rubs off easily … 9 stays on) — higher = more persistent/amount retained; record direction when mapping.", "Source is CO_371 TD itself (identity noted)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "TD categories: 1 rubs off easily; 2 90% rubs off; 3 75% rubs off; 4 60% rubs off; 5 45% rubs off; 6 30% rubs off; 7 15% rubs off; 8 5% rubs off; 9 stays on."), ["quality"],
   f"{BL_TAG}, variable CO_371:0000023 BLOOM (trait CO_371:0000199 Fruit bloom amount; method CO_371:0000340; scale CO_371:0000532 1-9). File sha256 {BL_SHA}.", anatomy="fruit (bloom)",
   co="source variable itself: CO_371:0000023 BLOOM (identity noted)"),
 C("fruit-colour-td", "Fruit colour (blueberry, CO_371 TD v1.0)",
   "Fruit colour rated on TD 1-9 scale from black fruit to aluminum blue fruits (CO_371:0000034 FRCL).",
   "Visually survey fruit colour on the TD 1-9 fruit-colour scale (CO_371:0000034, method CO_371:0000497).",
   "Visually survey fruit colour and assign TD state 1 (black) to 9 (aluminum blue) per printed categories.",
   "fruits (visual survey)", ["Category order as printed in TD (black→…→aluminum blue) — this is a colour-order scale, not a ripeness-intensity scale; do not reinterpret direction.", "Wax-removed fruit colour (CO_371:0000035) is a different variable — not encoded here."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "TD categories: 1 black fruit; 2 light black fruit; 3 dark purple fruit; 4 light purple fruit; 5 dark red fruit; 6 light red fruit; 7 dark blue fruits; 8 light blue fruits; 9 aluminum blue fruits."), ["quality"],
   f"{BL_TAG}, variable CO_371:0000034 FRCL (trait CO_371:0000209 Fruit color; method CO_371:0000497; scale CO_371:0000536 1-9 fruit color). File sha256 {BL_SHA}.", anatomy="fruit",
   co="source variable itself: CO_371:0000034 FRCL (identity noted)"),
 C("fruit-firmness-scale-td", "Fruit firmness rating (blueberry, CO_371 TD v1.0)",
   "Rated fruit firmness on TD 1-9 scale from very soft to very firm (CO_371:0000053 FRFRM).",
   "Rate fruit firmness on a scale of 1 to 9 (CO_371:0000053, method CO_371:0000397 Rating of fruit firmness).",
   "Rate fruit firmness 1 (very soft) to 9 (very firm) per TD categories (8 = nice pop, optimal firmness).",
   "fruits (rating basis per TD context)", ["Rated (estimation) firmness here — distinct from measured firmness variables (penetrometer g/mm CO_371:0000022, machine N CO_371:0000052, deferred).", "Category spellings paraphrased from TD ('moderatly firm' in TD cleaned to moderately in description only)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "TD categories: 1 very soft; 2 mostly soft; 3 moderately soft; 4 semi soft; 5 semi firm; 6 moderately firm; 7 mostly firm; 8 nice pop, optimal firmness; 9 very firm."), ["quality"],
   f"{BL_TAG}, variable CO_371:0000053 FRFRM (trait CO_371:0000227 Fruit firmness, scale; method CO_371:0000397; scale CO_371:0000541 1-9 fruit firmness). File sha256 {BL_SHA}.", anatomy="fruit",
   co="source variable itself: CO_371:0000053 FRFRM (identity noted; measured-firmness TD variants are different variables)"),
 C("fruit-soluble-solids-td", "Fruit soluble solids, Brix from 200 g (blueberry, CO_371 TD v1.0)",
   "Soluble solids (Brix) from juice of a 200 g homogenised berry sample measured with a refractometer (CO_371:0000093 SS).",
   "Measure Brix from juice of a 200 g homogenised berry sample with a refractometer (CO_371:0000093, method CO_371:0000503).",
   "Homogenise a 200 g berry sample, measure juice Brix with a refractometer, and record Brix value.",
   "200 g homogenised berry sample (juice)", ["This 200 g-juice variant only — TD variants SS5 (sample), SS3 (20 fruit) and SSP (percent) are different variables/methods, deferred; do not pool bases.", "Refractometer specified in TD method — calibration per study."],
   "continuous", {"description": "Brix soluble solids from 200 g homogenised sample juice (minimum 0).", "minimum": 0}, ["quality"],
   f"{BL_TAG}, variable CO_371:0000093 SS (trait CO_371:0000266 Fruit soluble solids; method CO_371:0000503 Brix reading from juice of 200 g of fruit; scale CO_371:0000552 brix). File sha256 {BL_SHA}.", unit="Brix", anatomy="fruit juice",
   co="source variable itself: CO_371:0000093 SS (identity noted; SS5/SS3/SSP TD variants are different bases)"),
 C("fruit-ph-td", "Fruit juice pH (blueberry, CO_371 TD v1.0)",
   "pH of juice from 5 g berries diluted with 45 mL water, detected with pH meter (CO_371:0000080 FRPH).",
   "Measure pH in 5 g berry juice diluted with 45 mL water with a pH meter (CO_371:0000080, method CO_371:0000413).",
   "Dilute juice from 5 g berries with 45 mL water and measure pH with a pH meter per TD method.",
   "5 g berry juice in 45 mL water", ["Dilution ratio and meter basis are TD-specified — record per study; undiluted-juice pH would be a different variable.", "TD method text spelling ('dectected') paraphrased."],
   "continuous", {"description": "Juice pH (5 g berries in 45 mL water, pH meter); numeric pH scale, minimum 0.", "minimum": 0}, ["quality"],
   f"{BL_TAG}, variable CO_371:0000080 FRPH (trait CO_371:0000254 Fruit pH; method CO_371:0000413; scale CO_371:0000578 pH). File sha256 {BL_SHA}.", unit="pH", anatomy="fruit juice",
   co="source variable itself: CO_371:0000080 FRPH (identity noted)"),
 C("fruit-seed-count-td", "Fruit seed count (blueberry, CO_371 TD v1.0)",
   "Average number of seeds per fruit (count) (CO_371:0000090 SDN).",
   "Count seeds per fruit and average (CO_371:0000090, method CO_371:0000439 Number of seeds per fruit).",
   "Count seeds in sampled fruits and record average seeds per fruit.",
   "fruits (count basis per TD context)", ["Fruit sample size for averaging not specified in TD row — declare per study."],
   "integer", {"description": "Average seeds per fruit (count, minimum 0); averaging basis per study.", "minimum": 0}, ["quality"],
   f"{BL_TAG}, variable CO_371:0000090 SDN (trait CO_371:0000264 Fruit seed count; method CO_371:0000439; scale CO_371:0000556 count). File sha256 {BL_SHA}.", unit="seeds per fruit", anatomy="fruit (seeds)",
   co="source variable itself: CO_371:0000090 SDN (identity noted)"),
 C("plant-growth-habit-td", "Plant growth habit rating (blueberry, CO_371 TD v1.0)",
   "Plant growth habit rated willowy to stocky on TD 1-9 scale (CO_371:0000144 GRH).",
   "Visually rate plant growth habit on the TD 1-9 scale (CO_371:0000144, method CO_371:0000390).",
   "Visually rate growth habit 1 (willowy) to 9 (stocky) per TD percentage categories.",
   "whole plants (visual rating)", ["TD percentage-of-willowy categories as printed — encode verbatim.", "Distinct from monopodial-growth observation (CO_371:0000175, deferred)."],
   "ordinal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9], "TD categories: 1 willowy; 2 90% willowy; 3 75% willowy; 4 60% willowy; 5 45% willowy; 6 30% willowy; 7 15% willowy; 8 5% willowy; 9 stocky."), ["morphology"],
   f"{BL_TAG}, variable CO_371:0000144 GRH (trait CO_371:0000310 Plant growth habit; method CO_371:0000390; scale CO_371:0000548 1-9 growth habit). File sha256 {BL_SHA}.", anatomy="whole plant",
   co="source variable itself: CO_371:0000144 GRH (identity noted)"),
 C("plant-width-td", "Plant width in January (blueberry, CO_371 TD v1.0)",
   "Plant width measured in centimetres in January (CO_371:0000161 PLWTH).",
   "Measure plant width in centimetres in January (CO_371:0000161, method CO_371:0000448).",
   "In January, measure plant width in cm per TD method.",
   "individual plants in January", ["January timing is TD-specified (dormant-season width) — record date per study; growing-season width would be a different variable.", "Cf. packed plant height in January (same TD timing convention)."],
   "continuous", {"description": "Plant width in cm measured in January (minimum 0).", "minimum": 0}, ["morphology"],
   f"{BL_TAG}, variable CO_371:0000161 PLWTH (trait CO_371:0000324 Plant width; method CO_371:0000448; scale CO_371:0000554 cm). File sha256 {BL_SHA}.", unit="cm", stage="January", anatomy="whole plant (width)",
   co="source variable itself: CO_371:0000161 PLWTH (identity noted)"),
 C("plant-yield-kg-td", "Plant yield, measured kg per plant (blueberry, CO_371 TD v1.0)",
   "Average fruit yield in kg per plant from 4 plants/genotype (CO_371:0000164 YLDW).",
   "Measure average fruit yield (kg) per plant from 4 plants/genotype (CO_371:0000164, method CO_371:0000442).",
   "Measure fruit yield per plant (kg) averaged over 4 plants/genotype per TD method.",
   "4 plants/genotype, yield per plant in kg", ["Measured-kg variant only — TD rating yield (CO_371:0000163, 1-9) and per-acre yield (CO_371:0000162) are different variables, deferred; do not pool.", "Harvest completeness/ripeness basis per study must be declared."],
   "continuous", {"description": "Mean fruit yield in kg per plant (minimum 0), 4 plants/genotype basis.", "minimum": 0}, ["yield-components"],
   f"{BL_TAG}, variable CO_371:0000164 YLDW (trait CO_371:0000325 Plant yield; method CO_371:0000442 Measurement of yield per plant; scale CO_371:0000567 kg). File sha256 {BL_SHA}.", unit="kg per plant", anatomy="fruit yield",
   co="source variable itself: CO_371:0000164 YLDW (identity noted; YLD rating and per-acre TD variants are different variables)"),
 C("days-to-50pct-bloom-td", "Days to 50% bloom from Jan 1 (blueberry, CO_371 TD v1.0)",
   "Number of days from January 1st to 50% bloom (CO_371:0000125 50B).",
   "Count days from January 1st to 50% bloom (CO_371:0000125, method CO_371:0000478 Days to 50% bloom).",
   "Count days from January 1st until 50% bloom is reached.",
   "plot/plants (50% bloom threshold), Jan 1 origin", ["Origin is January 1st as TD-specified — declare year/site and observation frequency; do not pool with sowing/emergence-origin durations.", "Distinct from first-bloom date (Julian) and full-bloom date TD variables (deferred)."],
   "integer", {"description": "Days from January 1st to 50% bloom (minimum 0).", "minimum": 0}, ["phenology"],
   f"{BL_TAG}, variable CO_371:0000125 50B (trait CO_371:0000292 Plant 50% bloom; method CO_371:0000478; scale CO_371:0000558 days). File sha256 {BL_SHA}.", unit="days", stage="50% bloom", anatomy="whole plant (flowering)",
   co="source variable itself: CO_371:0000125 50B (identity noted)"),
],
# ---------------- coconut (key descriptors; 30-palm sample preamble) -------
"coconut": [
 C("stem-girth-150cm-2009", "Stem girth at 1.5 m (coconut, key descriptors)",
   "Stem girth at 1.5 m height in cm, measured at six and ten years after planting (descriptor 4.5.2; stem-morphology timing preamble).",
   "Measure stem girth (cm) at 1.5 m height at 6 and 10 years after planting (descriptor 4.5.2).",
   "At 1.5 m height, measure stem girth in cm at six and ten years after planting and average over the sampled palms.",
   "30 normal palms (key-booklet preamble; quantitative values averaged), ages 6 and 10 years", ["Age-conditioned measurement (6/10 years) is source-prescribed — palm age MUST be recorded (pack unresolved retained).", "Distinct position from packed girth at 20 cm (4.5.1) — record height basis per study."],
   "continuous", {"description": "Stem girth at 1.5 m in cm (minimum 0), at 6/10 years after planting.", "minimum": 0}, ["morphology"],
   f"Key access and utilization descriptors for coconut (2010; IPGRI 1995 numbering), descriptor 4.5.2 with stem-morphology preamble (6/10 years) and 30-palm sampling preamble, printed p.1. File sha256 {CO_SHA}.", unit="cm", stage="6 and 10 years after planting", anatomy="stem",
   co="`CO_326:0000079` StmGir_Meas_cm_H150 (trait CO_326:0000072 Stem girth) — candidate; mean/SD computation variants CO_326:0000081/0000083 are aggregations, not new traits — confirm age basis (6/10 yr) in CO method text"),
 C("height-between-11-leaf-scars-2009", "Height between 11 leaf scars (coconut, key descriptors)",
   "Height between 11 leaf scars (ten internodes) in cm, measured starting from 1.5 m from ground surface (descriptor 4.5.9).",
   "Measure height spanned by 11 leaf scars (10 internodes) starting at 1.5 m from ground (descriptor 4.5.9).",
   "Starting at 1.5 m from ground surface, measure the height between 11 leaf scars (ten internodes) in cm.",
   "palms (30-palm preamble basis), stem section from 1.5 m", ["Start height (1.5 m) is source-prescribed — record basis per study.", "Distinct from packed stem height to oldest green leaf (4.5.4) and from CO 10-internode-at-1.5m naming — compare definitions (see crosswalk)."],
   "continuous", {"description": "Height between 11 leaf scars (10 internodes) from 1.5 m, in cm (minimum 0).", "minimum": 0}, ["morphology"],
   f"Key descriptors for coconut, descriptor 4.9/4.5.9 (11 leaf scars = ten internodes, from 1.5 m), printed p.2. File sha256 {CO_SHA}.".replace("4.9/4.5.9", "4.5.9"), unit="cm", anatomy="stem internodes",
   co="`CO_326:0000089` Stm10IntnHt_Meas_cm (trait CO_326:0000090 Stem height of 10 internodes at 1.5m above ground) — candidate related; key descriptor spans 11 scars/10 internodes from 1.5 m — confirm equivalence of span definition before any verdict (already cited in pack crosswalk under stem height)"),
 C("pollination-behaviour-2009", "Pollination behaviour (coconut, key descriptors)",
   "Pollination behaviour: predominantly self-pollinated (generally dwarf), intermediate, or predominantly out-crossing (generally tall) (descriptor 1.14).",
   "Classify pollination behaviour into source states 1-3 (descriptor 1.14).",
   "Classify pollination behaviour as predominantly self-pollinated (1), intermediate (2) or predominantly out-crossing (3) per source definitions.",
   "palms/variety (dominant type per 30-palm preamble for qualitative descriptors)", ["Variety-level behaviour class as printed (dwarf/tall parentheticals are source glosses, not recording rules) — record basis per study.", "Distinct from inflorescence counts (female flowers/spikelets, deferred)."],
   "nominal", ORD([1, 2, 3], "Source states: 1 predominantly self-pollinated (generally dwarf varieties); 2 intermediate; 3 predominantly out-crossing (generally tall varieties)."), ["reproductive"],
   f"Key descriptors for coconut, descriptor 1.14 (inflorescence traits section), printed p.2. File sha256 {CO_SHA}.", anatomy="inflorescence (pollination)",
   co="`CO_326:0000513` AccPollGroup_Code (trait CO_326:0000514 Pollination group) — candidate related; CO code list must be compared with key states 1-3 before any verdict"),
 C("immature-fruit-colour-2009", "Immature fruit colour (coconut, key descriptors)",
   "Colour of immature fruit: yellow through red/green intermediates to red-yellow-green (brown) (descriptor 4.9.3).",
   "Classify immature fruit colour into source states 1-10 (descriptor 4.9.3).",
   "Classify immature fruit colour (yellow 1 to red-yellow-green/brown 10) per source states, recording dominant type over sampled palms/fruits.",
   "immature fruits (dominant type per preamble)", ["Immaturity stage basis not further specified in key booklet — declare fruit stage/size per study.", "Distinct from mature nut/fruit shape traits."],
   "nominal", ORD([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "Source states: 1 yellow; 2 yellow-red (pale orange); 3 red-yellow (orange); 4 red; 5 red-green (copper); 6 green-red (bronze); 7 green; 8 green-yellow (pale-green); 9 yellow-green (greenish yellow); 10 red-yellow-green (brown)."), ["quality"],
   f"Key descriptors for coconut, descriptor 4.9.3 (fruit section), printed p.2. File sha256 {CO_SHA}.", stage="immature fruit", anatomy="fruit (immature colour)",
   co="`CO_326:0000474` AccCol1_Code and siblings (trait CO_326:0000475 Immature fruit color; Colour code scale) — candidate related; CO accession colour-code system must be mapped to key states 1-10 by reviewer, not assumed"),
 C("fruit-polar-section-shape-2009", "Fruit polar section shape (coconut, key descriptors)",
   "Fruit polar section shape: round, egg-shaped, pear-shaped or elliptic (descriptor 4.9.10).",
   "Classify fruit polar section shape into source states 1-4 (descriptor 4.9.10).",
   "Classify fruit polar section shape as round (1), egg-shaped (2), pear-shaped (3) or elliptic (4).",
   "fruits (dominant type per preamble)", ["Polar-section basis as printed — record sectioning basis per study.", "Distinct from nut (without husk) shape (4.9.15, packed separately here)."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 round; 2 egg-shaped; 3 pear-shaped; 4 elliptic."), ["morphology", "quality"],
   f"Key descriptors for coconut, descriptor 4.9.10, printed p.2. File sha256 {CO_SHA}.", anatomy="fruit (polar section)",
   co="`CO_326:0000269` FrShpPol_Desc_Code (trait CO_326:0000270 Fruit polar section) — candidate related; CO shape code list must be compared with key states 1-4"),
 C("nut-shape-2009", "Nut appearance and shape (coconut, key descriptors)",
   "Nut (fruit without husk) appearance/shape: pointed, ovoid, almost round or oblate (descriptor 4.9.15).",
   "Classify husked-nut shape into source states 1-4 (descriptor 4.9.15).",
   "On nuts (fruit without husk), classify shape as pointed (1), ovoid (2), almost round (3) or oblate (4).",
   "nuts without husk (dominant type per preamble)", ["Husk-removed basis is source-prescribed — record dehusking per study.", "Distinct from whole-fruit polar shape (4.9.10, packed separately)."],
   "nominal", ORD([1, 2, 3, 4], "Source states: 1 pointed; 2 ovoid; 3 almost round; 4 oblate."), ["morphology", "quality"],
   f"Key descriptors for coconut, descriptor 4.9.15, printed p.3. File sha256 {CO_SHA}.", anatomy="nut (huskless fruit)",
   co="no candidate found in local CO_326 workbook by nut-shape search (2026-12-14; polar-section variable above is the separate whole-fruit descriptor) — none-found for nut shape"),
 C("husk-weight-2009", "Husk weight (coconut, key descriptors)",
   "Husk weight in g as a fruit-component analysis (FCA) measurand (descriptor 4.10.Xa).",
   "Weigh husk per fruit in g under fruit component analysis (descriptor 4.10.Xa; 30-palm preamble averaging).",
   "Under FCA, weigh husk in g per fruit and average over sampled palms/fruits per preamble.",
   "fruits under FCA (30-palm preamble; quantitative averaged)", ["FCA component definitions are distinct measurands (pack unresolved retained): husk vs whole fruit (packed) vs nut (packed) — do not pool.", "Fruits per palm in FCA sample per study must be declared."],
   "continuous", {"description": "Husk weight in g per fruit (minimum 0), FCA basis.", "minimum": 0}, ["quality"],
   f"Key descriptors for coconut, descriptor 4.10.Xa (fruit component analysis), printed p.3. File sha256 {CO_SHA}.", unit="g", stage="FCA fruits", anatomy="fruit husk",
   co="`CO_326:0000300` FrHskWt_Comp_g (trait CO_326:0000301 Husk weight) and computation variants — candidate related; CO variables are computation-derived (Comp) — confirm direct-weighing basis in CO method text"),
 C("shell-weight-2009", "Shell weight (coconut, key descriptors)",
   "Shell weight in g: nut without water and without endosperm (descriptor 4.10.4, FCA).",
   "Weigh shell (nut minus water and endosperm) in g under FCA (descriptor 4.10.4).",
   "Under FCA, weigh shell in g (nut without water and without endosperm) per fruit.",
   "nuts under FCA (30-palm preamble basis)", ["Component subtraction definition as printed — record component handling per study; shell weight must not be confused with nut weight (packed, fruit without husk)."],
   "continuous", {"description": "Shell weight in g (nut without water/endosperm, minimum 0), FCA basis.", "minimum": 0}, ["quality"],
   f"Key descriptors for coconut, descriptor 4.10.4, printed p.3. File sha256 {CO_SHA}.", unit="g", stage="FCA fruits", anatomy="nut shell",
   co="`CO_326:0000314` FrShellWt_Meas_g (trait CO_326:0000315 Shell weight) — candidate; mean/SD computation variants are aggregations — confirm subtraction basis in CO method text"),
 C("water-weight-2009", "Water weight (coconut, key descriptors)",
   "Water (coconut water) weight in g under fruit component analysis (descriptor 4.10.Xb).",
   "Weigh coconut water in g under FCA (descriptor 4.10.Xb).",
   "Under FCA, weigh water removed from nut in g per fruit.",
   "nuts under FCA (30-palm preamble basis)", ["FCA component — record nut maturity/stage per study (water content is stage-sensitive; source gives no stage rule here)."],
   "continuous", {"description": "Water weight in g per nut (minimum 0), FCA basis.", "minimum": 0}, ["quality"],
   f"Key descriptors for coconut, descriptor 4.10.Xb (fruit component analysis), printed p.3. File sha256 {CO_SHA}.", unit="g", stage="FCA fruits", anatomy="nut water",
   co="`CO_326:0000328` FrWatWt_Comp_g (trait CO_326:0000329 Water weight) — candidate related; CO computation variants — confirm direct-weighing basis"),
 C("endosperm-thickness-2009", "Endosperm thickness (coconut, key descriptors)",
   "Endosperm thickness in mm measured on the equator of the nut (descriptor 4.11.1).",
   "Measure endosperm thickness (mm) on the equator of the nut (descriptor 4.11.1).",
   "Measure endosperm thickness in mm at the equator of the nut.",
   "nuts (equator measurement; preamble basis)", ["Equator position is source-prescribed — record measurement positions/count per nut per study.", "Thickness (mm) here vs endosperm weight (4.11.X, deferred) — different measurands."],
   "continuous", {"description": "Endosperm thickness at nut equator in mm (minimum 0).", "minimum": 0}, ["quality"],
   f"Key descriptors for coconut, descriptor 4.11.1 (measured on equator of nut), printed p.3. File sha256 {CO_SHA}.", unit="mm", anatomy="endosperm",
   co="no direct candidate found in local CO_326 workbook by endosperm-thickness search (2026-12-14; solid-endosperm weight/DM/oil variables are different measurands) — none-found for thickness"),
 C("bunches-per-palm-per-year-2009", "Number of bunches per palm per year (coconut, key descriptors)",
   "Number of bunches per palm per year (descriptor 4.12.4, yield section).",
   "Count bunches per palm per year (descriptor 4.12.4).",
   "Count bunches produced per palm over one year (observation window per yield-section dates 4.12.1-4.12.2).",
   "individual palms over one year (yield observation window)", ["Year window basis follows yield-section date descriptors (4.12.1/4.12.2) — declare observation period per study; do not annualise partial windows without labelling.", "Count basis (harvested vs produced bunches) per study — declare."],
   "integer", {"description": "Bunches per palm per year (minimum 0), declared observation window.", "minimum": 0}, ["yield-components"],
   f"Key descriptors for coconut, descriptor 4.12.4 (yield section; observation dates 4.12.1-4.12.2), printed p.3. File sha256 {CO_SHA}.", unit="bunches per palm per year", anatomy="bunch (inflorescence/bunch yield)",
   co="`CO_326:0000390` YBunch_Count_BunchPerYear (trait CO_326:0000391 Bunch yield) — candidate; mean/SD variants are aggregations — confirm count/year basis in CO method text"),
 C("fruits-harvested-per-palm-per-year-2009", "Number of fruits harvested per palm per year (coconut, key descriptors)",
   "Number of fruits harvested per palm per year (descriptor 4.12.5, yield section).",
   "Count fruits harvested per palm per year (descriptor 4.12.5).",
   "Count fruits harvested per palm over one year (declared observation window).",
   "individual palms over one year (yield observation window)", ["Harvested (not produced) fruits as printed — declare harvest completeness/window per study.", "Distinct from bunches/year (packed separately) — fruit count vs bunch count must not be pooled."],
   "integer", {"description": "Fruits harvested per palm per year (minimum 0), declared observation window.", "minimum": 0}, ["yield-components"],
   f"Key descriptors for coconut, descriptor 4.12.5 (yield section), printed p.3. File sha256 {CO_SHA}.", unit="fruits per palm per year", anatomy="fruit (harvested yield)",
   co="no candidate found in local CO_326 workbook by fruits-per-palm/harvested-count search (2026-12-14; bunch-yield variables above count bunches, a different measurand) — none-found for fruit count"),
],
# ---------------- woody-plant (CO_357 workbook is the source) ---------------
"woody-plant": [
 C("branch-height-357", "Branch height (woody plant, CO_357 workbook)",
   "Height of the branch in cm measured with a pole graduated in centimetres (CO_357:0000049 HBM).",
   "Measure branch height with a centimetre-graduated pole (CO_357:0000049, method CO_357:2000028 Pole protocol).",
   "Measure branch height in cm with a graduated pole per workbook protocol.",
   "individual trees/branches (basis per workbook protocol)", ["Generic multi-species scope of CO_357 retained — species-specific packs need separate taxon scoping (pack unresolved retained).", "Source is CO_357 workbook itself; crosswalk cites source row (identity noted)."],
   "continuous", {"description": "Branch height in cm (minimum 0), pole measurement.", "minimum": 0}, ["morphology"],
   f"CO_357 supplied workbook (CO_357.xlsx), variable CO_357:0000049 HBM (trait CO_357:1000038 Branch height; method CO_357:2000028 Pole protocol; scale cm). Workbook sha256 {WO_SHA}.", unit="cm", anatomy="branch",
   co="source variable itself: CO_357:0000049 HBM (identity noted; no external mapping claimed)"),
 C("trunk-height-357", "Trunk height (woody plant, CO_357 workbook)",
   "Height of trunk below the first branches of the canopy, measured from soil to first canopy branches in m (CO_357:0000053 HTrunk).",
   "Measure trunk height from soil to first canopy branches (CO_357:0000053, method CO_357:2000029).",
   "Measure from soil to the first branches of the canopy in metres.",
   "individual trees", ["First-canopy-branch endpoint as workbook-defined — record endpoint per study; distinct from total tree height (packed v1).", "Source is CO_357 workbook itself (identity noted)."],
   "continuous", {"description": "Trunk height (soil to first canopy branches) in m (minimum 0).", "minimum": 0}, ["morphology"],
   f"CO_357 workbook, variable CO_357:0000053 HTrunk (trait CO_357:1000042 Height trunk; method CO_357:2000029; scale m). Workbook sha256 {WO_SHA}.", unit="m", anatomy="trunk",
   co="source variable itself: CO_357:0000053 HTrunk (identity noted)"),
 C("bark-thickness-357", "Bark thickness (woody plant, CO_357 workbook)",
   "Bark thickness in mm measured randomly at 130 cm (approx. breast height) with calliper/ruler (if bark detaches without damage) or bark gauges (CO_357:0000007 BarkT).",
   "Measure bark thickness randomly at 130 cm with calliper, ruler, or bark gauge per workbook protocol (CO_357:0000007).",
   "At ~130 cm from ground, measure bark thickness in mm randomly positioned, using calliper/ruler or bark gauge as workbook specifies.",
   "stems at 130 cm (random positions per protocol)", ["130 cm position and instrument alternatives are workbook-prescribed — record instrument per study.", "Bark = part external to wood/xylem incl. cambium per workbook trait description."],
   "continuous", {"description": "Bark thickness in mm at 130 cm (minimum 0).", "minimum": 0}, ["morphology"],
   f"CO_357 workbook, variable CO_357:0000007 BarkT (trait CO_357:1000005 Bark thickness; method CO_357:2000007 Bark thickness protocol; scale mm). Workbook sha256 {WO_SHA}.", unit="mm", stage="130 cm from ground", anatomy="bark (stem)",
   co="source variable itself: CO_357:0000007 BarkT (identity noted)"),
 C("bark-roughness-357", "Bark roughness (woody plant, CO_357 workbook)",
   "Visual bark-roughness score 0-4 from smooth/crackless to fully cracked bark (CO_357:0000006 BarkR).",
   "Visually assess bark roughness with the workbook reference scoring scale (CO_357:0000006, method CO_357:2000003 Visual scoring).",
   "Visually assess roughness of bark (external stem part incl. cambium) and assign workbook state 0-4.",
   "stems (visual scoring with reference scale)", ["Reference-scale visual scoring — record scorer/scale version per study.", "Scale class in workbook is Nominal despite ordered states — encoded ordinal per state order as printed categories; reviewer may reclassify."],
   "ordinal", ORD([0, 1, 2, 3, 4], "Workbook categories: 0 smooth bark, no cracks; 1 smooth bark, some cracks; 2 50% smooth bark, moderate cracks; 3 75% crack bark; 4 100% crack bark, moderate cracks."), ["morphology"],
   f"CO_357 workbook, variable CO_357:0000006 BarkR (trait CO_357:1000004 Bark roughness; method CO_357:2000003; scale CO_357:3000007). Workbook sha256 {WO_SHA}.", anatomy="bark (stem surface)",
   co="source variable itself: CO_357:0000006 BarkR (identity noted)"),
 C("branch-angle-357", "Branch angle (woody plant, CO_357 workbook)",
   "Branch angle quarter score 1-5 by angle to vertical axis, assessed on successive whorls discarding the last two (CO_357:0000003 ANG_n5).",
   "Visually assess branch angle with reference scale on minimum 2-3 successive whorls, discarding last two whorls (CO_357:0000003, method CO_357:2000005).",
   "On 2-3 successive whorls (last two discarded), assign angle quarter: 1 below 23°, 2 23-45°, 3 45-67°, 4 67-90°, 5 hanging down >90°.",
   "branches on successive whorls (last two discarded)", ["Whorl-selection rule is workbook-prescribed — record whorls assessed per study.", "5-state variant ANG_n5 used (3-state ANG_n3/ANG_n3b and 4-state ANG_n4 workbook variants are different scales — deferred)."],
   "ordinal", ORD([1, 2, 3, 4, 5], "Workbook categories: 1 4th quarter (below 23°); 2 3rd quarter (23-45°); 3 2nd quarter (45-67°); 4 1st quarter (67-90°); 5 hanging down (>90°)."), ["morphology"],
   f"CO_357 workbook, variable CO_357:0000003 ANG_n5 (trait CO_357:1000003 Branch angle; method CO_357:2000005; scale CO_357:3000005 on 5). Workbook sha256 {WO_SHA}.", anatomy="branch",
   co="source variable itself: CO_357:0000003 ANG_n5 (identity noted)"),
 C("basal-sweep-357", "Basal sweep presence (woody plant, CO_357 workbook)",
   "Presence/absence of basal sweep (basal curve assessment) (CO_357:0000018 CB).",
   "Visually assess basal sweep with reference scoring scale as absent (0) / present (1) (CO_357:0000018, method CO_357:2000016).",
   "Visually assess basal curve/sweep at stem base: absent (0) or present (1).",
   "stem bases (visual scoring)", ["Binary presence/absence as workbook scale — severity scoring would be a different variable."],
   "nominal", ORD([0, 1], "Workbook categories: 0 absence; 1 presence."), ["morphology"],
   f"CO_357 workbook, variable CO_357:0000018 CB (trait CO_357:1000011 Basal sweep; method CO_357:2000016; scale Presence/Absence CO_357:3000003). Workbook sha256 {WO_SHA}.", anatomy="stem base",
   co="source variable itself: CO_357:0000018 CB (identity noted)"),
 C("fork-presence-357", "Fork presence (woody plant, CO_357 workbook)",
   "Presence/absence of forks (appearance of sequential branches inclined >45°) (CO_357:0000036 FO).",
   "Visually assess fork presence/absence with reference scoring scale (CO_357:0000036, method CO_357:2000003).",
   "Visually assess whether forks (sequential branches >45° inclination) are present: absent (0) or present (1).",
   "whole trees (visual scoring)", ["Workbook trait is 'Fork quantity' assessed here via its Presence/Absence variable FO — count variants (NBFO/nFork) are different variables, deferred.", "Fork definition (>45° sequential branches) as workbook trait description."],
   "nominal", ORD([0, 1], "Workbook categories: 0 absence; 1 presence (fork presence variable CO_357:0000036)."), ["morphology"],
   f"CO_357 workbook, variable CO_357:0000036 FO (trait CO_357:1000026 Fork quantity; method CO_357:2000003; scale Presence/Absence). Workbook sha256 {WO_SHA}.", anatomy="stem/branches (forks)",
   co="source variable itself: CO_357:0000036 FO (identity noted)"),
 C("deviation-from-verticality-357", "Deviation from verticality (woody plant, CO_357 workbook)",
   "Measured deviation from verticality in degrees (CO_357:0000084 VER).",
   "Measure deviation from verticality in degrees (CO_357:0000084, method CO_357:2100002 Measurement).",
   "Measure the tree's deviation from vertical in degrees.",
   "individual trees", ["Workbook method row gives no further procedural detail (instrument/endpoint per study must be declared) — record instrument and measurement endpoint per study.", "Distinct from branch angle (packed separately)."],
   "continuous", {"description": "Deviation from verticality in degrees (minimum 0); instrument/endpoint per study (workbook method detail minimal).", "minimum": 0}, ["morphology"],
   f"CO_357 workbook, variable CO_357:0000084 VER (trait CO_357:1000072 Deviation from verticality; method CO_357:2100002 Measurement; scale Degree). Workbook sha256 {WO_SHA}.", unit="degree", anatomy="whole tree (verticality)",
   co="source variable itself: CO_357:0000084 VER (identity noted)"),
 C("crown-size-357", "Crown size (woody plant, CO_357 workbook)",
   "Crown size as average of two perpendicular crown diameter measurements (longest axis first), computed in m (CO_357:0000101 crown_size).",
   "Compute crown size as mean of two perpendicular crown diameters (formula in workbook) (CO_357:0000101, method CO_357:2000040).",
   "Measure crown diameter along longest axis edge-to-edge and a second perpendicular diameter; average the two (workbook formula crown_size = (d1+d2)/2) in m.",
   "whole trees (two perpendicular crown diameters)", ["Computation formula is workbook-prescribed — record both diameters per study.", "Crown footprint width as trait description — not crown volume/area."],
   "continuous", {"description": "Crown size in m: mean of two perpendicular crown diameters (minimum 0).", "minimum": 0}, ["morphology"],
   f"CO_357 workbook, variable CO_357:0000101 crown_size (trait CO_357:1000086 Crown size; method CO_357:2000040 Crown size protocol + Formula; scale m). Workbook sha256 {WO_SHA}.", unit="m", anatomy="crown",
   co="source variable itself: CO_357:0000101 crown_size (identity noted)"),
 C("shoot-length-357", "Shoot length (woody plant, CO_357 workbook)",
   "Total length of the shoot in cm (CO_357:0000203 LPOUS).",
   "Measure total shoot length in cm (CO_357:0000203, method CO_357:2100002 Measurement).",
   "Measure total shoot length in centimetres.",
   "individual shoots (basis per study)", ["Workbook method row is generic Measurement — shoot selection/position per study must be declared."],
   "continuous", {"description": "Total shoot length in cm (minimum 0).", "minimum": 0}, ["morphology"],
   f"CO_357 workbook, variable CO_357:0000203 LPOUS (trait CO_357:1000167 Shoot length; method CO_357:2100002; scale cm). Workbook sha256 {WO_SHA}.", unit="cm", anatomy="shoot",
   co="source variable itself: CO_357:0000203 LPOUS (identity noted)"),
 C("lamina-length-357", "Lamina length (woody plant, CO_357 workbook)",
   "Lamina (leaf blade) length in cm (CO_357:0000253 LL).",
   "Measure lamina length in cm (CO_357:0000253, method CO_357:2100002 Measurement).",
   "Measure lamina length in centimetres on sampled leaves.",
   "leaves (basis per study)", ["Workbook method row generic — leaf selection/position per study must be declared.", "Distinct from lamina largest width (packed separately) and leaf area (deferred)."],
   "continuous", {"description": "Lamina length in cm (minimum 0).", "minimum": 0}, ["morphology"],
   f"CO_357 workbook, variable CO_357:0000253 LL (trait CO_357:1000212 Lamina length; method CO_357:2100002; scale cm). Workbook sha256 {WO_SHA}.", unit="cm", anatomy="leaf lamina",
   co="source variable itself: CO_357:0000253 LL (identity noted)"),
 C("lamina-largest-width-357", "Lamina largest width (woody plant, CO_357 workbook)",
   "Largest width of the lamina in cm (CO_357:0000252 WP).",
   "Measure largest lamina width in cm (CO_357:0000252, method CO_357:2100002 Measurement).",
   "Measure the largest width of the lamina in centimetres on sampled leaves.",
   "leaves (basis per study)", ["Largest-width definition as workbook trait description — record leaf basis per study."],
   "continuous", {"description": "Lamina largest width in cm (minimum 0).", "minimum": 0}, ["morphology"],
   f"CO_357 workbook, variable CO_357:0000252 WP (trait CO_357:1000211 Lamina largest width; method CO_357:2100002; scale cm). Workbook sha256 {WO_SHA}.", unit="cm", anatomy="leaf lamina",
   co="source variable itself: CO_357:0000252 WP (identity noted)"),
],
}

DROPPED = {
 "apple": "Deferred by cap discipline (16-trait ceiling): tree habit conditional set (char. 3, ramified only), shoot internode length (4), leaf length/width/ratio/glossiness/incisions/shape-in-cross-section (7,8,9,11,12,13), petiole set (14-16), flower arrangement/stigma position/anthocyanin (18-20), young-fruit over-colour area (21), fruit ratio/ribbing/crowning (25,27,28), over-colour hue/intensity/pattern/conspicuousness (30,31,33,34), russet areas (35-37), fruit lenticels (38), stalk cavity/eye basin (40-43), flesh firmness (44, lab/penetrometer basis in Ad. 44 — separate decision), secondary flesh colour/distribution (46-48), time of eating maturity (51). All encodable UPOV candidates; none dropped for lack of scale.",
 "strawberry": "Deferred by cap discipline: foliage/stolon set (5,6), leaf rugosity/glossiness/shape/margin/incisions/profile (9,10,12,13,14,15), petiole hair attitude (17), stipule anthocyanin (18), flower petal/calyx/stamen set (20-25), fruit apex/calyx-end shapes (30,31), achene band/position/density (33,34,36), calyx attachment/sepals/calibre (37-39), core colour (41), flowering runners (44). IPGRI scanned strawberry descriptors were not used in v1 (no extractable text) and remain unused — UPOV source only this wave.",
 "banana": "Bounded by source: key booklet exhausts at 13 traits (4 packed + 9 added here: 6.2.1, 6.4.5, 6.4.6, 6.4.7, 6.7.2, 6.7.3, 6.7.4b, 6.7.6, 6.7.7, 6.7.22, 7.4, 7.9, 7.10). Abiotic drought (8.2) and biotic listings black sigatoka (9.1.2), Fusarium wilt/VCG note (9.1.3), burrowing nematode (9.2.1), weevil borer (9.2.4) carry NO scoring states/method in the booklet — gaps, not encoded. 12-16 target cannot be met from this booklet alone; full IPGRI/CIRAD/INIBAP 1996 banana descriptors are the Phase-B completion source.",
 "grape": "Deferred by cap discipline: shoot colour/hair-density sets (6.1.3-6.1.4, 6.1.6-6.1.15), young-leaf hair sets (6.1.17-6.1.20), mature-leaf lobe/tooth/sinus/hair sets (6.1.23-6.1.40), woody-shoot surface/colour (6.1.41-6.1.42), inflorescence sex (6.2.1), berry seed presence (6.2.7), flesh anthocyanin/juiciness/firmness (6.2.9-6.2.11), detachment/seed traits (6.2.13-6.2.16), evaluation yield/must/rootstock set (7.1.3, 7.1.5-7.1.14, 7.1.16-7.1.21 incl. sugar/acid lab assays). All carry source states/bases; deferred, not gaps. Genus Vitis spp. scope retained.",
 "blueberry": "Deferred by cap discipline / variant discipline: TD contains 178 variable rows incl. many chemistry (anthocyanin/flavanol/acid/sugar analyte variants), pest/disease presence (0/1 visual) and duplicate-method variants of packed traits (20-fruit diameter CO_371:0000045, 25-fruit weight CO_371:0000117 — v1 pack encodes 30-fruit methods only, retained). Encodable deferred examples: bud cold damage LT50, fruit firmness measured (penetrometer), fruit cluster tightness, picking scar, ease of release, uniform ripening, plant vigor/bush size computations, phenology date (Julian) variants, yield rating/per-acre variants. Flower-colour category meanings are a documented gap inside the encoded record (TD row lists scale 0-9 without categories).",
 "coconut": "Deferred candidates: female flower number (4.8.13), spikelet number (4.8.X), endosperm weight (4.11.X), copra weight per nut (4.12.7, printed formula copra = dry endosperm * 100/94 — derivation candidate for a future wave, not encoded here), dry meat oil content Soxhlet % (4.13.1, formula + method named — lab assay deferred), strong-wind resistance (7.X, sourced 1-9 resistance scale 1/3/5/7/9 — deferred candidate, not a gap). Gaps: drought (7.3) and biotic listings (bud rot 8.1.2, CFDV 8.2.1, lethal yellowing 8.6.1, rhinoceros beetle 8.7.34) carry no scales in booklet. Yield observation dates (4.12.1-4.12.2) are passport/window descriptors used as basis for the packed yield counts, not traits themselves.",
 "woody-plant": "Deferred by cap discipline from the 499-variable CO_357 workbook: leaf area (CO_357:0000257, WinDIAS image-analysis protocol named in workbook — encodable, deferred), petiole length, leaf quantity/dry mass, wood density/infradensity, tree-ring width, crown dieback/defoliation/survival scores, budflush/budset/blossoming/senescence BBCH date sets, physiology/chemistry/cork anatomy blocks (lab/instrument-specific variants, many duplicate-method rows per trait). Tree shape scoring (CO_357:0000040) deferred because workbook categories list only endpoints 0=Null/10=Perfect (incomplete state list as printed). Generic multi-species CO_357 scope retained throughout.",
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
        src = srcs[0]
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
    for c in concepts:
        for d in c["domains"]:
            if d not in cov:
                cov.append(d)
    rep["coverage_domains"] = cov
    rep["validation"]["notes"] = (rep["validation"].get("notes", "") + f" PACK-EXPAND-004 ({DATE}) added {len(concepts)} candidate traits from pack sources (v1 records unchanged); see reports/pack-expansion-004/.").strip()
    dump(base / "report.json", rep)
    cw = base / "ONTOLOGY-CROSSWALK.md"
    lines = ["", f"## PACK-EXPAND-004 candidate additions ({DATE})", "",
             "Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.",
             ""]
    for c in concepts:
        lines.append(f"- **{c['label']}** — {c.get('co') or 'no candidate asserted'}")
    lines.append("")
    with open(cw, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    reg_p = HERE / "EXPANSION-BASELINE.json"
    reg = load(reg_p) if reg_p.is_file() else {"mission": "PACK-EXPAND-004", "start_commit": "757f541ecef1da8acbbdf1f8a18af5ebb9e3672d", "crops": {}}
    reg["crops"][pack] = {"before_traits": before_traits, "before_domains": before_domains,
                          "before_records": before_files,
                          "after_traits": before_traits + len(concepts),
                          "after_domains": sorted(set(before_domains) | {d for c in concepts for d in c["domains"]}),
                          "after_records": len(man["record_files"]),
                          "added": added, "dropped_or_deferred": DROPPED.get(pack, "")}
    dump(reg_p, reg)
    rep_p = HERE / "CROP-EXPANSION-REPORT.md"
    if not rep_p.is_file():
        rep_p.write_text("# PACK-EXPAND-004 crop expansion report\n\nPer-crop additions, locators, dropped/deferred candidates and gaps. All new records are candidates pending independent review.\n", encoding="utf-8")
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
