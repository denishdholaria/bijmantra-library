#!/usr/bin/env python3
"""PACK-EXPAND-039 regression tests: sesame leaf margin, dimensions, glands and angle.

Offline/deterministic. Proves:
- the 184 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 56 distinct trait slugs / 224 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 185-224,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.4.7 [1,2,3]
  and 7.4.15 [0,1]; ordinal 7.4.8 [0,3,5,7] with value meanings and
  "most common state" wording; ordinal 7.4.16 [1,2,3] with threshold
  classes and value meanings; continuous 7.4.9-7.4.14 in cm with minimum 0
  and no invented maximum;
- the printed stage beginning of flowering is preserved for 7.4.8 and no
  stage is invented for the other nine; method caveats preserve sampling
  and protocol gaps;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 039-era totals (45 packs, 4,074 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-039"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-039"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "d5f09b97bffa4424667a9466673395f322c03553"
STAGE_BEGIN = "beginning of flowering"

TRAITS = {
    "basal-leaf-margin-2004": {
        "descriptor": "7.4.7",
        "name": "Basal leaf margin",
        "page": "35",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology"],
        "anatomy": "basal leaf (margin)",
    },
    "basal-leaf-lobe-incision-2004": {
        "descriptor": "7.4.8",
        "name": "Lobe incision of basal leaf",
        "page": "35",
        "scale_type": "ordinal",
        "allowed": [0, 3, 5, 7],
        "value_meanings": [
            "0 = Absent (leaf entire)",
            "3 = Weak",
            "5 = Medium",
            "7 = Strong (three or more lobes)",
        ],
        "domains": ["morphology"],
        "anatomy": "basal leaf (lobe incision, lower half of main stem)",
        "stage": STAGE_BEGIN,
    },
    "basal-leaf-length-2004": {
        "descriptor": "7.4.9",
        "name": "Length of basal leaf [cm]",
        "page": "36",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "basal leaf",
    },
    "basal-leaf-width-2004": {
        "descriptor": "7.4.10",
        "name": "Width of basal leaf [cm]",
        "page": "36",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "basal leaf",
    },
    "middle-leaf-length-2004": {
        "descriptor": "7.4.11",
        "name": "Length of middle (mid-level/mid-height) leaf [cm]",
        "page": "36",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "middle leaf",
    },
    "middle-leaf-width-2004": {
        "descriptor": "7.4.12",
        "name": "Width of middle (mid-level/mid-height) leaf [cm]",
        "page": "36",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "middle leaf",
    },
    "top-leaf-length-2004": {
        "descriptor": "7.4.13",
        "name": "Length of top leaf [cm]",
        "page": "36",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "top leaf",
    },
    "top-leaf-width-2004": {
        "descriptor": "7.4.14",
        "name": "Width of top leaf [cm]",
        "page": "36",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "top leaf",
    },
    "leaf-glands-2004": {
        "descriptor": "7.4.15",
        "name": "Leaf glands",
        "page": "36",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology"],
        "anatomy": "leaf (glands)",
    },
    "leaf-angle-main-stem-2004": {
        "descriptor": "7.4.16",
        "name": "Leaf angle to main stem",
        "page": "36",
        "scale_type": "ordinal",
        "allowed": [1, 2, 3],
        "value_meanings": [
            "1 = Acute (<90°)",
            "2 = Horizontal (=90°)",
            "3 = Drooping (>90°)",
        ],
        "domains": ["morphology"],
        "anatomy": "leaf angle to main stem",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "basal-leaf-margin-2004": [
        "1 entire", "2 serrate", "3 dentate", "fig. 14", "printed p.35",
        "7.4.7",
    ],
    "basal-leaf-lobe-incision-2004": [
        "0 absent (leaf entire)", "3 weak", "5 medium",
        "7 strong (three or more lobes)", "fig. 15 printed p.35",
        "no intermediate codes are printed", "most common state", "7.4.8",
    ],
    "basal-leaf-length-2004": [
        "mean length in cm of five leaves from the basal portion of the main stem",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.36", "7.4.9",
    ],
    "basal-leaf-width-2004": [
        "mean width in cm of five leaves from the basal portion of the main stem",
        "continuous cm with minimum 0", "no maximum printed",
        "width location", "printed p.36", "7.4.10",
    ],
    "middle-leaf-length-2004": [
        "mean length in cm of five leaves from the middle portion of the main stem",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.36", "7.4.11",
    ],
    "middle-leaf-width-2004": [
        "mean width in cm measured at the widest point of five leaves from the middle portion of the main stem",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.36", "7.4.12",
    ],
    "top-leaf-length-2004": [
        "mean length in cm of five leaves from the top of the main stem at five cm below the apex",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.36", "7.4.13",
    ],
    "top-leaf-width-2004": [
        "mean width in cm measured at the widest point of five leaves from the top of the main stem at five cm below the apex",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.36", "7.4.14",
    ],
    "leaf-glands-2004": [
        "0 absent", "1 present", "printed p.36", "7.4.15",
    ],
    "leaf-angle-main-stem-2004": [
        "1 acute (<90°)", "2 horizontal (=90°)", "3 drooping (>90°)",
        "measured on the main stem and not on branches", "fig. 16",
        "printed p.36", "grouped threshold classes, not measured degrees",
        "7.4.16",
    ],
}

METHOD_NEEDLES = {
    "basal-leaf-margin-2004": [
        "definition of basal leaves", "tooth orientation criteria",
        "nominal three-state scale [1,2,3]", "no stage is asserted",
        "7.4.8", "7.4.6",
    ],
    "basal-leaf-lobe-incision-2004": [
        "lower half of the main stem at beginning of flowering",
        "most common state", "ordinal four-state source scale [0,3,5,7]",
        "do not interpolate missing codes", "scope stage is 'beginning of flowering'",
        "7.4.7", "7.4.5", "7.4.6",
    ],
    "basal-leaf-length-2004": [
        "mean length of five leaves from the basal portion",
        "mean of at least five measurements per accession",
        "continuous length in cm", "no stage is asserted", "7.4.10", "7.4.17",
        "7.4.11", "7.4.13",
    ],
    "basal-leaf-width-2004": [
        "does not state 'measured at the widest point'",
        "mean width of five leaves from the basal portion",
        "continuous width in cm", "no stage is asserted",
        "do not assume widest-point measurement", "7.4.9", "7.4.12", "7.4.14",
    ],
    "middle-leaf-length-2004": [
        "middle, mid-level and mid-height",
        "mean length of five leaves from the middle portion",
        "continuous length in cm", "no stage is asserted", "7.4.9", "7.4.13",
    ],
    "middle-leaf-width-2004": [
        "mean width measured at the widest point of five leaves",
        "continuous width in cm", "no stage is asserted", "7.4.10", "7.4.14",
    ],
    "top-leaf-length-2004": [
        "five cm below the apex",
        "mean length of five leaves from the top of the main stem",
        "continuous length in cm", "no stage is asserted", "7.4.9", "7.4.11",
    ],
    "top-leaf-width-2004": [
        "five cm below the apex", "widest point",
        "continuous width in cm", "no stage is asserted", "7.4.10", "7.4.12",
    ],
    "leaf-glands-2004": [
        "no definition or size threshold for a gland",
        "nominal binary scale [0,1]", "gland count", "no stage is asserted",
        "7.1.1", "7.4.2", "7.4.21",
    ],
    "leaf-angle-main-stem-2004": [
        "measured on the main stem and not on the branches",
        "acute (<90°)", "horizontal (=90°)", "drooping (>90°)",
        "ordinal three-class scale [1,2,3]",
        "do not convert codes to continuous degree values",
        "no stage is asserted", "7.4.4", "7.3.7",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand039Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 039 assertions pin
        # the mission-era suffixes <= 224.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 224)
        self.assertEqual(self.baseline["before_records"], 184)
        self.assertEqual(self.baseline["after_records"], 224)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 46)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 56)
        self.assertEqual(self.baseline["before_trait_records"], 46)
        self.assertEqual(self.baseline["after_trait_records"], 56)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 224]
        self.assertEqual(len(era), 224)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 56)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(185, 225)))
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
        for n, rel in zip(range(185, 225), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 184)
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
        self.assertIn("re-verified 2026-12-24", self.baseline["source"]["retrieved_via"])
        self.assertIn("CGSPACE", self.baseline["source"]["retrieved_via"])
        note = self.baseline["pre_existing_metadata_note"]
        self.assertIn("Records 01-16", note)
        self.assertIn("PACK-EXPAND-007", note)
        self.assertIn("PACK-EXPAND-023", note)
        self.assertIn("PACK-EXPAND-037", note)
        self.assertIn("PACK-EXPAND-038", note)
        self.assertIn("PACK-EXPAND-039 records (185-224)", note)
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
            self.assertEqual(r["evidence_class"], "verified-primary", r["local_code"])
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
            self.assertEqual(r["scope"]["taxon"], "Sesamum indicum L.", r["local_code"])
            self.assertEqual(r["scope"]["anatomy"], meta["anatomy"], r["local_code"])
            if "stage" in meta:
                self.assertEqual(r["scope"]["stage"], meta["stage"], r["local_code"])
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
                    self.assertIn(domain, report["coverage_domains"], r["local_code"])
            if r["kind"] == "variable":
                for field, expected_kind in (
                    ("trait_ref", "trait"),
                    ("method_ref", "method"),
                    ("scale_ref", "scale"),
                ):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    target = by_key[(ref["id"], ref["version"])]
                    self.assertEqual(target["kind"], expected_kind, r["local_code"])
                    self.assertEqual(
                        target["local_code"].rsplit("-", 1)[0], code,
                        r["local_code"],
                    )
                    self.assertEqual(target["namespace"], NAMESPACE, r["local_code"])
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
                    self.assertEqual(entry["value_meanings"], meta["value_meanings"])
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
        self.assertGreaterEqual(total_records, 4074)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 224)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-039",
            "7.4.7", "7.4.8", "7.4.9", "7.4.10", "7.4.11", "7.4.12",
            "7.4.13", "7.4.14", "7.4.15", "7.4.16",
            "40 candidate records", "56 trait slugs / 224 records",
            "185-224", "byte-unchanged",
            "section 7.4 descriptors 7.4.1-7.4.16 are now represented",
            "nominal scales preserve printed states",
            "[1,2,3]", "[0,1]", "[0,3,5,7]",
            "continuous cm with minimum 0", "no maximum printed",
            "no intermediate codes printed", "most common state",
            "measured on the main stem and not branches",
            "grouped classes are not measured degrees",
            "no stage is asserted", "7.4.8 is recorded at beginning of flowering",
            "mean of at least five measurements per accession",
            "fig. 14", "fig. 15", "fig. 16", "pp.35-36",
            "38 co_*.xlsx workbooks", "no local sesame crop-ontology workbook",
            "no co mapping is accepted", "accessed_date 2026-12-24",
            "remaining manual descriptors not started",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-039", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-039", "PACK-EXPAND-038", "PACK-EXPAND-037",
            "PACK-EXPAND-023", "PACK-EXPAND-007", "Mission 030",
            "224 records", "56 source-specific",
            "184 records", "46 source-specific",
            "144 records", "36 source-specific",
            "104 records", "26 source-specific",
            "7.4.7", "7.4.8", "7.4.9", "7.4.10", "7.4.11", "7.4.12",
            "7.4.13", "7.4.14", "7.4.15", "7.4.16",
            "`beginning of flowering`", "ordinal `[0, 3, 5, 7]`",
            "ordinal `[1, 2, 3]`", "continuous `cm`",
            "five cm below the apex", "widest point",
            "measured on the main stem and not branches",
            "candidate only", "No CO mapping is accepted",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-038 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-039 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.4.7", "7.4.8", "7.4.9", "7.4.10", "7.4.11", "7.4.12",
            "7.4.13", "7.4.14", "7.4.15", "7.4.16",
            "no local co index for sesame", "index absent, not searched",
            "nominal `[1, 2, 3]`", "ordinal `[0, 3, 5, 7]`",
            "ordinal `[1, 2, 3]`", "continuous cm minimum 0",
            "five cm below the apex", "widest point",
            "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
