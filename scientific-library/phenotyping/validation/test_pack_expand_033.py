#!/usr/bin/env python3
"""PACK-EXPAND-033 regression tests: quinoa stem, branch, panicle and grain descriptors.

Offline/deterministic. Proves:
- the 184 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 56 distinct trait slugs / 224 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 185-224,
  resolve their variable chains, and cite the exact 2013 manual SHA-256,
  descriptor, printed page, minimum-descriptor marker and scope;
- nominal/continuous scale semantics preserve printed states, units and
  no invented continuous thresholds;
- method records preserve the source caveats: 7.5.6 printed 7.9 Remarks
  discrepancy and unstated colour details, 7.5.7 continuous lodging ratio and
  7.5.7.1 phenological-phase qualifier with no printed states, 7.6.3 no
  stage/branch definition, 7.8.7 no stage and three nominal states, 7.9.2
  closed covers grain at physiological maturity, 7.9.3 perigonium colour
  coffee series and 7.10 elaboration with no stage, 7.9.5 20-grain thickness
  excluding perigonium with no stage/device/orientation, 7.9.7 literal g/cm³
  from grain weight in a known volume with no stage and no silent unit
  conversion, 7.9.9 literal "Sucrose" label not a content measurement, and
  7.9.11 vitreous/opaque with no stage/preparation;
- all packs remain at or above 16 distinct trait slugs and programme
  records are append-only at or above the 033-era totals (45 packs, 3,866
  records, 158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-033"
BASE = PHENO / "crops/quinoa/0.1.0"
MARKER = "PACK-EXPAND-033"
SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"
SOURCE_ID = "c3670000-0000-4000-8000-000000000001"
ID_PREFIX = "c3670001-0000-4000-8000-"
NAMESPACE = "bm-quinoa-wave3"
CO_SHA = "a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c"

TRAITS = {
    "striae-colour-2013": (
        "7.5.6", "Striae colour", "30", False,
    ),
    "plant-lodging-percent-2013": (
        "7.5.7", "Plant lodging [%]", "30", False,
    ),
    "position-of-primary-branches-2013": (
        "7.6.3", "Position of primary branches", "30", False,
    ),
    "panicle-density-2013": (
        "7.8.7", "Panicle density", "33", True,
    ),
    "perigonium-appearance-2013": (
        "7.9.2", "Perigonium appearance", "34", False,
    ),
    "perigonium-colour-2013": (
        "7.9.3", "Perigonium colour", "34", False,
    ),
    "grain-thickness-2013": (
        "7.9.5", "Grain thickness [mm]", "34", False,
    ),
    "grain-hectolitre-weight-2013": (
        "7.9.7", "Grain hectolitre weight [g/cm³]", "35", False,
    ),
    "pericarp-aspect-2013": (
        "7.9.9", "Pericarp aspect", "35", False,
    ),
    "episperm-appearance-2013": (
        "7.9.11", "Episperm appearance", "35", False,
    ),
}
NEW_TRAITS = set(TRAITS)
NOMINAL = {
    "striae-colour-2013": [1, 2, 3, 4, 99],
    "position-of-primary-branches-2013": [1, 2],
    "panicle-density-2013": [1, 2, 3],
    "perigonium-appearance-2013": [1, 2],
    "perigonium-colour-2013": [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 99,
    ],
    "pericarp-aspect-2013": [1, 2],
    "episperm-appearance-2013": [1, 2],
}
CONTINUOUS = {
    "plant-lodging-percent-2013": ("%", 0, 100),
    "grain-thickness-2013": ("mm", 0, None),
    "grain-hectolitre-weight-2013": ("g/cm³", 0, None),
}
DOMAINS = {
    "striae-colour-2013": ["morphology"],
    "plant-lodging-percent-2013": ["harvestability"],
    "position-of-primary-branches-2013": ["morphology"],
    "panicle-density-2013": ["morphology"],
    "perigonium-appearance-2013": ["morphology", "seed"],
    "perigonium-colour-2013": ["quality", "seed"],
    "grain-thickness-2013": ["morphology", "seed"],
    "grain-hectolitre-weight-2013": ["quality", "seed"],
    "pericarp-aspect-2013": ["quality", "seed"],
    "episperm-appearance-2013": ["quality", "seed"],
}
SCALE_NEEDLES = {
    "striae-colour-2013": [
        "1 green", "2 yellow", "3 red", "4 purple", "99 other",
        "elaborate in descriptor 7.9, remarks",
        "middle part of the mid third at full flowering",
    ],
    "plant-lodging-percent-2013": [
        "ratio of number of lodged plants over total number of plants of the accession",
        "unit %", "minimum 0 and maximum 100 are definitional percentage bounds",
        "not source-printed thresholds", "7.5.7.1",
    ],
    "position-of-primary-branches-2013": [
        "1 oblique from main stem", "2 slightly curved from the base",
        "observation stage not printed",
    ],
    "panicle-density-2013": [
        "1 lax", "2 intermediate", "3 compact", "minimum descriptor",
        "observation stage not printed",
    ],
    "perigonium-appearance-2013": [
        "1 semi-opened", "2 closed", "completely covers the grain",
        "physiological maturity",
    ],
    "perigonium-colour-2013": [
        "1 green", "2 white", "3 cream", "4 yellow", "5 golden yellow",
        "6 pink", "7 red", "8 orange", "9 light coffee", "10 coffee",
        "11 dark coffee", "12 reddish coffee", "13 purple", "14 grey",
        "15 black", "99 other", "elaborate in descriptor 7.10 remarks",
    ],
    "grain-thickness-2013": [
        "average grain thickness in millimetres over 20 grains",
        "perigonium excluded", "minimum 0 is a definitional lower bound",
        "no maximum or thresholds",
    ],
    "grain-hectolitre-weight-2013": [
        "grain hectolitre weight in g/cm³", "grain weight in a known volume",
        "minimum 0 is a definitional lower bound for density",
        "no maximum or thresholds",
    ],
    "pericarp-aspect-2013": [
        "1 ashen", "2 sucrose", "printed labels as written",
        "no definitions printed", "grain pericarp",
    ],
    "episperm-appearance-2013": [
        "1 vitreous (translucent hyaline)", "2 opaque", "grain episperm",
    ],
}
METHOD_NEEDLES = {
    "striae-colour-2013": [
        "observed in the middle part of mid third at full flowering",
        "section 7.5 is stem", "do not substitute mid third leaves from section 7.7",
        "descriptor 7.9, remarks", "7.10", "no 7.9 remarks subsection",
        "preserve the cross-reference as printed",
        "not an ordered severity scale", "do not average codes",
        "presence of striae (7.5.5)", "main stem colour (7.5.3)",
        "no sample size, magnification, lighting, colour chart",
    ],
    "plant-lodging-percent-2013": [
        "ratio between number of lodged plants over total number of plants of the accession",
        "prints [%]", "minimum 0 and maximum 100 are definitional",
        "7.5.7.1 phenological phase", "no phase states or vocabulary",
        "required qualifier", "not modeled as a separate state scale",
        "do not invent codes", "do not substitute ordinal lodging",
        "state the denominator", "main stem shape (7.5.1)",
        "striae (7.5.5-7.5.6)",
    ],
    "position-of-primary-branches-2013": [
        "1 oblique from main stem", "2 slightly curved from the base",
        "no observation stage, sample size, branch definition",
        "do not import physiological maturity from descriptor 7.6.2",
        "not an ordered severity scale", "do not average codes",
        "convert them to angles", "presence of branching (7.6.1)",
        "number of primary branches (7.6.2, recorded at physiological maturity)",
        "growth habit (7.3)",
    ],
    "panicle-density-2013": [
        "asterisked minimum descriptor", "1 lax, 2 intermediate and 3 compact",
        "no observation stage, sample size, panicle part, density definition",
        "do not infer physiological maturity from adjacent panicle length/width descriptors (7.8.5-7.8.6)",
        "nominal category states (three classes)",
        "not a continuous compactness measurement", "do not average codes",
        "collapse classes across studies", "panicle shape (7.8.4)",
        "panicle length (7.8.5)", "panicle width (7.8.6)",
        "panicle colour (7.8.2-7.8.3)", "leafiness",
    ],
    "perigonium-appearance-2013": [
        "recorded at physiological maturity", "1 semi-opened and 2 closed",
        "completely covers the grain",
        "no sample size, grain/panicle scoring unit, lighting, magnification or handling",
        "parenthetical 'completely covers the grain' is part of the printed definition",
        "not an ordered severity scale", "do not average codes",
        "perigonium colour (7.9.3)", "dehiscence degree (7.9.1)",
        "grain width (7.9.4)",
        "grain thickness (7.9.5, which excludes the perigonium)",
    ],
    "perigonium-colour-2013": [
        "states 1-15 plus 99 other",
        "99-other elaboration instruction in descriptor 7.10 remarks",
        "no observation stage",
        "do not import physiological maturity from adjacent descriptors 7.9.2/7.9.4",
        "coffee shade series", "do not treat them as an ordered scale",
        "or average codes as linear values", "keep 99 separate",
        "pericarp colour (7.9.10)", "episperm colour (7.9.12)",
        "do not merge layer colours",
        "perigonium handling/removal is not prescribed",
    ],
    "grain-thickness-2013": [
        "average of 20 grains excluding the perigonium",
        "no observation stage, measuring device, grain orientation/axis",
        "hydration/moisture condition or rounding",
        "record in millimetres [mm]",
        "no numeric minimum, maximum or class thresholds",
        "minimum 0 is a definitional lower bound",
        "grain width (7.9.4, also average of 20 grains excluding perigonium)",
        "1000-grain weight (7.9.6)", "grain shape (7.9.13)",
        "do not substitute thickness for width",
        "compute volume without a declared geometry",
    ],
    "grain-hectolitre-weight-2013": [
        "'grain weight in a known volume' with heading unit [g/cm³]",
        "no observation stage, sample size, volume/device, filling or tapping protocol",
        "moisture basis, impurity/perigonium handling or rounding",
        "record in g/cm³ as printed",
        "no numeric minimum, maximum or class thresholds",
        "minimum 0 is a definitional lower bound for density",
        "preserve the printed title 'grain hectolitre weight' and unit g/cm³",
        "do not silently convert to kg/hl",
        "1000-grain weight (7.9.6)", "grain width (7.9.4)",
        "grain thickness (7.9.5)", "seed yield per plant (7.9.8)",
        "mass per known volume is not single-grain weight",
    ],
    "pericarp-aspect-2013": [
        "states '1 ashen' and '2 sucrose'",
        "state 2 label 'sucrose' is ambiguous and retained verbatim",
        "must not be interpreted as a sucrose-content measurement",
        "without explicit adjudication", "no definitions, observation stage",
        "not an ordered severity scale", "do not average codes",
        "state definitions are not printed",
        "pericarp colour (7.9.10)", "episperm appearance (7.9.11)",
        "episperm colour (7.9.12)", "grain shape (7.9.13)",
        "do not confuse pericarp aspect with pericarp colour",
    ],
    "episperm-appearance-2013": [
        "1 vitreous (translucent hyaline) and 2 opaque",
        "no observation stage, sample size, lighting, magnification, grain preparation",
        "not an ordered severity scale", "do not average codes",
        "parenthetical 'translucent hyaline' is part of state 1",
        "do not recode it as a transparency measurement",
        "episperm colour (7.9.12)", "pericarp colour (7.9.10)",
        "pericarp aspect (7.9.9)", "grain shape (7.9.13)",
        "grain layers are distinct",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand033Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 033 assertions pin
        # the mission-era suffixes <= 224.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 224)
        self.assertEqual(self.baseline["before_records"], 184)
        self.assertEqual(self.baseline["after_records"], 224)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 46)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 56)
        self.assertEqual(self.baseline["before_trait_records"], 46)
        self.assertEqual(self.baseline["after_trait_records"], 56)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 224
        ]
        self.assertEqual(len(era), 224)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 56)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(185, 225)))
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
        for n, rel in zip(range(185, 225), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 184)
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
            "PACK-EXPAND-033 records (185-224)",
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
        for code, (unit, minimum, maximum) in CONTINUOUS.items():
            scale = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = scale["details"]
            self.assertEqual(details["scale_type"], "continuous", code)
            self.assertEqual(details["unit"], unit, code)
            domain = details["value_domain"]
            self.assertEqual(domain["minimum"], minimum, code)
            if maximum is None:
                self.assertNotIn("maximum", domain, code)
            else:
                self.assertEqual(domain["maximum"], maximum, code)
            self.assertNotIn("allowed_values", domain, code)
            desc = domain["description"].lower()
            for needle in SCALE_NEEDLES[code]:
                self.assertIn(needle.lower(), desc, f"{code}: missing {needle!r}")

    def test_scope_stages_and_anatomy(self):
        expected = {
            "striae-colour-2013": (
                "full flowering",
                "striae in the middle part of the mid third (stem context, section 7.5)",
            ),
            "plant-lodging-percent-2013": (
                None, "accession stand (whole plants, lodging)",
            ),
            "position-of-primary-branches-2013": (
                None, "primary branches",
            ),
            "panicle-density-2013": (
                None, "panicle",
            ),
            "perigonium-appearance-2013": (
                "physiological maturity", "perigonium (around grain)",
            ),
            "perigonium-colour-2013": (
                None, "perigonium (around grain)",
            ),
            "grain-thickness-2013": (
                None, "grain (perigonium excluded)",
            ),
            "grain-hectolitre-weight-2013": (
                None, "grain (known volume)",
            ),
            "pericarp-aspect-2013": (
                None, "grain pericarp",
            ),
            "episperm-appearance-2013": (
                None, "grain episperm",
            ),
        }
        for code, (stage, anatomy) in expected.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
            if stage is None:
                self.assertNotIn("stage", trait["scope"], code)
            else:
                self.assertEqual(trait["scope"]["stage"], stage, code)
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
        self.assertGreaterEqual(total_records, 3866)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 224)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "morphology", "seed", "yield-components", "harvestability",
            "quality", "phenology", "abiotic-stress", "reproductive",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-033", "7.5.6", "7.5.7", "7.6.3", "7.8.7",
            "7.9.2", "7.9.3", "7.9.5", "7.9.7", "7.9.9", "7.9.11",
            "56 trait slugs / 224 records", "7.5.7.1",
            "phenological-phase qualifier", "full flowering",
            "physiological maturity", "minimum descriptors",
            "nominal scales 7.5.6 [1,2,3,4,99]", "7.6.3 [1,2]",
            "7.8.7 [1,2,3]", "7.9.2 [1,2]", "7.9.3 [1..15,99]",
            "7.9.9 [1,2]", "7.9.11 [1,2]",
            "continuous scales 7.5.7 plant lodging [%]",
            "definitional bounds minimum 0 and maximum 100",
            "7.9.5 grain thickness mm",
            "7.9.7 grain hectolitre weight g/cm³",
            "do not average nominal codes", "descriptor 7.9, remarks",
            "7.10", "lodged/total accession plant ratio",
            "not separately modeled", "state 2 'sucrose'",
            "sucrose-content measurement", "vitreous (translucent hyaline)",
            "co_367.xlsx", CO_SHA.lower(),
            "co_367:0000025", "co_367:0000026",
            "co_367:0000027", "co_367:0000028",
            "co_367:0000063", "co_367:0000064",
            "co_367:0000065", "co_367:0000066",
            "co_367:0000129", "co_367:0000130",
            "co_367:0000131", "co_367:0000109",
            "co_367:0000079", "co_367:0000009", "co_367:0000013",
            "co_367:0000075", "co_367:0000132", "co_367:0000135",
            "no mapping accepted", "byte-unchanged",
            "accessed_date 2026-12-23",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-033", report["validation"]["notes"])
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
            "PACK-EXPAND-033", "224 records", "56 trait slugs",
            "184 records", "46 trait slugs",
            "PACK-EXPAND-032", "PACK-EXPAND-031", "PACK-EXPAND-003",
            "PACK-EXPAND-021", "7.5.6", "7.9.11", "CO_367",
            "candidate only", "no mapping is approved",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-021 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-031 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-032 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-033 candidate additions", crosswalk)
        for needle in (
            "CO_367:0000025", "CO_367:0000026", "CO_367:0000027",
            "CO_367:0000028", "CO_367:0000063", "CO_367:0000064",
            "CO_367:0000065", "CO_367:0000066", "CO_367:0000129",
            "CO_367:0000130", "CO_367:0000131", "CO_367:0000109",
            "CO_367:0000079", "CO_367:0000009", "CO_367:0000013",
            "CO_367:0000075", "CO_367:0000132", "CO_367:0000135",
            "7.5.6", "7.5.7", "7.6.3", "7.8.7", "7.9.2",
            "7.9.3", "7.9.5", "7.9.7", "7.9.9", "7.9.11",
            "1-3-5-7-9", "1-3-5-7", "BBCH 89", "BBCH 99",
            "no mapping or equivalence is approved", "candidate only",
            "none-found",
        ):
            self.assertIn(needle, crosswalk, needle)


if __name__ == "__main__":
    unittest.main()
