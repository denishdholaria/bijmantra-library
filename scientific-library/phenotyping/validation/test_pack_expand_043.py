#!/usr/bin/env python3
"""PACK-EXPAND-043 regression tests: sesame remaining capsule and seed descriptors.

Offline/deterministic. Proves:
- the 344 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 96 distinct trait slugs / 384 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 345-384,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.6.11 [0,1],
  7.6.12 [1,2,3,4], 7.6.14 [1,2,3,4,99], 7.7.1 [1,2,3,4,5,6,99] and
  7.7.3 [1,2,3,4,99]; ordinal 7.6.15 [1,2] with value meanings; continuous
  7.6.9 and 7.6.10 in mm, 7.7.4 in % (unit inferred from printed
  'as a percentage') and 7.7.5 in g, all minimum 0 and no maximum printed;
- stages match what is printed: physiological maturity for 7.6.9 and
  7.6.10, immature stage of the capsule for 7.6.11, and no stage for the
  other seven descriptors;
- Fig. 21 p.44 and Fig. 22 p.45 references are retained for 7.7.1 and 7.7.3,
  and method caveats preserve sampling and protocol gaps;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 043-era totals (45 packs, 4,234 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-043"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-043"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "8104fe720a8e3bb8401d1f39a2106f27aee3438e"

MESOCARP_MEANINGS = [
    "1 = Thin",
    "2 = Thick",
]

TRAITS = {
    "mean-capsule-width-2004": {
        "descriptor": "7.6.9",
        "name": "Mean capsule width [mm]",
        "page": "43",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology", "reproductive"],
        "stage": "physiological maturity",
        "anatomy": "capsule (width)",
    },
    "mean-capsule-thickness-2004": {
        "descriptor": "7.6.10",
        "name": "Mean capsule thickness [mm]",
        "page": "43",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology", "reproductive"],
        "stage": "physiological maturity",
        "anatomy": "capsule (thickness)",
    },
    "anthocyanin-coloration-of-capsule-2004": {
        "descriptor": "7.6.11",
        "name": "Anthocyanin coloration of capsule",
        "page": "43",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology", "reproductive"],
        "stage": "immature stage of the capsule",
        "anatomy": "capsule (anthocyanin coloration)",
    },
    "colour-of-dry-capsules-2004": {
        "descriptor": "7.6.12",
        "name": "Colour of dry capsules",
        "page": "43",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4],
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (dry colour)",
    },
    "type-of-capsule-beak-2004": {
        "descriptor": "7.6.14",
        "name": "Type of capsule beak",
        "page": "43",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4, 99],
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (beak)",
    },
    "thickness-of-capsule-mesocarp-2004": {
        "descriptor": "7.6.15",
        "name": "Thickness of capsule mesocarp",
        "page": "43",
        "scale_type": "ordinal",
        "allowed": [1, 2],
        "value_meanings": MESOCARP_MEANINGS,
        "domains": ["morphology", "reproductive"],
        "anatomy": "capsule (mesocarp)",
    },
    "seed-coat-texture-2004": {
        "descriptor": "7.7.1",
        "name": "Seed coat texture",
        "page": "44",
        "figure": "Fig. 21",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4, 5, 6, 99],
        "domains": ["morphology", "seed"],
        "anatomy": "seed coat (texture)",
    },
    "seed-shape-2004": {
        "descriptor": "7.7.3",
        "name": "Seed shape",
        "page": "45",
        "figure": "Fig. 22",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4, 99],
        "domains": ["morphology", "seed"],
        "anatomy": "seed (shape)",
    },
    "seed-coat-percentage-2004": {
        "descriptor": "7.7.4",
        "name": "Seed coat percentage",
        "page": "45",
        "scale_type": "continuous",
        "unit": "%",
        "minimum": 0,
        "domains": ["seed", "quality"],
        "anatomy": "seed coat (percentage)",
    },
    "1000-seed-weight-2004": {
        "descriptor": "7.7.5",
        "name": "1000-seed weight [g]",
        "page": "45",
        "scale_type": "continuous",
        "unit": "g",
        "minimum": 0,
        "domains": ["seed", "yield-components"],
        "anatomy": "seed (1000-seed weight)",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "mean-capsule-width-2004": [
        "mean capsule width in mm",
        "five randomly selected capsules from the middle of the main stem",
        "each from a different plant at physiological maturity",
        "printed cross-reference (4.2.13)",
        "continuous mm with minimum 0 and no maximum printed",
        "printed p.43", "7.6.9",
    ],
    "mean-capsule-thickness-2004": [
        "mean capsule thickness in mm",
        "five randomly selected capsules at physiological maturity",
        "from the middle of the main stem",
        "no cross-reference printed",
        "continuous mm with minimum 0 and no maximum printed",
        "printed p.43", "7.6.10",
    ],
    "anthocyanin-coloration-of-capsule-2004": [
        "0 absent; 1 present",
        "immature stage of the capsule",
        "printed cross-reference (4.2.17)",
        "nominal presence/absence scale",
        "printed p.43", "7.6.11",
    ],
    "colour-of-dry-capsules-2004": [
        "1 green; 2 straw/yellow; 3 brown/tan; 4 purple",
        "sun dried",
        "nominal colour classes",
        "not ordered severity or moisture classes",
        "printed p.43", "7.6.12",
    ],
    "type-of-capsule-beak-2004": [
        "1 short; 2 long; 3 curved; 4 cleft; 99 other (specify in descriptor 7.8 remarks)",
        "mixed shape/length classes",
        "other category, not a quantity",
        "printed p.43", "7.6.14",
    ],
    "thickness-of-capsule-mesocarp-2004": [
        "1 thin; 2 thick",
        "printed cross-reference (4.2.19)",
        "no intermediate classes or thresholds",
        "printed p.43", "7.6.15",
    ],
    "seed-coat-texture-2004": [
        "1 smooth; 2 partially rough; 3 radially rough; 4 partially radially rough; 5 reticulately rough; 6 partially reticulately rough; 99 other (specify in descriptor 7.8 remarks)",
        "fig. 21 printed p.44",
        "printed cross-reference (4.3.2)",
        "nominal texture classes",
        "printed p.44", "7.7.1",
    ],
    "seed-shape-2004": [
        "1 oval with convex side; 2 oval with concave side; 3 elongated; 4 winged; 99 other (specify in descriptor 7.8 remarks)",
        "fig. 22 printed p.45",
        "nominal shape classes",
        "printed p.45", "7.7.3",
    ],
    "seed-coat-percentage-2004": [
        "seed coat percentage in percent",
        "dry-weight basis",
        "printed cross-reference (4.3.3)",
        "unit inferred from the printed phrase 'as a percentage'",
        "no bracketed unit printed",
        "minimum 0 and no maximum printed",
        "printed p.45", "7.7.4",
    ],
    "1000-seed-weight-2004": [
        "1000-seed weight in g",
        "weight in grams of 1000 random seeds taken from the bulk harvest",
        "printed cross-reference (4.3.4)",
        "continuous g with minimum 0 and no maximum printed",
        "printed p.45", "7.7.5",
    ],
}

METHOD_NEEDLES = {
    "mean-capsule-width-2004": [
        "five randomly selected capsules",
        "middle of the main stem",
        "each from a different plant",
        "physiological maturity",
        "five capsules from five different plants",
        "fresh or dried",
        "printed cross-reference (4.2.13)",
        "7.6.8", "7.6.10", "7.6.15",
    ],
    "mean-capsule-thickness-2004": [
        "repeating physiological maturity",
        "printing no cross-reference",
        "middle of the main stem",
        "five capsules from five different plants",
        "whole-capsule thickness",
        "7.6.9", "7.6.15",
    ],
    "anthocyanin-coloration-of-capsule-2004": [
        "immature stage of the capsule",
        "0 absent",
        "1 present",
        "printed cross-reference (4.2.17)",
        "nominal binary scale [0,1]",
        "not quantities or severity",
        "7.6.12",
    ],
    "colour-of-dry-capsules-2004": [
        "sun-dried capsules",
        "(sun dried)",
        "sample condition, not a plant stage",
        "not an ordered maturity or severity scale",
        "7.6.11", "7.7.2",
    ],
    "type-of-capsule-beak-2004": [
        "1 short", "2 long", "3 curved", "4 cleft",
        "99 other (specify in descriptor 7.8 remarks)",
        "short and long are length words mixed with curved and cleft shape classes",
        "other category not a quantity",
        "7.6.4", "7.6.13",
    ],
    "thickness-of-capsule-mesocarp-2004": [
        "printed cross-reference (4.2.19)",
        "1 thin or 2 thick",
        "ordinal two-state scale [1,2]",
        "no intermediate classes",
        "no thresholds",
        "7.6.10",
    ],
    "seed-coat-texture-2004": [
        "fig. 21",
        "printed cross-reference (4.3.2)",
        "1 smooth", "2 partially rough", "3 radially rough",
        "4 partially radially rough", "5 reticulately rough",
        "6 partially reticulately rough",
        "99 other (specify in descriptor 7.8 remarks)",
        "nominal scale [1,2,3,4,5,6,99]",
        "not one ordered severity scale",
        "7.7.2", "7.7.3",
    ],
    "seed-shape-2004": [
        "fig. 22",
        "1 oval with convex side", "2 oval with concave side",
        "3 elongated", "4 winged",
        "99 other (specify in descriptor 7.8 remarks)",
        "nominal scale [1,2,3,4,99]",
        "not measurements or an ordered size scale",
        "7.7.1", "7.6.4",
    ],
    "seed-coat-percentage-2004": [
        "printed cross-reference (4.3.3)",
        "percentage of seed weight",
        "dry weight basis",
        "unit '%' is inferred",
        "no bracketed unit is printed",
        "no maximum printed",
        "denominator includes the seed coat",
        "7.7.2", "7.7.5",
    ],
    "1000-seed-weight-2004": [
        "printed cross-reference (4.3.4)",
        "weight in grams of 1000 random seeds taken from the bulk harvest",
        "bulk harvest",
        "no maximum printed",
        "reconcile with the section 7 preamble",
        "no stage is asserted",
        "7.7.4", "8.1.7",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand043Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 043 assertions pin
        # the mission-era suffixes <= 384.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 384)
        self.assertEqual(self.baseline["before_records"], 344)
        self.assertEqual(self.baseline["after_records"], 384)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 86)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 96)
        self.assertEqual(self.baseline["before_trait_records"], 86)
        self.assertEqual(self.baseline["after_trait_records"], 96)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 384]
        self.assertEqual(len(era), 384)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 96)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(345, 385)))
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
        for n, rel in zip(range(345, 385), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n}-"), rel)
            rec = load(BASE / rel)
            self.assertEqual(int(rec["id"].split("-")[-1]), n, rel)
        self.assertEqual(len({r["id"] for r in self.records}), len(self.records))
        self.assertEqual(
            len({r["local_code"] for r in self.records}), len(self.records)
        )

    def test_preexisting_records_and_source_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 344)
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
        self.assertIn("PACK-EXPAND-042", note)
        self.assertIn("PACK-EXPAND-043 records (345-384)", note)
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
            if "figure" in meta:
                self.assertIn(meta["figure"], loc, r["local_code"])
            self.assertEqual(
                r["scope"]["taxon"], "Sesamum indicum L.", r["local_code"]
            )
            self.assertEqual(
                r["scope"]["anatomy"], meta["anatomy"], r["local_code"]
            )
            if "stage" in meta:
                self.assertEqual(
                    r["scope"]["stage"], meta["stage"], r["local_code"]
                )
            else:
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
        staged = {
            code: meta["stage"]
            for code, meta in TRAITS.items()
            if "stage" in meta
        }
        self.assertEqual(
            staged,
            {
                "mean-capsule-width-2004": "physiological maturity",
                "mean-capsule-thickness-2004": "physiological maturity",
                "anthocyanin-coloration-of-capsule-2004":
                    "immature stage of the capsule",
            },
        )
        for code, meta in TRAITS.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
            self.assertEqual(trait["scope"]["anatomy"], meta["anatomy"], code)
            if "stage" in meta:
                self.assertEqual(trait["scope"]["stage"], meta["stage"], code)
            else:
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
        self.assertGreaterEqual(total_records, 4234)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 384)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-043",
            "7.6.9", "7.6.10", "7.6.11", "7.6.12", "7.6.14", "7.6.15",
            "7.7.1", "7.7.3", "7.7.4", "7.7.5",
            "40 candidate records", "96 trait slugs / 384 records",
            "345-384", "byte-unchanged",
            "7.6.16 seeds per capsule", "7.6.17 seed dormancy",
            "section 7.7 is now fully represented",
            "nominal scales preserve printed states",
            "7.6.11 anthocyanin coloration of capsule [0,1]",
            "7.6.12 colour of dry capsules [1,2,3,4]",
            "7.6.14 type of capsule beak [1,2,3,4,99]",
            "7.7.1 seed coat texture [1,2,3,4,5,6,99]",
            "7.7.3 seed shape [1,2,3,4,99]",
            "ordinal 7.6.15 thickness of capsule mesocarp [1,2]",
            "continuous 7.7.4 seed coat percentage in %",
            "7.7.5 1000-seed weight in g",
            "unit inferred from printed 'as a percentage'; no bracketed unit printed",
            "99 is an other category not a quantity",
            "no intermediate classes or thresholds",
            "physiological maturity",
            "immature stage of the capsule",
            "no stage is asserted for the other seven 043 descriptors",
            "prints cross-reference (4.2.13)",
            "prints cross-reference (4.2.17)",
            "prints cross-reference (4.2.19)",
            "prints cross-reference (4.3.2)",
            "prints cross-reference (4.3.3)",
            "prints cross-reference (4.3.4)",
            "five randomly selected capsules",
            "(sun dried)",
            "(see fig. 21)",
            "(see fig. 22)",
            "dry weight basis",
            "1000 random seeds taken from the bulk harvest",
            "fig. 21", "fig. 22",
            "38 co_*.xlsx workbooks",
            "no local sesame crop-ontology workbook",
            "no co mapping is accepted",
            "accessed_date 2026-12-24",
            "remaining manual descriptors not started",
            "8.2.2 amino acid composition", "8.2.4 oil composition",
            "8.2.5 oil stability", "8.3.2 micronutrients content",
            "8.3.3 anti-nutritional factors",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-043", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-043", "PACK-EXPAND-042", "PACK-EXPAND-041",
            "PACK-EXPAND-007", "Mission 030",
            "384 records", "96 source-specific",
            "344 records", "86 source-specific",
            "304 records", "76 source-specific",
            "7.6.9", "7.6.10", "7.6.11", "7.6.12", "7.6.14", "7.6.15",
            "7.7.1", "7.7.3", "7.7.4", "7.7.5",
            "continuous `mm`", "nominal `[0, 1]`",
            "nominal `[1, 2, 3, 4]`", "nominal `[1, 2, 3, 4, 99]`",
            "ordinal `[1, 2]`", "nominal `[1, 2, 3, 4, 5, 6, 99]`",
            "continuous `%`", "continuous `g`",
            "printed cross-reference `(4.2.13)`",
            "`(4.2.17)`", "`(4.2.19)`", "`(4.3.2)`", "`(4.3.3)`",
            "`(4.3.4)`", "Fig. 21 p.44", "Fig. 22 p.45",
            "physiological maturity", "immature stage of the capsule",
            "No stage is asserted",
            "no stage is asserted for the other seven 043 descriptors",
            "sample condition, not a plant stage",
            "dry-weight basis", "candidate only",
            "No CO mapping is accepted",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-042 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-043 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.6.9", "7.6.10", "7.6.11", "7.6.12", "7.6.14", "7.6.15",
            "7.7.1", "7.7.3", "7.7.4", "7.7.5",
            "no local co index for sesame", "index absent, not searched",
            "nominal `[0, 1]`", "nominal `[1, 2, 3, 4]`",
            "nominal `[1, 2, 3, 4, 99]`", "ordinal `[1, 2]`",
            "nominal `[1, 2, 3, 4, 5, 6, 99]`",
            "continuous mm", "continuous %", "continuous g",
            "printed cross-reference (4.2.13)",
            "printed cross-reference (4.2.17)",
            "printed cross-reference (4.2.19)",
            "printed cross-reference (4.3.2)",
            "printed cross-reference (4.3.3)",
            "printed cross-reference (4.3.4)",
            "fig. 21 reference (p.44)", "fig. 22 reference (p.45)",
            "immature stage of the capsule", "no stage printed",
            "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
