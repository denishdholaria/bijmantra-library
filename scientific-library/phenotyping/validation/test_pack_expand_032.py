#!/usr/bin/env python3
"""PACK-EXPAND-032 regression tests: remaining quinoa leaf and panicle descriptors.

Offline/deterministic. Proves:
- the 144 pre-existing records and source 01 are byte-unchanged;
- the pack reaches 46 distinct trait slugs / 184 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 145-184,
  resolve their variable chains, and cite the exact 2013 manual SHA-256,
  descriptor, printed page, minimum-descriptor marker and scope;
- nominal/continuous scale semantics preserve printed states, units and
  no invented continuous thresholds;
- method records preserve the source caveats: 7.7.3 basal-versus-mid-third
  leaf-position conflict, Fig. 5 reliance and unstated device/endpoints for
  leaf dimensions, categorical colour states and missing colour charts,
  7.7.9 absent-versus-colour states and missing granule definition, 7.8.2
  purple-red mixture restriction, 7.8.3 compound states and 99-other
  elaboration, and 7.8.6 maximum main-panicle width with at least 10 plants;
- all packs remain at or above 16 distinct trait slugs and programme
  records are append-only at or above the 032-era totals (45 packs, 3,826
  records, 158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-032"
BASE = PHENO / "crops/quinoa/0.1.0"
MARKER = "PACK-EXPAND-032"
SHA = "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d"
SOURCE_ID = "c3670000-0000-4000-8000-000000000001"
ID_PREFIX = "c3670001-0000-4000-8000-"
NAMESPACE = "bm-quinoa-wave3"
CO_SHA = "a5d941bcc3b88b5b2d85de26a8b81a4391d3201452e4750ce4b0512e498c6b2c"

TRAITS = {
    "number-of-teeth-on-leaf-blade-2013": (
        "7.7.3", "Number of teeth on leaf blade", "31", False,
    ),
    "petiole-length-2013": ("7.7.4", "Petiole length [cm]", "31", False),
    "maximum-leaf-length-2013": (
        "7.7.5", "Maximum leaf length [cm]", "31", False,
    ),
    "maximum-leaf-width-2013": (
        "7.7.6", "Maximum leaf width [cm]", "31", False,
    ),
    "petiole-colour-2013": ("7.7.7", "Petiole colour", "31", False),
    "leaf-lamina-colour-2013": (
        "7.7.8", "Leaf lamina colour", "31", False,
    ),
    "leaf-granules-colour-2013": (
        "7.7.9", "Leaf granules colour", "32", False,
    ),
    "panicle-colour-at-flowering-2013": (
        "7.8.2", "Panicle colour at flowering", "32", True,
    ),
    "panicle-colour-at-physiological-maturity-2013": (
        "7.8.3", "Panicle colour at physiological maturity", "32", True,
    ),
    "panicle-width-2013": ("7.8.6", "Panicle width [cm]", "33", True),
}
NEW_TRAITS = set(TRAITS)
NOMINAL = {
    "petiole-colour-2013": [1, 2, 3],
    "leaf-lamina-colour-2013": [1, 2, 3],
    "leaf-granules-colour-2013": [0, 1, 2, 3, 4],
    "panicle-colour-at-flowering-2013": [1, 2, 3, 4],
    "panicle-colour-at-physiological-maturity-2013": [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 99,
    ],
}
CONTINUOUS = {
    "number-of-teeth-on-leaf-blade-2013": ("teeth per leaf", 0),
    "petiole-length-2013": ("cm", 0),
    "maximum-leaf-length-2013": ("cm", 0),
    "maximum-leaf-width-2013": ("cm", 0),
    "panicle-width-2013": ("cm", 0),
}
DOMAINS = {code: ["morphology"] for code in NEW_TRAITS}
SCALE_NEEDLES = {
    "number-of-teeth-on-leaf-blade-2013": [
        "teeth per leaf", "minimum 0", "no maximum",
        "leaf-position conflict", "basal leaves", "mid third",
    ],
    "petiole-length-2013": [
        "petiole length in centimetres", "average of at least 10 plants",
        "one leaf per plant", "minimum 0", "no maximum",
    ],
    "maximum-leaf-length-2013": [
        "maximum leaf length in centimetres", "average of at least 10 plants",
        "one leaf per plant", "minimum 0", "no maximum",
    ],
    "maximum-leaf-width-2013": [
        "maximum leaf width in centimetres", "average of at least 10 plants",
        "one leaf per plant", "minimum 0", "no maximum",
    ],
    "petiole-colour-2013": [
        "1 green", "2 green-red (ridged/variegated)", "3 red",
        "petiole", "full flowering",
    ],
    "leaf-lamina-colour-2013": [
        "1 green", "2 green-red (ridged/variegated)", "3 red",
        "leaf lamina", "full flowering",
    ],
    "leaf-granules-colour-2013": [
        "0 absent", "1 white", "2 white-red (ridged/variegated)",
        "3 purple", "4 red", "full flowering",
    ],
    "panicle-colour-at-flowering-2013": [
        "1 green", "2 purple", "3 red", "mixture (purple and red)",
        "minimum descriptor",
    ],
    "panicle-colour-at-physiological-maturity-2013": [
        "1 white", "2 purple", "3 red", "4 pink", "5 yellow", "6 orange",
        "7 brown", "8 grey", "9 black", "10 red and white",
        "11 red and pink", "12 red and yellow", "13 green",
        "14 red and green", "99 other", "minimum descriptor",
    ],
    "panicle-width-2013": [
        "maximum width of the main panicle", "at least 10 plants",
        "minimum 0", "no maximum",
    ],
}
METHOD_NEEDLES = {
    "number-of-teeth-on-leaf-blade-2013": [
        "leaf-position conflict", "section 7.7 preamble",
        "mid third leaves of main stem", "basal leaves",
        "one leaf per plant", "at least 10 leaves", "at full flowering",
        "do not silently equate", "magnification", "fractional",
        "leaf margin (7.7.2)", "leaf dimensions (7.7.4-7.7.6)",
    ],
    "petiole-length-2013": [
        "section 7.7 preamble", "mid third leaves of main stem",
        "at least 10 plants", "one leaf per plant", "full flowering",
        "fig. 5 is not reproduced", "exact petiole endpoints",
        "centimetres [cm]", "no numeric minimum, maximum or class thresholds",
        "minimum 0 is a definitional", "do not sum petiole and blade",
        "leaf length (7.7.5)", "leaf width (7.7.6)", "petiole colour (7.7.7)",
    ],
    "maximum-leaf-length-2013": [
        "section 7.7 preamble", "mid third leaves of main stem",
        "at least 10 plants", "one leaf per plant", "full flowering",
        "fig. 5 is not reproduced", "whether petiole excluded",
        "centimetres [cm]", "no numeric minimum, maximum or class thresholds",
        "minimum 0 is a definitional", "petiole length (7.7.4)",
        "maximum leaf width (7.7.6)", "leaf margin (7.7.2)",
    ],
    "maximum-leaf-width-2013": [
        "section 7.7 preamble", "mid third leaves of main stem",
        "at least 10 plants", "one leaf per plant", "full flowering",
        "fig. 5 is not reproduced", "width plane",
        "whether lobes or teeth are included", "centimetres [cm]",
        "no numeric minimum, maximum or class thresholds",
        "minimum 0 is a definitional", "maximum leaf length (7.7.5)",
        "petiole length (7.7.4)", "panicle width (7.8.6)",
    ],
    "petiole-colour-2013": [
        "section 7.7 preamble", "mid third leaves of main stem",
        "from at least 10 plants", "at full flowering",
        "7.7.7 prints no separate stage", "colour chart",
        "nominal states 1 green, 2 green-red (ridged/variegated) and 3 red",
        "not an ordered severity", "do not average codes",
        "leaf lamina colour (7.7.8)", "leaf granules colour (7.7.9)",
        "main stem colour (7.5.3)",
    ],
    "leaf-lamina-colour-2013": [
        "section 7.7 preamble", "mid third leaves of main stem",
        "from at least 10 plants", "at full flowering",
        "7.7.8 prints no separate stage", "colour chart",
        "nominal states 1 green, 2 green-red (ridged/variegated) and 3 red",
        "not an ordered severity", "do not average codes",
        "petiole colour (7.7.7)", "leaf granules colour (7.7.9)",
        "main stem colour (7.5.3)",
    ],
    "leaf-granules-colour-2013": [
        "observed at full flowering", "section 7.7 preamble",
        "mid third leaves of main stem", "at least 10 plants",
        "no definition of granules", "magnification", "leaf surface",
        "state 0 absent is distinct", "0-4 as an ordered severity",
        "or average codes", "petiole colour (7.7.7)",
        "leaf lamina colour (7.7.8)",
    ],
    "panicle-colour-at-flowering-2013": [
        "asterisked minimum descriptor", "observed at flowering",
        "no sample size", "state 4 is printed as 'mixture (purple and red)' only",
        "do not generalize to arbitrary bicolour", "not an ordered severity scale",
        "do not average codes", "panicle colour at physiological maturity (7.8.3)",
        "main stem colour (7.5.3)", "shape 7.8.4", "length 7.8.5",
        "width 7.8.6", "density 7.8.7",
    ],
    "panicle-colour-at-physiological-maturity-2013": [
        "asterisked minimum descriptor", "observed at physiological maturity",
        "no sample size", "states 1-14 are printed nominal colour categories",
        "compound states intact", "elaborate 99 in descriptor 7.10 remarks",
        "do not average codes as linear values",
        "panicle colour at flowering (7.8.2)", "main stem colour (7.5.3)",
        "shape 7.8.4", "length 7.8.5", "width 7.8.6", "density 7.8.7",
    ],
    "panicle-width-2013": [
        "asterisked minimum descriptor",
        "maximum width of the main panicle at physiological maturity",
        "average of at least 10 plants", "prints no measuring device",
        "whether branches or leaf tips are included", "centimetres [cm]",
        "no numeric minimum, maximum or class thresholds",
        "minimum 0 is a definitional", "main panicle length (7.8.5)",
        "panicle density (7.8.7)", "panicle shape (7.8.4)", "leaf width (7.7.6)",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand032Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 032 assertions pin
        # the mission-era suffixes <= 184.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 184)
        self.assertEqual(self.baseline["before_records"], 144)
        self.assertEqual(self.baseline["after_records"], 184)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 36)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 46)
        self.assertEqual(self.baseline["before_trait_records"], 36)
        self.assertEqual(self.baseline["after_trait_records"], 46)
        self.assertEqual(self.manifest["source_files"], ["sources/01-source.json"])
        era = [
            r for r in self.records
            if int(r["id"].split("-")[-1]) <= 184
        ]
        self.assertEqual(len(era), 184)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 46)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(145, 185)))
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
        for n, rel in zip(range(145, 185), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 144)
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
            "PACK-EXPAND-032 records (145-184)",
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
            self.assertEqual(entry["domains"], ["morphology"])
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
        for code, (unit, minimum) in CONTINUOUS.items():
            scale = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = scale["details"]
            self.assertEqual(details["scale_type"], "continuous", code)
            self.assertEqual(details["unit"], unit, code)
            domain = details["value_domain"]
            self.assertEqual(domain["minimum"], minimum, code)
            self.assertNotIn("allowed_values", domain, code)
            self.assertNotIn("maximum", domain, code)
            desc = domain["description"].lower()
            for needle in SCALE_NEEDLES[code]:
                self.assertIn(needle.lower(), desc, f"{code}: missing {needle!r}")

    def test_scope_stages_and_anatomy(self):
        expected = {
            "number-of-teeth-on-leaf-blade-2013": (
                "full flowering",
                "leaf blade (7.7.3 says basal leaves; section 7.7 preamble says mid third main-stem leaves)",
            ),
            "petiole-length-2013": (
                "full flowering", "petiole of mid third leaves of main stem",
            ),
            "maximum-leaf-length-2013": (
                "full flowering", "mid third leaves of main stem (maximum leaf length)",
            ),
            "maximum-leaf-width-2013": (
                "full flowering", "mid third leaves of main stem (maximum leaf width)",
            ),
            "petiole-colour-2013": (
                "full flowering", "petiole of mid third leaves of main stem",
            ),
            "leaf-lamina-colour-2013": (
                "full flowering", "leaf lamina of mid third leaves of main stem",
            ),
            "leaf-granules-colour-2013": (
                "full flowering",
                "leaf granules (mid third main-stem leaves per section 7.7 preamble)",
            ),
            "panicle-colour-at-flowering-2013": ("flowering", "panicle"),
            "panicle-colour-at-physiological-maturity-2013": (
                "physiological maturity", "panicle",
            ),
            "panicle-width-2013": (
                "physiological maturity", "main panicle (maximum width)",
            ),
        }
        for code, (stage, anatomy) in expected.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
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
        self.assertGreaterEqual(total_records, 3826)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 184)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "morphology", "seed", "yield-components", "harvestability",
            "quality", "phenology", "abiotic-stress", "reproductive",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-032", "7.7.3", "7.7.4", "7.7.5", "7.7.6",
            "7.7.7", "7.7.8", "7.7.9", "7.8.2", "7.8.3", "7.8.6",
            "46 trait slugs / 184 records", "section 7.7 preamble",
            "basal leaves", "mid third", "full flowering", "flowering",
            "physiological maturity", "minimum descriptors",
            "nominal scales 7.7.7 [1,2,3]",
            "continuous scales 7.7.3 teeth per leaf with minimum 0",
            "7.8.3 [1..14,99]", "do not average nominal codes",
            "fig. 5", "not reproduced", "colour chart",
            "state 0 absent", "mixture state 4 means purple and red only",
            "99 other", "maximum width of the main panicle",
            "co_367.xlsx", CO_SHA.lower(),
            "co_367:0000071", "co_367:0000072", "co_367:0000073",
            "co_367:0000074", "co_367:0000091", "co_367:0000075",
            "co_367:0000041", "no mapping accepted", "byte-unchanged",
            "accessed_date 2026-12-23",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-032", report["validation"]["notes"])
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
            "PACK-EXPAND-032", "184 records", "46 trait slugs",
            "PACK-EXPAND-031", "PACK-EXPAND-003", "PACK-EXPAND-021",
            "7.7.3", "7.8.6", "CO_367", "candidate only",
            "no mapping is approved",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-021 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-031 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-032 candidate additions", crosswalk)
        for needle in (
            "CO_367:0000071", "CO_367:0000072", "CO_367:0000073",
            "CO_367:0000074", "CO_367:0000091", "CO_367:0000075",
            "CO_367:0000041",
            "7.7.3", "7.7.4", "7.7.5", "7.7.6", "7.7.7",
            "7.7.8", "7.7.9", "7.8.2", "7.8.3", "7.8.6",
            "Nominal", "no mapping or equivalence is approved",
            "candidate only", "13-16-4-7-15", "Panicle length",
        ):
            self.assertIn(needle, crosswalk, needle)


if __name__ == "__main__":
    unittest.main()
