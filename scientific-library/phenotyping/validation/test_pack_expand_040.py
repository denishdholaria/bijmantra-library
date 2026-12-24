#!/usr/bin/env python3
"""PACK-EXPAND-040 regression tests: sesame petiole and inflorescence descriptors.

Offline/deterministic. Proves:
- the 224 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 66 distinct trait slugs / 264 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 225-264,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.4.20 [1,2,3,4,99],
  7.4.22 [1,2,3] and 7.5.5 [1,2,3]; ordinal 7.4.21 [0,3,5,7] and 7.5.4 [1,2,3,4]
  with value meanings; continuous 7.4.17-7.4.19 in cm and 7.5.7 in mm with
  minimum 0 and no invented maximum; integer 7.5.6 with minimum 0;
- no stage is asserted for any of the ten descriptors (none is printed), and
  method caveats preserve sampling and protocol gaps;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 040-era totals (45 packs, 4,114 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-040"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-040"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "d21a06cb4a92c1d51b68fd6bd338f14a50d38788"

TRAITS = {
    "basal-leaf-petiole-length-2004": {
        "descriptor": "7.4.17",
        "name": "Petiole length of basal leaf [cm]",
        "page": "37",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "basal leaf petiole",
    },
    "middle-leaf-petiole-length-2004": {
        "descriptor": "7.4.18",
        "name": "Petiole length at middle (mid-level/mid-height) leaf [cm]",
        "page": "37",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "middle leaf petiole",
    },
    "top-leaf-petiole-length-2004": {
        "descriptor": "7.4.19",
        "name": "Petiole length of top leaf [cm]",
        "page": "37",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "top leaf petiole",
    },
    "petiole-colour-2004": {
        "descriptor": "7.4.20",
        "name": "Petiole colour",
        "page": "37",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4, 99],
        "domains": ["morphology"],
        "anatomy": "petiole (colour, fully-formed mature leaves)",
    },
    "petiole-hairiness-2004": {
        "descriptor": "7.4.21",
        "name": "Petiole hairiness",
        "page": "37",
        "scale_type": "ordinal",
        "allowed": [0, 3, 5, 7],
        "value_meanings": [
            "0 = Glabrous (hair absent)",
            "3 = Weak or sparse",
            "5 = Medium",
            "7 = Strong or profuse",
        ],
        "domains": ["morphology"],
        "anatomy": "petiole (hairiness)",
    },
    "petiole-hair-shape-2004": {
        "descriptor": "7.4.22",
        "name": "Shape of petiole hair",
        "page": "37",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology"],
        "anatomy": "petiole (hair)",
    },
    "extra-floral-nectary-development-2004": {
        "descriptor": "7.5.4",
        "name": "Extra-floral nectary development",
        "page": "38",
        "scale_type": "ordinal",
        "allowed": [1, 2, 3, 4],
        "value_meanings": [
            "1 = Rudimentary",
            "2 = Small",
            "3 = Medium",
            "4 = Large",
        ],
        "domains": ["morphology", "reproductive"],
        "anatomy": "extra-floral nectary (development)",
    },
    "extra-floral-nectar-colour-2004": {
        "descriptor": "7.5.5",
        "name": "Extra-floral nectar colour",
        "page": "38",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology", "reproductive"],
        "anatomy": "extra-floral nectar (colour)",
    },
    "nodes-to-first-flower-2004": {
        "descriptor": "7.5.6",
        "name": "Number of nodes to first flower",
        "page": "38",
        "scale_type": "integer",
        "unit": "nodes",
        "minimum": 0,
        "domains": ["morphology", "reproductive"],
        "anatomy": "main stem (nodes to first flower)",
    },
    "corolla-length-2004": {
        "descriptor": "7.5.7",
        "name": "Corolla length [mm]",
        "page": "38",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology", "reproductive"],
        "anatomy": "corolla",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "basal-leaf-petiole-length-2004": [
        "mean petiole length in cm of five leaves from the basal portion of the main stem",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.37", "7.4.17",
    ],
    "middle-leaf-petiole-length-2004": [
        "mean petiole length in cm of five leaves from the middle portion of the main stem",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.37", "7.4.18",
    ],
    "top-leaf-petiole-length-2004": [
        "mean petiole length in cm of five leaves from the top of the main stem at five cm below the apex",
        "continuous cm with minimum 0", "no maximum printed",
        "printed p.37", "7.4.19",
    ],
    "petiole-colour-2004": [
        "1 green", "2 greenish purple", "3 purple", "4 pink",
        "99 other (specify in descriptor 7.8 remarks)",
        "fully-formed, mature leaves", "printed p.37", "7.4.20",
    ],
    "petiole-hairiness-2004": [
        "0 glabrous (hair absent)", "3 weak or sparse", "5 medium",
        "7 strong or profuse", "fig. 6 printed p.31",
        "fig. 10 printed p.33", "no intermediate codes are printed",
        "7.4.21",
    ],
    "petiole-hair-shape-2004": [
        "1 short and straight; 2 medium and straight; 3 long and bent",
        "fig. 7 printed p.31", "printed p.37", "7.4.22",
    ],
    "extra-floral-nectary-development-2004": [
        "1 rudimentary", "2 small", "3 medium", "4 large",
        "fig. 17, printed p.38", "ordered development or size classes, not linear measurements",
        "7.5.4",
    ],
    "extra-floral-nectar-colour-2004": [
        "1 light yellow", "2 yellow", "3 purple", "printed p.38",
        "7.5.5",
    ],
    "nodes-to-first-flower-2004": [
        "number of nodes on the main stem to first flower",
        "integer count, minimum 0, no maximum printed",
        "unit recorded as nodes with no unit printed",
        "printed p.38", "7.5.6",
    ],
    "corolla-length-2004": [
        "average corolla length in mm of five fully developed flowers",
        "continuous mm with minimum 0 and no maximum printed",
        "printed p.38", "7.5.7",
    ],
}

METHOD_NEEDLES = {
    "basal-leaf-petiole-length-2004": [
        "basal-portion boundary", "mean of five leaves from the basal portion of the main stem",
        "mean of at least five measurements per accession", "no stage is asserted",
        "7.4.18", "7.4.19", "7.4.9",
    ],
    "middle-leaf-petiole-length-2004": [
        "middle, mid-level and mid-height",
        "mean of five leaves from the middle portion of the main stem",
        "mean of at least five measurements per accession", "no stage is asserted",
        "7.4.17", "7.4.19", "7.4.11",
    ],
    "top-leaf-petiole-length-2004": [
        "five cm below the apex", "single sampling position or a zone boundary",
        "mean of five leaves from the top of the main stem",
        "mean of at least five measurements per accession", "no stage is asserted",
        "7.4.17", "7.4.18", "7.4.13",
    ],
    "petiole-colour-2004": [
        "fully-formed, mature", "99 other (specify in descriptor 7.8 remarks)",
        "99 is an other category and not a quantity", "no stage key is asserted",
        "7.4.1",
    ],
    "petiole-hairiness-2004": [
        "0 glabrous (hair absent)", "ordinal four-state source scale [0,3,5,7]",
        "do not interpolate missing codes (1, 2, 4, 6)", "no stage is asserted",
        "fig. 6 printed p.31", "fig. 10 printed p.33",
        "7.4.2", "7.3.3", "7.4.22",
    ],
    "petiole-hair-shape-2004": [
        "1 short and straight, 2 medium and straight, 3 long and bent",
        "nominal scale [1,2,3]", "do not treat codes as length measurements",
        "no stage is asserted", "7.4.3", "7.3.4", "7.4.21",
    ],
    "extra-floral-nectary-development-2004": [
        "1 rudimentary, 2 small, 3 medium, 4 large",
        "printed cross-reference (4.2.7)", "ordinal four-state source scale [1,2,3,4]",
        "not linear measurements", "no stage is asserted",
        "fig. 17 printed p.38", "7.5.5", "7.4.15",
    ],
    "extra-floral-nectar-colour-2004": [
        "1 light yellow, 2 yellow, 3 purple", "nominal scale [1,2,3]",
        "no stage is asserted",
        "do not record other colours under the three printed states without a declared extension",
        "7.5.4", "7.4.20",
    ],
    "nodes-to-first-flower-2004": [
        "printed cross-reference (4.2.10)", "observed on the main stem",
        "starting node", "first-flower definition", "integer count scale",
        "unit is recorded as 'nodes'", "no stage is asserted",
        "7.5.2", "7.5.3", "7.3.10", "7.3.11",
    ],
    "corolla-length-2004": [
        "average of five fully developed flowers",
        "mean of at least five measurements per accession", "no stage is asserted",
        "7.5.14", "7.5.15", "7.5.18", "7.5.9",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand040Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 040 assertions pin
        # the mission-era suffixes <= 264.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 264)
        self.assertEqual(self.baseline["before_records"], 224)
        self.assertEqual(self.baseline["after_records"], 264)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 56)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 66)
        self.assertEqual(self.baseline["before_trait_records"], 56)
        self.assertEqual(self.baseline["after_trait_records"], 66)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 264]
        self.assertEqual(len(era), 264)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 66)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(225, 265)))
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
        for n, rel in zip(range(225, 265), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 224)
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
        self.assertIn("PACK-EXPAND-039", note)
        self.assertIn("PACK-EXPAND-040 records (225-264)", note)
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
                self.assertIn(details["scale_type"], ("continuous", "integer"), code)
                self.assertEqual(details["scale_type"], meta["scale_type"], code)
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
            # No stage is printed for any of the ten 040 descriptors.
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
        self.assertGreaterEqual(total_records, 4114)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 264)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-040",
            "7.4.17", "7.4.18", "7.4.19", "7.4.20", "7.4.21", "7.4.22",
            "7.5.4", "7.5.5", "7.5.6", "7.5.7",
            "40 candidate records", "66 trait slugs / 264 records",
            "225-264", "byte-unchanged",
            "complete the section 7.4 leaf and petiole descriptors",
            "nominal [1,2,3] for 7.4.22 shape of petiole hair",
            "[1,2,3,4,99] for 7.4.20 petiole colour",
            "ordinal [0,3,5,7] for 7.4.21 petiole hairiness",
            "ordinal [1,2,3,4] for 7.5.4 extra-floral nectary development",
            "continuous cm for 7.4.17-7.4.19",
            "continuous mm for 7.5.7 corolla length",
            "integer count for 7.5.6 nodes to first flower",
            "minimum 0 and no maximum printed",
            "99 is an other category not a quantity",
            "no intermediate codes",
            "no stage is asserted for any of the ten 040 descriptors",
            "observed on fully-formed, mature, leaves",
            "observed on the main stem",
            "mean of at least five measurements per accession",
            "fig. 6 (p.31) and fig. 10 (p.33)",
            "fig. 7 (p.31)", "fig. 17 (p.38)",
            "printed cross-reference (4.2.7)", "printed cross-reference (4.2.10)",
            "38 co_*.xlsx workbooks", "no local sesame crop-ontology workbook",
            "no co mapping is accepted", "accessed_date 2026-12-24",
            "remaining manual descriptors not started",
            "7.5.20 anther filament colour",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-040", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-040", "PACK-EXPAND-039", "PACK-EXPAND-038",
            "PACK-EXPAND-037", "PACK-EXPAND-023", "PACK-EXPAND-007",
            "Mission 030",
            "264 records", "66 source-specific",
            "224 records", "56 source-specific",
            "184 records", "46 source-specific",
            "144 records", "36 source-specific",
            "104 records", "26 source-specific",
            "7.4.17", "7.4.18", "7.4.19", "7.4.20", "7.4.21", "7.4.22",
            "7.5.4", "7.5.5", "7.5.6", "7.5.7",
            "`[1, 2, 3, 4, 99]`", "ordinal `[0, 3, 5, 7]`",
            "ordinal `[1, 2, 3, 4]`", "continuous `cm`", "continuous `mm`",
            "integer count", "`nodes`", "fully-formed, mature leaves",
            "Fig. 6 p.31", "Fig. 10 p.33", "Fig. 7 p.31", "Fig. 17 p.38",
            "five cm below the apex", "No stage is asserted",
            "candidate only", "No CO mapping is accepted",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-039 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-040 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.4.17", "7.4.18", "7.4.19", "7.4.20", "7.4.21", "7.4.22",
            "7.5.4", "7.5.5", "7.5.6", "7.5.7",
            "no local co index for sesame", "index absent, not searched",
            "nominal `[1, 2, 3, 4, 99]`", "ordinal `[0, 3, 5, 7]`",
            "ordinal `[1, 2, 3, 4]`", "continuous cm minimum 0",
            "continuous mm minimum 0", "integer count minimum 0",
            "fully-formed mature leaves", "five cm below the apex",
            "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
