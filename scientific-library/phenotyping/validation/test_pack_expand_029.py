#!/usr/bin/env python3
"""PACK-EXPAND-029 regression tests: remaining oat primary-grain traits.

Offline/deterministic. Proves:
- the 64 pre-existing records and source 01 are byte-unchanged;
- the pack reaches all 22 distinct trait slugs / 88 records with the same
  single source (no new source file) and covers all 22 TG/20/11 characteristics;
- the 24 new records continue the ID/file sequences at suffixes 65-88,
  resolve their variable chains, and cite the exact UPOV TG/20/11 PDF SHA-256,
  characteristic, method/key/stage and printed page;
- five QN scales are grouped ordinal (printed values 1, 3, 5 or 1, 3, 5, 7, 9)
  and one QL scale uses nominal printed notes 1/9 (absent/present, no 0/1
  recoding);
- method records preserve printed key (a) (A. sativa only), stages 80-92 for
  chars. 16-19 and stage 92 for chars. 20-21, char. 16's brown/black lemma
  condition, no asterisks, Ad. 16-19/21 p.18, no Ad. 20 printed, Ad. 19's
  panicle mean of awned grains and char. 20's absence of (+);
- all packs remain at or above 16 distinct trait slugs and programme records
  and sources are append-only at or above the 029 snapshot totals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-029"
BASE = PHENO / "crops/oat/0.1.0"
MARKER = "PACK-EXPAND-029"
SHA = "6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4"
SOURCE_ID = "c3500000-0000-4000-8000-000000000001"
ID_PREFIX = "c3500001-0000-4000-8000-"
RELEASE = "TG/20/11, 2018-10-30"
NAMESPACE = "bm-oat-wave3"
TAXON = "Avena sativa L.; Avena nuda L."

# slug -> (characteristic, type, assessment, plus, table page, explanation,
#          stage)
TRAITS = {
    "primary-grain-lemma-back-hairiness-upov20": (
        "16", "QL", "VG|A", True, "13", "Ad. 16 p.18", "80-92",
    ),
    "primary-grain-base-hairiness-upov20": (
        "17", "QN", "VG|A", True, "13", "Ad. 17 p.18", "80-92",
    ),
    "primary-grain-basal-hair-length-upov20": (
        "18", "QN", "VG|A", True, "13", "Ad. 18 p.18", "80-92",
    ),
    "primary-grain-awn-frequency-upov20": (
        "19", "QN", "VG|B", True, "13", "Ad. 19 p.18", "80-92",
    ),
    "primary-grain-lemma-length-upov20": (
        "20", "QN", "MG|A/MS|A", False, "14", "no Ad. 20 printed", "92",
    ),
    "primary-grain-rachilla-length-upov20": (
        "21", "QN", "VG|A", True, "14", "Ad. 21 p.18", "92",
    ),
}
NEW_TRAITS = set(TRAITS)
PREVIOUS_SLUGS = {
    "time-of-panicle-emergence-upov20", "plant-length-upov20",
    "panicle-length-upov20", "grain-husk-upov20",
    "seed-lemma-colour-upov20", "plant-growth-habit-upov20",
    "lowest-leaf-sheath-hairiness-upov20",
    "leaf-blade-margin-hairiness-upov20",
    "recurved-flag-leaf-frequency-upov20",
    "stem-uppermost-node-hairiness-upov20",
    "flag-leaf-sheath-glaucosity-upov20", "glume-glaucosity-upov20",
    "panicle-branch-attitude-upov20", "glume-length-upov20",
    "primary-grain-lemma-glaucosity-upov20", "seasonal-type-upov20",
}
# slug -> list of (printed value, state name)
STATES = {
    "primary-grain-lemma-back-hairiness-upov20": [
        (1, "absent"), (9, "present"),
    ],
    "primary-grain-base-hairiness-upov20": [
        (1, "absent or weak"), (3, "medium"), (5, "strong"),
    ],
    "primary-grain-basal-hair-length-upov20": [
        (1, "short"), (3, "medium"), (5, "long"),
    ],
    "primary-grain-awn-frequency-upov20": [
        (1, "absent or low"), (3, "medium"), (5, "high"),
    ],
    "primary-grain-lemma-length-upov20": [
        (1, "very short"), (3, "short"), (5, "medium"), (7, "long"),
        (9, "very long"),
    ],
    "primary-grain-rachilla-length-upov20": [
        (1, "short"), (3, "medium"), (5, "long"),
    ],
}
EXPECTED_SCALE_TYPE = {
    "QN": "ordinal",
    "QL": "nominal",
}
METHOD_NEEDLES = {
    "primary-grain-lemma-back-hairiness-upov20": [
        "key (a)", "stages 80-92", "brown or black",
        "Seed: color of lemma brown or black", "not asterisked (*)",
        "Ad. 16", "diagrams states 1 absent and 9 present",
        "do not recode to 0/1", "characteristic 1", "white or yellow",
        "Avena sativa L. only", "A. nuda",
    ],
    "primary-grain-base-hairiness-upov20": [
        "key (a)", "stages 80-92", "absent or weak", "medium", "strong",
        "not asterisked (*)", "Ad. 17", "diagrams states 1, 3 and 5",
        "hair counts", "Avena sativa L. only", "A. nuda",
    ],
    "primary-grain-basal-hair-length-upov20": [
        "key (a)", "stages 80-92", "short", "medium", "long",
        "not asterisked (*)", "Ad. 18", "diagrams states 1, 3 and 5",
        "no numeric length cut-offs or unit", "millimetres",
        "Avena sativa L. only", "A. nuda",
    ],
    "primary-grain-awn-frequency-upov20": [
        "key (a)", "stages 80-92", "absent or low", "medium", "high",
        "not asterisked (*)", "Ad. 19",
        "mean number of awned grains in the panicle",
        "no numeric awn-count, percentage or frequency cut-offs",
        "Avena sativa L. only", "A. nuda",
    ],
    "primary-grain-lemma-length-upov20": [
        "key (a)", "stage 92", "very short", "short", "medium", "long",
        "very long", "not asterisked (*)", "prints no (+)",
        "no individual explanation Ad. 20 printed",
        "no numeric length cut-offs or unit", "centimetres",
        "Avena sativa L. only", "A. nuda",
    ],
    "primary-grain-rachilla-length-upov20": [
        "key (a)", "stage 92", "short", "medium", "long",
        "not asterisked (*)", "Ad. 21", "diagrams states 1, 3 and 5",
        "no numeric length cut-offs or unit", "centimetres",
        "Avena sativa L. only", "A. nuda",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand029Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack, but the 029-era
        # assertions stay pinned to suffix <= 88.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 88)
        self.assertEqual(self.baseline["before_records"], 64)
        self.assertEqual(self.baseline["after_records"], 88)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 16)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 22)
        self.assertEqual(self.baseline["before_trait_records"], 16)
        self.assertEqual(self.baseline["after_trait_records"], 22)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 88
        ]
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 22)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        self.assertEqual(slugs, PREVIOUS_SLUGS | NEW_TRAITS)
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 24)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(65, 89)))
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
        self.assertEqual(len(new_rels), 24)
        for n, rel in zip(range(65, 89), new_rels):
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
            "Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Oats TG/20/11",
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
        self.assertIn("30-page", self.baseline["source"]["retrieved_via"])
        self.assertIn("source 01", self.baseline["source"]["retrieved_via"])
        self.assertIn("TG/20/11", self.baseline["source"]["retrieved_via"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            char, typ, assessment, plus, page, explanation, stage = TRAITS[code]
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(r["evidence_class"], "verified-primary", r["local_code"])
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertEqual(r["namespace"], NAMESPACE, r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            dumped = json.dumps(r).lower()
            self.assertNotIn("review", dumped, r["local_code"])
            self.assertNotIn("approval", dumped, r["local_code"])
            self.assertEqual(r["provenance"]["source_release"], RELEASE, r["local_code"])
            self.assertEqual(r["provenance"]["accessed_date"], "2026-12-23", r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn("UPOV TG/20/11", loc, r["local_code"])
            self.assertIn("Table of Characteristics", loc, r["local_code"])
            plus_text = ", (+)" if plus else ""
            type_bits = f"{typ}, {assessment}{plus_text}"
            stage_bits = f"stages {stage}" if stage == "80-92" else f"stage {stage}"
            self.assertIn(
                f"characteristic {char} ({type_bits}, key (a) A. sativa only, {stage_bits}",
                loc, r["local_code"],
            )
            self.assertIn(f"printed p.{page}", loc, r["local_code"])
            self.assertIn("key (a) definition printed p.15", loc, r["local_code"])
            self.assertIn(explanation, loc, r["local_code"])
            if char == "16":
                self.assertIn(
                    "conditional only for varieties with Seed colour of lemma brown or black",
                    loc, r["local_code"],
                )
            self.assertEqual(r["scope"]["taxon"], TAXON, r["local_code"])
            self.assertEqual(r["scope"]["stage"], stage, r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(r["details"]["documentation_level"], "D2", r["local_code"])
                self.assertEqual(
                    set(r["details"]["trait_domains"]), {"morphology"}, r["local_code"]
                )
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
        self.assertEqual(len(ordinal), 5)
        self.assertEqual(len(nominal), 1)
        self.assertEqual(
            set(ordinal),
            {
                "primary-grain-base-hairiness-upov20",
                "primary-grain-basal-hair-length-upov20",
                "primary-grain-awn-frequency-upov20",
                "primary-grain-lemma-length-upov20",
                "primary-grain-rachilla-length-upov20",
            },
        )
        self.assertEqual(
            set(nominal), {"primary-grain-lemma-back-hairiness-upov20"}
        )
        dom = next(
            load(p) for p in BASE.glob("records/*-primary-grain-lemma-back-hairiness-upov20-scale.json")
        )["details"]["value_domain"]
        self.assertEqual(dom["allowed_values"], [1, 9])
        self.assertEqual(dom["description"], "UPOV states: 1 absent; 9 present.")
        self.assertEqual(len(STATES["primary-grain-lemma-back-hairiness-upov20"]), 2)
        self.assertEqual(len(STATES["primary-grain-base-hairiness-upov20"]), 3)
        self.assertEqual(len(STATES["primary-grain-basal-hair-length-upov20"]), 3)
        self.assertEqual(len(STATES["primary-grain-awn-frequency-upov20"]), 3)
        self.assertEqual(len(STATES["primary-grain-lemma-length-upov20"]), 5)
        self.assertEqual(len(STATES["primary-grain-rachilla-length-upov20"]), 3)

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
            loc = method["provenance"]["evidence_locator"]
            self.assertIn(
                "key (a) A. sativa only", loc, code
            )
            if code == "primary-grain-lemma-length-upov20":
                self.assertNotIn("(+)", loc, code)
                self.assertIn("no Ad. 20 printed", loc, code)
            else:
                self.assertIn("(+)", loc, code)
                self.assertIn("and Ad. ", loc, code)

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
        self.assertGreaterEqual(total_records, 3714)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 88)
        self.assertEqual(report["sources_checked"], 1)
        for domain in ("morphology", "quality", "phenology"):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"])
        for needle in (
            "PACK-EXPAND-029",
            "chars. 16, 17, 18, 19, 20, 21",
            "22 trait slugs / 88 records",
            "covers all 22 characteristics",
            "key (a)",
            "Explanations 8.1 p.15",
            "Avena sativa L. only",
            "A. nuda L.",
            "stages 80-92",
            "stage 92",
            "brown or black",
            "None of chars. 16-21 is asterisked (*)",
            "char. 16 is QL nominal with states 1 absent and 9 present",
            "Ad. 16 p.18 diagrams those two states",
            "Ad. 17 p.18 diagrams 1/3/5",
            "Ad. 18 p.18 diagrams 1/3/5",
            "Ad. 19 p.18 directs observing the mean number of awned grains in the panicle",
            "no (+) and no Ad. 20 printed",
            "Ad. 21 p.18 diagrams 1/3/5",
            "printed p.13 for chars. 16-19 and p.14 for chars. 20-21",
            "do not recode to 0/1",
            "printed values 1, 3 and 5",
            "printed values 1, 3, 5, 7 and 9",
            "no Ad. 20 is printed",
            "CO_350.xlsx",
            "328 variables",
            "211 traits",
            "No mapping accepted",
            "CO_350:0000183",
            "CO_350:0000069",
            "CO_350:0005053",
            "CO_350:0005414",
            "CO_350:0000160",
            "CO_350:0000066",
            "CO_350:0000251",
            "CO_350:0000078",
            "CO_350:0000129",
            "CO_350:0000138",
            "CO_350:0000133",
            "CO_350:0005054",
            "CO_350:0005057",
            "64 pre-existing records",
            "Wave 3 records 01-16",
            "PACK-EXPAND-003 records 17-64",
            "remain byte-unchanged",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-029", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-029", "88 records", "22 source-specific",
            "all 22 of the 22 characteristics", "PACK-EXPAND-003",
            "64 records", "16 traits", "Wave 3 pending-packs",
            "UPOV TG/20/11", "Key (a)", "stages 80-92", "stage 92",
            "brown or black", "no individual explanation Ad. 20 is printed",
            "1 absent / 9 present",
            "CO_350:0000183", "CO_350:0000069", "CO_350:0000129",
            "CO_350:0000138", "CO_350:0005054", "CO_350:0005057",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-029 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-003 candidate additions", crosswalk)
        for name in (
            "Primary grain hairiness of back of lemma",
            "Primary grain hairiness of base",
            "Primary grain length of basal hairs",
            "Primary grain frequency of awns",
            "Primary grain length of lemma",
            "Primary grain length of rachilla",
        ):
            self.assertIn(name, crosswalk, name)
        for char in TRAITS.values():
            self.assertIn(f"char. {char[0]}", crosswalk)
        for needle in (
            "CO_350:0000183", "CO_350:0000069", "CO_350:0005053",
            "CO_350:0005414", "CO_350:0000468", "CO_350:0000470",
            "CO_350:0000472", "CO_350:0000129", "CO_350:0000411",
            "CO_350:0000413", "CO_350:0000415", "CO_350:0000138",
            "CO_350:0000133", "CO_350:0000134", "CO_350:0005054",
            "CO_350:0005415", "CO_350:0005057", "CO_350:0005418",
            "No mapping accepted", "none-found", "incompatible",
        ):
            self.assertIn(needle, crosswalk, needle)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"] or r["kind"] != "trait":
                continue
            for domain in r["details"]["trait_domains"]:
                self.assertIn(domain, report["coverage_domains"], r["local_code"])


if __name__ == "__main__":
    unittest.main()
