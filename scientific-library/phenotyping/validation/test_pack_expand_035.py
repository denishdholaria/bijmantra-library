#!/usr/bin/env python3
"""PACK-EXPAND-035 regression tests: bambara groundnut yield, seed and quality descriptors.

Offline/deterministic. Proves:
- the 104 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 36 distinct trait slugs / 144 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 105-144,
  resolve their variable chains, and cite the exact 2000 manual SHA-256,
  descriptor, name and printed page;
- all ten scales are continuous minimum-0 scales with no invented maximum,
  preserving printed units literally (d, mm, 1/100 mm, %, seeds per pod,
  g/m2, % DW), including fractional count-derived means for seeds per pod;
- method and caveat records preserve printed timing/sample sizes and the
  protocols the source does not print (maturity criterion, measurement axes,
  formula/moisture protocol, harvest area, seed definition, analytical method);
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 035-era totals (45 packs, 3,914 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-035"
BASE = PHENO / "crops/bambara-groundnut/0.1.0"
MARKER = "PACK-EXPAND-035"
SHA = "711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9"
SOURCE_ID = "c3660000-0000-4000-8000-000000000001"
ID_PREFIX = "c3660001-0000-4000-8000-"
NAMESPACE = "bm-bambara-wave3"
RELEASE = "2000 (revision of IBPGR/IITA/GTZ 1987)"
CO_SHA = "94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe"
START_COMMIT = "10db5d748d67592c331e622d3d1766d451bc7aa2"

TRAITS = {
    "days-planting-to-maturity-2000": {
        "descriptor": "8.1.14",
        "name": "Number of days from planting to maturity [d]",
        "page": "33",
        "unit": "d",
        "domains": ["phenology"],
        "anatomy": "whole plant (phenology)",
    },
    "pod-length-2000": {
        "descriptor": "8.2.1",
        "name": "Pod length [mm]",
        "page": "33",
        "unit": "mm",
        "domains": ["morphology"],
        "anatomy": "pod",
        "stage": "within two months after harvest",
    },
    "pod-width-2000": {
        "descriptor": "8.2.2",
        "name": "Pod width [mm]",
        "page": "33",
        "unit": "mm",
        "domains": ["morphology"],
        "anatomy": "pod",
        "stage": "within two months after harvest",
    },
    "shell-thickness-2000": {
        "descriptor": "8.2.3",
        "name": "Shell thickness [1/100 mm]",
        "page": "33",
        "unit": "1/100 mm",
        "domains": ["morphology"],
        "anatomy": "pod shell",
        "stage": "within two months after harvest",
    },
    "shelling-percentage-2000": {
        "descriptor": "8.2.4",
        "name": "Shelling percentage [%]",
        "page": "33",
        "unit": "%",
        "domains": ["yield-components"],
        "anatomy": "pod (shelling percentage; mature seed weight at 12% moisture content)",
        "stage": "within two months after harvest",
    },
    "seeds-per-pod-2000": {
        "descriptor": "8.2.6",
        "name": "Number of seeds per pod",
        "page": "33",
        "unit": "seeds per pod",
        "domains": ["yield-components"],
        "anatomy": "pod",
        "stage": "within two months after harvest",
    },
    "seed-yield-per-area-2000": {
        "descriptor": "8.2.8",
        "name": "Yield [g/m2]",
        "page": "33",
        "unit": "g/m2",
        "domains": ["yield-components"],
        "anatomy": "seed (dried, per unit area)",
    },
    "seed-length-2000": {
        "descriptor": "8.2.9",
        "name": "Seed length [mm]",
        "page": "34",
        "unit": "mm",
        "domains": ["morphology", "seed"],
        "anatomy": "seed",
        "stage": "within two months after harvest",
    },
    "seed-width-2000": {
        "descriptor": "8.2.10",
        "name": "Seed width [mm]",
        "page": "34",
        "unit": "mm",
        "domains": ["morphology", "seed"],
        "anatomy": "seed",
        "stage": "within two months after harvest",
    },
    "protein-content-2000": {
        "descriptor": "8.3.1",
        "name": "Protein content [% DW]",
        "page": "34",
        "unit": "% DW",
        "domains": ["quality", "seed"],
        "anatomy": "seed",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "days-planting-to-maturity-2000": [
        "minimum 0", "no maximum printed", "days from planting to maturity",
        "maturity definition and method unstated",
    ],
    "pod-length-2000": [
        "minimum 0", "no maximum printed", "10 pods",
        "within two months after harvest",
    ],
    "pod-width-2000": [
        "minimum 0", "no maximum printed", "10 pods",
        "within two months after harvest",
    ],
    "shell-thickness-2000": [
        "minimum 0", "no maximum printed", "1/100 mm", "10 pods",
        "unit not converted",
    ],
    "shelling-percentage-2000": [
        "minimum 0", "no maximum printed", "10 pods",
        "12% moisture content", "formula and moisture protocol unstated",
    ],
    "seeds-per-pod-2000": [
        "minimum 0", "no maximum printed", "count-derived continuous mean",
        "may be fractional", "10 pods", "within two months after harvest",
    ],
    "seed-yield-per-area-2000": [
        "minimum 0", "no maximum printed", "g/m2", "12% moisture content",
        "harvest area and protocol unstated",
    ],
    "seed-length-2000": [
        "minimum 0", "no maximum printed", "10 seeds",
        "within two months after harvest",
    ],
    "seed-width-2000": [
        "minimum 0", "no maximum printed", "10 seeds",
        "within two months after harvest",
    ],
    "protein-content-2000": [
        "minimum 0", "no maximum printed", "% dw", "analytical method unstated",
    ],
}

METHOD_NEEDLES = {
    "days-planting-to-maturity-2000": [
        "no method text", "maturity definition", "plant proportion threshold",
        "planting or emergence baseline", "declare them",
        "maturity criterion", "planting baseline",
        "do not substitute another crop's maturity definition",
        "7.2.1", "7.2.2", "do not merge phenological events",
    ],
    "pod-length-2000": [
        "within two months after harvest", "10 pods", "pod axis and endpoints",
        "pod maturity and hydration condition", "selection rule and rounding",
        "8.2.2", "8.2.3", "7.3.1", "8.2.9",
    ],
    "pod-width-2000": [
        "within two months after harvest", "10 pods",
        "axis perpendicular to pod length", "widest point",
        "pod maturity and hydration condition", "8.2.1", "8.2.3", "8.2.10",
    ],
    "shell-thickness-2000": [
        "1/100 mm", "10 pods", "shell measurement location",
        "shell positions", "do not convert 1/100 mm",
        "10 micrometres", "no maximum", "8.2.1", "8.2.2", "8.2.4",
    ],
    "shelling-percentage-2000": [
        "12% moisture content", "10 pods", "formula", "denominator",
        "ratio of pooled weights", "drying or moisture-adjustment protocol",
        "definitional bounds 0 to 100", "minimum 0 and no maximum",
        "8.2.7", "8.2.6",
    ],
    "seeds-per-pod-2000": [
        "within two months after harvest", "10 pods", "filled/aborted/immature",
        "fractional", "count-derived means", "8.2.5", "8.2.8", "8.2.7",
    ],
    "seed-yield-per-area-2000": [
        "g/m2", "12% moisture content", "harvest area",
        "plot or sampling frame", "shelling status (seed in shell or shelled)",
        "cleaning and impurity handling", "do not silently convert g/m2",
        "another area basis", "8.2.7", "8.2.4",
    ],
    "seed-length-2000": [
        "within two months after harvest", "10 seeds", "seed axis and endpoints",
        "hilum or radicle orientation", "seed hydration or moisture condition",
        "8.2.10", "8.2.1", "7.4.1",
    ],
    "seed-width-2000": [
        "within two months after harvest", "10 seeds",
        "axis perpendicular to seed length", "widest point", "hilum orientation",
        "seed hydration or moisture condition", "8.2.9", "8.2.2", "7.4.1",
    ],
    "protein-content-2000": [
        "% dw", "analytical method", "conversion factor", "dry-weight",
        "seed sample and preparation", "no analytical method",
        "do not substitute fresh-weight", "8.3.2", "8.3.3",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand035Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 035 assertions pin
        # the mission-era suffixes <= 144.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 144)
        self.assertEqual(self.baseline["before_records"], 104)
        self.assertEqual(self.baseline["after_records"], 144)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 26)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 36)
        self.assertEqual(self.baseline["before_trait_records"], 26)
        self.assertEqual(self.baseline["after_trait_records"], 36)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 144
        ]
        self.assertEqual(len(era), 144)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 36)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [
            r for r in self.records
            if MARKER in r["provenance"]["created_by"]
        ]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(105, 145)))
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
            self.assertTrue(code.endswith("-2000"), code)
            self.assertIn(code, slugs, code)
            self.assertEqual(
                by_slug[code], {"trait", "method", "scale", "variable"}, code
            )
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 40)
        for n, rel in zip(range(105, 145), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 104)
        self.assertEqual(
            sha(BASE / "sources/01-source.json"),
            self.baseline["source_file_sha256"],
            "source 01 changed",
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
            src["title"],
            "Descriptors for bambara groundnut (Vigna subterranea)",
        )
        self.assertEqual(src["url"], "https://hdl.handle.net/10568/72704")
        self.assertIn(SHA, src["evidence_locator"])
        self.assertEqual(self.baseline["source"]["sha256"], SHA)
        self.assertEqual(self.baseline["source"]["release"], RELEASE)
        self.assertTrue(self.baseline["source"]["sha_match"])
        self.assertIn("CGSPACE", self.baseline["source"]["retrieved_via"])
        self.assertIn(
            "re-verified 2026-12-24", self.baseline["source"]["retrieved_via"]
        )
        note = self.baseline["pre_existing_metadata_note"]
        self.assertIn("source_release '2000'", note)
        self.assertIn("PACK-EXPAND-001", note)
        self.assertIn("PACK-EXPAND-022", note)
        self.assertIn("PACK-EXPAND-035 records (105-144)", note)
        self.assertIn("accessed_date 2026-12-24", note)
        foundation = self.baseline["foundation"]
        self.assertEqual(foundation["branch"], "main")
        self.assertEqual(foundation["commit"], START_COMMIT)
        self.assertIsNone(foundation["pull_request"])
        self.assertTrue(foundation["direct_to_main"])
        self.assertEqual(self.baseline["start_commit"], START_COMMIT)
        self.assertEqual(self.baseline["co_workbook"]["sha256"], CO_SHA)
        self.assertEqual(self.baseline["co_workbook"]["data_rows"], 163)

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
            self.assertIn(
                "Descriptors for bambara groundnut (Vigna subterranea) "
                "(IPGRI/IITA/BAMNET, 2000)",
                loc,
                r["local_code"],
            )
            locator_head = (
                f"evaluation descriptor {meta['descriptor']} {meta['name']}"
            )
            self.assertIn(locator_head, loc, r["local_code"])
            self.assertIn(f"printed p.{meta['page']}", loc, r["local_code"])
            self.assertEqual(
                r["scope"]["taxon"], "Vigna subterranea (L.) Verdc.",
                r["local_code"],
            )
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
            self.assertEqual(entry["scale_type"], "continuous")
            self.assertEqual(entry["unit"], meta["unit"])
            self.assertEqual(entry["minimum"], 0)
            self.assertNotIn("maximum", entry, code)
            self.assertIn(f"descriptor {meta['descriptor']}", entry["locator"])
            self.assertIn(f"printed p.{meta['page']}", entry["locator"])
            self.assertEqual(entry["source_id"], SOURCE_ID)

    def test_scales_units_and_bounds(self):
        for code, meta in TRAITS.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], "continuous", code)
            self.assertEqual(details["unit"], meta["unit"], code)
            domain = details["value_domain"]
            self.assertEqual(domain["minimum"], 0, code)
            self.assertNotIn("maximum", domain, code)
            self.assertNotIn("allowed_values", domain, code)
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
        self.assertGreaterEqual(total_records, 3914)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 144)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "morphology", "phenology", "seed", "quality", "roots", "nutrient",
            "yield-components",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-035", "8.1.14", "8.2.1", "8.2.2", "8.2.3", "8.2.4",
            "8.2.6", "8.2.8", "8.2.9", "8.2.10", "8.3.1",
            "36 trait slugs / 144 records", "40 candidate records",
            "105-144", "1/100 mm", "g/m2", "% dw", "seeds per pod",
            "fractional", "count-derived continuous mean", "no maximum",
            "minimum 0", "do not silently convert", "12% moisture content",
            "analytical method", "conversion factor", "dry-weight",
            "planting/emergence baseline", "harvest area", "shelling status",
            "co_366.xlsx", CO_SHA.lower(), "163 data rows",
            "no mapping accepted", "byte-unchanged", "accessed_date 2026-12-24",
            "7.1.5", "9.1/9.2", "suffix 61",
            "co_366:0000176", "co_366:0000349", "co_366:0000212",
            "co_366:0000215", "co_366:0000247", "co_366:0000336",
            "co_366:0000021", "co_366:0000239", "co_366:0000187",
            "co_366:0000193", "co_366:0000218", "co_366:0000221",
            "co_366:0000027", "method typo in workbook", "standard chemical method",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-035", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        self.assertEqual(
            sha(PHENO.parent / "resources" / "CO_366.xlsx"), CO_SHA
        )
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-035", "PACK-EXPAND-022", "PACK-EXPAND-001",
            "144 records", "36 trait slugs", "104 records", "26 trait slugs",
            "16 records", "17-64", "65-104", "105-144",
            "8.1.14", "8.2.1", "8.3.1", "CO_366", "candidate only",
            "no mapping is approved",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-022 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-035 candidate additions", crosswalk)
        for needle in (
            "CO_366:0000176", "CO_366:0000349", "CO_366:0000212",
            "CO_366:0000215", "CO_366:0000247", "CO_366:0000336",
            "CO_366:0000021", "CO_366:0000239", "CO_366:0000187",
            "CO_366:0000193", "CO_366:0000218", "CO_366:0000221",
            "CO_366:0000027", "CO_366:0000189", "CO_366:0000191",
            "CO_366:0000343", "CO_366:0000468",
            "8.1.14", "8.2.1", "8.2.10", "8.3.1", "1/100 mm", "um",
            "moinsture", "swapped", "candidate only", "human review",
            "no mapping or equivalence is accepted",
        ):
            self.assertIn(needle, crosswalk, needle)


if __name__ == "__main__":
    unittest.main()
