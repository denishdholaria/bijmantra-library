#!/usr/bin/env python3
"""PACK-EXPAND-042 regression tests: sesame remaining inflorescence and capsule descriptors.

Offline/deterministic. Proves:
- the 304 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 86 distinct trait slugs / 344 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 305-344,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.5.19 [0,1],
  7.5.20 [1,2,99], 7.5.21 [0,1], 7.6.3 [1,2], 7.6.4 [1,2,3,4], 7.6.5 [1,2]
  and 7.6.7 [1,2,3]; ordinal 7.5.22 [1,2,3] and 7.6.6 [0,3,5,7] with value
  meanings; continuous 7.5.18 in mm with minimum 0 and no invented maximum;
- no stage is asserted for any of the ten descriptors (none is printed), and
  method caveats preserve sampling and protocol gaps;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 042-era totals (45 packs, 4,194 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-042"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-042"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "cbb633323b3b9b2dea5dbda0aa8ec93c01accdc0"

HAIR_MEANINGS = [
    "0 = Glabrous (hair absent)",
    "3 = Weak or sparse",
    "5 = Medium",
    "7 = Strong or profuse",
]
STYLE_MEANINGS = [
    "1 = Short (stigma terminating below the position of anthers)",
    "2 = Medium (stigma position at anther's level)",
    "3 = Long (stigma protruding outside the position of anthers)",
]

TRAITS = {
    "length-of-longest-lip-2004": {
        "descriptor": "7.5.18",
        "name": "Length of the longest lip [mm]",
        "page": "40",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology", "reproductive"],
        "anatomy": "corolla (longest lip)",
    },
    "foveola-absence-presence-2004": {
        "descriptor": "7.5.19",
        "name": "Absence/presence of foveola",
        "page": "40",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology", "reproductive"],
        "anatomy": "corolla (interior foveola)",
    },
    "anther-filament-colour-2004": {
        "descriptor": "7.5.20",
        "name": "Anther filament colour",
        "page": "41",
        "scale_type": "nominal",
        "allowed": [1, 2, 99],
        "domains": ["reproductive", "quality"],
        "anatomy": "anther filament (colour)",
    },
    "anther-connective-tip-gland-2004": {
        "descriptor": "7.5.21",
        "name": "Anther connective tip gland",
        "page": "41",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology", "reproductive"],
        "anatomy": "anther connective tip (gland)",
    },
    "style-length-2004": {
        "descriptor": "7.5.22",
        "name": "Style length",
        "page": "41",
        "scale_type": "ordinal",
        "allowed": [1, 2, 3],
        "value_meanings": STYLE_MEANINGS,
        "domains": ["morphology", "reproductive"],
        "anatomy": "style (stigma position relative to anthers)",
    },
    "carpels-per-capsule-2004": {
        "descriptor": "7.6.3",
        "name": "Number of carpels per capsule",
        "page": "41",
        "scale_type": "nominal",
        "allowed": [1, 2],
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (carpels)",
    },
    "bicarpellate-capsule-shape-2004": {
        "descriptor": "7.6.4",
        "name": "Bicarpellate capsule shape",
        "page": "42",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4],
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (bicarpellate, shape)",
    },
    "capsule-arrangement-2004": {
        "descriptor": "7.6.5",
        "name": "Capsule arrangement",
        "page": "42",
        "scale_type": "nominal",
        "allowed": [1, 2],
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (arrangement)",
    },
    "capsule-hairiness-2004": {
        "descriptor": "7.6.6",
        "name": "Capsule hairiness",
        "page": "42",
        "scale_type": "ordinal",
        "allowed": [0, 3, 5, 7],
        "value_meanings": HAIR_MEANINGS,
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (hairiness)",
    },
    "capsule-hair-shape-2004": {
        "descriptor": "7.6.7",
        "name": "Shape of capsule hair",
        "page": "43",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (hair)",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "length-of-longest-lip-2004": [
        "longest corolla lip length in mm",
        "continuous mm with minimum 0 and no maximum printed",
        "printed p.40", "7.5.18",
    ],
    "foveola-absence-presence-2004": [
        "0 absent; 1 present",
        "small v- or w-shaped depression in the interior middle of the corolla below the lower lip",
        "fig. 18 printed p.40", "printed p.40", "7.5.19",
    ],
    "anther-filament-colour-2004": [
        "1 white; 2 white with violet dots; 99 other (specify in descriptor 7.8 remarks)",
        "printed p.41", "7.5.20",
    ],
    "anther-connective-tip-gland-2004": [
        "0 absent; 1 present", "anther connective tip gland",
        "printed p.41", "7.5.21",
    ],
    "style-length-2004": [
        "1 short (stigma terminating below the position of anthers)",
        "2 medium (stigma position at anther's level)",
        "3 long (stigma protruding outside the position of anthers)",
        "printed cross-reference (4.2.6)",
        "ordered positional classes, not mm measurements",
        "printed p.41", "7.5.22",
    ],
    "carpels-per-capsule-2004": [
        "1 bicarpellate; 2 tetracarpellate",
        "printed cross-reference (4.2.15)",
        "class labels, not numeric carpel counts",
        "printed p.41", "7.6.3",
    ],
    "bicarpellate-capsule-shape-2004": [
        "1 tapered at apex; 2 narrow oblong; 3 broad oblong; 4 square",
        "bicarpellate capsule from the middle of the main stem",
        "fig. 19 printed p.42", "printed cross-reference (4.2.14)",
        "not an ordered size scale", "printed p.42", "7.6.4",
    ],
    "capsule-arrangement-2004": [
        "1 monocapsular; 2 multicapsular (record the number of capsules per node in descriptor 7.8 remarks)",
        "fig. 20 printed p.42", "printed p.42", "7.6.5",
    ],
    "capsule-hairiness-2004": [
        "0 glabrous (hair absent)", "3 weak or sparse", "5 medium",
        "7 strong or profuse", "fig. 6 printed p.31",
        "fig. 10 printed p.33", "no intermediate codes are printed",
        "printed p.42", "7.6.6",
    ],
    "capsule-hair-shape-2004": [
        "1 short and straight; 2 medium and straight; 3 long and bent",
        "fig. 7 printed p.31", "printed p.43", "7.6.7",
    ],
}

METHOD_NEEDLES = {
    "length-of-longest-lip-2004": [
        "length of the longest lip measured in mm",
        "longest lip when lips differ", "lip endpoints",
        "mean of at least five measurements per accession",
        "no stage is asserted", "7.5.7", "7.5.9", "7.5.22",
    ],
    "foveola-absence-presence-2004": [
        "small v or w shaped depression",
        "interior middle of the corolla below the lower lip",
        "fig. 18 printed p.40", "nominal binary scale [0,1]",
        "do not infer depth or area", "no stage is asserted",
        "7.5.16", "7.5.17",
    ],
    "anther-filament-colour-2004": [
        "1 white, 2 white with violet dots, 99 other",
        "99 is an other category and not a quantity",
        "no stage is asserted", "7.5.21", "7.5.14",
    ],
    "anther-connective-tip-gland-2004": [
        "anther connective tip gland", "nominal binary scale [0,1]",
        "do not rank, average or treat as number of glands",
        "no stage is asserted", "7.5.20", "7.5.4", "7.4.15",
    ],
    "style-length-2004": [
        "printed cross-reference (4.2.6)",
        "stigma terminating below the position of anthers",
        "stigma position at anther's level",
        "stigma protruding outside the position of anthers",
        "ordinal three-state scale [1,2,3]",
        "intervals are not equal", "no stage is asserted", "7.5.7",
    ],
    "carpels-per-capsule-2004": [
        "printed cross-reference (4.2.15)",
        "1 bicarpellate, 2 tetracarpellate",
        "class labels, not direct numeric carpel counts",
        "no stage is asserted", "7.6.2", "7.6.4",
    ],
    "bicarpellate-capsule-shape-2004": [
        "printed cross-reference (4.2.14)",
        "capsule from the middle of main stem", "(see fig. 19)",
        "1 tapered at apex, 2 narrow oblong, 3 broad oblong, 4 square",
        "not an ordered size scale", "tetracarpellate capsules",
        "no stage is asserted", "7.6.3", "7.6.5", "7.6.8",
    ],
    "capsule-arrangement-2004": [
        "1 monocapsular, 2 multicapsular", "(see fig. 20)",
        "record the number of capsules per node in descriptor 7.8 remarks",
        "nominal binary scale [1,2]", "no stage is asserted", "7.6.1", "7.6.3",
    ],
    "capsule-hairiness-2004": [
        "printed cross-reference (4.2.16)", "see fig. 6 and 10",
        "ordinal four-state source scale [0,3,5,7]",
        "do not interpolate missing codes (1, 2, 4, 6)",
        "fig. 6 printed p.31", "fig. 10 printed p.33",
        "no stage is asserted", "7.6.7", "7.5.10",
    ],
    "capsule-hair-shape-2004": [
        "(see fig. 7)", "1 short and straight, 2 medium and straight, 3 long and bent",
        "nominal scale [1,2,3]", "do not treat codes as length measurements",
        "fig. 7 printed p.31", "no stage is asserted", "7.6.6", "7.5.11",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand042Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 042 assertions pin
        # the mission-era suffixes <= 344.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 344)
        self.assertEqual(self.baseline["before_records"], 304)
        self.assertEqual(self.baseline["after_records"], 344)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 76)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 86)
        self.assertEqual(self.baseline["before_trait_records"], 76)
        self.assertEqual(self.baseline["after_trait_records"], 86)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 344]
        self.assertEqual(len(era), 344)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 86)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(305, 345)))
        self.assertTrue(all(r["id"].startswith(ID_PREFIX) for r in new))
        self.assertTrue(all(r["namespace"] == NAMESPACE for r in new))
        self.assertEqual(
            {r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS
        )
        by_slug = {}
        for r in new:
            by_slug.setdefault(r["local_code"].rsplit("-", 1)[0], set()).add(
                r["kind"]
            )
        for code in NEW_TRAITS:
            self.assertTrue(code.endswith("-2004"), code)
            self.assertIn(code, slugs, code)
            self.assertEqual(
                by_slug[code], {"trait", "method", "scale", "variable"}, code
            )
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 40)
        for n, rel in zip(range(305, 345), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)
            rec = load(BASE / rel)
            self.assertEqual(int(rec["id"].split("-")[-1]), n, rel)
        self.assertEqual(len({r["id"] for r in self.records}), len(self.records))
        self.assertEqual(
            len({r["local_code"] for r in self.records}), len(self.records)
        )

    def test_preexisting_records_and_source_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 304)
        self.assertEqual(
            sha(BASE / "sources/ipgri2004.json"),
            self.baseline["source_file_sha256"],
            "source file changed",
        )
        locks = load(BASE / "record-locks.sha256.json")["files"]
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")

    def test_source_metadata_unchanged(self):
        srcs = [load(BASE / rel) for rel in self.manifest["source_files"]]
        self.assertEqual(len(srcs), 1)
        src = srcs[0]
        self.assertEqual(src["id"], SOURCE_ID)
        self.assertEqual(src["release"], RELEASE)
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        self.assertEqual(
            src["title"], "Descriptors for sesame (Sesamum spp.) (2004)"
        )
        self.assertEqual(src["url"], "https://hdl.handle.net/10568/72609")
        self.assertIn("Full PDF read", src["evidence_locator"])
        self.assertIn("8.1.2", src["evidence_locator"])
        self.assertEqual(self.baseline["source"]["sha256"], SHA)
        self.assertEqual(self.baseline["source"]["release"], RELEASE)
        self.assertTrue(self.baseline["source"]["sha_match"])
        self.assertIn(
            "re-verified 2026-12-24", self.baseline["source"]["retrieved_via"]
        )
        self.assertIn("CGSPACE", self.baseline["source"]["retrieved_via"])
        note = self.baseline["pre_existing_metadata_note"]
        self.assertIn("Records 01-16", note)
        self.assertIn("PACK-EXPAND-007", note)
        self.assertIn("PACK-EXPAND-023", note)
        self.assertIn("PACK-EXPAND-037", note)
        self.assertIn("PACK-EXPAND-038", note)
        self.assertIn("PACK-EXPAND-039", note)
        self.assertIn("PACK-EXPAND-040", note)
        self.assertIn("PACK-EXPAND-041", note)
        self.assertIn("PACK-EXPAND-042 records (305-344)", note)
        self.assertIn("accessed_date 2026-12-24", note)
        foundation = self.baseline["foundation"]
        self.assertEqual(foundation["branch"], "main")
        self.assertEqual(foundation["commit"], START_COMMIT)
        self.assertIsNone(foundation["pull_request"])
        self.assertTrue(foundation["direct_to_main"])
        self.assertEqual(self.baseline["start_commit"], START_COMMIT)
        self.assertIn("absent", self.baseline["co_workbook"]["status"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        added_by_code = {x["trait"]: x for x in self.baseline["added"]}
        self.assertEqual(len(added_by_code), 10)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            meta = TRAITS[code]
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(
                r["evidence_class"], "verified-primary", r["local_code"]
            )
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertEqual(r["namespace"], NAMESPACE, r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            dumped = json.dumps(r, ensure_ascii=False).lower()
            self.assertNotIn("review", dumped, r["local_code"])
            self.assertNotIn("approval", dumped, r["local_code"])
            self.assertEqual(
                r["provenance"]["source_release"], RELEASE, r["local_code"]
            )
            self.assertEqual(
                r["provenance"]["accessed_date"], "2026-12-24", r["local_code"]
            )
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("PDF sha256", loc, r["local_code"])
            self.assertIn("Descriptors for sesame", loc, r["local_code"])
            self.assertIn("2004", loc, r["local_code"])
            locator_head = (
                f"characterization descriptor {meta['descriptor']} {meta['name']}"
            )
            self.assertIn(locator_head, loc, r["local_code"])
            self.assertIn(f"printed p.{meta['page']}", loc, r["local_code"])
            self.assertEqual(
                r["scope"]["taxon"], "Sesamum indicum L.", r["local_code"]
            )
            self.assertEqual(
                r["scope"]["anatomy"], meta["anatomy"], r["local_code"]
            )
            self.assertNotIn("stage", r["scope"], r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(
                    r["details"]["documentation_level"], "D2", r["local_code"]
                )
                self.assertEqual(
                    r["details"]["trait_domains"], meta["domains"], r["local_code"]
                )
                for domain in r["details"]["trait_domains"]:
                    self.assertIn(
                        domain, report["coverage_domains"], r["local_code"]
                    )
            if r["kind"] == "variable":
                for field, expected_kind in (
                    ("trait_ref", "trait"),
                    ("method_ref", "method"),
                    ("scale_ref", "scale"),
                ):
                    ref = r["details"][field]
                    self.assertIn(
                        (ref["id"], ref["version"]), by_key, r["local_code"]
                    )
                    target = by_key[(ref["id"], ref["version"])]
                    self.assertEqual(target["kind"], expected_kind, r["local_code"])
                    self.assertEqual(
                        target["local_code"].rsplit("-", 1)[0], code,
                        r["local_code"],
                    )
                    self.assertEqual(
                        target["namespace"], NAMESPACE, r["local_code"]
                    )
                self.assertEqual(
                    r["details"]["experimental_verification"], "none",
                    r["local_code"],
                )
                self.assertEqual(
                    r["details"]["comparability"], "insufficient evidence",
                    r["local_code"],
                )
                self.assertEqual(
                    r["details"]["documentation_level"], "D2", r["local_code"]
                )
        for code, meta in TRAITS.items():
            entry = added_by_code[code]
            self.assertEqual(entry["descriptor"], meta["descriptor"])
            self.assertEqual(entry["name"], meta["name"])
            self.assertEqual(entry["domains"], meta["domains"])
            self.assertEqual(entry["scale_type"], meta["scale_type"])
            if "allowed" in meta:
                self.assertEqual(entry["allowed_values"], meta["allowed"])
                if "value_meanings" in meta:
                    self.assertEqual(
                        entry["value_meanings"], meta["value_meanings"]
                    )
            if "unit" in meta:
                self.assertEqual(entry["unit"], meta["unit"])
                self.assertEqual(entry["minimum"], meta["minimum"])
                self.assertNotIn("maximum", entry, code)
            self.assertIn(
                f"characterization descriptor {meta['descriptor']} {meta['name']}",
                entry["locator"],
            )
            self.assertIn(f"printed p.{meta['page']}", entry["locator"])
            self.assertEqual(entry["source_id"], SOURCE_ID)

    def test_scales_units_and_bounds(self):
        for code, meta in TRAITS.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], meta["scale_type"], code)
            domain = details["value_domain"]
            if meta["scale_type"] in ("nominal", "ordinal"):
                self.assertEqual(domain["allowed_values"], meta["allowed"], code)
                self.assertNotIn("minimum", domain, code)
                self.assertNotIn("maximum", domain, code)
                self.assertNotIn("unit", details, code)
                if "value_meanings" in meta:
                    self.assertEqual(
                        domain["value_meanings"], meta["value_meanings"], code
                    )
                else:
                    self.assertNotIn("value_meanings", domain, code)
            else:
                self.assertEqual(details["scale_type"], "continuous", code)
                self.assertEqual(details["unit"], meta["unit"], code)
                self.assertEqual(domain["minimum"], meta["minimum"], code)
                self.assertNotIn("maximum", domain, code)
                self.assertNotIn("allowed_values", domain, code)
                self.assertNotIn("value_meanings", domain, code)
            desc = domain["description"].lower()
            for needle in SCALE_NEEDLES[code]:
                self.assertIn(needle.lower(), desc, f"{code}: missing {needle!r}")

    def test_scope_stages_and_anatomy(self):
        for code, meta in TRAITS.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
            self.assertEqual(trait["scope"]["anatomy"], meta["anatomy"], code)
            # No stage is printed for any of the ten 042 descriptors.
            self.assertNotIn("stage", trait["scope"], code)

    def test_method_caveats_preserved(self):
        for code in NEW_TRAITS:
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            details = method["details"]
            self.assertTrue(details.get("procedure"), code)
            self.assertTrue(details.get("sampling_unit"), code)
            self.assertTrue(details.get("assumptions"), code)
            self.assertTrue(
                any("declare" in a.lower() for a in details["assumptions"]),
                code,
            )
            text = json.dumps(details, ensure_ascii=False).lower()
            for needle in METHOD_NEEDLES[code]:
                self.assertIn(needle.lower(), text, f"{code}: missing {needle!r}")

    def test_programme_threshold_and_totals(self):
        packs = sorted(
            d for d in (PHENO / "crops").iterdir()
            if (d / "0.1.0/manifest.json").exists()
        )
        self.assertGreaterEqual(len(packs), 45)
        total_records = 0
        total_sources = 0
        for pack in packs:
            manifest = load(pack / "0.1.0/manifest.json")
            total_records += len(manifest["record_files"])
            total_sources += len(manifest["source_files"])
            slugs = set()
            for rel in manifest["record_files"]:
                rec = load(pack / "0.1.0" / rel)
                if rec["kind"] == "trait":
                    slugs.add(rec["local_code"].removesuffix("-trait"))
            self.assertGreaterEqual(len(slugs), 16, pack.name)
        # Append-only: later missions may only grow the programme totals.
        self.assertGreaterEqual(total_records, 4194)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 344)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-042",
            "7.5.18", "7.5.19", "7.5.20", "7.5.21", "7.5.22",
            "7.6.3", "7.6.4", "7.6.5", "7.6.6", "7.6.7",
            "40 candidate records", "86 trait slugs / 344 records",
            "305-344", "byte-unchanged",
            "descriptor 7.5.22 completes section 7.5",
            "7.6.9-7.6.12, 7.6.14 and 7.6.15 remain outstanding",
            "nominal scales preserve printed states",
            "7.5.19 absence/presence of foveola [0,1]",
            "7.5.20 anther filament colour [1,2,99]",
            "7.5.21 anther connective tip gland [0,1]",
            "7.6.3 number of carpels per capsule [1,2]",
            "7.6.4 bicarpellate capsule shape [1,2,3,4]",
            "7.6.5 capsule arrangement [1,2]",
            "7.6.7 shape of capsule hair [1,2,3]",
            "ordinal 7.5.22 style length [1,2,3]",
            "ordinal 7.6.6 capsule hairiness [0,3,5,7]",
            "continuous 7.5.18 length of the longest lip in mm with minimum 0 and no maximum printed",
            "99 is an other category not a quantity",
            "no intermediate codes",
            "no stage is asserted for any of the ten 042 descriptors",
            "length of the longest lip measured in mm",
            "small v or w shaped depression in the interior middle of the corolla below the lower lip",
            "1 white, 2 white with violet dots, 99 other",
            "anther connective tip gland",
            "printed cross-reference (4.2.6)",
            "printed cross-reference (4.2.15)",
            "capsule from the middle of main stem",
            "(see fig. 19)", "(see fig. 20)",
            "record multicapsular capsules per node in descriptor 7.8 remarks",
            "printed cross-reference (4.2.16)",
            "(see fig. 6 and 10)",
            "fig. 6 p.31, fig. 10 p.33",
            "(see fig. 7)", "fig. 7 p.31",
            "mean of at least five measurements per accession",
            "38 co_*.xlsx workbooks", "no local sesame crop-ontology workbook",
            "no co mapping is accepted", "accessed_date 2026-12-24",
            "remaining manual descriptors not started",
            "7.6.9 mean capsule width", "7.6.10 mean capsule thickness",
            "7.6.11 anthocyanin coloration of capsule",
            "7.6.12 colour of dry capsules",
            "7.6.14 type of capsule beak",
            "7.6.15 thickness of capsule mesocarp",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-042", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-042", "PACK-EXPAND-041", "PACK-EXPAND-040",
            "PACK-EXPAND-039", "PACK-EXPAND-038", "PACK-EXPAND-037",
            "PACK-EXPAND-023", "PACK-EXPAND-007", "Mission 030",
            "344 records", "86 source-specific",
            "304 records", "76 source-specific",
            "264 records", "66 source-specific",
            "224 records", "56 source-specific",
            "184 records", "46 source-specific",
            "144 records", "36 source-specific",
            "104 records", "26 source-specific",
            "7.5.18", "7.5.19", "7.5.20", "7.5.21", "7.5.22",
            "7.6.3", "7.6.4", "7.6.5", "7.6.6", "7.6.7",
            "continuous `mm`", "nominal `[0, 1]`", "nominal `[1, 2, 99]`",
            "ordinal `[1, 2, 3]`", "printed cross-reference `(4.2.6)`",
            "nominal `[1, 2]`", "printed cross-reference `(4.2.15)`",
            "nominal `[1, 2, 3, 4]`", "printed cross-reference `(4.2.14)`",
            "Fig. 19 p.42", "Fig. 20 p.42", "ordinal `[0, 3, 5, 7]`",
            "Fig. 6 p.31", "Fig. 10 p.33",
            "printed cross-reference `(4.2.16)`", "Fig. 7 p.31",
            "No stage is asserted", "candidate only",
            "No CO mapping is accepted",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-041 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-042 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.5.18", "7.5.19", "7.5.20", "7.5.21", "7.5.22",
            "7.6.3", "7.6.4", "7.6.5", "7.6.6", "7.6.7",
            "no local co index for sesame", "index absent, not searched",
            "nominal `[0, 1]`", "nominal `[1, 2, 99]`",
            "ordinal `[1, 2, 3]`", "printed cross-reference (4.2.6)",
            "nominal `[1, 2]`", "printed cross-reference (4.2.15)",
            "nominal `[1, 2, 3, 4]`", "printed cross-reference (4.2.14)",
            "fig. 19 reference (p.42)", "fig. 20 reference (p.42)",
            "ordinal `[0, 3, 5, 7]`", "printed cross-reference (4.2.16)",
            "fig. 6 (p.31) and fig. 10 (p.33)",
            "fig. 7 reference (p.31)",
            "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
