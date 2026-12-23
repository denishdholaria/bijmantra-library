#!/usr/bin/env python3
"""PACK-EXPAND-028 regression tests: remaining strawberry flower and fruit traits.

Offline/deterministic. Proves:
- the 112 pre-existing records and source 01 are byte-unchanged;
- the pack reaches all 44 distinct trait slugs / 176 records with the same
  single source (no new source file);
- the 64 new records continue the ID/file sequences at suffixes 113-176,
  resolve their variable chains, and cite the exact UPOV TG/22/11 PDF SHA-256,
  characteristic, method/key/stage and printed page;
- nine QN scales are grouped ordinal, five PQ scales are nominal and two QL
  scales use nominal printed notes 1/9 (absent/present, no 0/1 recoding);
- method records preserve printed keys (b)/(d), the no-key status of char. 44,
  Ad. 21/23/29/30/31/33/34/36/37/38/39/41, the absent Ad. 22/24/25/44,
  asterisk status for chars. 21/22/25/34/37/38/39/44, char. 31's neck
  exclusion, char. 33's 1/3/5/7/9 diagrams, char. 36's defined-area example,
  char. 39's held-flat sepals, char. 41's See Ad. 40 cross-reference and
  non-terminal/picking-ripeness caveats;
- all packs remain at or above 16 distinct trait slugs and programme records
  and sources are append-only at or above the 028 snapshot totals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-028"
BASE = PHENO / "crops/strawberry/0.1.0"
MARKER = "PACK-EXPAND-028"
SHA = "f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f"
SOURCE_ID = "c3720000-0000-4000-8000-000000000001"
ID_PREFIX = "c3720001-0000-4000-8000-"
RELEASE = "TG/22/11 (2023-08-31)"
NAMESPACE = "bm-strawberry-wave3"
TAXON = "Fragaria × ananassa (Duchesne ex Weston) Duchesne ex Rozier"

# slug -> (characteristic, type, assessment, plus, key or None, table page,
#          explanation, stage, domains)
TRAITS = {
    "flower-calyx-size-relative-corolla-upov22": (
        "21", "QN", "VG", True, "(b)", "13", "Ad. 21 printed p.24",
        "full flower", {"morphology", "reproductive"},
    ),
    "flower-stamen-presence-upov22": (
        "22", "QL", "VG", False, "(b)", "13", "no Ad. 22 printed",
        "full flower", {"morphology", "reproductive"},
    ),
    "petal-shape-upov22": (
        "23", "PQ", "VG", True, "(b)", "13", "Ad. 23 printed p.24",
        "full flower", {"morphology", "reproductive"},
    ),
    "petal-length-width-ratio-upov22": (
        "24", "QN", "MG/VG", False, "(b)", "13", "no Ad. 24 printed",
        "full flower", {"morphology", "reproductive"},
    ),
    "petal-upper-side-colour-upov22": (
        "25", "PQ", "VG", False, "(b)", "14", "no Ad. 25 printed",
        "full flower", {"morphology", "reproductive"},
    ),
    "fruit-maximum-width-position-upov22": (
        "29", "QN", "VG", True, "(d)", "15", "Ad. 29 printed p.25",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-apex-shape-upov22": (
        "30", "PQ", "VG", True, "(d)", "15", "Ad. 30 printed p.26",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-calyx-end-shape-upov22": (
        "31", "PQ", "VG", True, "(d)", "15", "Ad. 31 printed p.26",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-band-without-achenes-width-upov22": (
        "33", "QN", "VG", True, "(d)", "16", "Ad. 33 printed p.26",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-achene-position-upov22": (
        "34", "QN", "VG", True, "(d)", "16", "Ad. 34 printed p.27",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-achene-density-upov22": (
        "36", "QN", "MG/VG", True, "(d)", "17", "Ad. 36 printed p.27",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-calyx-attachment-position-upov22": (
        "37", "QN", "VG", True, "(d)", "17", "Ad. 37 printed p.27",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-sepal-attitude-upov22": (
        "38", "QN", "VG", True, "(d)", "17", "Ad. 38 printed p.27",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-calyx-fruit-diameter-ratio-upov22": (
        "39", "QN", "VG", True, "(d)", "17", "Ad. 39 printed p.28",
        "picking ripeness", {"morphology", "quality"},
    ),
    "fruit-core-colour-upov22": (
        "41", "PQ", "VG", True, "(d)", "18", "Ad. 41 printed p.28 (See Ad. 40)",
        "picking ripeness", {"quality"},
    ),
    "flowering-runners-upov22": (
        "44", "QL", "VG", False, None, "19", "no Ad. 44 printed",
        "not specified (no key printed)", {"morphology", "reproductive"},
    ),
}
NEW_TRAITS = set(TRAITS)
PREVIOUS_SLUGS = {
    "plant-growth-habit-upov22", "plant-vigor-upov22",
    "fruit-length-width-ratio-upov22", "fruit-size-upov22",
    "plant-foliage-density-upov22", "inflorescence-position-upov22",
    "leaf-size-upov22", "leaf-upper-colour-upov22",
    "petiole-length-upov22", "flower-diameter-upov22",
    "fruit-shape-upov22", "fruit-colour-upov22",
    "fruit-achene-colour-upov22", "fruit-flesh-colour-upov22",
    "time-of-beginning-of-flowering-upov22",
    "time-of-beginning-of-fruit-ripening-upov22",
    "plant-stolon-number-upov22", "stolon-anthocyanin-intensity-upov22",
    "leaf-rugosity-upov22", "leaf-glossiness-upov22",
    "terminal-leaflet-length-width-ratio-upov22",
    "terminal-leaflet-base-shape-upov22", "terminal-leaflet-margin-upov22",
    "terminal-leaflet-margin-incision-depth-upov22",
    "leaf-cross-section-profile-upov22", "petiole-hair-attitude-upov22",
    "stipule-anthocyanin-intensity-upov22", "flower-petal-arrangement-upov22",
}
# slug -> list of (printed value, state name)
STATES = {
    "flower-calyx-size-relative-corolla-upov22": [
        (1, "smaller"), (2, "same size"), (3, "larger"),
    ],
    "flower-stamen-presence-upov22": [(1, "absent"), (9, "present")],
    "petal-shape-upov22": [
        (1, "elliptic"), (2, "circular"), (3, "transverse elliptic"),
        (4, "ovate"),
    ],
    "petal-length-width-ratio-upov22": [
        (1, "low"), (2, "medium"), (3, "high"),
    ],
    "petal-upper-side-colour-upov22": [
        (1, "greenish white"), (2, "white"), (3, "light pink"),
        (4, "medium pink"), (5, "dark pink"), (6, "red"),
    ],
    "fruit-maximum-width-position-upov22": [
        (1, "strongly towards calyx"), (2, "moderately towards calyx"),
        (3, "at middle"),
    ],
    "fruit-apex-shape-upov22": [
        (1, "acute"), (2, "rounded"), (3, "retuse"), (4, "notched"),
        (5, "truncate"),
    ],
    "fruit-calyx-end-shape-upov22": [
        (1, "obtuse"), (2, "rounded"), (3, "flattened"), (4, "retuse"),
    ],
    "fruit-band-without-achenes-width-upov22": [
        (1, "absent or very narrow"), (2, "very narrow to narrow"),
        (3, "narrow"), (4, "narrow to medium"), (5, "medium"),
        (6, "medium to broad"), (7, "broad"), (8, "broad to very broad"),
        (9, "very broad"),
    ],
    "fruit-achene-position-upov22": [
        (1, "strongly below surface"), (2, "slightly below surface"),
        (3, "level with surface"), (4, "above surface"),
    ],
    "fruit-achene-density-upov22": [
        (1, "sparse"), (2, "medium"), (3, "dense"),
    ],
    "fruit-calyx-attachment-position-upov22": [
        (1, "inserted"), (2, "level with fruit"), (3, "raised"),
    ],
    "fruit-sepal-attitude-upov22": [
        (1, "upwards"), (2, "outwards"), (3, "downwards"),
    ],
    "fruit-calyx-fruit-diameter-ratio-upov22": [
        (1, "much smaller"), (2, "slightly smaller"), (3, "same size"),
        (4, "slightly larger"), (5, "much larger"),
    ],
    "fruit-core-colour-upov22": [
        (1, "white"), (2, "light red"), (3, "medium red"), (4, "dark red"),
    ],
    "flowering-runners-upov22": [(1, "absent"), (9, "present")],
}
EXPECTED_SCALE_TYPE = {
    "QN": "ordinal",
    "PQ": "nominal",
    "QL": "nominal",
}
METHOD_NEEDLES = {
    "flower-calyx-size-relative-corolla-upov22": [
        "full flower", "key (b)", "excluding the terminal flower",
        "first flush of flowers for remontant varieties", "asterisked (*)",
        "Ad. 21", "smaller", "same size", "larger",
        "calyx or corolla measurements",
    ],
    "flower-stamen-presence-upov22": [
        "full flower", "key (b)", "excluding the terminal flower",
        "first flush of flowers for remontant varieties", "asterisked (*)",
        "no individual explanation Ad. 22 is printed", "1 absent and 9 present",
        "do not recode to 0/1",
    ],
    "petal-shape-upov22": [
        "key (b)", "excluding the terminal flower",
        "first flush of flowers for remontant varieties", "Ad. 23",
        "elliptic", "circular", "transverse elliptic", "ovate",
        "nominal 1-4",
    ],
    "petal-length-width-ratio-upov22": [
        "key (b)", "excluding the terminal flower",
        "first flush of flowers for remontant varieties",
        "no individual explanation Ad. 24 is printed", "no numeric ratio cut-offs",
        "low", "medium", "high",
    ],
    "petal-upper-side-colour-upov22": [
        "key (b)", "excluding the terminal flower",
        "first flush of flowers for remontant varieties", "asterisked (*)",
        "no individual explanation Ad. 25 is printed", "greenish white",
        "dark pink", "red", "pigment concentrations",
    ],
    "fruit-maximum-width-position-upov22": [
        "picking ripeness", "key (d)",
        "excluding the terminal fruits of infructescences", "Ad. 29",
        "strongly towards calyx", "moderately towards calyx", "at middle",
        "millimetres",
    ],
    "fruit-apex-shape-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences", "Ad. 30",
        "acute", "rounded", "retuse", "notched", "truncate", "angles",
    ],
    "fruit-calyx-end-shape-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences", "Ad. 31",
        "excluding the neck", "obtuse", "rounded", "flattened", "retuse",
    ],
    "fruit-band-without-achenes-width-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences", "Ad. 33",
        "diagrams states 1, 3, 5, 7 and 9 only", "absent or very narrow",
        "very narrow to narrow", "very broad", "millimetres",
    ],
    "fruit-achene-position-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences",
        "asterisked (*)", "Ad. 34", "central part of the fruit surface",
        "strongly below surface", "slightly below surface", "level with surface",
        "above surface", "protrusion depths",
    ],
    "fruit-achene-density-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences", "Ad. 36",
        "central part of the fruit", "1 cm square", "visual assessment",
        "sparse", "medium", "dense", "no density cut-offs",
    ],
    "fruit-calyx-attachment-position-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences",
        "asterisked (*)", "Ad. 37", "inserted", "level with fruit", "raised",
        "recession or protrusion depths",
    ],
    "fruit-sepal-attitude-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences",
        "asterisked (*)", "Ad. 38", "upwards", "outwards", "downwards",
        "angles",
    ],
    "fruit-calyx-fruit-diameter-ratio-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences",
        "asterisked (*)", "Ad. 39", "sepals held flat", "much smaller",
        "slightly smaller", "same size", "slightly larger", "much larger",
    ],
    "fruit-core-colour-upov22": [
        "key (d)", "excluding the terminal fruits of infructescences",
        "not asterisked", "See Ad. 40", "excluding the core", "white",
        "light red", "medium red", "dark red", "pigment concentrations",
    ],
    "flowering-runners-upov22": [
        "no key printed", "no individual explanation Ad. 44 is printed",
        "asterisked (*)", "1 absent and 9 present", "do not recode to 0/1",
        "flowering runners", "plant number of stolons",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand028Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 028-era
        # assertions stay pinned to suffix <= 176.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 176)
        self.assertEqual(self.baseline["before_records"], 112)
        self.assertEqual(self.baseline["after_records"], 176)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 28)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 44)
        self.assertEqual(self.baseline["before_trait_records"], 28)
        self.assertEqual(self.baseline["after_trait_records"], 44)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 176
        ]
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 44)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        self.assertEqual(slugs, PREVIOUS_SLUGS | NEW_TRAITS)
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 64)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(113, 177)))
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
        self.assertEqual(len(new_rels), 64)
        for n, rel in zip(range(113, 177), new_rels):
            self.assertTrue(Path(rel).name.startswith(f"{n}-"), rel)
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
            if key is not None:
                type_bits = f"{typ}, {assessment}{plus_text}, key {key}"
                key_sentence = f"key {key} in Explanations 8.1 printed p.20"
            else:
                type_bits = f"{typ}, {assessment}{plus_text}"
                key_sentence = "no key printed;"
            self.assertIn(
                f"characteristic {char} ({type_bits})", loc, r["local_code"]
            )
            self.assertIn(f"printed p.{page}", loc, r["local_code"])
            self.assertIn(key_sentence, loc, r["local_code"])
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
        nominal = []
        ordinal = []
        for code in NEW_TRAITS:
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            states = STATES[code]
            typ = TRAITS[code][1]
            expected_type = EXPECTED_SCALE_TYPE[typ]
            self.assertEqual(details["scale_type"], expected_type, code)
            if expected_type == "nominal":
                nominal.append(code)
            else:
                ordinal.append(code)
            self.assertNotIn("unit", details, code)
            domain = details["value_domain"]
            self.assertEqual(
                domain["allowed_values"], [v for v, _ in states], code
            )
            self.assertEqual(
                domain["description"],
                "UPOV states: " + "; ".join(
                    f"{v} {state}" for v, state in states
                ) + ".",
                code,
            )
            self.assertNotIn("minimum", domain, code)
            self.assertNotIn("maximum", domain, code)
        self.assertEqual(len(ordinal), 9)
        self.assertEqual(len(nominal), 7)
        self.assertEqual(
            set(ordinal),
            {
                "flower-calyx-size-relative-corolla-upov22",
                "petal-length-width-ratio-upov22",
                "fruit-maximum-width-position-upov22",
                "fruit-band-without-achenes-width-upov22",
                "fruit-achene-position-upov22",
                "fruit-achene-density-upov22",
                "fruit-calyx-attachment-position-upov22",
                "fruit-sepal-attitude-upov22",
                "fruit-calyx-fruit-diameter-ratio-upov22",
            },
        )
        self.assertEqual(
            set(nominal),
            {
                "flower-stamen-presence-upov22", "petal-shape-upov22",
                "petal-upper-side-colour-upov22", "fruit-apex-shape-upov22",
                "fruit-calyx-end-shape-upov22", "fruit-core-colour-upov22",
                "flowering-runners-upov22",
            },
        )
        for code in ("flower-stamen-presence-upov22", "flowering-runners-upov22"):
            dom = next(
                load(p) for p in BASE.glob(f"records/*-{code}-scale.json")
            )["details"]["value_domain"]
            self.assertEqual(dom["allowed_values"], [1, 9], code)
            self.assertEqual(dom["description"], "UPOV states: 1 absent; 9 present.", code)
        self.assertEqual(len(STATES["flower-calyx-size-relative-corolla-upov22"]), 3)
        self.assertEqual(len(STATES["petal-shape-upov22"]), 4)
        self.assertEqual(len(STATES["petal-length-width-ratio-upov22"]), 3)
        self.assertEqual(len(STATES["petal-upper-side-colour-upov22"]), 6)
        self.assertEqual(len(STATES["fruit-maximum-width-position-upov22"]), 3)
        self.assertEqual(len(STATES["fruit-apex-shape-upov22"]), 5)
        self.assertEqual(len(STATES["fruit-calyx-end-shape-upov22"]), 4)
        self.assertEqual(len(STATES["fruit-band-without-achenes-width-upov22"]), 9)
        self.assertEqual(len(STATES["fruit-achene-position-upov22"]), 4)
        self.assertEqual(len(STATES["fruit-achene-density-upov22"]), 3)
        self.assertEqual(len(STATES["fruit-calyx-attachment-position-upov22"]), 3)
        self.assertEqual(len(STATES["fruit-sepal-attitude-upov22"]), 3)
        self.assertEqual(len(STATES["fruit-calyx-fruit-diameter-ratio-upov22"]), 5)
        self.assertEqual(len(STATES["fruit-core-colour-upov22"]), 4)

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
        for code, key in (
            ("flower-calyx-size-relative-corolla-upov22", "(b)"),
            ("flower-stamen-presence-upov22", "(b)"),
            ("petal-shape-upov22", "(b)"),
            ("petal-length-width-ratio-upov22", "(b)"),
            ("petal-upper-side-colour-upov22", "(b)"),
            ("fruit-maximum-width-position-upov22", "(d)"),
            ("fruit-apex-shape-upov22", "(d)"),
            ("fruit-calyx-end-shape-upov22", "(d)"),
            ("fruit-band-without-achenes-width-upov22", "(d)"),
            ("fruit-achene-position-upov22", "(d)"),
            ("fruit-achene-density-upov22", "(d)"),
            ("fruit-calyx-attachment-position-upov22", "(d)"),
            ("fruit-sepal-attitude-upov22", "(d)"),
            ("fruit-calyx-fruit-diameter-ratio-upov22", "(d)"),
            ("fruit-core-colour-upov22", "(d)"),
        ):
            loc = next(
                load(p) for p in BASE.glob(f"records/*-{code}-method.json")
            )["provenance"]["evidence_locator"]
            self.assertIn(f"key {key} in Explanations 8.1 printed p.20", loc, code)
        loc44 = next(
            load(p) for p in BASE.glob("records/*-flowering-runners-upov22-method.json")
        )["provenance"]["evidence_locator"]
        self.assertIn("no key printed;", loc44)
        self.assertNotIn("key (", loc44)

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
        self.assertGreaterEqual(total_records, 3690)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 176)
        self.assertEqual(report["sources_checked"], 1)
        for domain in ("morphology", "quality", "reproductive", "phenology"):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        for needle in (
            "PACK-EXPAND-028",
            "chars. 21, 22, 23, 24, 25, 29, 30, 31, 33, 34, 36, 37, 38, 39, 41, 44",
            "44 trait slugs / 176 records",
            "covers all 44 characteristics",
            "key (b)",
            "key (d)",
            "char. 44 prints no key",
            "Chars. 21, 22, 25, 34, 37, 38, 39 and 44 are asterisked (*)",
            "Ad. 21 p.24",
            "no Ad. 22 is printed",
            "Ad. 23 p.24",
            "no Ad. 24 or Ad. 25 is printed",
            "Ad. 29 p.25",
            "Ad. 30 p.26",
            "Char. 31 excludes the neck",
            "states 1, 3, 5, 7 and 9 only",
            "central part of the fruit surface",
            "1 cm square",
            "sepals held flat",
            "See Ad. 40",
            "excluding the core",
            "No Ad. 22, Ad. 24, Ad. 25 or Ad. 44 is printed.",
            "allowed values 1 and 9",
            "do not recode to 0/1",
            "PQ chars. 23, 25, 30, 31 and 41 are nominal 1-N",
            "QN chars. 21, 24, 29, 33, 34, 36, 37, 38 and 39 are grouped ordinal 1-N",
            "CO_372:0000005",
            "CO_372:0000095",
            "CO_372:0000132",
            "CO_372:0000400",
            "CO_372:0000052",
            "CO_372:0000191",
            "CO_372:0000013",
            "CO_372:0000187",
            "CO_372:0000186",
            "CO_372:0000185",
            "CO_372:0000037",
            "CO_372:0000083",
            "CO_372:0000189",
            "CO_372:0000345",
            "CO_372:0000104",
            "CO_372:0000009",
            "CO_372:0000163",
            "132 variables",
            "No mapping accepted",
            "112 pre-existing records",
            "Wave 3 records 01-16",
            "PACK-EXPAND-004 records 17-64",
            "PACK-EXPAND-027 records 65-112",
            "remain byte-unchanged",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-028", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-028", "176 records", "44 source-specific",
            "44 of the 44 characteristics", "PACK-EXPAND-027",
            "112 records", "28 source-specific", "PACK-EXPAND-004",
            "64 records", "16 source-specific", "Wave 3 pending-packs",
            "UPOV TG/22/11", "Char. 44 prints no key", "1 absent and 9 present",
            "CO_372:0000005", "CO_372:0000095", "CO_372:0000132",
            "CO_372:0000400", "CO_372:0000191", "CO_372:0000189",
            "CO_372:0000345", "CO_372:0000163",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-028 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-027 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-004 candidate additions", crosswalk)
        for name in (
            "Flower size of calyx in relation to corolla", "Flower stamen",
            "Petal shape", "Petal ratio length/width",
            "Petal colour of upper side", "Fruit position of maximum width",
            "Fruit shape of apex", "Fruit shape at calyx end",
            "Fruit width of band without achenes", "Fruit position of achenes",
            "Fruit density of achenes", "Fruit position of calyx attachment",
            "Fruit attitude of sepals",
            "Fruit diameter of calyx in relation to diameter of fruit",
            "Fruit colour of core", "Flowering runners",
        ):
            self.assertIn(name, crosswalk, name)
        for char in TRAITS.values():
            self.assertIn(f"char. {char[0]}", crosswalk)
        for needle in (
            "CO_372:0000005", "CO_372:0000095", "CO_372:0000132",
            "CO_372:0000400", "CO_372:0000052", "CO_372:0000191",
            "CO_372:0000013", "CO_372:0000187", "CO_372:0000186",
            "CO_372:0000185", "CO_372:0000037", "CO_372:0000083",
            "CO_372:0000189", "CO_372:0000345", "CO_372:0000104",
            "CO_372:0000103", "CO_372:0000131", "CO_372:0000382",
            "CO_372:0000009", "CO_372:0000163", "No mapping", "none-found",
            "incompatible",
        ):
            self.assertIn(needle, crosswalk, needle)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"] or r["kind"] != "trait":
                continue
            for domain in r["details"]["trait_domains"]:
                self.assertIn(domain, report["coverage_domains"], r["local_code"])


if __name__ == "__main__":
    unittest.main()
