#!/usr/bin/env python3
"""PACK-EXPAND-031 regression tests: quinoa characterization and abiotic-stress descriptors.

Offline/deterministic. Proves:
- the 104 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 36 distinct trait slugs / 144 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 105-144,
  resolve their variable chains, and cite the exact 2013 manual SHA-256,
  descriptor, printed page and scope;
- nominal/continuous/ordinal scale semantics preserve printed states, units and
  no invented continuous thresholds;
- method records preserve the source caveats: Fig. 4 reliance for 7.5.1,
  10-plant averaging and unstated device for 7.5.2, retained Undetermined state
  for 7.5.4, no sample size for 7.5.5/7.6.1, section 7.7 mid-third leaf and
  at least 10-plant rules for 7.7.1/7.7.2, categorical margin codes,
  male-sterility parentheticals for 7.8.1, natural-condition susceptibility
  direction and missing thresholds for 9.2/9.4;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 031-era totals (45 packs, 3,786 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-031"
BASE = PHENO / "crops/quinoa/0.1.0"
MARKER = "PACK-EXPAND-031"
SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"
SOURCE_ID = "c3670000-0000-4000-8000-000000000001"
ID_PREFIX = "c3670001-0000-4000-8000-"
NAMESPACE = "bm-quinoa-wave3"

TRAITS = {
    "main-stem-shape-2013": ("7.5.1", "Main stem shape", "28"),
    "main-stem-diameter-2013": ("7.5.2", "Main stem diameter [mm]", "29"),
    "pigmented-axils-presence-2013": (
        "7.5.4", "Presence of pigmented axils", "29",
    ),
    "stem-striae-presence-2013": ("7.5.5", "Presence of striae", "30"),
    "branching-presence-2013": ("7.6.1", "Presence of branching", "30"),
    "leaf-shape-2013": ("7.7.1", "Leaf shape", "30"),
    "leaf-margin-2013": ("7.7.2", "Leaf margin", "31"),
    "male-sterility-2013": ("7.8.1", "Male sterility", "32"),
    "reaction-to-high-temperatures-2013": (
        "9.2", "Reaction to high temperatures", "39",
    ),
    "reaction-to-high-soil-moisture-2013": (
        "9.4", "Reaction to high soil moisture", "39",
    ),
}
NEW_TRAITS = set(TRAITS)
NOMINAL = {
    "main-stem-shape-2013": [1, 2],
    "pigmented-axils-presence-2013": [0, 1, 2],
    "stem-striae-presence-2013": [0, 1],
    "branching-presence-2013": [0, 1],
    "leaf-shape-2013": [1, 2],
    "leaf-margin-2013": [1, 2, 3],
    "male-sterility-2013": [0, 1],
}
ORDINAL = {
    "reaction-to-high-temperatures-2013": [1, 3, 5, 7, 9],
    "reaction-to-high-soil-moisture-2013": [1, 3, 5, 7, 9],
}
DOMAINS = {
    **{code: ["morphology"] for code in (
        "main-stem-shape-2013", "main-stem-diameter-2013",
        "pigmented-axils-presence-2013", "stem-striae-presence-2013",
        "branching-presence-2013", "leaf-shape-2013", "leaf-margin-2013",
    )},
    "male-sterility-2013": ["reproductive"],
    "reaction-to-high-temperatures-2013": ["abiotic-stress"],
    "reaction-to-high-soil-moisture-2013": ["abiotic-stress"],
}
METHOD_NEEDLES = {
    "main-stem-shape-2013": [
        "cross sectional view", "bottom third", "physiological maturity",
        "fig. 4 is not reproduced", "1 cylindrical or 2 angular",
        "do not convert to diameter", "7.5.2", "7.5.3", "7.4",
    ],
    "main-stem-diameter-2013": [
        "middle of the plant bottom third", "average of at least 10 plants",
        "does not name the measuring device", "millimetres [mm]",
        "no numeric minimum, maximum or class thresholds",
        "minimum 0 is a definitional lower bound", "7.5.1", "7.5.3", "7.4",
    ],
    "pigmented-axils-presence-2013": [
        "intersection of main stem and primary branches", "at flowering",
        "2 undetermined", "plants with red stem and branches",
        "do not collapse it into absent or present", "lighting",
        "do not average codes as linear measurements", "7.5.3",
    ],
    "stem-striae-presence-2013": [
        "main stem at plant flowering", "0 absent", "1 present",
        "do not include striae colour (7.5.6)", "7.5.3", "7.5.6",
    ],
    "branching-presence-2013": [
        "gives no observation stage", "branch-size threshold",
        "not a branch count or branchiness score",
        "number of primary branches (7.6.2)",
        "position of primary branches (7.6.3)",
        "ordinal branchiness scoring systems",
    ],
    "leaf-shape-2013": [
        "section 7.7 preamble", "mid third leaves of the main stem",
        "at least 10 plants", "at full flowering",
        "1 rhomboidal and 2 triangular", "do not convert to length/width ratios",
        "leaf margin (7.7.2)", "leaf size (7.7.4-7.7.6)",
        "leaf colour (7.7.7-7.7.9)",
    ],
    "leaf-margin-2013": [
        "section 7.7 preamble", "mid third leaves of the main stem",
        "from at least 10 plants", "at full flowering",
        "1 entire, 2 dentate and 3 serrate", "not an ordered severity scale",
        "do not average codes as linear values", "leaf shape (7.7.1)",
        "number of teeth on leaf blade (7.7.3)",
    ],
    "male-sterility-2013": [
        "0 absent (stigma exsertion)", "1 present (absence of anthers)",
        "at full flowering",
        "refers to male sterility (anther absence), not general flower presence",
        "no magnification", "bagging", "pollen viability",
        "do not infer male sterility from exserted stigma alone",
        "do not pool with other reproductive traits",
    ],
    "reaction-to-high-temperatures-2013": [
        "natural conditions during warm season only",
        "requires conditions to be clearly specified",
        "lower scores mean lower susceptibility (greater heat tolerance)",
        "do not invert or rescale",
        "no heat threshold, symptom definition, sample size or observation interval",
        "do not pool with controlled-environment heat assays",
    ],
    "reaction-to-high-soil-moisture-2013": [
        "descriptor 9.4 gives no additional procedure beyond section 9",
        "clearly specified", "waterlogging/soil-moisture event",
        "lower scores mean lower susceptibility (greater tolerance of high soil moisture)",
        "do not invert or rescale",
        "no soil-moisture threshold, symptom definition, sample size or observation interval",
        "do not pool with managed waterlogging or pot assays",
    ],
}
SCALE_NEEDLES = {
    "main-stem-shape-2013": ["1 cylindrical", "2 angular", "bottom third"],
    "main-stem-diameter-2013": [
        "millimetres", "middle of the plant bottom third",
        "average of at least 10 plants", "lower bound 0",
    ],
    "pigmented-axils-presence-2013": [
        "0 absent", "1 present", "2 undetermined", "red stem and branches",
        "cannot be seen",
    ],
    "stem-striae-presence-2013": ["0 absent", "1 present", "main stem striae"],
    "branching-presence-2013": ["0 absent", "1 present", "presence of branching"],
    "leaf-shape-2013": ["1 rhomboidal", "2 triangular", "mid third main-stem"],
    "leaf-margin-2013": ["1 entire", "2 dentate", "3 serrate"],
    "male-sterility-2013": [
        "0 absent (stigma exsertion)", "1 present (absence of anthers)",
    ],
    "reaction-to-high-temperatures-2013": [
        "1 very low or no visible sign of susceptibility", "3 low",
        "5 intermediate", "7 high", "9 very high", "section 9 susceptibility scale",
        "printed p.38",
    ],
    "reaction-to-high-soil-moisture-2013": [
        "1 very low or no visible sign of susceptibility", "3 low",
        "5 intermediate", "7 high", "9 very high", "section 9 susceptibility scale",
        "printed p.38",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand031Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 031 assertions pin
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
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(105, 145)))
        self.assertTrue(all(r["id"].startswith(ID_PREFIX) for r in new))
        self.assertTrue(all(r["namespace"] == NAMESPACE for r in new))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        by_slug = {}
        for r in new:
            by_slug.setdefault(r["local_code"].rsplit("-", 1)[0], set()).add(r["kind"])
        for code in NEW_TRAITS:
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
        self.assertEqual(
            src["release"],
            "IPGRI quinoa descriptors book (descriptor numbering as printed)",
        )
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        self.assertEqual(
            src["title"],
            "Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives",
        )
        self.assertEqual(
            src["url"], "https://hdl.handle.net/10568/69165"
        )
        self.assertIn(SHA, src["evidence_locator"])
        self.assertEqual(self.baseline["source"]["sha256"], SHA)
        self.assertEqual(self.baseline["source"]["release"], "2013")
        self.assertTrue(self.baseline["source"]["sha_match"])
        self.assertIn("re-verified 2026-12-23", self.baseline["source"]["retrieved_via"])
        self.assertIn("CGSPACE", self.baseline["source"]["retrieved_via"])
        self.assertIn(
            "source_release '2010'", self.baseline["pre_existing_metadata_note"]
        )
        self.assertIn(
            "source_release '2013'", self.baseline["pre_existing_metadata_note"]
        )

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            descriptor, name, page = TRAITS[code]
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["evidence_class"], "verified-primary", r["local_code"])
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertEqual(r["namespace"], NAMESPACE, r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            dumped = json.dumps(r, ensure_ascii=False).lower()
            self.assertNotIn("review", dumped, r["local_code"])
            self.assertNotIn("approval", dumped, r["local_code"])
            self.assertEqual(r["provenance"]["source_release"], "2013", r["local_code"])
            self.assertEqual(
                r["provenance"]["accessed_date"], "2026-12-23", r["local_code"]
            )
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("PDF sha256", loc, r["local_code"])
            self.assertIn(
                "Descriptors for quinoa (Chenopodium quinoa Willd.) and wild relatives",
                loc, r["local_code"],
            )
            kindword = "evaluation" if descriptor.startswith("9.") else "characterization"
            self.assertIn(
                f"{kindword} descriptor {descriptor} {name}", loc, r["local_code"]
            )
            self.assertIn(f"printed p.{page}", loc, r["local_code"])
            self.assertEqual(
                r["scope"]["taxon"], "Chenopodium quinoa Willd.", r["local_code"]
            )
            if descriptor.startswith("9."):
                self.assertIn("section 9 susceptibility scale printed p.38", loc)
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])
                self.assertEqual(r["details"]["trait_domains"], DOMAINS[code], r["local_code"])
                for domain in r["details"]["trait_domains"]:
                    self.assertIn(domain, report["coverage_domains"], r["local_code"])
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
                    r["details"]["comparability"], "insufficient evidence",
                    r["local_code"],
                )
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])

    def test_scales_units_and_states(self):
        for code, allowed in NOMINAL.items():
            scale = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = scale["details"]
            self.assertEqual(details["scale_type"], "nominal", code)
            self.assertNotIn("unit", details, code)
            domain = details["value_domain"]
            self.assertEqual(domain["allowed_values"], allowed, code)
            self.assertNotIn("minimum", domain, code)
            self.assertNotIn("maximum", domain, code)
            desc = domain["description"].lower()
            for needle in SCALE_NEEDLES[code]:
                self.assertIn(needle.lower(), desc, f"{code}: missing {needle!r}")
        diameter = next(load(p) for p in BASE.glob(
            "records/*-main-stem-diameter-2013-scale.json"
        ))
        details = diameter["details"]
        self.assertEqual(details["scale_type"], "continuous")
        self.assertEqual(details["unit"], "mm")
        domain = details["value_domain"]
        self.assertEqual(domain["minimum"], 0)
        self.assertNotIn("allowed_values", domain)
        self.assertNotIn("maximum", domain)
        for needle in SCALE_NEEDLES["main-stem-diameter-2013"]:
            self.assertIn(needle.lower(), domain["description"].lower(), needle)
        for code, allowed in ORDINAL.items():
            scale = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = scale["details"]
            self.assertEqual(details["scale_type"], "ordinal", code)
            self.assertNotIn("unit", details, code)
            domain = details["value_domain"]
            self.assertEqual(domain["allowed_values"], allowed, code)
            self.assertNotIn("minimum", domain, code)
            self.assertNotIn("maximum", domain, code)
            desc = domain["description"].lower()
            for needle in SCALE_NEEDLES[code]:
                self.assertIn(needle.lower(), desc, f"{code}: missing {needle!r}")

    def test_scope_stages_and_anatomy(self):
        expected = {
            "main-stem-shape-2013": (
                "physiological maturity", "main stem (bottom third, cross section)",
            ),
            "main-stem-diameter-2013": (
                "physiological maturity", "main stem (middle of bottom third)",
            ),
            "pigmented-axils-presence-2013": (
                "flowering", "main stem and primary branch axils",
            ),
            "stem-striae-presence-2013": ("flowering", "main stem"),
            "branching-presence-2013": (None, "whole plant (branching)"),
            "leaf-shape-2013": (
                "full flowering", "mid third leaves of main stem",
            ),
            "leaf-margin-2013": (
                "full flowering", "mid third leaves of main stem",
            ),
            "male-sterility-2013": ("full flowering", "flowers (anthers and stigma)"),
            "reaction-to-high-temperatures-2013": (None, "whole plant"),
            "reaction-to-high-soil-moisture-2013": (None, "whole plant"),
        }
        for code, (stage, anatomy) in expected.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
            self.assertEqual(trait["scope"]["anatomy"], anatomy, code)
            if stage is None:
                self.assertNotIn("stage", trait["scope"], code)
            else:
                self.assertEqual(trait["scope"]["stage"], stage, code)

    def test_method_caveats_preserved(self):
        for code in NEW_TRAITS:
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            details = method["details"]
            self.assertTrue(details.get("procedure"), code)
            self.assertTrue(details.get("sampling_unit"), code)
            self.assertTrue(details.get("assumptions"), code)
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
        self.assertGreaterEqual(total_records, 3786)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 144)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "morphology", "seed", "yield-components", "harvestability",
            "quality", "phenology", "abiotic-stress", "reproductive",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-031", "7.5.1", "7.5.2", "7.5.4", "7.5.5", "7.6.1",
            "7.7.1", "7.7.2", "7.8.1", "9.2", "9.4",
            "36 trait slugs / 144 records", "physiological maturity",
            "main stem bottom third", "flowering", "full flowering",
            "at least 10 plants", "natural warm-season conditions",
            "nominal scales", "continuous scale 7.5.2 in mm with minimum 0",
            "ordinal scales 9.2 and 9.4", "definitional diameter lower bound",
            "do not average", "fig. 4", "undetermined",
            "1 entire/2 dentate/3 serrate are categorical", "stigma exsertion",
            "absence of anthers", "lower scores mean lower susceptibility",
            "no heat/soil-moisture thresholds",
            "co_367.xlsx",
            "a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c",
            "co_367:0000044", "co_367:0000083", "co_367:0000079",
            "co_367:0000087", "co_367:0000091", "co_367:0000009",
            "no mapping accepted", "source_release '2010'",
            "source_release '2013'", "accessed_date 2026-12-23",
            "byte-unchanged",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-031", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-031", "144 records", "36 trait slugs",
            "PACK-EXPAND-003", "PACK-EXPAND-021", "7.5.1", "9.4",
            "CO_367", "candidate only", "no mapping is approved",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-021 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-031 candidate additions", crosswalk)
        for needle in (
            "CO_367:0000044", "CO_367:0000083", "CO_367:0000079",
            "CO_367:0000087", "CO_367:0000091", "CO_367:0000009",
            "7.5.1", "7.5.2", "7.5.4", "7.5.5", "7.6.1", "7.7.1",
            "7.7.2", "7.8.1", "9.2", "9.4", "Nominal",
            "no mapping or equivalence is approved", "candidate only",
            "state 2 Undetermined", "1-3-5", "branch amount",
        ):
            self.assertIn(needle, crosswalk, needle)


if __name__ == "__main__":
    unittest.main()
