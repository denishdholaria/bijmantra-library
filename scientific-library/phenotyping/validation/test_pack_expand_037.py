#!/usr/bin/env python3
"""PACK-EXPAND-037 regression tests: sesame seedling, root and stem-hair descriptors.

Offline/deterministic. Proves:
- the 104 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 36 distinct trait slugs / 144 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 105-144,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.1.1 [0,1],
  7.1.2 [1,2], 7.1.3 [1,2,99], 7.1.4 [0,1], 7.1.5 [1,2], 7.2.3 [1,2,3],
  7.3.4 [1,2,3]; ordinal 7.3.3 stem hairiness [0,3,5,7]; continuous 7.1.6 and
  7.1.7 in mm with minimum 0 and no invented maximum;
- section 7.1 stage is preserved for 7.1.1-7.1.7 and no stage is invented for
  7.2.3, 7.3.3 or 7.3.4; method caveats preserve sampling and protocol gaps;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 037-era totals (45 packs, 3,994 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-037"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-037"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "2ca6b4bba2a0f3380aa1da354423d8a688b049a8"
SEEDLING_STAGE = "within 7 to 15 days after germination"

TRAITS = {
    "leaf-enations-2004": {
        "descriptor": "7.1.1",
        "name": "Leaf enations",
        "page": "28",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology", "seedling"],
        "anatomy": "leaf (enations)",
        "stage": SEEDLING_STAGE,
    },
    "cotyledon-colour-2004": {
        "descriptor": "7.1.2",
        "name": "Colour of cotyledons",
        "page": "28",
        "scale_type": "nominal",
        "allowed": [1, 2],
        "domains": ["morphology", "seedling"],
        "anatomy": "cotyledons",
        "stage": SEEDLING_STAGE,
    },
    "cotyledon-shape-2004": {
        "descriptor": "7.1.3",
        "name": "Shape of cotyledons",
        "page": "28",
        "scale_type": "nominal",
        "allowed": [1, 2, 99],
        "domains": ["morphology", "seedling"],
        "anatomy": "cotyledons",
        "stage": SEEDLING_STAGE,
    },
    "cotyledon-hairiness-2004": {
        "descriptor": "7.1.4",
        "name": "Cotyledon hairiness",
        "page": "28",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology", "seedling"],
        "anatomy": "cotyledons",
        "stage": SEEDLING_STAGE,
    },
    "cotyledon-insertion-2004": {
        "descriptor": "7.1.5",
        "name": "Insertion of cotyledons",
        "page": "28",
        "scale_type": "nominal",
        "allowed": [1, 2],
        "domains": ["morphology", "seedling"],
        "anatomy": "cotyledons",
        "stage": SEEDLING_STAGE,
    },
    "cotyledon-length-2004": {
        "descriptor": "7.1.6",
        "name": "Length of cotyledon [mm]",
        "page": "28",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology", "seedling"],
        "anatomy": "cotyledon",
        "stage": SEEDLING_STAGE,
    },
    "hypocotyl-length-2004": {
        "descriptor": "7.1.7",
        "name": "Length of hypocotyl [mm]",
        "page": "28",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology", "seedling"],
        "anatomy": "hypocotyl",
        "stage": SEEDLING_STAGE,
    },
    "root-system-2004": {
        "descriptor": "7.2.3",
        "name": "Root system",
        "page": "30",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology", "roots"],
        "anatomy": "root system",
    },
    "stem-hairiness-2004": {
        "descriptor": "7.3.3",
        "name": "Stem hairiness",
        "page": "30",
        "scale_type": "ordinal",
        "allowed": [0, 3, 5, 7],
        "value_meanings": [
            "0 = Glabrous (hair absent)",
            "3 = Weak or sparse",
            "5 = Medium",
            "7 = Strong or profuse",
        ],
        "domains": ["morphology"],
        "anatomy": "stem (hairiness)",
    },
    "stem-hair-shape-2004": {
        "descriptor": "7.3.4",
        "name": "Shape of hair",
        "page": "31",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology"],
        "anatomy": "stem (hair)",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "leaf-enations-2004": ["0 absent", "1 present", "7.1.1"],
    "cotyledon-colour-2004": ["1 green", "2 green with white margin", "7.1.2"],
    "cotyledon-shape-2004": [
        "1 flat", "2 cup shaped", "99 other", "descriptor 7.8 remarks", "7.1.3",
    ],
    "cotyledon-hairiness-2004": ["0 absent", "1 present", "7.1.4"],
    "cotyledon-insertion-2004": ["1 sessile", "2 pedicellate", "7.1.5"],
    "cotyledon-length-2004": [
        "mean cotyledon length in mm", "minimum 0", "no maximum printed",
        "7 to 15 days after germination", "endpoints", "instrument unstated",
    ],
    "hypocotyl-length-2004": [
        "mean hypocotyl length in mm", "minimum 0", "no maximum printed",
        "7 to 15 days after germination", "endpoints", "straightening",
        "instrument unstated",
    ],
    "root-system-2004": [
        "1 shallow fibrous", "2 deep thin taproot", "3 tuberous thick taproot",
        "fig. 5", "printed p.30",
    ],
    "stem-hairiness-2004": [
        "0 glabrous (hair absent)", "3 weak or sparse", "5 medium",
        "7 strong or profuse", "fig. 6 printed p.31", "no intermediate codes",
    ],
    "stem-hair-shape-2004": [
        "1 short and straight", "2 medium and straight", "3 long and bent",
        "fig. 7", "printed p.31",
    ],
}

METHOD_NEEDLES = {
    "leaf-enations-2004": [
        "0 absent, 1 present", "leaf position", "enation definition",
        "sample size", "within 7 to 15 days after germination",
        "nominal binary scale [0,1]", "do not treat 0/1 as a continuous measurement",
    ],
    "cotyledon-colour-2004": [
        "green with white margin", "lighting", "colour chart",
        "margin width threshold", "nominal scale [1,2]", "descriptor 7.8 remarks",
    ],
    "cotyledon-shape-2004": [
        "99 other", "descriptor 7.8 remarks", "cup shaped", "viewing orientation",
        "99 is an other category", "flat/cup boundary",
    ],
    "cotyledon-hairiness-2004": [
        "cotyledon surfaces and margins", "magnification",
        "hair density threshold", "nominal binary scale [0,1]", "7.3.3", "7.3.4",
    ],
    "cotyledon-insertion-2004": [
        "petiole threshold", "sessile", "pedicellate", "nominal scale [1,2]",
        "visible petiole length threshold",
    ],
    "cotyledon-length-2004": [
        "at least five measurements", "section 7 preamble", "petiole",
        "endpoints", "instrument", "whether five different seedlings",
        "continuous length in mm", "7.1.7", "7.3.1",
    ],
    "hypocotyl-length-2004": [
        "at least five measurements", "section 7 preamble", "root collar",
        "cotyledon node", "straightened", "continuous length in mm",
        "7.1.6", "7.3.1",
    ],
    "root-system-2004": [
        "shallow fibrous", "deep thin taproot", "tuberous thick taproot",
        "fig. 5", "excavation", "50% flowering",
        "nominal three-state scale [1,2,3]",
        "do not infer root system from shoot phenotype",
    ],
    "stem-hairiness-2004": [
        "0 glabrous (hair absent)", "weak or sparse", "strong or profuse",
        "fig. 6", "ordinal four-state source scale [0,3,5,7]",
        "do not interpolate", "50% flowering", "7.3.4", "7.1.4",
    ],
    "stem-hair-shape-2004": [
        "short and straight", "medium and straight", "long and bent", "fig. 7",
        "length thresholds", "nominal scale [1,2,3]",
        "shared with leaf hair shape (7.4.3", "7.3.3",
        "do not merge amount and shape",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand037Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 037 assertions pin
        # the mission-era suffixes <= 144.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 144)
        self.assertEqual(self.baseline["before_records"], 104)
        self.assertEqual(self.baseline["after_records"], 144)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 26)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 36)
        self.assertEqual(self.baseline["before_trait_records"], 26)
        self.assertEqual(self.baseline["after_trait_records"], 36)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 144]
        self.assertEqual(len(era), 144)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 36)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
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
        for n, rel in zip(range(105, 145), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 104)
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
        self.assertIn("PACK-EXPAND-037 records (105-144)", note)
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
                self.assertEqual(details["unit"], meta["unit"], code)
                self.assertEqual(domain["minimum"], meta["minimum"], code)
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
        self.assertGreaterEqual(total_records, 3994)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 144)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-037", "7.1.1", "7.1.2", "7.1.3", "7.1.4",
            "7.1.5", "7.1.6", "7.1.7", "7.2.3", "7.3.3", "7.3.4",
            "40 candidate records", "36 trait slugs / 144 records",
            "105-144", "byte-unchanged", "nominal scales preserve printed state lists",
            "[0,1]", "[1,2]", "[1,2,99]", "[0,3,5,7]",
            "99 other (specify in descriptor 7.8 remarks)",
            "continuous mm with minimum 0", "no maximum printed",
            "fig. 5", "fig. 6", "fig. 7", "no intermediate codes are printed",
            "within 7 to 15 days after germination",
            "mean of at least five measurements",
            "no stage is asserted for 7.2.3, 7.3.3 or 7.3.4",
            "no local sesame crop-ontology workbook",
            "no sesamum workbook among co_320-co_374",
            "no co mapping is accepted", "pack-expand-023",
            "accessed_date 2026-12-24", "remaining manual descriptors not started",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-037", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-037", "PACK-EXPAND-023", "PACK-EXPAND-007",
            "Mission 030", "144 records", "36 source-specific",
            "104 records", "26 source-specific", "7.1.1", "7.1.7", "7.2.3",
            "7.3.3", "7.3.4", "within 7 to 15 days after germination",
            "ordinal `[0, 3, 5, 7]`", "candidate only",
            "No CO mapping is accepted",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-023 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-037 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.1.1", "7.1.2", "7.1.3", "7.1.4", "7.1.5", "7.1.6", "7.1.7",
            "7.2.3", "7.3.3", "7.3.4", "no local co index for sesame",
            "index absent, not searched", "nominal `[1, 2, 3]`",
            "ordinal `[0, 3, 5, 7]`", "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
