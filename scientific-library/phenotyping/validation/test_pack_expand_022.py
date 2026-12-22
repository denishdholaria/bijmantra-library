#!/usr/bin/env python3
"""PACK-EXPAND-022 regression tests: bambara groundnut evaluation descriptors.

Offline/deterministic. Proves:
- the 64 pre-existing records are byte-unchanged;
- the pack reaches 26 distinct trait slugs / 104 records with the same single
  source (no new source file);
- the 40 new records continue the ID/file sequences at suffixes 65-104,
  resolve their variable chains, and cite 2000 evaluation descriptors with the
  exact manual SHA-256 and printed pages;
- all ten scales are continuous minimum-0 means with mm or count-derived units
  and no invented maximum, allowing fractional averaged counts;
- method and caveat records preserve sample sizes, timing, node/stem selection
  ambiguities and the distinctness of stems, branches and nodes;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 022 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-022"
BASE = PHENO / "crops/bambara-groundnut/0.1.0"
MARKER = "PACK-EXPAND-022"
SHA = "711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9"
SOURCE_ID = "c3660000-0000-4000-8000-000000000001"
ID_PREFIX = "c3660001-0000-4000-8000-"
RELEASE = "2000 (revision of IBPGR/IITA/GTZ 1987)"
NEW_TRAITS = {
    "peduncle-length-2000",
    "flowers-per-peduncle-2000",
    "number-of-leaves-2000",
    "terminal-leaflet-length-2000",
    "terminal-leaflet-width-2000",
    "petiole-length-2000",
    "internode-length-2000",
    "nodes-per-stem-2000",
    "branches-per-stem-2000",
    "stems-per-plant-2000",
}
DESCRIPTORS = {
    "peduncle-length-2000": "8.1.1",
    "flowers-per-peduncle-2000": "8.1.2",
    "number-of-leaves-2000": "8.1.3",
    "terminal-leaflet-length-2000": "8.1.4",
    "terminal-leaflet-width-2000": "8.1.5",
    "petiole-length-2000": "8.1.6",
    "internode-length-2000": "8.1.10",
    "nodes-per-stem-2000": "8.1.11",
    "branches-per-stem-2000": "8.1.12",
    "stems-per-plant-2000": "8.1.13",
}
PAGES = {
    "peduncle-length-2000": "32",
    "flowers-per-peduncle-2000": "32",
    "number-of-leaves-2000": "32",
    "terminal-leaflet-length-2000": "32",
    "terminal-leaflet-width-2000": "32",
    "petiole-length-2000": "32",
    "internode-length-2000": "33",
    "nodes-per-stem-2000": "33",
    "branches-per-stem-2000": "33",
    "stems-per-plant-2000": "33",
}
UNITS = {
    "peduncle-length-2000": "mm",
    "flowers-per-peduncle-2000": "flowers per peduncle",
    "number-of-leaves-2000": "leaves per plant",
    "terminal-leaflet-length-2000": "mm",
    "terminal-leaflet-width-2000": "mm",
    "petiole-length-2000": "mm",
    "internode-length-2000": "mm",
    "nodes-per-stem-2000": "nodes per stem",
    "branches-per-stem-2000": "branches per stem",
    "stems-per-plant-2000": "stems per plant",
}
COUNT_MEANS = {
    "flowers-per-peduncle-2000",
    "number-of-leaves-2000",
    "nodes-per-stem-2000",
    "branches-per-stem-2000",
    "stems-per-plant-2000",
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand022Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 022-era
        # assertions stay pinned to suffix <= 104.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 104)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 104)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 26)
        self.assertEqual(self.baseline["before_trait_records"], 16)
        self.assertEqual(self.baseline["after_trait_records"], 26)
        self.assertGreaterEqual(len(self.manifest["source_files"]), 1)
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
        self.assertTrue(all(r["namespace"] == "bm-bambara-wave3" for r in new))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        by_slug = {}
        for r in new:
            by_slug.setdefault(r["local_code"].rsplit("-", 1)[0], set()).add(r["kind"])
        for code in NEW_TRAITS:
            self.assertTrue(code.endswith("-2000"), code)
            self.assertIn(code, slugs, code)
            self.assertEqual(by_slug[code], {"trait", "method", "scale", "variable"}, code)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 40)
        for n, rel in zip(range(65, 105), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)

    def test_preexisting_records_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 64)

    def test_source_metadata_unchanged(self):
        srcs = [load(BASE / rel) for rel in self.manifest["source_files"]]
        src = next(s for s in srcs if s["id"] == SOURCE_ID)
        self.assertIn(SHA, src["evidence_locator"])
        self.assertEqual(src["release"], RELEASE)
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        self.assertIn("10568/72704", self.baseline["source"]["retrieved_via"])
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
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn("Descriptors for bambara groundnut", loc, r["local_code"])
            self.assertIn("2000", loc, r["local_code"])
            code = r["local_code"].rsplit("-", 1)[0]
            self.assertIn(f"descriptor {DESCRIPTORS[code]}", loc, r["local_code"])
            self.assertIn(f"printed p.{PAGES[code]}", loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], "Vigna subterranea (L.) Verdc.", r["local_code"])
            if r["kind"] == "variable":
                for field in ("trait_ref", "method_ref", "scale_ref"):
                    ref = r["details"][field]
                    self.assertIn((ref["id"], ref["version"]), by_key, r["local_code"])
                    target = by_key[(ref["id"], ref["version"])]
                    self.assertEqual(
                        target["local_code"].rsplit("-", 1)[0],
                        code,
                        r["local_code"],
                    )
                    self.assertEqual(
                        target["namespace"], "bm-bambara-wave3", r["local_code"]
                    )
                self.assertEqual(
                    r["details"]["experimental_verification"], "none", r["local_code"]
                )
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
            if code in COUNT_MEANS:
                self.assertIn(
                    "count-derived continuous mean",
                    details["value_domain"]["description"],
                    code,
                )
                self.assertIn("fractional", details["value_domain"]["description"], code)
            else:
                self.assertIn("mm", details["value_domain"]["description"], code)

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
        expected = {
            "peduncle-length-2000": ["two peduncles", "ten", "open-flower", "instrument", "8.1.2"],
            "flowers-per-peduncle-2000": ["10 peduncles", "8.1.1", "fractional", "flower structures", "open-flower"],
            "number-of-leaves-2000": ["10 plants", "two weeks after first flowering", "leaves or leaflets", "fractional", "counting rule"],
            "terminal-leaflet-length-2000": ["three leaves", "fourth node", "five healthy plants", "15 total", "node counting direction"],
            "terminal-leaflet-width-2000": ["three leaves", "fourth node", "15 total", "widest point perpendicular to the midrib"],
            "petiole-length-2000": ["three leaves", "fourth node", "petiole endpoints", "petiolule/rachis", "8.1.4/8.1.5"],
            "internode-length-2000": ["three longest stems", "fourth internode", "per plant or across", "from the stem base or apex", "10 weeks after planting"],
            "nodes-per-stem-2000": ["three stems", "five healthy plants", "node", "fractional", "harvest"],
            "branches-per-stem-2000": ["three stems", "five healthy plants", "branch", "branch order", "fractional"],
            "stems-per-plant-2000": ["five healthy plants", "stem", "fractional", "8.1.12", "8.1.11"],
        }
        for code, needles in expected.items():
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
        self.assertGreaterEqual(total_records, 3398)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 104)
        self.assertEqual(report["sources_checked"], 1)
        self.assertIn("morphology", report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        self.assertIn("PACK-EXPAND-022", unresolved)
        self.assertIn("Count-derived means", unresolved)
        self.assertIn("sampling designs are underspecified", unresolved)
        self.assertIn("CO_366.xlsx", unresolved)
        self.assertIn("PACK-EXPAND-022", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-022", readme)
        self.assertIn("104 records", readme)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-022 candidate additions", crosswalk)
        for candidate_id in (
            "CO_366:0000206",
            "CO_366:0000180",
            "CO_366:0000197",
            "CO_366:0000224",
            "CO_366:0000227",
            "CO_366:0000209",
            "CO_366:0000203",
            "CO_366:0000231",
            "CO_366:0000154",
            "CO_366:0000243",
        ):
            self.assertIn(candidate_id, crosswalk)


if __name__ == "__main__":
    unittest.main()
