#!/usr/bin/env python3
"""PACK-EXPAND-026 regression tests: remaining apple fruit descriptors.

Offline/deterministic. Proves:
- the 160 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 51 distinct trait slugs / 204 records with the same single
  source (no new source file), completing all 51 TG/14/10 characteristics;
- the 44 new records continue the ID/file sequences at suffixes 161-204,
  resolve their variable chains, and cite the exact UPOV TG/14/10 PDF SHA-256,
  characteristic, method/key/stage and printed page;
- nine QN scales are grouped ordinal and two PQ scales are nominal, with no
  invented numeric units, thresholds or extra states;
- method records preserve printed key (e)/stage 89, Ad. 35-38, Ad. 40
  sectioning, the absent Ad. 41, Ad. 45 secondary-colour rule, Ad. 48 cross
  section, and no explicit exclusion for char. 47;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 026 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-026"
BASE = PHENO / "crops/apple/0.1.0"
MARKER = "PACK-EXPAND-026"
SHA = "905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16"
SOURCE_ID = "c3700000-0000-4000-8000-000000000001"
ID_PREFIX = "c3700001-0000-4000-8000-"
RELEASE = "TG/14/10 (2023-10-24)"
NAMESPACE = "bm-apple-wave3"
TAXON = "Malus domestica (Suckow) Borkh."
CHARACTERISTICS = {
    "fruit-russet-stalk-attachment-upov14": "35",
    "fruit-russet-cheeks-upov14": "36",
    "fruit-russet-eye-basin-upov14": "37",
    "fruit-lenticel-number-upov14": "38",
    "fruit-stalk-cavity-depth-upov14": "40",
    "fruit-calyx-eye-upov14": "41",
    "fruit-eye-basin-depth-upov14": "42",
    "fruit-eye-basin-width-upov14": "43",
    "fruit-flesh-secondary-colour-upov14": "46",
    "fruit-flesh-secondary-colour-extent-upov14": "47",
    "fruit-flesh-reddish-distribution-upov14": "48",
}
NEW_TRAITS = set(CHARACTERISTICS)
PAGES = {
    "fruit-russet-stalk-attachment-upov14": "19",
    "fruit-russet-cheeks-upov14": "19",
    "fruit-russet-eye-basin-upov14": "20",
    "fruit-lenticel-number-upov14": "20",
    "fruit-stalk-cavity-depth-upov14": "20",
    "fruit-calyx-eye-upov14": "21",
    "fruit-eye-basin-depth-upov14": "21",
    "fruit-eye-basin-width-upov14": "21",
    "fruit-flesh-secondary-colour-upov14": "22",
    "fruit-flesh-secondary-colour-extent-upov14": "22",
    "fruit-flesh-reddish-distribution-upov14": "23",
}
ASSESSMENTS = {
    "fruit-russet-stalk-attachment-upov14": "VG",
    "fruit-russet-cheeks-upov14": "VG",
    "fruit-russet-eye-basin-upov14": "VG",
    "fruit-lenticel-number-upov14": "MG/VG",
    "fruit-stalk-cavity-depth-upov14": "MG/VG",
    "fruit-calyx-eye-upov14": "VG",
    "fruit-eye-basin-depth-upov14": "MG/VG",
    "fruit-eye-basin-width-upov14": "MG/VG",
    "fruit-flesh-secondary-colour-upov14": "VG",
    "fruit-flesh-secondary-colour-extent-upov14": "VG",
    "fruit-flesh-reddish-distribution-upov14": "VG",
}
TYPES = {
    code: ("PQ" if code in {
        "fruit-flesh-secondary-colour-upov14",
        "fruit-flesh-reddish-distribution-upov14",
    } else "QN")
    for code in NEW_TRAITS
}
EXPLANATIONS = {
    "fruit-russet-stalk-attachment-upov14": "Ad. 35 printed p.32 (refers to Ad. 40)",
    "fruit-russet-cheeks-upov14": "Ad. 36 printed p.32 (refers to Ad. 35 and Ad. 40)",
    "fruit-russet-eye-basin-upov14": "Ad. 37 printed p.32 (refers to Ad. 35 and Ad. 40)",
    "fruit-lenticel-number-upov14": "Ad. 38 printed p.33",
    "fruit-stalk-cavity-depth-upov14": "Ad. 40 printed p.34",
    "fruit-calyx-eye-upov14": "no Ad. 41 printed",
    "fruit-eye-basin-depth-upov14": "Ad. 42 printed p.34 (refers to Ad. 40)",
    "fruit-eye-basin-width-upov14": "Ad. 43 printed p.34 (refers to Ad. 40)",
    "fruit-flesh-secondary-colour-upov14": "Ad. 46 printed p.35 (refers to Ad. 45)",
    "fruit-flesh-secondary-colour-extent-upov14": "Ad. 47 printed p.35 (refers to Ad. 45)",
    "fruit-flesh-reddish-distribution-upov14": "Ad. 48 printed p.35",
}
STATES = {
    "fruit-russet-stalk-attachment-upov14": ["absent or small", "medium", "large"],
    "fruit-russet-cheeks-upov14": ["absent or small", "medium", "large"],
    "fruit-russet-eye-basin-upov14": ["absent or small", "medium", "large"],
    "fruit-lenticel-number-upov14": ["very few", "few", "medium", "many", "very many"],
    "fruit-stalk-cavity-depth-upov14": ["very shallow", "shallow", "medium", "deep", "very deep"],
    "fruit-calyx-eye-upov14": ["closed", "partially open", "fully open"],
    "fruit-eye-basin-depth-upov14": ["very shallow", "shallow", "medium", "deep", "very deep"],
    "fruit-eye-basin-width-upov14": ["very narrow", "narrow", "medium", "broad", "very broad"],
    "fruit-flesh-secondary-colour-upov14": [
        "none", "white", "greenish", "yellowish white", "yellowish",
        "orangish", "pinkish", "reddish",
    ],
    "fruit-flesh-secondary-colour-extent-upov14": [
        "very small", "small", "medium", "large", "very large",
    ],
    "fruit-flesh-reddish-distribution-upov14": [
        "none", "under skin only", "around core only",
        "under skin and around core", "throughout",
    ],
}
DOMAINS = {
    code: ({"quality"} if code in {
        "fruit-flesh-secondary-colour-upov14",
        "fruit-flesh-secondary-colour-extent-upov14",
        "fruit-flesh-reddish-distribution-upov14",
    } else {"morphology"})
    for code in NEW_TRAITS
}
METHOD_NEEDLES = {
    "fruit-russet-stalk-attachment-upov14": [
        "ripe-for-eating", "key (e)", "stage 89", "absent or small", "large",
        "Ad. 35", "Ad. 40", "dull brown rough finish",
        "do not invent percentage cut-offs",
    ],
    "fruit-russet-cheeks-upov14": [
        "key (e)", "stage 89", "Ad. 36", "Ad. 35", "outer part of the fruit skin",
        "stalk cavity", "eye basin", "lines e-f and a-b", "absent or small", "large",
    ],
    "fruit-russet-eye-basin-upov14": [
        "key (e)", "stage 89", "Ad. 37", "Ad. 35", "Ad. 40", "eye basin",
        "absent or small", "large", "dull brown rough finish",
    ],
    "fruit-lenticel-number-upov14": [
        "key (e)", "stage 89", "Ad. 38", "central part of the fruit",
        "defined area", "1 cm²", "density", "very few", "very many",
        "characteristic 5",
    ],
    "fruit-stalk-cavity-depth-upov14": [
        "key (e)", "stage 89", "Ad. 40", "central axis", "knife or scalpel",
        "e-f", "e-g", "f-h", "larger side", "very shallow", "very deep",
        "no numeric depth cut-offs",
    ],
    "fruit-calyx-eye-upov14": [
        "key (e)", "stage 89", "no individual explanation Ad. 41",
        "closed", "partially open", "fully open", "opening angles",
    ],
    "fruit-eye-basin-depth-upov14": [
        "key (e)", "stage 89", "Ad. 42", "Ad. 40", "central axis", "a-b",
        "a-c", "b-d", "larger side", "very shallow", "very deep",
    ],
    "fruit-eye-basin-width-upov14": [
        "key (e)", "stage 89", "Ad. 43", "Ad. 40", "central axis", "a-b",
        "very narrow", "very broad", "larger-side rule",
    ],
    "fruit-flesh-secondary-colour-upov14": [
        "key (e)", "stage 89", "Ad. 46", "Ad. 45", "largest surface area",
        "second largest", "darker colour", "none", "reddish",
        "colour-chart codes",
    ],
    "fruit-flesh-secondary-colour-extent-upov14": [
        "key (e)", "stage 89", "Ad. 47", "Ad. 45", "very small", "very large",
        "no explicit exclusion", "do not invent an extra state",
        "percentage area",
    ],
    "fruit-flesh-reddish-distribution-upov14": [
        "key (e)", "stage 89", "Ad. 48", "cross section",
        "pinkish or reddish", "under skin only", "around core only",
        "under skin and around core", "throughout", "colour-chart codes",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand026Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 026-era
        # assertions stay pinned to suffix <= 204.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 204)
        self.assertEqual(self.baseline["before_records"], 160)
        self.assertEqual(self.baseline["after_records"], 204)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 40)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 51)
        self.assertEqual(self.baseline["before_trait_records"], 40)
        self.assertEqual(self.baseline["after_trait_records"], 51)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in self.records if r["kind"] == "trait"
        }
        self.assertGreaterEqual(len(slugs), 51)
        self.assertEqual(len(slugs), 51)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 44)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(161, 205)))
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
        self.assertEqual(len(new_rels), 44)
        for n, rel in zip(range(161, 205), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n}-"), rel)
            rec = load(BASE / rel)
            self.assertEqual(int(rec["id"].split("-")[-1]), n, rel)
        self.assertEqual(len({r["id"] for r in self.records}), len(self.records))
        self.assertEqual(len({r["local_code"] for r in self.records}), len(self.records))
        self.assertEqual(
            slugs,
            {
                "tree-vigor-upov14", "fruit-weight-upov14", "fruit-height-upov14",
                "fruit-diameter-upov14", "tree-type-upov14",
                "shoot-lenticel-number-upov14", "leaf-blade-attitude-upov14",
                "leaf-blade-colour-upov14", "flower-diameter-upov14",
                "fruit-shape-upov14", "fruit-ground-colour-upov14",
                "fruit-over-colour-area-upov14", "fruit-stalk-length-upov14",
                "fruit-flesh-main-colour-upov14",
                "time-of-beginning-of-flowering-upov14", "time-for-harvest-upov14",
                "tree-habit-upov14", "shoot-internode-length-upov14",
                "leaf-blade-width-upov14", "leaf-margin-incisions-upov14",
                "leaf-blade-cross-section-upov14", "petiole-length-upov14",
                "flower-petal-arrangement-upov14", "fruit-height-diameter-ratio-upov14",
                "fruit-over-colour-hue-upov14", "fruit-over-colour-pattern-upov14",
                "fruit-flesh-firmness-upov14", "time-of-eating-maturity-upov14",
                "leaf-blade-length-upov14", "leaf-blade-length-width-ratio-upov14",
                "leaf-blade-glossiness-upov14", "leaf-petiole-length-ratio-upov14",
                "petiole-anthocyanin-extent-upov14", "flower-stigma-position-upov14",
                "flower-filament-anthocyanin-upov14",
                "young-fruit-over-colour-area-upov14", "fruit-ribbing-upov14",
                "fruit-calyx-crowning-upov14", "fruit-over-colour-intensity-upov14",
                "fruit-stripe-conspicuousness-upov14",
                "fruit-russet-stalk-attachment-upov14", "fruit-russet-cheeks-upov14",
                "fruit-russet-eye-basin-upov14", "fruit-lenticel-number-upov14",
                "fruit-stalk-cavity-depth-upov14", "fruit-calyx-eye-upov14",
                "fruit-eye-basin-depth-upov14", "fruit-eye-basin-width-upov14",
                "fruit-flesh-secondary-colour-upov14",
                "fruit-flesh-secondary-colour-extent-upov14",
                "fruit-flesh-reddish-distribution-upov14",
            },
        )

    def test_preexisting_records_and_source_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 160)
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
            "Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Apple TG/14/10",
        )
        self.assertEqual(
            src["publisher"],
            "International Union for the Protection of New Varieties of Plants (UPOV)",
        )
        self.assertIn("upov.int", src["url"])
        self.assertIn(SHA, src["evidence_locator"])
        self.assertIn("PDF sha256", src["evidence_locator"])
        self.assertEqual(self.baseline["source"]["sha256"], SHA)
        self.assertEqual(self.baseline["source"]["release"], RELEASE)
        self.assertTrue(self.baseline["source"]["sha_match"])
        self.assertIn("TG/14/10", self.baseline["source"]["retrieved_via"])
        self.assertIn("source 01", self.baseline["source"]["retrieved_via"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["evidence_class"], "verified-primary", r["local_code"])
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertEqual(r["namespace"], NAMESPACE, r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            dumped = json.dumps(r).lower()
            self.assertNotIn("review", dumped, r["local_code"])
            self.assertNotIn("approval", dumped, r["local_code"])
            self.assertEqual(r["provenance"]["source_release"], RELEASE, r["local_code"])
            self.assertEqual(r["provenance"]["accessed_date"], "2026-12-22", r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn("UPOV TG/14/10", loc, r["local_code"])
            self.assertIn("Table of Characteristics", loc, r["local_code"])
            self.assertIn(
                f"characteristic {CHARACTERISTICS[code]} ("
                f"{TYPES[code]}, {ASSESSMENTS[code]}, key (e), stage 89)",
                loc, r["local_code"],
            )
            self.assertIn(f"printed p.{PAGES[code]}", loc, r["local_code"])
            self.assertIn("key (e) printed p.26", loc, r["local_code"])
            self.assertIn(EXPLANATIONS[code], loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], TAXON, r["local_code"])
            self.assertEqual(r["scope"]["stage"], "89 (ripe for eating)", r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])
                self.assertEqual(set(r["details"]["trait_domains"]), DOMAINS[code], r["local_code"])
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

    def test_scale_semantics(self):
        for code in NEW_TRAITS:
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            states = STATES[code]
            self.assertEqual(
                details["scale_type"],
                "nominal" if TYPES[code] == "PQ" else "ordinal",
                code,
            )
            self.assertNotIn("unit", details, code)
            domain = details["value_domain"]
            self.assertEqual(domain["allowed_values"], list(range(1, len(states) + 1)), code)
            self.assertEqual(
                domain["description"],
                "UPOV states: " + "; ".join(
                    f"{i} {state}" for i, state in enumerate(states, 1)
                ) + ".",
                code,
            )
            self.assertNotIn("minimum", domain, code)
            self.assertNotIn("maximum", domain, code)
        self.assertEqual(len(STATES["fruit-flesh-secondary-colour-upov14"]), 8)
        self.assertEqual(len(STATES["fruit-russet-stalk-attachment-upov14"]), 3)
        self.assertEqual(len(STATES["fruit-stalk-cavity-depth-upov14"]), 5)
        self.assertEqual(len(STATES["fruit-flesh-reddish-distribution-upov14"]), 5)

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
        self.assertGreaterEqual(total_records, 3578)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 204)
        self.assertEqual(report["sources_checked"], 1)
        for domain in ("morphology", "quality", "reproductive", "phenology"):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        for needle in (
            "PACK-EXPAND-026",
            "chars. 35, 36, 37, 38, 40, 41, 42, 43, 46, 47, 48",
            "key (e)",
            "stage 89",
            "no Ad. 41 is printed",
            "Ad. 40",
            "No numeric depth",
            "no explicit exclusion",
            "CO_370:0000921",
            "CO_370:0000956",
            "CO_370:0000899-0000918",
            "No mapping accepted",
            "all 51 characteristics",
            "160 pre-existing records",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-026", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-026", readme)
        self.assertIn("204 records", readme)
        self.assertIn("51 source-specific", readme)
        self.assertIn("all 51 characteristics", readme)
        # Preserve earlier milestone strings used by prior tests.
        self.assertIn("160 records", readme)
        self.assertIn("40 source-specific", readme)
        self.assertIn("112 records", readme)
        self.assertIn("28 source-specific", readme)
        self.assertIn("64 records", readme)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-026 candidate additions", crosswalk)
        for number in CHARACTERISTICS.values():
            self.assertIn(f"char. {number}", crosswalk)
        for code in NEW_TRAITS:
            self.assertIn(code, crosswalk)
        for needle in (
            "CO_370:0000921", "CO_370:0000956", "CO_370:0000899–0000918",
            "No mapping", "none-found",
        ):
            self.assertIn(needle, crosswalk, needle)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"] or r["kind"] != "trait":
                continue
            for domain in r["details"]["trait_domains"]:
                self.assertIn(domain, report["coverage_domains"], r["local_code"])


if __name__ == "__main__":
    unittest.main()
