#!/usr/bin/env python3
"""PACK-EXPAND-038 regression tests: sesame stem, branching, internode and leaf descriptors.

Offline/deterministic. Proves:
- the 144 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 46 distinct trait slugs / 184 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 145-184,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.3.5 [1,2],
  7.3.6 [0,1], 7.3.7 [1,2,3,4], 7.4.1 [1,2,3,4,99], 7.4.4 [1,2,3,4],
  7.4.6 [1,2,3]; ordinal 7.4.2 [0,3,5,7]; continuous 7.3.9 in cm with
  minimum 0 and no invented maximum; integer 7.3.11 minimum 0 with unit
  secondary branches per plant;
- printed stages are preserved for 7.4.1 (onset of flowering) and 7.4.4
  (beginning of flowering) and no stage is invented for the other eight;
  method caveats preserve sampling and protocol gaps;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 038-era totals (45 packs, 4,034 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-038"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-038"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "8c975b5830d0166496b4cc1fa2e888b9cc3163ab"
STAGE_ONSET = "onset of flowering"
STAGE_BEGIN = "beginning of flowering"

TRAITS = {
    "stem-shape-cross-section-2004": {
        "descriptor": "7.3.5",
        "name": "Stem shape in cross section",
        "page": "31",
        "scale_type": "nominal",
        "allowed": [1, 2],
        "domains": ["morphology"],
        "anatomy": "stem (cross section)",
    },
    "stem-fasciation-2004": {
        "descriptor": "7.3.6",
        "name": "Stem fasciation",
        "page": "32",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology"],
        "anatomy": "stem (fasciation)",
    },
    "stem-branching-2004": {
        "descriptor": "7.3.7",
        "name": "Stem branching",
        "page": "32",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4],
        "domains": ["morphology"],
        "anatomy": "stem (branching arrangement)",
    },
    "internode-length-2004": {
        "descriptor": "7.3.9",
        "name": "Internode length [cm]",
        "page": "32",
        "scale_type": "continuous",
        "unit": "cm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "stem (internode)",
    },
    "secondary-branch-number-2004": {
        "descriptor": "7.3.11",
        "name": "Number of secondary branches",
        "page": "32",
        "scale_type": "integer",
        "unit": "secondary branches per plant",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "secondary branches",
    },
    "leaf-colour-2004": {
        "descriptor": "7.4.1",
        "name": "Leaf colour",
        "page": "32",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4, 99],
        "domains": ["morphology"],
        "anatomy": "leaf (fully formed functional leaf)",
        "stage": STAGE_ONSET,
    },
    "leaf-hairiness-2004": {
        "descriptor": "7.4.2",
        "name": "Leaf hairiness",
        "page": "33",
        "scale_type": "ordinal",
        "allowed": [0, 3, 5, 7],
        "value_meanings": [
            "0 = Glabrous (hair absent)",
            "3 = Weak or sparse",
            "5 = Medium",
            "7 = Strong or profuse",
        ],
        "domains": ["morphology"],
        "anatomy": "leaf (ventral surface of bottom leaves)",
    },
    "leaf-hair-shape-2004": {
        "descriptor": "7.4.3",
        "name": "Shape of hair",
        "page": "33",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology"],
        "anatomy": "leaf (hair)",
    },
    "leaf-arrangement-2004": {
        "descriptor": "7.4.4",
        "name": "Leaf arrangement",
        "page": "33",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4],
        "domains": ["morphology"],
        "anatomy": "upper half of main stem (leaf arrangement)",
        "stage": STAGE_BEGIN,
    },
    "basal-leaf-profile-2004": {
        "descriptor": "7.4.6",
        "name": "Basal leaf profile",
        "page": "34",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology"],
        "anatomy": "basal leaf (blade cross-section at middle)",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "stem-shape-cross-section-2004": [
        "1 round", "2 square", "fig. 8", "printed p.31", "7.3.5",
    ],
    "stem-fasciation-2004": [
        "0 absent", "1 present", "printed p.32", "7.3.6",
    ],
    "stem-branching-2004": [
        "1 opposite", "2 alternate", "3 ternate", "4 mixed",
        "fig. 9", "printed p.32", "7.3.7",
    ],
    "internode-length-2004": [
        "average of 10 internode distances",
        "five replicate branches from the same plant",
        "continuous cm", "minimum 0", "no maximum printed", "7.3.9",
        "printed p.32",
    ],
    "secondary-branch-number-2004": [
        "secondary branches per plant", "minimum 0", "printed p.32",
        "7.3.11", "sampling and stage unstated",
    ],
    "leaf-colour-2004": [
        "1 green", "2 green with yellowish cast", "3 green with blue-gray cast",
        "4 green with purple cast", "99 other", "descriptor 7.8 remarks",
        "printed p.32", "7.4.1",
    ],
    "leaf-hairiness-2004": [
        "0 glabrous (hair absent)", "3 weak or sparse", "5 medium",
        "7 strong or profuse", "fig. 10 printed p.33",
        "no intermediate codes are printed", "7.4.2",
    ],
    "leaf-hair-shape-2004": [
        "1 short and straight", "2 medium and straight", "3 long and bent",
        "fig. 7 printed p.31", "heading printed p.33", "7.4.3",
    ],
    "leaf-arrangement-2004": [
        "1 opposite", "2 alternate", "3 ternate", "4 mixed",
        "fig. 11", "printed p.33", "7.4.4",
    ],
    "basal-leaf-profile-2004": [
        "1 flat", "2 cup shaped (concave)", "3 reverse cup shaped (convex)",
        "fig. 13", "printed p.34", "7.4.6",
    ],
}

METHOD_NEEDLES = {
    "stem-shape-cross-section-2004": [
        "section height or plane", "fresh or dried", "nominal two-state scale [1,2]",
        "50% flowering", "no stage is asserted", "7.3.6", "7.3.3",
    ],
    "stem-fasciation-2004": [
        "definition or threshold for fasciation", "nominal binary scale [0,1]",
        "no stage is asserted", "7.3.5", "7.3.7", "7.3.8",
    ],
    "stem-branching-2004": [
        "node series", "rule for assigning mixed", "nominal scale [1,2,3,4]",
        "50% flowering", "no stage is asserted", "7.3.8", "7.4.4",
    ],
    "internode-length-2004": [
        "average of 10 internode distances", "five replicate branches",
        "internode endpoints", "mean of at least five measurements",
        "continuous length in cm", "no stage is asserted", "7.3.1", "8.1.3",
    ],
    "secondary-branch-number-2004": [
        "no definition of a secondary branch", "integer count scale",
        "secondary branches per plant", "no stage is asserted", "7.3.10",
    ],
    "leaf-colour-2004": [
        "not at apex and not at physiological maturity", "onset of flowering",
        "descriptor 7.8 remarks", "nominal scale [1,2,3,4,99]",
        "99 is an other category", "only main colours are listed",
    ],
    "leaf-hairiness-2004": [
        "ventral surface of bottom leaves", "fig. 10",
        "ordinal four-state source scale [0,3,5,7]", "do not interpolate",
        "no stage is asserted", "50% flowering", "7.3.3", "7.1.4", "7.4.3",
    ],
    "leaf-hair-shape-2004": [
        "shares the heading 'shape of hair' with stem hair shape (7.3.4)",
        "fig. 7", "nominal scale [1,2,3]", "scores amount rather than shape",
        "no stage is asserted", "7.4.2", "7.3.4",
    ],
    "leaf-arrangement-2004": [
        "upper half of the main stem at beginning of flowering",
        "beginning of flowering", "mixed is a category",
        "nominal scale [1,2,3,4]", "fig. 11", "7.3.7", "7.3.8",
    ],
    "basal-leaf-profile-2004": [
        "cross-section at the middle of the leaf blade", "fig. 13",
        "adaxial or abaxial orientation", "nominal scale [1,2,3]",
        "no stage is asserted", "cotyledon shape (7.1.3)", "leaf shape (7.4.5)",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand038Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 038 assertions pin
        # the mission-era suffixes <= 184.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 184)
        self.assertEqual(self.baseline["before_records"], 144)
        self.assertEqual(self.baseline["after_records"], 184)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 36)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 46)
        self.assertEqual(self.baseline["before_trait_records"], 36)
        self.assertEqual(self.baseline["after_trait_records"], 46)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 184]
        self.assertEqual(len(era), 184)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 46)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(145, 185)))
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
        for n, rel in zip(range(145, 185), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 144)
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
        self.assertIn("PACK-EXPAND-038 records (145-184)", note)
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
            elif meta["scale_type"] == "continuous":
                self.assertEqual(details["unit"], meta["unit"], code)
                self.assertEqual(domain["minimum"], meta["minimum"], code)
                self.assertNotIn("maximum", domain, code)
                self.assertNotIn("allowed_values", domain, code)
            else:
                self.assertEqual(details["scale_type"], "integer", code)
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
        self.assertGreaterEqual(total_records, 4034)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 184)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-038", "7.3.5", "7.3.6", "7.3.7", "7.3.9", "7.3.11",
            "7.4.1", "7.4.2", "7.4.3", "7.4.4", "7.4.6",
            "40 candidate records", "46 trait slugs / 184 records",
            "145-184", "byte-unchanged",
            "section 7.3 stem descriptors are now fully represented",
            "nominal scales preserve printed states", "[1,2]", "[0,1]",
            "[1,2,3,4]", "[1,2,3,4,99]", "[0,3,5,7]", "[1,2,3]",
            "continuous cm with minimum 0", "no maximum printed",
            "secondary branches per plant", "no intermediate codes are printed",
            "99 other", "no stage is asserted",
            "recorded at onset of flowering",
            "recorded on the upper half of the main stem at beginning of flowering",
            "average of 10 internode distances",
            "five replicate branches from the same plant",
            "fig. 8 p.31", "fig. 9 p.32", "fig. 10 p.33", "fig. 11 p.33",
            "fig. 13 p.34", "fig. 7 p.31",
            "38 co_*.xlsx workbooks", "no local sesame crop-ontology workbook",
            "no co mapping is accepted", "accessed_date 2026-12-24",
            "remaining manual descriptors not started",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-038", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-038", "PACK-EXPAND-037", "PACK-EXPAND-023",
            "PACK-EXPAND-007", "Mission 030", "184 records", "46 source-specific",
            "144 records", "36 source-specific", "7.3.5", "7.3.11", "7.4.1",
            "7.4.6", "`onset of flowering`", "`beginning of flowering`",
            "ordinal `[0, 3, 5, 7]`", "`secondary branches per plant`",
            "candidate only", "No CO mapping is accepted",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-037 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-038 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.3.5", "7.3.6", "7.3.7", "7.3.9", "7.3.11",
            "7.4.1", "7.4.2", "7.4.3", "7.4.4", "7.4.6",
            "no local co index for sesame", "index absent, not searched",
            "nominal `[1, 2]`", "ordinal `[0, 3, 5, 7]`",
            "continuous cm minimum 0", "integer count minimum 0",
            "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
