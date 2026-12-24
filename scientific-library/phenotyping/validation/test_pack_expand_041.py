#!/usr/bin/env python3
"""PACK-EXPAND-041 regression tests: sesame inflorescence descriptors.

Offline/deterministic. Proves:
- the 264 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 76 distinct trait slugs / 304 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 265-304,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.5.8 [1,2,99],
  7.5.11/7.5.13 [1,2,3], 7.5.15 [1..9,99], 7.5.16 [0..4,99] and 7.5.17
  [0,1]; ordinal 7.5.10 and 7.5.12 [0,3,5,7] with value meanings; continuous
  7.5.1 in days (printed [d]) and 7.5.9 in mm with minimum 0 and no invented
  maximum;
- no stage is asserted for any of the ten descriptors (none is printed), and
  method caveats preserve sampling and protocol gaps;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 041-era totals (45 packs, 4,154 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-041"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-041"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "1fefb4d053fc4508e1de9c4828f224a7f0488652"

HAIR_MEANINGS = [
    "0 = Glabrous (hair absent)",
    "3 = Weak or sparse",
    "5 = Medium",
    "7 = Strong or profuse",
]

TRAITS = {
    "days-to-flower-initiation-2004": {
        "descriptor": "7.5.1",
        "name": "Days to flower initiation [d]",
        "page": "37",
        "scale_type": "continuous",
        "unit": "days",
        "minimum": 0,
        "domains": ["phenology"],
        "anatomy": None,
    },
    "calyx-tip-colour-2004": {
        "descriptor": "7.5.8",
        "name": "Calyx tip colour",
        "page": "38",
        "scale_type": "nominal",
        "allowed": [1, 2, 99],
        "domains": ["reproductive", "quality"],
        "anatomy": "calyx (tip, colour)",
    },
    "calyx-lobe-length-2004": {
        "descriptor": "7.5.9",
        "name": "Length of calyx lobe [mm]",
        "page": "39",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology", "reproductive"],
        "anatomy": "calyx lobe",
    },
    "calyx-hairiness-2004": {
        "descriptor": "7.5.10",
        "name": "Calyx hairiness",
        "page": "39",
        "scale_type": "ordinal",
        "allowed": [0, 3, 5, 7],
        "value_meanings": HAIR_MEANINGS,
        "domains": ["morphology", "reproductive"],
        "anatomy": "calyx (hairiness)",
    },
    "calyx-hair-shape-2004": {
        "descriptor": "7.5.11",
        "name": "Shape of calyx hair",
        "page": "39",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology", "reproductive"],
        "anatomy": "calyx (hair)",
    },
    "corolla-hairiness-2004": {
        "descriptor": "7.5.12",
        "name": "Corolla hairiness",
        "page": "39",
        "scale_type": "ordinal",
        "allowed": [0, 3, 5, 7],
        "value_meanings": HAIR_MEANINGS,
        "domains": ["morphology", "reproductive"],
        "anatomy": "corolla (hairiness)",
    },
    "corolla-hair-shape-2004": {
        "descriptor": "7.5.13",
        "name": "Shape of corolla hair",
        "page": "39",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["morphology", "reproductive"],
        "anatomy": "corolla (hair)",
    },
    "interior-corolla-colour-2004": {
        "descriptor": "7.5.15",
        "name": "Interior corolla colour",
        "page": "40",
        "scale_type": "nominal",
        "allowed": [1, 2, 3, 4, 5, 6, 7, 8, 9, 99],
        "domains": ["reproductive", "quality"],
        "anatomy": "corolla (interior, colour)",
    },
    "corolla-interior-pigmentation-2004": {
        "descriptor": "7.5.16",
        "name": "Corolla interior pigmentation",
        "page": "40",
        "scale_type": "nominal",
        "allowed": [0, 1, 2, 3, 4, 99],
        "domains": ["reproductive", "quality"],
        "anatomy": "corolla (interior, pigmentation)",
    },
    "lower-lip-colour-2004": {
        "descriptor": "7.5.17",
        "name": "Lower lip colour",
        "page": "40",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["reproductive", "quality"],
        "anatomy": "corolla lower lip (colour)",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "days-to-flower-initiation-2004": [
        "number of days from sowing or first irrigation to first flower initiation",
        "printed unit [d]",
        "continuous days with minimum 0 and no maximum printed",
        "printed p.37", "7.5.1",
    ],
    "calyx-tip-colour-2004": [
        "1 green; 2 purple; 99 other (specify in descriptor 7.8 remarks)",
        "printed p.38", "7.5.8",
    ],
    "calyx-lobe-length-2004": [
        "average calyx lobe length in mm of five fully developed flowers",
        "continuous mm with minimum 0 and no maximum printed",
        "printed p.39", "7.5.9",
    ],
    "calyx-hairiness-2004": [
        "0 glabrous (hair absent)", "3 weak or sparse", "5 medium",
        "7 strong or profuse", "fig. 6 printed p.31",
        "fig. 10 printed p.33", "no intermediate codes are printed",
        "7.5.10",
    ],
    "calyx-hair-shape-2004": [
        "1 short and straight; 2 medium and straight; 3 long and bent",
        "fig. 7 printed p.31", "printed p.39", "7.5.11",
    ],
    "corolla-hairiness-2004": [
        "0 glabrous (hair absent)", "3 weak or sparse", "5 medium",
        "7 strong or profuse", "fig. 6 printed p.31",
        "fig. 10 printed p.33", "no intermediate codes are printed",
        "7.5.12",
    ],
    "corolla-hair-shape-2004": [
        "1 short and straight; 2 medium and straight; 3 long and bent",
        "fig. 7 printed p.31", "printed p.39", "7.5.13",
    ],
    "interior-corolla-colour-2004": [
        "1 white; 2 white with pink shading", "3 white with deep pink shading",
        "4 pink", "5 light violet", "6 dark violet", "7 purple", "8 red",
        "9 light maroon", "99 other (specify in descriptor 7.8 remarks)",
        "state 9 is light maroon", "printed p.40", "7.5.15",
    ],
    "corolla-interior-pigmentation-2004": [
        "0 absent; 1 pigmented throughout",
        "2 pigmentation along the lip region of corolla tube",
        "3 pigmentation in the supra foveolate region",
        "4 pigmentation in the infra foveolate region",
        "99 other (specify in descriptor 7.8 remarks)",
        "dark violet/purple/red flakes", "not ordered severity",
        "printed p.40", "7.5.16",
    ],
    "lower-lip-colour-2004": [
        "0 colourless; 1 coloured", "printed cross-reference (4.2.3)",
        "printed p.40", "7.5.17",
    ],
}

METHOD_NEEDLES = {
    "days-to-flower-initiation-2004": [
        "sowing or first irrigation", "first flower initiation",
        "day-zero", "days", "printed symbol is [d]",
        "mean of at least five measurements per accession",
        "no separate stage key is asserted", "7.5.2", "7.5.6", "7.3.1",
    ],
    "calyx-tip-colour-2004": [
        "1 green, 2 purple, 99 other",
        "99 is an other category and not a quantity",
        "no stage is asserted", "7.5.15", "7.5.9",
    ],
    "calyx-lobe-length-2004": [
        "average of five fully developed flowers", "fully developed",
        "calyx lobe endpoints", "mean of at least five measurements per accession",
        "no stage is asserted", "7.5.7", "7.5.18",
    ],
    "calyx-hairiness-2004": [
        "0 glabrous (hair absent)", "ordinal four-state source scale [0,3,5,7]",
        "do not interpolate missing codes (1, 2, 4, 6)",
        "fig. 6 printed p.31", "fig. 10 printed p.33",
        "no stage is asserted", "7.5.12",
    ],
    "calyx-hair-shape-2004": [
        "1 short and straight, 2 medium and straight, 3 long and bent",
        "nominal scale [1,2,3]", "do not treat codes as length measurements",
        "fig. 7 printed p.31", "no stage is asserted", "7.5.10",
    ],
    "corolla-hairiness-2004": [
        "printed cross-reference (4.2.8)",
        "ordinal four-state source scale [0,3,5,7]",
        "fig. 6 printed p.31", "fig. 10 printed p.33",
        "no stage is asserted", "7.5.10",
    ],
    "corolla-hair-shape-2004": [
        "1 short and straight, 2 medium and straight, 3 long and bent",
        "nominal scale [1,2,3]", "fig. 7 printed p.31",
        "no stage is asserted", "7.5.12",
    ],
    "interior-corolla-colour-2004": [
        "1 white, 2 white with pink shading, 3 white with deep pink shading, "
        "4 pink, 5 light violet, 6 dark violet, 7 purple, 8 red, 9 light maroon, 99 other",
        "nominal scale [1,2,3,4,5,6,7,8,9,99]",
        "99 is an other category and not a quantity",
        "state 9 is light maroon", "no stage is asserted", "7.5.14",
    ],
    "corolla-interior-pigmentation-2004": [
        "(dark violet/purple/red flakes)",
        "nominal scale [0,1,2,3,4,99]",
        "not an ordered severity scale",
        "supra foveolate", "infra foveolate",
        "7.5.19", "no stage is asserted", "7.5.15",
    ],
    "lower-lip-colour-2004": [
        "printed cross-reference (4.2.3)", "0 colourless, 1 coloured",
        "nominal binary scale [0,1]", "no stage is asserted", "7.5.16",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand041Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 041 assertions pin
        # the mission-era suffixes <= 304.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 304)
        self.assertEqual(self.baseline["before_records"], 264)
        self.assertEqual(self.baseline["after_records"], 304)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 66)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 76)
        self.assertEqual(self.baseline["before_trait_records"], 66)
        self.assertEqual(self.baseline["after_trait_records"], 76)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 304]
        self.assertEqual(len(era), 304)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 76)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(265, 305)))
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
        for n, rel in zip(range(265, 305), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 264)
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
        self.assertIn("PACK-EXPAND-041 records (265-304)", note)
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
            if meta["anatomy"] is None:
                self.assertNotIn("anatomy", r["scope"], r["local_code"])
            else:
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
            if meta["anatomy"] is None:
                self.assertNotIn("anatomy", trait["scope"], code)
            else:
                self.assertEqual(trait["scope"]["anatomy"], meta["anatomy"], code)
            # No stage is printed for any of the ten 041 descriptors.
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
        self.assertGreaterEqual(total_records, 4154)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 304)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-041",
            "7.5.1", "7.5.8", "7.5.9", "7.5.10", "7.5.11", "7.5.12",
            "7.5.13", "7.5.15", "7.5.16", "7.5.17",
            "40 candidate records", "76 trait slugs / 304 records",
            "265-304", "byte-unchanged",
            "7.5.18-7.5.22 remain outstanding",
            "nominal scales preserve printed states",
            "7.5.8 calyx tip colour [1,2,99]",
            "7.5.11 shape of calyx hair and 7.5.13 shape of corolla hair [1,2,3]",
            "7.5.15 interior corolla colour [1,2,3,4,5,6,7,8,9,99]",
            "state 9 is light maroon, unlike exterior corolla colour 7.5.14 state 9 maroon",
            "7.5.16 corolla interior pigmentation [0,1,2,3,4,99]",
            "7.5.17 lower lip colour [0,1]",
            "ordinal 7.5.10 calyx hairiness and 7.5.12 corolla hairiness [0,3,5,7]",
            "continuous 7.5.1 days to flower initiation in days (printed [d]) and 7.5.9 calyx lobe length in mm",
            "minimum 0 and no maximum printed",
            "99 is an other category not a quantity",
            "no intermediate codes",
            "no stage is asserted for any of the ten 041 descriptors",
            "number of days from sowing or first irrigation to first flower initiation",
            "average of five fully developed flowers",
            "mean of at least five measurements per accession",
            "fig. 6 p.31, fig. 10 p.33",
            "fig. 7 p.31",
            "printed cross-reference (4.2.8)",
            "printed cross-reference (4.2.3)",
            "dark violet/purple/red flakes",
            "38 co_*.xlsx workbooks", "no local sesame crop-ontology workbook",
            "no co mapping is accepted", "accessed_date 2026-12-24",
            "remaining manual descriptors not started",
            "7.5.18 length of the longest lip",
            "7.5.19 absence/presence of foveola",
            "7.5.20 anther filament colour",
            "7.5.21 anther connective tip gland",
            "7.5.22 style length",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-041", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-041", "PACK-EXPAND-040", "PACK-EXPAND-039",
            "PACK-EXPAND-038", "PACK-EXPAND-037", "PACK-EXPAND-023",
            "PACK-EXPAND-007", "Mission 030",
            "304 records", "76 source-specific",
            "264 records", "66 source-specific",
            "224 records", "56 source-specific",
            "184 records", "46 source-specific",
            "144 records", "36 source-specific",
            "104 records", "26 source-specific",
            "7.5.1", "7.5.8", "7.5.9", "7.5.10", "7.5.11", "7.5.12",
            "7.5.13", "7.5.15", "7.5.16", "7.5.17",
            "nominal `[1, 2, 99]`", "nominal `[0, 1]`",
            "nominal `[1, 2, 3, 4, 5, 6, 7, 8, 9, 99]`",
            "ordinal `[0, 3, 5, 7]`", "continuous `days`", "continuous `mm`",
            "state 9 is light maroon", "Fig. 6 p.31", "Fig. 10 p.33",
            "Fig. 7 p.31", "printed cross-reference `(4.2.8)`",
            "printed cross-reference `(4.2.3)`", "No stage is asserted",
            "candidate only", "No CO mapping is accepted",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-040 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-041 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.5.1", "7.5.8", "7.5.9", "7.5.10", "7.5.11", "7.5.12",
            "7.5.13", "7.5.15", "7.5.16", "7.5.17",
            "no local co index for sesame", "index absent, not searched",
            "nominal `[1, 2, 99]`", "nominal `[1, 2, 3]`",
            "nominal `[1, 2, 3, 4, 5, 6, 7, 8, 9, 99]`",
            "nominal `[0, 1, 2, 3, 4, 99]`", "nominal `[0, 1]`",
            "ordinal `[0, 3, 5, 7]`",
            "continuous days (printed `[d]`) minimum 0",
            "continuous mm minimum 0", "state 9 light maroon",
            "printed cross-reference (4.2.8)",
            "printed cross-reference (4.2.3)",
            "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
