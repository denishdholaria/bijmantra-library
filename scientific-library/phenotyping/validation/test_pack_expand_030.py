#!/usr/bin/env python3
"""PACK-EXPAND-030 regression tests: grape evaluation and rootstock descriptors.

Offline/deterministic. Proves:
- the 104 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 34 distinct trait slugs / 136 records with the same single
  source (no new source file added);
- the 32 new records continue the ID/file sequences at suffixes 105-136,
  resolve their variable chains, and cite the exact IPGRI 1997 manual
  SHA-256, evaluation descriptor, printed page, stage bracket and scope;
- all eight scales are grouped ordinal with the printed codes only and no
  invented continuous unit;
- method records preserve the source caveats: 7.1.2 non-fruit scope and
  starred descriptor parallel to 7.1.1, 7.1.3 fractional count classes,
  7.1.16 conversion factor 1.3 with no numeric thresholds, 7.1.17 approximate
  sugar labels and 7.2 Notes requirement, 7.1.18 acid bases and 10-shoot
  berry average, 7.1.19 subdescriptor headings with no printed states,
  7.1.20 25-30°C woody-cutting callus test, 7.1.21 normal propagation woody
  cuttings, and no invented stage for 7.1.20/7.1.21;
- all packs remain at or above 16 distinct trait slugs and programme records
  and sources are append-only at or above the 030-era totals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-030"
BASE = PHENO / "crops/grape/0.1.0"
MARKER = "PACK-EXPAND-030"
SHA = "9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a"
SOURCE_ID = "c3560000-0000-4000-8000-000000000001"
ID_PREFIX = "c3560001-0000-4000-8000-"
NAMESPACE = "bm-grape-wave3"

TRAITS = {
    "time-of-bud-burst-non-fruit-1997": (
        "7.1.2", "Time of bud burst", "39", "BBCH 5-9 (bud burst)",
    ),
    "inflorescences-per-shoot-1997": (
        "7.1.3", "Inflorescence: number of inflorescences per shoot", "39", "61-68",
    ),
    "bunch-weight-per-hectare-1997": (
        "7.1.16", "Bunch weight [kg/ha]", "42", "89",
    ),
    "must-sugar-content-1997": (
        "7.1.17", "Sugar content of must [%]", "42", "89",
    ),
    "must-total-acid-content-1997": (
        "7.1.18", "Total acid content of must", "42", "89",
    ),
    "rootstock-cane-yield-1997": (
        "7.1.19", "Rootstock: yield of canes/ha", "42", "00",
    ),
    "rootstock-callus-formation-1997": (
        "7.1.20", "Rootstock: formation of callus (upper end)", "43", None,
    ),
    "rootstock-adventitious-root-formation-1997": (
        "7.1.21", "Rootstock: adventitious root formation", "43", None,
    ),
}
NEW_TRAITS = set(TRAITS)
ALLOWED = {
    "time-of-bud-burst-non-fruit-1997": [1, 3, 5, 7, 9],
    "inflorescences-per-shoot-1997": [1, 2, 3, 4],
    "bunch-weight-per-hectare-1997": [3, 5, 7],
    "must-sugar-content-1997": [3, 5, 7],
    "must-total-acid-content-1997": [1, 3, 5, 7, 9],
    "rootstock-cane-yield-1997": [1, 3, 5, 7, 9],
    "rootstock-callus-formation-1997": [1, 3, 5, 7, 9],
    "rootstock-adventitious-root-formation-1997": [1, 3, 5, 7, 9],
}
METHOD_NEEDLES = {
    "time-of-bud-burst-non-fruit-1997": [
        "varieties not for fruit production", "parallel descriptor to 7.1.1",
        "do not pool", "no day thresholds", "calendar anchor", "starred", "not an extra state",
        "upov code [u-2]", "no oiv code", "stage bracket [5-9]",
    ],
    "inflorescences-per-shoot-1997": [
        "ordered grouped count classes", "do not convert codes to raw counts",
        "interpolate counts", "6.2.2", "counting-window", "shoot-middle-third",
        "7.1.13", "7.1.16",
    ],
    "bunch-weight-per-hectare-1997": [
        "only three states are printed", "no numeric kg/ha or hl/ha thresholds",
        "1.3", "hl/ha", "kg/ha", "7.1.14", "7.1.15", "7.1.19",
        "experimental or farm-scale",
    ],
    "must-sugar-content-1997": [
        "approximate", "~15%", "~18%", "~21%", "exact cut-offs",
        "cluster yield", "7.2 notes", "7.1.10", "7.1.18",
    ],
    "must-total-acid-content-1997": [
        "healthy", "fully turgescent", "all bunches of 10 shoots",
        "tartaric acid", "sulphuric acid", "41-205 meq",
        "only the state 1 row prints", "not automatically upper limits",
        "do not silently convert",
    ],
    "rootstock-cane-yield-1997": [
        "no numeric cane-yield thresholds", "rupestris du lot", "3309 couderc",
        "kober 5bb", "7.1.19.1", "7.1.19.2", "no states or methods",
        "do not merge these subdescriptors", "not numeric limits", "stage bracket [00]",
    ],
    "rootstock-callus-formation-1997": [
        "no bbch stage bracket is printed", "do not invent one", "25-30°c",
        "woody cuttings", "upper end", "7.2 notes", "41b", "kober 5bb",
        "gloire de montpellier", "no numeric callus thresholds",
    ],
    "rootstock-adventitious-root-formation-1997": [
        "no bbch stage bracket is printed", "do not invent one",
        "normal propagation conditions", "woody cuttings", "vitis berlandieri",
        "kober 5bb", "gloire de montpellier",
        "no numeric root-count or percentage thresholds",
        "do not pool callus and adventitious root outcomes",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand030Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 030 assertions pin
        # the mission-era suffixes <= 136.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 136)
        self.assertEqual(self.baseline["before_records"], 104)
        self.assertEqual(self.baseline["after_records"], 136)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 26)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 34)
        self.assertEqual(self.baseline["before_trait_records"], 26)
        self.assertEqual(self.baseline["after_trait_records"], 34)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 136
        ]
        self.assertEqual(len(era), 136)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 34)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 32)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(105, 137)))
        self.assertTrue(all(r["id"].startswith(ID_PREFIX) for r in new))
        self.assertTrue(all(r["namespace"] == NAMESPACE for r in new))
        self.assertEqual({r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS)
        by_slug = {}
        for r in new:
            by_slug.setdefault(r["local_code"].rsplit("-", 1)[0], set()).add(r["kind"])
        for code in NEW_TRAITS:
            self.assertIn(code, slugs, code)
            self.assertEqual(by_slug[code], {"trait", "method", "scale", "variable"}, code)
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 32)
        for n, rel in zip(range(105, 137), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n}-"), rel)
            rec = load(BASE / rel)
            self.assertEqual(int(rec["id"].split("-")[-1]), n, rel)
        self.assertEqual(len({r["id"] for r in self.records}), len(self.records))
        self.assertEqual(len({r["local_code"] for r in self.records}), len(self.records))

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
        self.assertEqual(src["release"], "1997")
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        self.assertEqual(src["title"], "Descriptors for grapevine (Vitis spp.)")
        self.assertEqual(
            src["publisher"],
            "International Plant Genetic Resources Institute (IPGRI)",
        )
        self.assertEqual(src["url"], "https://hdl.handle.net/10568/72784")
        self.assertIn(SHA, src["evidence_locator"])
        self.assertIn("PDF sha256", src["evidence_locator"])
        self.assertEqual(self.baseline["source"]["sha256"], SHA)
        self.assertEqual(self.baseline["source"]["release"], "1997")
        self.assertTrue(self.baseline["source"]["sha_match"])
        self.assertIn("CGSPACE", self.baseline["source"]["retrieved_via"])
        self.assertIn("10568/72784", self.baseline["source"]["retrieved_via"])
        self.assertIn("7.1.1 method record", self.baseline["pre_existing_metadata_note"])
        self.assertIn("suffix 54", self.baseline["pre_existing_metadata_note"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            descriptor, name, page, stage = TRAITS[code]
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["evidence_class"], "verified-primary", r["local_code"])
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertEqual(r["namespace"], NAMESPACE, r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            dumped = json.dumps(r, ensure_ascii=False).lower()
            self.assertNotIn("review", dumped, r["local_code"])
            self.assertNotIn("approval", dumped, r["local_code"])
            self.assertEqual(r["provenance"]["source_release"], "1997", r["local_code"])
            self.assertEqual(r["provenance"]["accessed_date"], "2026-12-23", r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn("IPGRI Descriptors for Grapevine (1997)", loc, r["local_code"])
            self.assertIn(f"evaluation descriptor {descriptor} {name}", loc, r["local_code"])
            self.assertIn(f"printed p.{page}.", loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], "Vitis spp.", r["local_code"])
            if stage is None:
                self.assertNotIn("stage", r["scope"], r["local_code"])
                self.assertIn("no stage bracket printed", loc, r["local_code"])
            else:
                self.assertEqual(r["scope"]["stage"], stage, r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])
                self.assertTrue(r["details"]["trait_domains"], r["local_code"])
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
                    r["details"]["comparability"], "insufficient evidence", r["local_code"]
                )
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])

    def test_scale_semantics_and_units(self):
        scale_needles = {
            "time-of-bud-burst-non-fruit-1997": [
                "only varieties not for fruit production", "1 very early",
                "3 early", "5 medium", "7 late", "9 very late",
            ],
            "inflorescences-per-shoot-1997": [
                "1 up to 1", "2 1.1 to 2", "3 2.1 to 3", "4 more than 3",
            ],
            "bunch-weight-per-hectare-1997": [
                "3 low", "5 medium", "7 high", "1.3", "no numeric state thresholds",
            ],
            "must-sugar-content-1997": [
                "~15% sugar", "~18% sugar", "~21% sugar", "approximate",
                "not exact thresholds",
            ],
            "must-total-acid-content-1997": [
                "1 very low (41 meq", "tartaric acid ≤3 g/l", "sulphuric acid ≤2 g/l",
                "9 very high (205 meq", "tartaric acid 15 g/l", "sulphuric acid 10 g/l",
            ],
            "rootstock-cane-yield-1997": [
                "1 very low", "3 low", "5 medium", "7 high", "9 very high",
                "rupestris du lot", "3309 couderc", "kober 5bb",
                "no numeric thresholds",
            ],
            "rootstock-callus-formation-1997": [
                "1 very low", "3 low", "5 medium", "7 high", "9 very high",
                "41b", "kober 5bb", "gloire de montpellier", "no numeric thresholds",
            ],
            "rootstock-adventitious-root-formation-1997": [
                "1 very low", "3 low", "5 medium", "7 high", "9 very high",
                "vitis berlandieri", "kober 5bb", "gloire de montpellier",
                "no numeric thresholds",
            ],
        }
        for code, allowed in ALLOWED.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], "ordinal", code)
            self.assertNotIn("unit", details, code)
            domain = details["value_domain"]
            self.assertEqual(domain["allowed_values"], allowed, code)
            self.assertNotIn("minimum", domain, code)
            self.assertNotIn("maximum", domain, code)
            desc = domain["description"].lower()
            for needle in scale_needles[code]:
                self.assertIn(needle.lower(), desc, f"{code}: missing {needle!r}")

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

    def test_stage_scope_and_descriptor_locators(self):
        expected_locator_details = {
            "time-of-bud-burst-non-fruit-1997": [
                "[U-2] [5-9]", "only varieties not for fruit production",
                "starred minimum/highly discriminating descriptor",
            ],
            "inflorescences-per-shoot-1997": [
                "[O-153] [61-68]", "printed reference 6.2.2",
            ],
            "bunch-weight-per-hectare-1997": [
                "[O-504] [89]", "printed reference 6.2.27",
            ],
            "must-sugar-content-1997": [
                "[O-505] [89]", "printed reference 6.2.28",
            ],
            "must-total-acid-content-1997": [
                "[O-506] [89]", "printed reference 6.2.29",
            ],
            "rootstock-cane-yield-1997": [
                "[O-551] [00]", "printed reference 6.1.55",
                "7.1.19.1 and 7.1.19.2 print no states or methods",
            ],
            "rootstock-callus-formation-1997": [
                "[O-552]", "printed reference 6.1.56", "no stage bracket printed",
            ],
            "rootstock-adventitious-root-formation-1997": [
                "[O-553]", "printed reference 6.1.57", "no stage bracket printed",
            ],
        }
        for code, needles in expected_locator_details.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
            loc = trait["provenance"]["evidence_locator"]
            for needle in needles:
                self.assertIn(needle, loc, f"{code}: missing {needle!r}")
            if code in ("rootstock-callus-formation-1997",
                        "rootstock-adventitious-root-formation-1997"):
                self.assertNotIn("stage", trait["scope"], code)
            else:
                self.assertIn("stage", trait["scope"], code)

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
        self.assertGreaterEqual(total_records, 3746)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 136)
        self.assertEqual(report["sources_checked"], 1)
        for domain in ("morphology", "quality", "phenology", "yield-components"):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-030", "7.1.2", "7.1.3", "7.1.16", "7.1.17",
            "7.1.18", "7.1.19", "7.1.20", "7.1.21",
            "34 trait slugs / 136 records", "bbch [5-9]",
            "varieties not for fruit production", "starred (★)", "parallel to 7.1.1",
            "stage [61-68]", "stage [89]", "stage [00]", "no stage bracket",
            "1.3", "hl/ha", "kg/ha", "~15/~18/~21%",
            "tartaric acid [g/l]", "sulphuric acid [g/l]",
            "healthy fully turgescent", "all bunches of 10 shoots",
            "7.1.19.1", "7.1.19.2", "25-30°c", "normal propagation conditions",
            "co_356.xlsx", "28eae3dc6dec259730fb818c41e634a3a60ef3271869d512204953bef8d9406f",
            "co_356:1000092", "co_356:1000248", "co_356:1000219",
            "co_356:1000234", "co_356:1000197", "co_356:1000196",
            "co_356:1000195", "co_356:1000226", "co_356:1000153",
            "no mapping accepted", "source_release '2010'", "source_release '1997'",
            "accessed_date 2026-12-23", "suffix 54", "not encoded",
            "byte-unchanged",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-030", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-030", "136 records", "34 trait slugs",
            "PACK-EXPAND-004", "PACK-EXPAND-020", "7.1.2", "7.1.21",
            "rootstock", "CO_356", "candidate only",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-020 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-030 candidate additions", crosswalk)
        for needle in (
            "CO_356:1000092", "CO_356:1000248", "CO_356:1000219",
            "CO_356:1000234", "CO_356:1000197", "CO_356:1000196",
            "CO_356:1000195", "CO_356:1000226", "CO_356:1000153",
            "7.1.2", "7.1.3", "7.1.16", "7.1.17", "7.1.18",
            "7.1.19", "7.1.20", "7.1.21", "Nominal", "no mapping",
            "candidate only", "7.1.19.1", "7.1.19.2",
        ):
            self.assertIn(needle, crosswalk, needle)


if __name__ == "__main__":
    unittest.main()
