#!/usr/bin/env python3
"""PACK-EXPAND-027 regression tests: strawberry stolon, leaf, petiole, stipule and petal traits.

Offline/deterministic. Proves:
- the 64 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 28 distinct trait slugs / 112 records with the same single
  source (no new source file);
- the 48 new records continue the ID/file sequences at suffixes 65-112,
  resolve their variable chains, and cite the exact UPOV TG/22/11 PDF SHA-256,
  characteristic, method/key/stage and printed page;
- eleven QN scales are grouped ordinal and one PQ scale (char. 12) is nominal,
  with no invented numeric units, thresholds or extra states;
- method records preserve printed keys (a)/(b)/(c), Ad. 6/9/10/12/13/14/15/17/20,
  the absent Ad. 5/11/18, asterisk status for chars. 9/10/11/17/20, the
  middle-third stolon, upper-leaf-side, diagram-only incision depth and
  non-terminal/first-flush flower caveats;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 027 snapshot total.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-027"
BASE = PHENO / "crops/strawberry/0.1.0"
MARKER = "PACK-EXPAND-027"
SHA = "f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f"
SOURCE_ID = "c3720000-0000-4000-8000-000000000001"
ID_PREFIX = "c3720001-0000-4000-8000-"
RELEASE = "TG/22/11 (2023-08-31)"
NAMESPACE = "bm-strawberry-wave3"
TAXON = "Fragaria × ananassa (Duchesne ex Weston) Duchesne ex Rozier"

# slug -> (characteristic, type, assessment, plus, key, table page, explanation,
#          stage, domains)
TRAITS = {
    "plant-stolon-number-upov22": (
        "5", "QN", "VG", False, "(c)", "9", "no Ad. 5 printed",
        "end of bearing (non-remontant varieties)", {"morphology"},
    ),
    "stolon-anthocyanin-intensity-upov22": (
        "6", "QN", "VG", True, "(c)", "9", "Ad. 6 printed p.20",
        "end of bearing (non-remontant varieties)", {"morphology"},
    ),
    "leaf-rugosity-upov22": (
        "9", "QN", "VG", True, "(a)", "10", "Ad. 9 printed p.21",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "leaf-glossiness-upov22": (
        "10", "QN", "VG", True, "(a)", "10", "Ad. 10 printed p.21",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "terminal-leaflet-length-width-ratio-upov22": (
        "11", "QN", "MG/VG", False, "(a)", "10", "no Ad. 11 printed",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "terminal-leaflet-base-shape-upov22": (
        "12", "PQ", "VG", True, "(a)", "10", "Ad. 12 printed p.22",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "terminal-leaflet-margin-upov22": (
        "13", "QN", "VG", True, "(a)", "11", "Ad. 13 printed p.22",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "terminal-leaflet-margin-incision-depth-upov22": (
        "14", "QN", "VG", True, "(a)", "11", "Ad. 14 printed p.22",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "leaf-cross-section-profile-upov22": (
        "15", "QN", "VG", True, "(a)", "11", "Ad. 15 printed p.22",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "petiole-hair-attitude-upov22": (
        "17", "QN", "VG", True, "(a)", "12", "Ad. 17 printed p.23",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "stipule-anthocyanin-intensity-upov22": (
        "18", "QN", "VG", False, "(a)", "12", "no Ad. 18 printed",
        "shortly before beginning of fruit ripening", {"morphology"},
    ),
    "flower-petal-arrangement-upov22": (
        "20", "QN", "VG", True, "(b)", "13", "Ad. 20 printed p.23",
        "full flower", {"morphology", "reproductive"},
    ),
}
NEW_TRAITS = set(TRAITS)
STATES = {
    "plant-stolon-number-upov22": [
        "absent or very few", "very few to few", "few", "few to medium",
        "medium", "medium to many", "many", "many to very many", "very many",
    ],
    "stolon-anthocyanin-intensity-upov22": [
        "absent or very weak", "weak", "medium", "strong", "very strong",
    ],
    "leaf-rugosity-upov22": [
        "absent or very weak", "weak", "medium", "strong", "very strong",
    ],
    "leaf-glossiness-upov22": ["absent or weak", "medium", "strong"],
    "terminal-leaflet-length-width-ratio-upov22": [
        "shorter than broad", "as short as broad",
        "slightly longer than broad", "much longer than broad",
    ],
    "terminal-leaflet-base-shape-upov22": ["acute", "obtuse", "rounded"],
    "terminal-leaflet-margin-upov22": ["serrate", "serrate to crenate", "crenate"],
    "terminal-leaflet-margin-incision-depth-upov22": [
        "very shallow", "shallow", "medium", "deep", "very deep",
    ],
    "leaf-cross-section-profile-upov22": ["concave", "straight", "convex"],
    "petiole-hair-attitude-upov22": ["adpressed", "upwards", "outwards", "downwards"],
    "stipule-anthocyanin-intensity-upov22": [
        "absent or very weak", "weak", "medium", "strong", "very strong",
    ],
    "flower-petal-arrangement-upov22": ["free", "touching", "overlapping"],
}
METHOD_NEEDLES = {
    "plant-stolon-number-upov22": [
        "end of bearing of non-remontant", "key (c)",
        "no key timing for remontant varieties", "no individual explanation Ad. 5 is printed",
        "do not convert states to stolon counts",
    ],
    "stolon-anthocyanin-intensity-upov22": [
        "key (c)", "middle third of the stolons", "Ad. 6",
        "absent or very weak", "very strong", "pigment concentrations",
    ],
    "leaf-rugosity-upov22": [
        "shortly before the beginning of fruit ripening", "fully developed leaves",
        "key (a)", "asterisked (*)", "Ad. 9", "surface-height measurements",
    ],
    "leaf-glossiness-upov22": [
        "key (a)", "upper side of the leaf", "Ad. 10", "asterisked (*)",
        "gloss units", "absent or weak", "strong",
    ],
    "terminal-leaflet-length-width-ratio-upov22": [
        "key (a)", "asterisked (*)", "no individual explanation Ad. 11 is printed",
        "no numeric ratio cut-offs", "shorter than broad", "much longer than broad",
    ],
    "terminal-leaflet-base-shape-upov22": [
        "key (a)", "Ad. 12", "PQ", "nominal", "acute", "obtuse", "rounded",
        "angles",
    ],
    "terminal-leaflet-margin-upov22": [
        "key (a)", "Ad. 13", "serrate", "serrate to crenate", "crenate",
        "tooth counts",
    ],
    "terminal-leaflet-margin-incision-depth-upov22": [
        "key (a)", "Ad. 14", "arrows", "no numeric cut-offs or unit",
        "very shallow", "very deep", "millimetres",
    ],
    "leaf-cross-section-profile-upov22": [
        "key (a)", "Ad. 15", "concave", "straight", "convex", "curvature",
    ],
    "petiole-hair-attitude-upov22": [
        "key (a)", "Ad. 17", "asterisked (*)", "adpressed", "upwards",
        "outwards", "downwards", "angle cut-offs",
    ],
    "stipule-anthocyanin-intensity-upov22": [
        "key (a)", "no individual explanation Ad. 18 is printed",
        "absent or very weak", "very strong", "pigment concentrations",
    ],
    "flower-petal-arrangement-upov22": [
        "full flower", "key (b)", "excluding the terminal flower",
        "first flush of flowers for remontant varieties", "Ad. 20",
        "asterisked (*)", "free", "touching", "overlapping", "overlap areas",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand027Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 027-era
        # assertions stay pinned to suffix <= 112.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 112)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 112)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 28)
        self.assertEqual(self.baseline["before_trait_records"], 16)
        self.assertEqual(self.baseline["after_trait_records"], 28)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 112
        ]
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 28)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        self.assertEqual(
            slugs,
            {
                "plant-growth-habit-upov22", "plant-vigor-upov22",
                "fruit-length-width-ratio-upov22", "fruit-size-upov22",
                "plant-foliage-density-upov22", "inflorescence-position-upov22",
                "leaf-size-upov22", "leaf-upper-colour-upov22",
                "petiole-length-upov22", "flower-diameter-upov22",
                "fruit-shape-upov22", "fruit-colour-upov22",
                "fruit-achene-colour-upov22", "fruit-flesh-colour-upov22",
                "time-of-beginning-of-flowering-upov22",
                "time-of-beginning-of-fruit-ripening-upov22",
                *NEW_TRAITS,
            },
        )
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
            self.assertTrue(Path(rel).name.startswith(f"{n}-"), rel)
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
            "Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Strawberry TG/22/11",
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
        self.assertIn("40-page", self.baseline["source"]["retrieved_via"])
        self.assertIn("source 01", self.baseline["source"]["retrieved_via"])
        self.assertIn("TG/22/11", self.baseline["source"]["retrieved_via"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            char, typ, assessment, plus, key, page, explanation, stage, domains = TRAITS[code]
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
            self.assertIn("UPOV TG/22/11", loc, r["local_code"])
            self.assertIn("Table of Characteristics", loc, r["local_code"])
            plus_text = ", (+)" if plus else ""
            self.assertIn(
                f"characteristic {char} ({typ}, {assessment}{plus_text}, key {key})",
                loc, r["local_code"],
            )
            self.assertIn(f"printed p.{page}", loc, r["local_code"])
            self.assertIn(f"key {key} in Explanations 8.1 printed p.20", loc, r["local_code"])
            self.assertIn(explanation, loc, r["local_code"])
            self.assertEqual(r["scope"]["taxon"], TAXON, r["local_code"])
            self.assertEqual(r["scope"]["stage"], stage, r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])
                self.assertEqual(set(r["details"]["trait_domains"]), domains, r["local_code"])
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
            typ = TRAITS[code][1]
            self.assertEqual(
                details["scale_type"],
                "nominal" if typ == "PQ" else "ordinal",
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
        self.assertEqual(len(STATES["plant-stolon-number-upov22"]), 9)
        self.assertEqual(len(STATES["stolon-anthocyanin-intensity-upov22"]), 5)
        self.assertEqual(len(STATES["leaf-rugosity-upov22"]), 5)
        self.assertEqual(len(STATES["leaf-glossiness-upov22"]), 3)
        self.assertEqual(len(STATES["terminal-leaflet-length-width-ratio-upov22"]), 4)
        self.assertEqual(len(STATES["terminal-leaflet-base-shape-upov22"]), 3)
        self.assertEqual(len(STATES["terminal-leaflet-margin-upov22"]), 3)
        self.assertEqual(len(STATES["terminal-leaflet-margin-incision-depth-upov22"]), 5)
        self.assertEqual(len(STATES["leaf-cross-section-profile-upov22"]), 3)
        self.assertEqual(len(STATES["petiole-hair-attitude-upov22"]), 4)
        self.assertEqual(len(STATES["stipule-anthocyanin-intensity-upov22"]), 5)
        self.assertEqual(len(STATES["flower-petal-arrangement-upov22"]), 3)
        nominal = [
            code for code in NEW_TRAITS
            if next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            ["details"]["scale_type"] == "nominal"
        ]
        self.assertEqual(nominal, ["terminal-leaflet-base-shape-upov22"])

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
        self.assertGreaterEqual(total_records, 3626)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 112)
        self.assertEqual(report["sources_checked"], 1)
        for domain in ("morphology", "quality", "reproductive", "phenology"):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        for needle in (
            "PACK-EXPAND-027",
            "chars. 5, 6, 9, 10, 11, 12, 13, 14, 15, 17, 18, 20",
            "28 trait slugs / 112 records",
            "16 TG/22/11 characteristics unused",
            "key (a)",
            "key (b)",
            "key (c)",
            "no key timing for remontant varieties",
            "Chars. 9, 10, 11, 17 and 20 are asterisked (*)",
            "middle third of the stolons",
            "no numeric cut-offs or unit",
            "No Ad. 5, Ad. 11 or Ad. 18 is printed.",
            "declare lighting",
            "Char. 12 is PQ encoded nominal 1-3",
            "Declare handling of remontant varieties",
            "CO_372:0000103",
            "CO_372:0000131",
            "CO_372:0000382",
            "CO_372:0000033",
            "CO_372:0000413",
            "CO_372:0000173",
            "CO_372:0000138/0000139",
            "CO_372:0000079",
            "132 variables",
            "No mapping accepted",
            "64 pre-existing records",
            "Wave 3 records 01-16",
            "PACK-EXPAND-004 records 17-64",
            "remain byte-unchanged",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-027", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-027", readme)
        self.assertIn("112 records", readme)
        self.assertIn("28 source-specific", readme)
        self.assertIn("64 records", readme)
        self.assertIn("16 source-specific", readme)
        self.assertIn("PACK-EXPAND-004", readme)
        self.assertIn("UPOV TG/22/11", readme)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-027 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-004 candidate additions", crosswalk)
        for name in (
            "Plant number of stolons", "Stolon intensity of anthocyanin coloration",
            "Leaf rugosity", "Leaf glossiness",
            "Terminal leaflet length in relation to width",
            "Terminal leaflet shape of base", "Terminal leaflet margin",
            "Terminal leaflet depth of incisions of margin",
            "Leaf profile in cross-section", "Petiole attitude of hairs",
            "Stipule intensity of anthocyanin coloration",
            "Flower arrangement of petals",
        ):
            self.assertIn(name, crosswalk)
        for char in TRAITS.values():
            self.assertIn(f"char. {char[0]}", crosswalk)
        for needle in (
            "CO_372:0000103", "CO_372:0000131", "CO_372:0000382",
            "CO_372:0000033", "CO_372:0000413", "CO_372:0000173",
            "CO_372:0000138", "CO_372:0000079", "No mapping", "none-found",
        ):
            self.assertIn(needle, crosswalk, needle)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"] or r["kind"] != "trait":
                continue
            for domain in r["details"]["trait_domains"]:
                self.assertIn(domain, report["coverage_domains"], r["local_code"])


if __name__ == "__main__":
    unittest.main()
