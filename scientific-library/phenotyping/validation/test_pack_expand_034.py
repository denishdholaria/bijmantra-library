#!/usr/bin/env python3
"""PACK-EXPAND-034 regression tests: quinoa remaining characterization descriptors.

Offline/deterministic. Proves:
- the 224 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 58 distinct trait slugs / 232 records with the same single
  source (no new source file added);
- the 8 new records continue the ID/file sequences at suffixes 225-232,
  resolve their variable chains, and cite the exact 2013 manual SHA-256,
  descriptor, printed page, minimum-descriptor marker and scope;
- nominal scale semantics preserve printed states and no stage is invented;
- method records preserve the source caveats: 7.2 no stage/sample/basis or
  woodiness threshold, quantitative-preamble non-application, not growth
  habit (7.3), 7.1 trial-management not modeled; 7.9.12 minimum descriptor,
  coffee shade series and 99-other/7.10 Remarks, no stage/sample/lighting/
  magnification/preparation/colour chart, grain layer/aspect distinctions;
- all packs remain at or above 16 distinct trait slugs and programme
  records are append-only at or above the 034-era totals (45 packs, 3,874
  records, 158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-034"
BASE = PHENO / "crops/quinoa/0.1.0"
MARKER = "PACK-EXPAND-034"
SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"
SOURCE_ID = "c3670000-0000-4000-8000-000000000001"
ID_PREFIX = "c3670001-0000-4000-8000-"
NAMESPACE = "bm-quinoa-wave3"
CO_SHA = "a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c"

TRAITS = {
    "type-of-growth-2013": (
        "7.2", "Type of growth", "28", False,
    ),
    "episperm-colour-2013": (
        "7.9.12", "Episperm colour", "35", True,
    ),
}
NEW_TRAITS = set(TRAITS)
NOMINAL = {
    "type-of-growth-2013": [1, 2],
    "episperm-colour-2013": [1, 2, 3, 4, 5, 6, 7, 8, 99],
}
DOMAINS = {
    "type-of-growth-2013": ["morphology"],
    "episperm-colour-2013": ["quality", "seed"],
}
SCALE_NEEDLES = {
    "type-of-growth-2013": [
        "1 herbaceous", "2 shrubby", "observation stage not printed",
    ],
    "episperm-colour-2013": [
        "1 transparent", "2 white", "3 cream", "4 light coffee", "5 coffee",
        "6 dark coffee", "7 reddish coffee", "8 black", "99 other",
        "elaborate in descriptor 7.10 remarks", "minimum descriptor",
    ],
}
METHOD_NEEDLES = {
    "type-of-growth-2013": [
        "source prints only states 1 herbaceous and 2 shrubby",
        "no observation stage, sample size, plant basis, height/woodiness threshold or measurement method",
        "section 7 preamble sampling instructions are printed for quantitative descriptors, while 7.2 is nominal",
        "do not assume they apply silently", "not an ordered severity scale",
        "do not average codes", "convert them to measurements",
        "growth habit (7.3, simple/branched to bottom third/second third/main panicle undefined)",
        "do not merge type of growth with branching architecture",
        "sowing density (7.1) is a trial-management descriptor",
    ],
    "episperm-colour-2013": [
        "asterisked minimum descriptor in the source list",
        "states 1-8 plus 99 other",
        "elaborate in descriptor 7.10 remarks",
        "no observation stage, sample size, lighting, magnification, grain preparation or colour chart",
        "do not import physiological maturity from adjacent grain descriptors",
        "coffee shade series", "do not treat them as an ordered scale",
        "average codes as linear values", "keep 99 separate and elaborate it",
        "pericarp colour (7.9.10)", "perigonium colour (7.9.3)",
        "episperm appearance (7.9.11)", "pericarp aspect (7.9.9)",
        "do not merge layer colours or substitute appearance for colour",
        "grain preparation/removal is not prescribed",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand034Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 034 assertions pin
        # the mission-era suffixes <= 232.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 232)
        self.assertEqual(self.baseline["before_records"], 224)
        self.assertEqual(self.baseline["after_records"], 232)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 56)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 58)
        self.assertEqual(self.baseline["before_trait_records"], 56)
        self.assertEqual(self.baseline["after_trait_records"], 58)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 232
        ]
        self.assertEqual(len(era), 232)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 58)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 8)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(225, 233)))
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
        self.assertEqual(len(new_rels), 8)
        for n, rel in zip(range(225, 233), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 224)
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
        self.assertIn(
            "PACK-EXPAND-034 records (225-232)",
            self.baseline["pre_existing_metadata_note"],
        )

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        added_by_code = {x["trait"]: x for x in self.baseline["added"]}
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            descriptor, name, page, is_minimum = TRAITS[code]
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
            locator_head = f"characterization descriptor {descriptor} {name}"
            self.assertIn(locator_head, loc, r["local_code"])
            if is_minimum:
                self.assertIn(
                    f"{locator_head} (minimum descriptor)", loc, r["local_code"]
                )
            else:
                self.assertNotIn("minimum descriptor", loc, r["local_code"])
            self.assertIn(f"printed p.{page}", loc, r["local_code"])
            self.assertEqual(
                r["scope"]["taxon"], "Chenopodium quinoa Willd.", r["local_code"]
            )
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
        for code in NEW_TRAITS:
            entry = added_by_code[code]
            descriptor, name, page, is_minimum = TRAITS[code]
            self.assertEqual(entry["descriptor"], descriptor)
            self.assertEqual(entry["name"], name)
            self.assertEqual(entry["domains"], DOMAINS[code])
            self.assertIn(f"printed p.{page}", entry["locator"])
            self.assertEqual(bool(entry.get("minimum_descriptor")), is_minimum)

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

    def test_scope_stages_and_anatomy(self):
        expected = {
            "type-of-growth-2013": "whole plant (type of growth)",
            "episperm-colour-2013": "grain episperm",
        }
        for code, anatomy in expected.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
            self.assertNotIn("stage", trait["scope"], code)
            self.assertEqual(trait["scope"]["anatomy"], anatomy, code)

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
        self.assertGreaterEqual(total_records, 3874)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 232)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "morphology", "seed", "yield-components", "harvestability",
            "quality", "phenology", "abiotic-stress", "reproductive",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-034", "7.2", "7.9.12",
            "58 trait slugs / 232 records", "8 candidate records",
            "225-232", "minimum descriptor",
            "nominal scales 7.2 [1,2]", "7.9.12 [1..8,99]",
            "do not average nominal codes", "descriptor 7.10 remarks",
            "coffee shade series", "growth habit (7.3)",
            "trial-management descriptors", "8.12 harvest index",
            "ambiguous formula layout without unit", "8.14/8.14.1",
            "mg/g protein heading", "8.1 sowing date",
            "section 7 quantitative-descriptor preamble rules",
            "grain preparation/colour chart",
            "grain layer colours/aspects",
            "41 data rows", "co_367.xlsx", CO_SHA.lower(),
            "co_367:0000013", "co_367:0000014",
            "co_367:0000015", "co_367:0000016",
            "co_367:0000071", "co_367:0000138",
            "co_367:0000142", "co_367:0000145",
            "no mapping accepted", "byte-unchanged",
            "accessed_date 2026-12-23",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-034", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        self.assertEqual(
            sha(PHENO.parent / "resources" / "CO_367.xlsx"), CO_SHA
        )
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-034", "232 records", "58 trait slugs",
            "224 records", "56 trait slugs", "184 records", "46 trait slugs",
            "PACK-EXPAND-033", "PACK-EXPAND-032", "PACK-EXPAND-031",
            "PACK-EXPAND-003", "PACK-EXPAND-021", "7.2", "7.9.12",
            "8.12", "8.14/8.14.1", "CO_367", "candidate only",
            "no mapping is approved",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-021 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-031 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-032 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-033 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-034 candidate additions", crosswalk)
        for needle in (
            "CO_367:0000013", "CO_367:0000014", "CO_367:0000015",
            "CO_367:0000016", "CO_367:0000071", "CO_367:0000138",
            "CO_367:0000142", "CO_367:0000145",
            "7.2", "7.9.12", "1-3-5-7", "BBCH 89",
            "herbaceous", "shrubby",
            "no mapping or equivalence is approved", "candidate only",
            "none-found",
        ):
            self.assertIn(needle, crosswalk, needle)


if __name__ == "__main__":
    unittest.main()
