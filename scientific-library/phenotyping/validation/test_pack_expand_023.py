#!/usr/bin/env python3
"""PACK-EXPAND-023 regression tests: sesame evaluation and seed-quality descriptors.

Offline/deterministic. Proves:
- the 64 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 26 distinct trait slugs / 104 records with the same single
  source (no new source file);
- the 40 new records continue the ID/file sequences at suffixes 65-104,
  resolve their variable chains, and cite 2004 evaluation descriptors with the
  exact manual SHA-256 and printed pages;
- nine continuous minimum-0 scales keep the source units, while lodging
  susceptibility stays ordinal [0, 3, 5, 7] despite the printed [%] heading;
- method and caveat records preserve sample sizes, timing, sampling/definition
  ambiguities, verbatim quality units and unprinted assay/drying methods;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 023 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-023"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-023"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
RELEASE = "2004"
NAMESPACE = "bm-sesame-m030"
NEW_TRAITS = {
    "days-to-emergence-2004",
    "stem-height-to-first-branch-2004",
    "lowest-branch-to-first-capsule-2004",
    "lodging-susceptibility-2004",
    "biomass-yield-per-plant-2004",
    "seed-yield-per-plant-2004",
    "harvest-index-2004",
    "seed-crude-protein-content-2004",
    "seed-oil-content-2004",
    "seed-dry-matter-content-2004",
}
DESCRIPTORS = {
    "days-to-emergence-2004": "8.1.1",
    "stem-height-to-first-branch-2004": "8.1.3",
    "lowest-branch-to-first-capsule-2004": "8.1.4",
    "lodging-susceptibility-2004": "8.1.5",
    "biomass-yield-per-plant-2004": "8.1.6",
    "seed-yield-per-plant-2004": "8.1.7",
    "harvest-index-2004": "8.1.8",
    "seed-crude-protein-content-2004": "8.2.1",
    "seed-oil-content-2004": "8.2.3",
    "seed-dry-matter-content-2004": "8.3.1",
}
PAGES = {
    "days-to-emergence-2004": "46",
    "stem-height-to-first-branch-2004": "46",
    "lowest-branch-to-first-capsule-2004": "46",
    "lodging-susceptibility-2004": "46",
    "biomass-yield-per-plant-2004": "46",
    "seed-yield-per-plant-2004": "46",
    "harvest-index-2004": "46",
    "seed-crude-protein-content-2004": "46",
    "seed-oil-content-2004": "47",
    "seed-dry-matter-content-2004": "47",
}
UNITS = {
    "days-to-emergence-2004": "days",
    "stem-height-to-first-branch-2004": "cm",
    "lowest-branch-to-first-capsule-2004": "cm",
    "biomass-yield-per-plant-2004": "g",
    "seed-yield-per-plant-2004": "g",
    "harvest-index-2004": "%",
    "seed-crude-protein-content-2004": "g/100g DW",
    "seed-oil-content-2004": "% DW",
    "seed-dry-matter-content-2004": "g/100g DW",
}
SCALE_KEYWORDS = {
    "days-to-emergence-2004": "days",
    "stem-height-to-first-branch-2004": "cm",
    "lowest-branch-to-first-capsule-2004": "cm",
    "biomass-yield-per-plant-2004": "g",
    "seed-yield-per-plant-2004": "g",
    "harvest-index-2004": "percent",
    "seed-crude-protein-content-2004": "g/100g DW",
    "seed-oil-content-2004": "% DW",
    "seed-dry-matter-content-2004": "g/100g DW",
}
METHOD_NEEDLES = {
    "days-to-emergence-2004": [
        "planting or first irrigation", "50% seedling emergence",
        "day zero", "rounding",
    ],
    "stem-height-to-first-branch-2004": [
        "five random plants", "middle of the plot", "observation stage",
        "first branch", "instrument",
    ],
    "lowest-branch-to-first-capsule-2004": [
        "five random plants", "middle of the plot", "lowest branch",
        "first capsule", "instrument",
    ],
    "lodging-susceptibility-2004": [
        "seed maturity", "0 none", "3 low", "5 medium", "7 high",
        "[%]", "cut-offs", "ordinal",
    ],
    "biomass-yield-per-plant-2004": [
        "five randomly selected plants", "physiological maturity",
        "biomass yield", "fresh or dry", "moisture basis",
    ],
    "seed-yield-per-plant-2004": [
        "five randomly selected plants", "moisture basis", "cleaned",
        "8.1.6", "7.7.5",
    ],
    "harvest-index-2004": [
        "total grain", "total biological yield",
        "randomly selected plants in a row", "number of plants",
        "moisture basis",
    ],
    "seed-crude-protein-content-2004": [
        "8.2.1", "only the trait name and unit", "conversion factor",
        "g/100g DW", "do not impute",
    ],
    "seed-oil-content-2004": [
        "8.2.3", "briefly indicating the estimation method",
        "relevant reference", "extraction", "% DW", "8.2.4",
    ],
    "seed-dry-matter-content-2004": [
        "8.3.1", "dry weight", "fresh weight", "g/100g DW", "minimum 0",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand023Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 023-era
        # assertions stay pinned to suffix <= 104.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 104)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 104)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 26)
        self.assertEqual(self.baseline["before_trait_records"], 16)
        self.assertEqual(self.baseline["after_trait_records"], 26)
        self.assertEqual(len(self.manifest["source_files"]), 1)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in self.records if r["kind"] == "trait"
        }
        self.assertGreaterEqual(len(slugs), 26)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(65, 105)))
        self.assertTrue(all(r["id"].startswith(ID_PREFIX) for r in new))
        self.assertTrue(all(r["namespace"] == NAMESPACE for r in new))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        by_slug = {}
        for r in new:
            by_slug.setdefault(r["local_code"].rsplit("-", 1)[0], set()).add(r["kind"])
        for code in NEW_TRAITS:
            self.assertTrue(code.endswith("-2004"), code)
            self.assertIn(code, slugs, code)
            self.assertEqual(by_slug[code], {"trait", "method", "scale", "variable"}, code)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 40)
        for n, rel in zip(range(65, 105), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)
        self.assertEqual(len({r["id"] for r in self.records}), len(self.records))
        self.assertEqual(len({r["local_code"] for r in self.records}), len(self.records))

    def test_preexisting_records_and_source_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 64)
        self.assertEqual(
            sha(BASE / "sources/ipgri2004.json"),
            self.baseline["source_file_sha256"],
            "source 01 changed",
        )

    def test_source_metadata_unchanged(self):
        srcs = [load(BASE / rel) for rel in self.manifest["source_files"]]
        src = next(s for s in srcs if s["id"] == SOURCE_ID)
        self.assertEqual(src["release"], RELEASE)
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        self.assertIn("10568/72609", src["url"])
        self.assertIn("Full PDF read", src["evidence_locator"])
        self.assertIn("8.1.2", src["evidence_locator"])
        self.assertEqual(self.baseline["source"]["sha256"], SHA)
        self.assertIn("10568/72609", self.baseline["source"]["retrieved_via"])
        self.assertTrue(self.baseline["source"]["sha_match"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["evidence_class"], "verified-primary", r["local_code"])
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            dumped = json.dumps(r).lower()
            self.assertNotIn("review", dumped, r["local_code"])
            self.assertNotIn("approval", dumped, r["local_code"])
            self.assertEqual(r["provenance"]["source_release"], RELEASE, r["local_code"])
            self.assertEqual(r["provenance"]["accessed_date"], "2026-12-22", r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn("Descriptors for sesame", loc, r["local_code"])
            self.assertIn("2004", loc, r["local_code"])
            code = r["local_code"].rsplit("-", 1)[0]
            self.assertIn(f"evaluation descriptor {DESCRIPTORS[code]}", loc, r["local_code"])
            self.assertIn(f"printed p.{PAGES[code]}.", loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], "Sesamum indicum L.", r["local_code"])
            if r["kind"] == "variable":
                for field, expected_kind in (
                    ("trait_ref", "trait"), ("method_ref", "method"),
                    ("scale_ref", "scale"),
                ):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    target = by_key[(ref["id"], ref["version"])]
                    self.assertEqual(target["kind"], expected_kind, r["local_code"])
                    self.assertEqual(
                        target["local_code"].rsplit("-", 1)[0], code, r["local_code"]
                    )
                    self.assertEqual(target["namespace"], NAMESPACE, r["local_code"])
                self.assertEqual(
                    r["details"]["experimental_verification"], "none", r["local_code"]
                )
                self.assertEqual(
                    r["details"]["comparability"], "insufficient evidence", r["local_code"]
                )
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])

    def test_scale_semantics_and_units(self):
        for code, unit in UNITS.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], "continuous", code)
            self.assertEqual(details["unit"], unit, code)
            self.assertNotIn("allowed_values", details.get("value_domain", {}), code)
            self.assertEqual(details["value_domain"]["minimum"], 0, code)
            self.assertNotIn("maximum", details["value_domain"], code)
            self.assertIn("minimum 0", details["value_domain"]["description"], code)
            self.assertIn(SCALE_KEYWORDS[code], details["value_domain"]["description"], code)
        doc = next(load(p) for p in BASE.glob("records/*-lodging-susceptibility-2004-scale.json"))
        details = doc["details"]
        self.assertEqual(details["scale_type"], "ordinal")
        self.assertEqual(details["value_domain"]["allowed_values"], [0, 3, 5, 7])
        self.assertEqual(
            details["value_domain"]["value_meanings"],
            ["0 = None (all plants standing)", "3 = Low", "5 = Medium", "7 = High"],
        )
        self.assertNotIn("unit", details)
        self.assertNotIn("minimum", details["value_domain"])
        self.assertIn("[%]", details["value_domain"]["description"])
        self.assertIn("cut-offs", details["value_domain"]["description"])

    def test_method_caveats_preserved(self):
        for code in NEW_TRAITS:
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            self.assertTrue(method["details"].get("procedure"), code)
            self.assertTrue(method["details"].get("sampling_unit"), code)
            self.assertTrue(method["details"].get("assumptions"), code)
            self.assertTrue(
                any("declare" in a.lower() for a in method["details"]["assumptions"]),
                code,
            )
        for code, needles in METHOD_NEEDLES.items():
            text = json.dumps(
                next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))["details"]
            ).lower()
            for needle in needles:
                self.assertIn(needle.lower(), text, f"{code}: missing {needle!r}")

    def test_programme_threshold_and_totals(self):
        packs = sorted(
            d for d in (PHENO / "crops").iterdir()
            if (d / "0.1.0/manifest.json").exists()
        )
        self.assertGreaterEqual(len(packs), 45)
        total_records = 0
        for pack in packs:
            manifest = load(pack / "0.1.0/manifest.json")
            total_records += len(manifest["record_files"])
            slugs = set()
            for rel in manifest["record_files"]:
                rec = load(pack / "0.1.0" / rel)
                if rec["kind"] == "trait":
                    slugs.add(rec["local_code"].removesuffix("-trait"))
            self.assertGreaterEqual(len(slugs), 16, pack.name)
        # Append-only: later missions may only grow the programme total.
        self.assertGreaterEqual(total_records, 3438)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 104)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        self.assertIn("PACK-EXPAND-023", unresolved)
        self.assertIn("Lodging susceptibility", unresolved)
        self.assertIn("ordinal [0, 3, 5, 7]", unresolved)
        self.assertIn("no analytical or drying method", unresolved)
        self.assertIn("no local sesame crop-ontology workbook", unresolved)
        self.assertIn("partially supersedes", unresolved)
        self.assertIn("PACK-EXPAND-023", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-023", readme)
        self.assertIn("104 records", readme)
        self.assertIn("26 source-specific", readme)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-023 candidate additions", crosswalk)
        for descriptor in DESCRIPTORS.values():
            self.assertIn(descriptor, crosswalk)
        self.assertIn("no local CO index for sesame", crosswalk)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"] or r["kind"] != "trait":
                continue
            for domain in r["details"]["trait_domains"]:
                self.assertIn(domain, report["coverage_domains"], r["local_code"])


if __name__ == "__main__":
    unittest.main()
