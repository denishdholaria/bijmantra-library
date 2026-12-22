#!/usr/bin/env python3
"""PACK-EXPAND-025 regression tests: apple leaf, flower and fruit descriptors.

Offline/deterministic. Proves:
- the 112 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 40 distinct trait slugs / 160 records with the same single
  source (no new source file);
- the 48 new records continue the ID/file sequences at suffixes 113-160,
  resolve their variable chains, and cite the exact UPOV TG/14/10 PDF SHA-256,
  characteristic, method/key/stage and printed page;
- all twelve scales are grouped ordinal UPOV states with no invented numeric
  units, thresholds or extra states;
- method records preserve the printed key/Ad. conditions, the Ad. 20 petal-drop
  timing, the absence of individual explanations for several characteristics,
  and the young-fruit/mature-fruit distinction;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 025 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-025"
BASE = PHENO / "crops/apple/0.1.0"
MARKER = "PACK-EXPAND-025"
SHA = "905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16"
SOURCE_ID = "c3700000-0000-4000-8000-000000000001"
ID_PREFIX = "c3700001-0000-4000-8000-"
RELEASE = "TG/14/10 (2023-10-24)"
NAMESPACE = "bm-apple-wave3"
TAXON = "Malus domestica (Suckow) Borkh."
CHARACTERISTICS = {
    "leaf-blade-length-upov14": "7",
    "leaf-blade-length-width-ratio-upov14": "9",
    "leaf-blade-glossiness-upov14": "11",
    "leaf-petiole-length-ratio-upov14": "15",
    "petiole-anthocyanin-extent-upov14": "16",
    "flower-stigma-position-upov14": "19",
    "flower-filament-anthocyanin-upov14": "20",
    "young-fruit-over-colour-area-upov14": "21",
    "fruit-ribbing-upov14": "27",
    "fruit-calyx-crowning-upov14": "28",
    "fruit-over-colour-intensity-upov14": "31",
    "fruit-stripe-conspicuousness-upov14": "34",
}
NEW_TRAITS = set(CHARACTERISTICS)
PAGES = {
    "leaf-blade-length-upov14": "10",
    "leaf-blade-length-width-ratio-upov14": "11",
    "leaf-blade-glossiness-upov14": "11",
    "leaf-petiole-length-ratio-upov14": "12",
    "petiole-anthocyanin-extent-upov14": "13",
    "flower-stigma-position-upov14": "13",
    "flower-filament-anthocyanin-upov14": "14",
    "young-fruit-over-colour-area-upov14": "14",
    "fruit-ribbing-upov14": "16",
    "fruit-calyx-crowning-upov14": "17",
    "fruit-over-colour-intensity-upov14": "18",
    "fruit-stripe-conspicuousness-upov14": "19",
}
ASSESSMENTS = {
    "leaf-blade-length-upov14": "MG/VG",
    "leaf-blade-length-width-ratio-upov14": "MG/VG",
    "leaf-blade-glossiness-upov14": "VG",
    "leaf-petiole-length-ratio-upov14": "MG/VG",
    "petiole-anthocyanin-extent-upov14": "VG",
    "flower-stigma-position-upov14": "VG",
    "flower-filament-anthocyanin-upov14": "VG",
    "young-fruit-over-colour-area-upov14": "VG",
    "fruit-ribbing-upov14": "VG",
    "fruit-calyx-crowning-upov14": "VG",
    "fruit-over-colour-intensity-upov14": "VG",
    "fruit-stripe-conspicuousness-upov14": "VG",
}
KEYS = {
    "leaf-blade-length-upov14": "key (c)",
    "leaf-blade-length-width-ratio-upov14": "key (c)",
    "leaf-blade-glossiness-upov14": "key (c)",
    "leaf-petiole-length-ratio-upov14": "key (c)",
    "petiole-anthocyanin-extent-upov14": "key (c)",
    "flower-stigma-position-upov14": "key (d)",
    "flower-filament-anthocyanin-upov14": "key (d)",
    "young-fruit-over-colour-area-upov14": None,
    "fruit-ribbing-upov14": "key (e)",
    "fruit-calyx-crowning-upov14": "key (e)",
    "fruit-over-colour-intensity-upov14": "keys (e)/(f)",
    "fruit-stripe-conspicuousness-upov14": "key (e)",
}
STATES = {
    "leaf-blade-length-upov14": [
        "very short", "very short to short", "short", "short to medium",
        "medium", "medium to long", "long", "long to very long", "very long",
    ],
    "leaf-blade-length-width-ratio-upov14": [
        "very low", "very low to low", "low", "low to medium", "medium",
        "medium to high", "high", "high to very high", "very high",
    ],
    "leaf-blade-glossiness-upov14": ["absent or weak", "medium", "strong"],
    "leaf-petiole-length-ratio-upov14": [
        "very low", "low", "medium", "high", "very high",
    ],
    "petiole-anthocyanin-extent-upov14": [
        "absent or very small", "small", "medium", "large", "very large",
    ],
    "flower-stigma-position-upov14": ["below", "same level", "above"],
    "flower-filament-anthocyanin-upov14": [
        "absent or very weak", "weak", "medium", "strong", "very strong",
    ],
    "young-fruit-over-colour-area-upov14": [
        "absent or very small", "very small to small", "small",
        "small to medium", "medium", "medium to large", "large",
        "large to very large", "very large",
    ],
    "fruit-ribbing-upov14": ["absent or weak", "medium", "strong"],
    "fruit-calyx-crowning-upov14": ["absent or weak", "medium", "strong"],
    "fruit-over-colour-intensity-upov14": [
        "very light", "very light to light", "light", "light to medium",
        "medium", "medium to dark", "dark", "dark to very dark", "very dark",
    ],
    "fruit-stripe-conspicuousness-upov14": ["absent or weak", "medium", "strong"],
}
DOMAINS = {
    "leaf-blade-length-upov14": {"morphology"},
    "leaf-blade-length-width-ratio-upov14": {"morphology"},
    "leaf-blade-glossiness-upov14": {"morphology"},
    "leaf-petiole-length-ratio-upov14": {"morphology"},
    "petiole-anthocyanin-extent-upov14": {"morphology"},
    "flower-stigma-position-upov14": {"morphology", "reproductive"},
    "flower-filament-anthocyanin-upov14": {"morphology", "reproductive"},
    "young-fruit-over-colour-area-upov14": {"morphology", "quality"},
    "fruit-ribbing-upov14": {"morphology"},
    "fruit-calyx-crowning-upov14": {"morphology"},
    "fruit-over-colour-intensity-upov14": {"quality"},
    "fruit-stripe-conspicuousness-upov14": {"quality"},
}
METHOD_NEEDLES = {
    "leaf-blade-length-upov14": [
        "fully developed leaves", "middle third", "vigorous", "key (c)",
        "stages 71-77", "Ad. 7", "do not convert", "very short", "very long",
    ],
    "leaf-blade-length-width-ratio-upov14": [
        "Ad. 9", "Ad. 7", "do not convert states to a numeric ratio",
        "key (c)", "very low", "very high", "length/width",
    ],
    "leaf-blade-glossiness-upov14": [
        "key (c)", "stages 71-77", "absent or weak", "medium", "strong",
        "no individual explanation Ad. 11", "do not impose gloss units",
    ],
    "leaf-petiole-length-ratio-upov14": [
        "Ad. 15", "Ad. 7", "key (c)", "very low", "very high",
        "do not convert states to a numeric ratio",
    ],
    "petiole-anthocyanin-extent-upov14": [
        "key (c)", "stages 71-77", "absent or very small", "very large",
        "no individual explanation Ad. 16", "percentage cut-offs",
    ],
    "flower-stigma-position-upov14": [
        "second or subsequent flowers", "start of anther dehiscence",
        "key (d)", "stages 60-65", "below", "same level", "above", "Ad. 19",
    ],
    "flower-filament-anthocyanin-upov14": [
        "second or subsequent flowers", "key (d)", "stages 65-69",
        "just after petal drop", "absent or very weak", "very strong",
        "Ad. 20", "silently reconcile",
    ],
    "young-fruit-over-colour-area-upov14": [
        "young fruit", "stages 73-74", "no key", "absent or very small",
        "very large", "no individual explanation Ad. 21", "percent area",
    ],
    "fruit-ribbing-upov14": [
        "ripe-for-eating", "key (e)", "stage 89", "absent or weak", "strong",
        "no individual explanation Ad. 27", "rib counts",
    ],
    "fruit-calyx-crowning-upov14": [
        "ripe-for-eating", "key (e)", "stage 89", "absent or weak", "strong",
        "no individual explanation Ad. 28", "calyx end",
    ],
    "fruit-over-colour-intensity-upov14": [
        "key (f)", "second colour flush", "very light", "very dark",
        "no absent state", "no individual explanation Ad. 31",
        "does not specify bloom removal",
    ],
    "fruit-stripe-conspicuousness-upov14": [
        "ripe-for-eating", "key (e)", "stage 89", "absent or weak", "strong",
        "no individual explanation Ad. 34", "key (e) only", "stripe counts",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand025Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 025-era
        # assertions stay pinned to suffix <= 160.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 160)
        self.assertEqual(self.baseline["before_records"], 112)
        self.assertEqual(self.baseline["after_records"], 160)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 28)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 40)
        self.assertEqual(self.baseline["before_trait_records"], 28)
        self.assertEqual(self.baseline["after_trait_records"], 40)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in self.records if r["kind"] == "trait"
        }
        self.assertGreaterEqual(len(slugs), 40)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 48)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(113, 161)))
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
        self.assertEqual(len(new_rels), 48)
        for n, rel in zip(range(113, 161), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)
            rec = load(BASE / rel)
            self.assertEqual(int(rec["id"].split("-")[-1]), n, rel)
        self.assertEqual(len({r["id"] for r in self.records}), len(self.records))
        self.assertEqual(len({r["local_code"] for r in self.records}), len(self.records))

    def test_preexisting_records_and_source_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 112)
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
            self.assertIn(f"characteristic {CHARACTERISTICS[code]} (", loc, r["local_code"])
            self.assertIn(f"QN, {ASSESSMENTS[code]}", loc, r["local_code"])
            if KEYS[code] is not None:
                self.assertIn(KEYS[code], loc, r["local_code"])
            else:
                self.assertIn("no key printed", loc, r["local_code"])
            self.assertIn(f"printed p.{PAGES[code]}", loc, r["local_code"])
            if code == "young-fruit-over-colour-area-upov14":
                self.assertIn("no Ad. 21 printed", loc, r["local_code"])
            elif code in {
                "leaf-blade-glossiness-upov14", "petiole-anthocyanin-extent-upov14",
                "fruit-ribbing-upov14", "fruit-calyx-crowning-upov14",
                "fruit-over-colour-intensity-upov14",
                "fruit-stripe-conspicuousness-upov14",
            }:
                self.assertIn(f"no Ad. {CHARACTERISTICS[code]} printed", loc, r["local_code"])
            else:
                self.assertIn("Ad.", loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], TAXON, r["local_code"])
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
            self.assertEqual(details["scale_type"], "ordinal", code)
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
        self.assertEqual(len(STATES["young-fruit-over-colour-area-upov14"]), 9)
        self.assertEqual(len(STATES["flower-stigma-position-upov14"]), 3)
        self.assertEqual(len(STATES["leaf-petiole-length-ratio-upov14"]), 5)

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
            text = json.dumps(details).lower()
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
        self.assertGreaterEqual(total_records, 3534)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 160)
        self.assertEqual(report["sources_checked"], 1)
        for domain in ("morphology", "quality", "reproductive", "phenology"):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        for needle in (
            "PACK-EXPAND-025",
            "chars. 7, 9, 11, 15, 16, 19, 20, 21, 27, 28, 31, 34",
            "key (c)",
            "key (d)",
            "just after petal drop",
            "no key",
            "no absent",
            "no individual explanations Ad. 11, 16, 21, 27, 28, 31 or 34",
            "CO_370:0000868-0000896",
            "CO_370:0000899-0000918",
            "CO_370:0000924",
            "no mapping accepted",
            "legacy and prior-mission metadata",
            "112 pre-existing records",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-025", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-025", readme)
        self.assertIn("160 records", readme)
        self.assertIn("40 source-specific", readme)
        # Preserve the 024-era milestone strings used by the earlier test.
        self.assertIn("112 records", readme)
        self.assertIn("28 source-specific", readme)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-025 candidate additions", crosswalk)
        for number in CHARACTERISTICS.values():
            self.assertIn(f"char. {number}", crosswalk)
        for code in NEW_TRAITS:
            self.assertIn(code, crosswalk)
        for needle in (
            "CO_370:0000868–0000896", "CO_370:0000899–0000918",
            "CO_370:0000924", "CO_370:0000928", "CO_370:0000931",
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
