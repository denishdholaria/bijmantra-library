#!/usr/bin/env python3
"""PACK-EXPAND-024 regression tests: apple characterization descriptors.

Offline/deterministic. Proves:
- the 64 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 28 distinct trait slugs / 112 records with the same single
  source (no new source file);
- the 48 new records continue the ID/file sequences at suffixes 65-112,
  resolve their variable chains, and cite the exact UPOV TG/14/10 PDF SHA-256,
  characteristic, method/key/stage and printed page;
- all twelve scales are grouped ordinal or nominal UPOV states with no
  invented numeric units or thresholds;
- method and caveat records preserve the printed key/Ad. conditions, ramified
  tree restriction, distal-half margin rule, bloom removal, penetrometer and
  eating-maturity/starch caveats;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 024 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-024"
BASE = PHENO / "crops/apple/0.1.0"
MARKER = "PACK-EXPAND-024"
SHA = "905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16"
SOURCE_ID = "c3700000-0000-4000-8000-000000000001"
ID_PREFIX = "c3700001-0000-4000-8000-"
RELEASE = "TG/14/10 (2023-10-24)"
NAMESPACE = "bm-apple-wave3"
TAXON = "Malus domestica (Suckow) Borkh."
CHARACTERISTICS = {
    "tree-habit-upov14": "3",
    "shoot-internode-length-upov14": "4",
    "leaf-blade-width-upov14": "8",
    "leaf-margin-incisions-upov14": "12",
    "leaf-blade-cross-section-upov14": "13",
    "petiole-length-upov14": "14",
    "flower-petal-arrangement-upov14": "18",
    "fruit-height-diameter-ratio-upov14": "25",
    "fruit-over-colour-hue-upov14": "30",
    "fruit-over-colour-pattern-upov14": "33",
    "fruit-flesh-firmness-upov14": "44",
    "time-of-eating-maturity-upov14": "51",
}
NEW_TRAITS = set(CHARACTERISTICS)
PAGES = {
    "tree-habit-upov14": "8",
    "shoot-internode-length-upov14": "9",
    "leaf-blade-width-upov14": "10",
    "leaf-margin-incisions-upov14": "11",
    "leaf-blade-cross-section-upov14": "12",
    "petiole-length-upov14": "12",
    "flower-petal-arrangement-upov14": "13",
    "fruit-height-diameter-ratio-upov14": "16",
    "fruit-over-colour-hue-upov14": "17",
    "fruit-over-colour-pattern-upov14": "19",
    "fruit-flesh-firmness-upov14": "21",
    "time-of-eating-maturity-upov14": "25",
}
UPOV_TYPES = {
    "tree-habit-upov14": "PQ",
    "shoot-internode-length-upov14": "QN",
    "leaf-blade-width-upov14": "QN",
    "leaf-margin-incisions-upov14": "QN",
    "leaf-blade-cross-section-upov14": "PQ",
    "petiole-length-upov14": "QN",
    "flower-petal-arrangement-upov14": "QN",
    "fruit-height-diameter-ratio-upov14": "QN",
    "fruit-over-colour-hue-upov14": "PQ",
    "fruit-over-colour-pattern-upov14": "PQ",
    "fruit-flesh-firmness-upov14": "QN",
    "time-of-eating-maturity-upov14": "QN",
}
ASSESSMENTS = {
    "tree-habit-upov14": "VG",
    "shoot-internode-length-upov14": "MG/VG",
    "leaf-blade-width-upov14": "MG/VG",
    "leaf-margin-incisions-upov14": "VG",
    "leaf-blade-cross-section-upov14": "VG",
    "petiole-length-upov14": "MG/VG",
    "flower-petal-arrangement-upov14": "VG",
    "fruit-height-diameter-ratio-upov14": "MG/VG",
    "fruit-over-colour-hue-upov14": "VG",
    "fruit-over-colour-pattern-upov14": "VG",
    "fruit-flesh-firmness-upov14": "MG/VG",
    "time-of-eating-maturity-upov14": "MG/VG",
}
KEYS = {
    "tree-habit-upov14": "key (a)",
    "shoot-internode-length-upov14": "key (b)",
    "leaf-blade-width-upov14": "key (c)",
    "leaf-margin-incisions-upov14": "key (c)",
    "leaf-blade-cross-section-upov14": "key (c)",
    "petiole-length-upov14": "key (c)",
    "flower-petal-arrangement-upov14": "key (d)",
    "fruit-height-diameter-ratio-upov14": "key (e)",
    "fruit-over-colour-hue-upov14": "keys (e)/(f)",
    "fruit-over-colour-pattern-upov14": "keys (e)/(f)",
    "fruit-flesh-firmness-upov14": "key (e)",
    "time-of-eating-maturity-upov14": None,
}
STATES = {
    "tree-habit-upov14": [
        "upright", "upright to spreading", "spreading", "drooping", "weeping",
    ],
    "shoot-internode-length-upov14": [
        "very short", "very short to short", "short", "short to medium",
        "medium", "medium to long", "long", "long to very long", "very long",
    ],
    "leaf-blade-width-upov14": [
        "very narrow", "very narrow to narrow", "narrow", "narrow to medium",
        "medium", "medium to broad", "broad", "broad to very broad",
        "very broad",
    ],
    "leaf-margin-incisions-upov14": [
        "crenate", "crenate to serrate", "serrate",
    ],
    "leaf-blade-cross-section-upov14": [
        "v-shaped", "concave", "flat with reflexed margins", "flat", "convex",
    ],
    "petiole-length-upov14": [
        "very short", "very short to short", "short", "short to medium",
        "medium", "medium to long", "long", "long to very long", "very long",
    ],
    "flower-petal-arrangement-upov14": [
        "free", "intermediate", "overlapping",
    ],
    "fruit-height-diameter-ratio-upov14": [
        "very low", "very low to low", "low", "low to medium", "medium",
        "medium to high", "high", "high to very high", "very high",
    ],
    "fruit-over-colour-hue-upov14": [
        "orange red", "pink red", "red", "purple red", "brown red",
    ],
    "fruit-over-colour-pattern-upov14": [
        "only solid flush", "solid flush with stripes", "only stripes",
        "flushed and mottled", "flushed, striped and mottled", "marbled",
    ],
    "fruit-flesh-firmness-upov14": [
        "very soft", "soft", "medium", "firm", "very firm",
    ],
    "time-of-eating-maturity-upov14": [
        "extremely early", "extremely early to very early", "very early",
        "very early to early", "early", "early to medium", "medium",
        "medium to late", "late", "late to very late", "very late",
        "very late to extremely late", "extremely late",
    ],
}
SCALE_TYPES = {
    "tree-habit-upov14": "nominal",
    "shoot-internode-length-upov14": "ordinal",
    "leaf-blade-width-upov14": "ordinal",
    "leaf-margin-incisions-upov14": "ordinal",
    "leaf-blade-cross-section-upov14": "nominal",
    "petiole-length-upov14": "ordinal",
    "flower-petal-arrangement-upov14": "ordinal",
    "fruit-height-diameter-ratio-upov14": "ordinal",
    "fruit-over-colour-hue-upov14": "nominal",
    "fruit-over-colour-pattern-upov14": "nominal",
    "fruit-flesh-firmness-upov14": "ordinal",
    "time-of-eating-maturity-upov14": "ordinal",
}
DOMAINS = {
    "tree-habit-upov14": {"morphology"},
    "shoot-internode-length-upov14": {"morphology"},
    "leaf-blade-width-upov14": {"morphology"},
    "leaf-margin-incisions-upov14": {"morphology"},
    "leaf-blade-cross-section-upov14": {"morphology"},
    "petiole-length-upov14": {"morphology"},
    "flower-petal-arrangement-upov14": {"morphology", "reproductive"},
    "fruit-height-diameter-ratio-upov14": {"morphology"},
    "fruit-over-colour-hue-upov14": {"quality"},
    "fruit-over-colour-pattern-upov14": {"quality"},
    "fruit-flesh-firmness-upov14": {"quality"},
    "time-of-eating-maturity-upov14": {"phenology"},
}
METHOD_NEEDLES = {
    "tree-habit-upov14": [
        "ramified", "characteristic 2", "satisfactory crop", "columnar",
        "key (a)", "nominal", "upright", "weeping",
    ],
    "shoot-internode-length-upov14": [
        "vernier caliper", "middle third", "lateral", "winter",
        "satisfactory crop", "key (b)", "stage 00", "very short", "very long",
    ],
    "leaf-blade-width-upov14": [
        "fully developed leaves", "middle third", "vigorous", "key (c)",
        "Ad. 7", "do not convert", "very narrow", "very broad",
    ],
    "leaf-margin-incisions-upov14": [
        "distal half", "predominant", "crenate to serrate", "key (c)",
        "do not derive", "serrate",
    ],
    "leaf-blade-cross-section-upov14": [
        "flat with reflexed margins", "flat", "nominal", "key (c)",
        "do not impose numerical angles", "v-shaped", "convex",
    ],
    "petiole-length-upov14": [
        "fully developed leaves", "Ad. 7", "do not convert", "petiole",
        "key (c)", "very short", "very long",
    ],
    "flower-petal-arrangement-upov14": [
        "second or subsequent flowers", "start of anther dehiscence",
        "key (d)", "intermediate", "overlap percentages", "free",
        "overlapping",
    ],
    "fruit-height-diameter-ratio-upov14": [
        "key (e)", "stage 89", "no individual explanation Ad. 25",
        "height and diameter", "do not convert states to a numeric ratio",
        "characteristic 23", "characteristic 24", "very low", "very high",
    ],
    "fruit-over-colour-hue-upov14": [
        "remove bloom", "removing bloom", "key (f)", "do not confuse with ground colour",
        "no 'absent'", "orange red", "brown red", "stage 89",
    ],
    "fruit-over-colour-pattern-upov14": [
        "key (f)", "only stripes (no flush)", "only stripes",
        "do not confuse pattern", "No absent state", "only solid flush",
        "marbled", "stage 89",
    ],
    "fruit-flesh-firmness-upov14": [
        "penetrometer", "no probe size", "kg/cm2", "do not equate grouped state 3",
        "very soft", "very firm", "key (e)", "stage 89",
    ],
    "time-of-eating-maturity-upov14": [
        "starch", "cold chambers", "no BBCH stage code", "13-state",
        "do not convert states to days", "time for harvest",
        "characteristic 50", "extremely early", "extremely late",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand024Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 024-era
        # assertions stay pinned to suffix <= 112.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 112)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 112)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 28)
        self.assertEqual(self.baseline["before_trait_records"], 16)
        self.assertEqual(self.baseline["after_trait_records"], 28)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in self.records if r["kind"] == "trait"
        }
        self.assertGreaterEqual(len(slugs), 28)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 48)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(65, 113)))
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
        for n, rel in zip(range(65, 113), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n:02d}-"), rel)
            rec = load(BASE / rel)
            self.assertEqual(int(rec["id"].split("-")[-1]), n, rel)
        self.assertEqual(len({r["id"] for r in self.records}), len(self.records))
        self.assertEqual(len({r["local_code"] for r in self.records}), len(self.records))

    def test_preexisting_records_and_source_byte_unchanged(self):
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(sha(BASE / rel), expected, f"{rel} changed")
        self.assertEqual(len(self.baseline["before_hashes"]), 64)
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
        self.assertIn("TG/14/10", src["release"])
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
            self.assertIn(
                f"{UPOV_TYPES[code]}, {ASSESSMENTS[code]}", loc, r["local_code"]
            )
            if KEYS[code] is not None:
                self.assertIn(KEYS[code], loc, r["local_code"])
            self.assertIn(f"printed p.{PAGES[code]}", loc, r["local_code"])
            if code != "time-of-eating-maturity-upov14":
                self.assertIn("Ad.", loc, r["local_code"])
            else:
                self.assertIn("no stage printed", loc, r["local_code"])
                self.assertIn("Ad. 51 printed p.35", loc, r["local_code"])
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
            self.assertEqual(details["scale_type"], SCALE_TYPES[code], code)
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
        for code in ("tree-habit-upov14", "leaf-blade-cross-section-upov14",
                     "fruit-over-colour-hue-upov14", "fruit-over-colour-pattern-upov14"):
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            self.assertEqual(doc["details"]["scale_type"], "nominal", code)
        self.assertEqual(len(STATES["time-of-eating-maturity-upov14"]), 13)
        self.assertEqual(len(STATES["fruit-over-colour-pattern-upov14"]), 6)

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
        self.assertGreaterEqual(total_records, 3486)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 112)
        self.assertEqual(report["sources_checked"], 1)
        for domain in ("morphology", "quality", "reproductive", "phenology"):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        for needle in (
            "PACK-EXPAND-024",
            "Tree: habit",
            "ramified",
            "PQ",
            "vernier caliper",
            "flat with reflexed margins",
            "second or subsequent flowers",
            "no Ad. 25",
            "removing bloom",
            "penetrometer",
            "cold chambers",
            "starch degradation",
            "CO_370",
            "CO_370:0000984",
            "CO_370:0001005",
            "No mapping accepted",
            "Wave 3 pending-packs",
            "operational supersession",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-024", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-024", readme)
        self.assertIn("112 records", readme)
        self.assertIn("28 source-specific", readme)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-024 candidate additions", crosswalk)
        for number in CHARACTERISTICS.values():
            self.assertIn(f"char. {number}", crosswalk)
        for code in NEW_TRAITS:
            self.assertIn(code, crosswalk)
        for needle in (
            "CO_370:0000868–0000896", "CO_370:0000984",
            "CO_370:0001005", "No mapping", "none-found",
        ):
            self.assertIn(needle, crosswalk, needle)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"] or r["kind"] != "trait":
                continue
            for domain in r["details"]["trait_domains"]:
                self.assertIn(domain, report["coverage_domains"], r["local_code"])


if __name__ == "__main__":
    unittest.main()
