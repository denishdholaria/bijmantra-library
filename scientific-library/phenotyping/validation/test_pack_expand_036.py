#!/usr/bin/env python3
"""PACK-EXPAND-036 regression tests: bambara groundnut characterization, quality, stress and ploidy descriptors.

Offline/deterministic. Proves:
- the 144 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 46 distinct trait slugs / 184 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 145-184,
  resolve their variable chains, and cite the exact 2000 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed state lists and units: nominal 7.1.5 [1,2,3],
  7.2.4 [0,1], 7.4.2.2 [1-12,99], 7.4.2.3 [1-19,99]; continuous 7.2.3 mm,
  8.3.2/8.3.3 '% DW' each minimum 0 with no invented maximum; ordinal 9.1/9.2
  [1,3,5,7,9] on the section 9 susceptibility scale; integer 13.2 ploidy
  level in x units minimum 1 with no maximum and no closed state list;
- method and caveat records preserve printed timing/state details and the
  protocols the source does not print (photoperiod treatment, banner sampling
  and endpoints, pigmentation scoring, testa colour/pattern timing and
  boundaries, analytical methods/dry-weight basis, stress protocols, ploidy
  assay/tissue);
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 036-era totals (45 packs, 3,954 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-036"
BASE = PHENO / "crops/bambara-groundnut/0.1.0"
MARKER = "PACK-EXPAND-036"
SHA = "711190de7ae139defa0264585384fd559673a5d66935d6bc28343e95994da3e9"
SOURCE_ID = "c3660000-0000-4000-8000-000000000001"
ID_PREFIX = "c3660001-0000-4000-8000-"
NAMESPACE = "bm-bambara-wave3"
RELEASE = "2000 (revision of IBPGR/IITA/GTZ 1987)"
CO_SHA = "94e7bb427c42a53b5b6b4a356e837c660eb56ffa4a129310e3a028b9a0194afe"
START_COMMIT = "25ca3dddb8477b391168d678a87f65a6a53f1497"

TRAITS = {
    "photoperiodic-reaction-type-2000": {
        "descriptor": "7.1.5",
        "name": "Photoperiodic reaction type",
        "locator": "characterization descriptor",
        "page": "27",
        "scale_type": "nominal",
        "allowed": [1, 2, 3],
        "domains": ["physiology"],
        "anatomy": "whole plant (photoperiodic reaction)",
    },
    "banner-length-2000": {
        "descriptor": "7.2.3",
        "name": "Banner length [mm]",
        "locator": "characterization descriptor",
        "page": "27",
        "scale_type": "continuous",
        "unit": "mm",
        "minimum": 0,
        "domains": ["morphology"],
        "anatomy": "flower (banner)",
    },
    "dark-pigmentation-wings-banner-2000": {
        "descriptor": "7.2.4",
        "name": "Dark pigmentation on wings and banner",
        "locator": "characterization descriptor",
        "page": "27",
        "scale_type": "nominal",
        "allowed": [0, 1],
        "domains": ["morphology"],
        "anatomy": "flower (wings and banner)",
    },
    "seed-testa-pure-colour-eye-pattern-2000": {
        "descriptor": "7.4.2.2",
        "name": "Testa with pure colour with an eye pattern around hilum",
        "locator": "characterization descriptor",
        "page": "29",
        "scale_type": "nominal",
        "allowed": list(range(1, 13)) + [99],
        "domains": ["seed", "quality"],
        "anatomy": "seed",
    },
    "seed-testa-mixed-colour-2000": {
        "descriptor": "7.4.2.3",
        "name": "Testa with mixed colour, with or without eye pattern around hilum",
        "locator": "characterization descriptor",
        "page": "30",
        "scale_type": "nominal",
        "allowed": list(range(1, 20)) + [99],
        "domains": ["seed", "quality"],
        "anatomy": "seed",
        "stage": "within two months after harvest",
    },
    "fat-content-2000": {
        "descriptor": "8.3.2",
        "name": "Fat content [% DW]",
        "locator": "evaluation descriptor",
        "page": "34",
        "scale_type": "continuous",
        "unit": "% DW",
        "minimum": 0,
        "domains": ["quality", "seed"],
        "anatomy": "seed",
    },
    "carbohydrate-content-2000": {
        "descriptor": "8.3.3",
        "name": "Carbohydrate content [% DW]",
        "locator": "evaluation descriptor",
        "page": "34",
        "scale_type": "continuous",
        "unit": "% DW",
        "minimum": 0,
        "domains": ["quality", "seed"],
        "anatomy": "seed",
    },
    "reaction-to-low-temperature-2000": {
        "descriptor": "9.1",
        "name": "Reaction to low temperature",
        "locator": "evaluation descriptor",
        "page": "34",
        "scale_type": "ordinal",
        "allowed": [1, 3, 5, 7, 9],
        "domains": ["abiotic-stress"],
        "anatomy": "whole plant",
    },
    "reaction-to-drought-2000": {
        "descriptor": "9.2",
        "name": "Reaction to drought",
        "locator": "evaluation descriptor",
        "page": "34",
        "scale_type": "ordinal",
        "allowed": [1, 3, 5, 7, 9],
        "domains": ["abiotic-stress"],
        "anatomy": "whole plant",
    },
    "ploidy-level-2000": {
        "descriptor": "13.2",
        "name": "Ploidy level",
        "locator": "cytological descriptor",
        "page": "37",
        "scale_type": "integer",
        "unit": "x (ploidy level)",
        "minimum": 1,
        "domains": ["morphology"],
        "anatomy": "chromosomes (ploidy)",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "photoperiodic-reaction-type-2000": [
        "short-day", "day-neutral", "long-day", "no other states",
        "no other states or 'other' code printed",
    ],
    "banner-length-2000": [
        "average banner length in mm", "two flowers of five plants",
        "minimum 0", "no maximum printed", "observation stage",
    ],
    "dark-pigmentation-wings-banner-2000": [
        "0 absent", "1 present", "7.2.4",
    ],
    "seed-testa-pure-colour-eye-pattern-2000": [
        "pure-colour testa", "1 cream testa with black butterfly-like eye",
        "12 grey testa with black triangular eye", "99 other",
    ],
    "seed-testa-mixed-colour-2000": [
        "mixed-colour testa",
        "1 black small dotted spots on brown background without eye",
        "19 dark brown holstein on cream background", "99 other",
    ],
    "fat-content-2000": [
        "fat content in percent dry weight", "% dw", "minimum 0",
        "no maximum printed", "analytical method unstated",
    ],
    "carbohydrate-content-2000": [
        "carbohydrate content in percent dry weight", "% dw", "minimum 0",
        "no maximum printed", "analytical method unstated",
    ],
    "reaction-to-low-temperature-2000": [
        "section 9 susceptibility scale",
        "1 very low or no visible sign of susceptibility", "3 low",
        "5 intermediate", "7 high", "9 very high",
    ],
    "reaction-to-drought-2000": [
        "section 9 susceptibility scale",
        "1 very low or no visible sign of susceptibility", "3 low",
        "5 intermediate", "7 high", "9 very high",
    ],
    "ploidy-level-2000": [
        "ploidy level in multiples", "2x, 3x, 4x, etc.", "minimum 1",
        "no maximum printed", "method and tissue unstated",
    ],
}

METHOD_NEEDLES = {
    "photoperiodic-reaction-type-2000": [
        "no daylength values", "daylength values",
        "photoperiod treatments", "plant stage",
        "do not treat state codes as linear measurements",
        "no 'other' code", "7.2.1", "7.2.2", "without a declared photoperiod experiment",
    ],
    "banner-length-2000": [
        "average length of two flowers of five plants",
        "two flowers are taken per plant", "banner endpoints",
        "no observation stage", "do not substitute another floral dimension",
        "8.1.1", "8.2.1", "8.2.9",
    ],
    "dark-pigmentation-wings-banner-2000": [
        "0 absent", "1 present", "flower age", "lighting",
        "either or both wings and banner", "no plant stage or timing",
        "do not extend to other organs", "7.1.3", "7.3.2",
    ],
    "seed-testa-pure-colour-eye-pattern-2000": [
        "fig. 5", "7.4.2.1", "7.4.2.3", "prints no 'recorded within",
        "nominal 12-state scale plus 99 other", "do not rank codes",
        "jointly encode testa background colour and eye pattern",
    ],
    "seed-testa-mixed-colour-2000": [
        "recorded within two months", "no definition of the two-month start point",
        "no munsell codes", "fig. 5", "fig. 6", "holstein patterns",
        "nominal 19-state scale plus 99 other", "declared crosswalk",
        "actual start point", "7.4.2.1", "7.4.2.2",
    ],
    "fat-content-2000": [
        "no analytical method, solvent or extraction procedure",
        "percent dry weight", "% dw", "do not substitute fresh-weight",
        "8.3.1", "8.3.3", "no observation stage",
    ],
    "carbohydrate-content-2000": [
        "no analytical method, hydrolysis or assay procedure",
        "by difference or direct carbohydrate determination", "% dw",
        "do not substitute fresh-weight", "8.3.1", "8.3.2", "no observation stage",
    ],
    "reaction-to-low-temperature-2000": [
        "artificial and/or natural", "clearly specified",
        "1 very low or no visible sign of susceptibility", "9 very high",
        "do not invert", "lower score means lower susceptibility",
        "do not pool artificial and natural", "no stress intensity or temperature",
        "9.2",
    ],
    "reaction-to-drought-2000": [
        "artificial and/or natural", "clearly specified", "soil moisture",
        "do not invert", "lower score means lower susceptibility",
        "do not pool artificial and natural drought assessments",
        "no soil moisture or irrigation regime", "9.1",
    ],
    "ploidy-level-2000": [
        "positive integer multiple of x", "cytological descriptor 13.2",
        "only the heading 'ploidy level' and the parenthetical examples '(2x, 3x, 4x, etc.)'",
        "definitional minimum 1", "no stored maximum", "open examples ('etc.')",
        "13.1", "13.3", "metaphase 1", "no tissue, plant organ or growth stage",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand036Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 036 assertions pin
        # the mission-era suffixes <= 184.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 184)
        self.assertEqual(self.baseline["before_records"], 144)
        self.assertEqual(self.baseline["after_records"], 184)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 36)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 46)
        self.assertEqual(self.baseline["before_trait_records"], 36)
        self.assertEqual(self.baseline["after_trait_records"], 46)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 184
        ]
        self.assertEqual(len(era), 184)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 46)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [
            r for r in self.records
            if MARKER in r["provenance"]["created_by"]
        ]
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
        for n, rel in zip(range(145, 185), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 144)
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
        self.assertIn("PACK-EXPAND-035", note)
        self.assertIn("PACK-EXPAND-036 records (145-184)", note)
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
                f"{meta['locator']} {meta['descriptor']} {meta['name']}"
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
            self.assertEqual(entry["scale_type"], meta["scale_type"])
            if "allowed" in meta:
                self.assertEqual(entry["allowed_values"], meta["allowed"])
            if "unit" in meta:
                self.assertEqual(entry["unit"], meta["unit"])
                self.assertEqual(entry["minimum"], meta["minimum"])
                self.assertNotIn("maximum", entry, code)
            self.assertIn(f"descriptor {meta['descriptor']}", entry["locator"])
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
        self.assertGreaterEqual(total_records, 3954)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 184)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "morphology", "phenology", "seed", "quality", "roots", "nutrient",
            "yield-components", "physiology", "abiotic-stress",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-036", "7.1.5", "7.2.3", "7.2.4", "7.4.2.2",
            "7.4.2.3", "8.3.2", "8.3.3", "9.1", "9.2", "13.2",
            "40 candidate records", "46 trait slugs / 184 records",
            "145-184", "byte-unchanged", "[1,2,3]", "[0,1]",
            "[1-12,99]", "[1-19,99]", "'% dw'", "minimum 0", "no maximum",
            "[1,3,5,7,9]", "integer 13.2", "minimum 1",
            "7.1.5 prints only the three states",
            "7.2.3 prints only 'average length of two flowers of five plants'",
            "7.2.4 prints only 0 absent/1 present",
            "7.4.2.2 prints no timing line",
            "7.4.2.3 prints 'recorded within two months'",
            "8.3.2/8.3.3 print only their headings",
            "13.2 prints only heading", "co_366.xlsx", CO_SHA.lower(),
            "163 data rows", "no mapping accepted",
            "co_366:0000304", "co_366:0000200", "co_366:0000278",
            "co_366:0000254", "co_366:0000262", "co_366:0000266",
            "co_366:0000308", "co_366:0000297", "co_366:0000024",
            "co_366:0000312", "co_366:0000451", "co_366:0000316",
            "co_366:0000320", "co_366:0000069",
            "no chromosome/ploidy variable found",
            "pack-expand-035", "accessed_date 2026-12-24",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-036", report["validation"]["notes"])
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
            "PACK-EXPAND-036", "PACK-EXPAND-035", "PACK-EXPAND-022",
            "PACK-EXPAND-001", "184 records", "46 trait slugs",
            "144 records", "36 trait slugs", "104 records", "26 trait slugs",
            "16 records", "17-64", "65-104", "105-144", "145-184",
            "7.1.5", "7.2.3", "7.4.2.2", "8.3.2", "9.1", "13.2",
            "CO_366", "candidate only", "no mapping is approved",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-035 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-036 candidate additions", crosswalk)
        for needle in (
            "co_366:0000304", "co_366:0000200", "co_366:0000278",
            "co_366:0000254", "co_366:0000262", "co_366:0000266",
            "co_366:0000308", "co_366:0000297", "co_366:0000024",
            "co_366:0000312", "co_366:0000451", "co_366:0000316",
            "co_366:0000320", "co_366:0000069",
            "163 data rows", "no direct candidate found", "open flower colour",
            "only categories 1-10 are populated", "internal conflict",
            "no chromosome-number or ploidy variable found",
            "candidate only", "human review",
            "no mapping or equivalence is accepted",
        ):
            self.assertIn(needle, crosswalk.lower(), needle)


if __name__ == "__main__":
    unittest.main()
