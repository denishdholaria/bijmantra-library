#!/usr/bin/env python3
"""PACK-EXPAND-044 regression tests: sesame capsule, quality and stress descriptors.

Offline/deterministic. Proves:
- the 384 pre-existing records and source metadata are byte-unchanged;
- the pack reaches 106 distinct trait slugs / 424 records with the same single
  source (no new source file added);
- the 40 new records continue the ID/file sequences at suffixes 385-424,
  resolve their variable chains, and cite the exact 2004 manual SHA-256,
  descriptor, name and printed page;
- scales preserve printed units and bounds: continuous 7.6.16
  (seeds per capsule), 7.6.17 (days; unit inferred from printed
  'Number of days'; no bracketed unit printed), 8.2.2 (printed µg/g DW),
  8.2.4 (repository unit label ratio because no unit printed), 8.2.5
  (printed %), 8.3.2 (no printed unit, no stored unit), each minimum 0 and
  no maximum printed; ordinal 9.1-9.4 [1,3,5,7,9] on the section 9
  abiotic stress susceptibility scale with printed value meanings and no
  intermediate even codes;
- stages match what is printed: 'physiologically matured seeds/capsules'
  only for 7.6.17 and no stage for the other nine descriptors;
- methods preserve printed protocol gaps and cross-references;
- all packs remain at or above 16 distinct trait slugs and programme records
  are append-only at or above the 044-era totals (45 packs, 4,274 records,
  158 sources).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
REPORT = PHENO / "reports/pack-expansion-044"
BASE = PHENO / "crops/sesame/0.1.0"
MARKER = "PACK-EXPAND-044"
SHA = "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9"
SOURCE_ID = "f0300000-0000-4000-8000-000000000001"
ID_PREFIX = "f0300001-0000-4000-8000-"
NAMESPACE = "bm-sesame-m030"
RELEASE = "2004"
START_COMMIT = "a6de269c4128fd09840ad91c5d26ccfc8e781c97"

STRESS_MEANINGS = [
    "1 = Very low or no visible sign of susceptibility",
    "3 = Low",
    "5 = Intermediate",
    "7 = High",
    "9 = Very high",
]

TRAITS = {
    "seeds-per-capsule-2004": {
        "descriptor_type": "characterization",
        "descriptor": "7.6.16",
        "name": "Seeds per capsule",
        "page": "44",
        "scale_type": "continuous",
        "unit": "seeds per capsule",
        "minimum": 0,
        "domains": ["yield-components", "reproductive"],
        "anatomy": "capsule (seeds)",
    },
    "seed-dormancy-2004": {
        "descriptor_type": "characterization",
        "descriptor": "7.6.17",
        "name": "Seed dormancy",
        "page": "44",
        "scale_type": "continuous",
        "unit": "days",
        "minimum": 0,
        "domains": ["seed", "phenology"],
        "stage": "physiologically matured seeds/capsules",
        "anatomy": "seed (dormancy)",
    },
    "amino-acid-composition-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "8.2.2",
        "name": "Amino acid composition [µg/g DW]",
        "page": "47",
        "scale_type": "continuous",
        "unit": "µg/g DW",
        "minimum": 0,
        "domains": ["quality", "seed"],
        "anatomy": "seed",
    },
    "oil-composition-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "8.2.4",
        "name": "Oil composition",
        "page": "47",
        "scale_type": "continuous",
        "unit": "ratio",
        "minimum": 0,
        "domains": ["quality", "seed"],
        "anatomy": "seed",
    },
    "oil-stability-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "8.2.5",
        "name": "Oil stability [%]",
        "page": "47",
        "scale_type": "continuous",
        "unit": "%",
        "minimum": 0,
        "domains": ["quality", "seed"],
        "anatomy": "seed",
    },
    "micronutrients-content-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "8.3.2",
        "name": "Micronutrients content",
        "page": "47",
        "scale_type": "continuous",
        "minimum": 0,
        "domains": ["quality", "seed"],
        "anatomy": "seed",
    },
    "reaction-to-low-temperature-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "9.1",
        "name": "Reaction to low temperature",
        "page": "47",
        "scale_type": "ordinal",
        "allowed": [1, 3, 5, 7, 9],
        "value_meanings": STRESS_MEANINGS,
        "domains": ["abiotic-stress"],
        "anatomy": "whole plant",
        "cross_reference": "(7.1)",
        "scale_extra": "(section 9 abiotic stress susceptibility scale on p.47)",
    },
    "reaction-to-higher-temperature-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "9.2",
        "name": "Reaction to higher temperature",
        "page": "47",
        "scale_type": "ordinal",
        "allowed": [1, 3, 5, 7, 9],
        "value_meanings": STRESS_MEANINGS,
        "domains": ["abiotic-stress"],
        "anatomy": "whole plant",
        "cross_reference": "(7.2)",
        "scale_extra": "(section 9 abiotic stress susceptibility scale on p.47)",
    },
    "reaction-to-drought-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "9.3",
        "name": "Reaction to drought",
        "page": "47",
        "scale_type": "ordinal",
        "allowed": [1, 3, 5, 7, 9],
        "value_meanings": STRESS_MEANINGS,
        "domains": ["abiotic-stress"],
        "anatomy": "whole plant",
        "cross_reference": "(7.3)",
        "scale_extra": "(section 9 abiotic stress susceptibility scale on p.47)",
    },
    "reaction-to-high-soil-moisture-2004": {
        "descriptor_type": "evaluation",
        "descriptor": "9.4",
        "name": "Reaction to high soil moisture",
        "page": "47",
        "scale_type": "ordinal",
        "allowed": [1, 3, 5, 7, 9],
        "value_meanings": STRESS_MEANINGS,
        "domains": ["abiotic-stress"],
        "anatomy": "whole plant",
        "cross_reference": "(7.4)",
        "scale_extra": "(section 9 abiotic stress susceptibility scale on p.47)",
    },
}
NEW_TRAITS = set(TRAITS)

SCALE_NEEDLES = {
    "seeds-per-capsule-2004": [
        "mean number of seeds per capsule from five randomly selected capsules",
        "five different plants taken from the middle of the main stem",
        "printed cross-reference (4.2.20)",
        "continuous mean in seeds per capsule",
        "minimum 0 and no maximum printed",
        "count-derived mean may be fractional",
        "printed p.44", "7.6.16",
    ],
    "seed-dormancy-2004": [
        "number of days required for germination to commence after harvest of physiologically matured seeds/capsules",
        "no printed cross-reference",
        "continuous duration in days",
        "unit inferred from printed phrase 'number of days'",
        "no bracketed unit printed",
        "minimum 0 and no maximum printed",
        "printed p.44", "7.6.17",
    ],
    "amino-acid-composition-2004": [
        "amino acid composition in the printed unit µg/g dw",
        "essential amino acids estimated in a seed sample, citing fao 1991",
        "no printed cross-reference",
        "continuous values per named amino acid",
        "minimum 0 and no maximum printed",
        "multi-analyte composition",
        "printed p.47", "8.2.2",
    ],
    "oil-composition-2004": [
        "ratio of oleic-linoleic fatty acids",
        "printed cross-reference (6.3.2)",
        "continuous dimensionless ratio",
        "repository unit label ratio because no unit is printed",
        "minimum 0 and no maximum printed",
        "numerator/denominator order",
        "printed p.47", "8.2.4",
    ],
    "oil-stability-2004": [
        "percentage of anti-oxidants (sesamin, sesamolin, lignans)",
        "printed cross-reference (6.3.3)",
        "continuous percentage",
        "minimum 0 and no maximum printed",
        "no accelerated oxidation or shelf-life protocol printed",
        "printed p.47", "8.2.5",
    ],
    "micronutrients-content-2004": [
        "for elements such as manganese, zinc and copper",
        "no printed cross-reference",
        "continuous concentrations with minimum 0 and no maximum printed",
        "no unit printed",
        "element-specific concentration unit and dry or fresh basis must be declared",
        "multi-element profile",
        "printed p.47", "8.3.2",
    ],
    "reaction-to-low-temperature-2004": [
        "source states on the section 9 abiotic stress susceptibility scale",
        "1 very low or no visible sign of susceptibility",
        "3 low; 5 intermediate; 7 high; 9 very high",
        "printed cross-reference (7.1)",
        "section 9 abiotic stress susceptibility scale printed p.47",
        "ordinal states; lower score means lower susceptibility",
        "no intermediate even codes printed",
        "printed p.47", "9.1",
    ],
    "reaction-to-higher-temperature-2004": [
        "source states on the section 9 abiotic stress susceptibility scale",
        "1 very low or no visible sign of susceptibility",
        "3 low; 5 intermediate; 7 high; 9 very high",
        "printed cross-reference (7.2)",
        "section 9 abiotic stress susceptibility scale printed p.47",
        "ordinal states; lower score means lower susceptibility",
        "no intermediate even codes printed",
        "printed p.47", "9.2",
    ],
    "reaction-to-drought-2004": [
        "source states on the section 9 abiotic stress susceptibility scale",
        "1 very low or no visible sign of susceptibility",
        "3 low; 5 intermediate; 7 high; 9 very high",
        "printed cross-reference (7.3)",
        "section 9 abiotic stress susceptibility scale printed p.47",
        "ordinal states; lower score means lower susceptibility",
        "no intermediate even codes printed",
        "printed p.47", "9.3",
    ],
    "reaction-to-high-soil-moisture-2004": [
        "source states on the section 9 abiotic stress susceptibility scale",
        "1 very low or no visible sign of susceptibility",
        "3 low; 5 intermediate; 7 high; 9 very high",
        "printed cross-reference (7.4)",
        "section 9 abiotic stress susceptibility scale printed p.47",
        "ordinal states; lower score means lower susceptibility",
        "no intermediate even codes printed",
        "printed p.47", "9.4",
    ],
}

METHOD_NEEDLES = {
    "seeds-per-capsule-2004": [
        "five randomly selected capsules",
        "five different plants",
        "middle of the main stem",
        "(4.2.20)",
        "aborted or immature seeds",
        "section 7 preamble",
        "five-capsule mean",
        "no plant stage is printed",
        "number of locules per capsule (7.6.2)",
        "seed dormancy (7.6.17)",
    ],
    "seed-dormancy-2004": [
        "germination to commence",
        "physiologically matured seeds/capsules",
        "no cross-reference is printed",
        "germination substrate",
        "dormancy-breaking",
        "days to emergence (8.1.1)",
        "days to physiological maturity (8.1.2/13)",
        "viability",
        "dormancy mechanism",
    ],
    "amino-acid-composition-2004": [
        "estimate essential amino acids",
        "fao 1991",
        "no cross-reference is printed",
        "list of essential amino acids",
        "hydrolysis or derivatisation",
        "multi-analyte",
        "do not sum or average",
        "dry-weight basis",
        "seed crude protein content (8.2.1)",
        "oil composition (8.2.4)",
        "oil stability (8.2.5)",
        "micronutrients content (8.3.2)",
        "anti-nutritional factors (8.3.3)",
    ],
    "oil-composition-2004": [
        "ratio of oleic-linoleic fatty acids",
        "cross-reference (6.3.2) is retained",
        "no unit",
        "numerator/denominator",
        "denominator (linoleic fatty acid",
        "do not silently invert",
        "convert it to a percentage",
        "oil content (8.2.3)",
        "oil stability (8.2.5)",
        "amino acid composition (8.2.2)",
        "seed coat percentage (7.7.4)",
    ],
    "oil-stability-2004": [
        "percentage of anti-oxidants (sesamin, sesamolin, lignans)",
        "cross-reference (6.3.3) is retained",
        "denominator (oil or seed)",
        "0-100 ceiling",
        "no accelerated oxidation, shelf-life or stability assay protocol",
        "direct shelf-life measurement",
        "oil content (8.2.3)",
        "oil composition (8.2.4)",
        "anti-nutritional factors (8.3.3)",
    ],
    "micronutrients-content-2004": [
        "e.g. manganese, zinc, copper, etc.",
        "no unit is printed",
        "no printed cross-reference",
        "examples are illustrative only",
        "do not restrict",
        "do not pool or compare values across different units or bases",
        "multi-analyte profile",
        "do not sum or average",
        "dry matter content (8.3.1)",
        "anti-nutritional factors (8.3.3)",
    ],
    "reaction-to-low-temperature-2004": [
        "reaction to low temperature",
        "printed cross-reference '(7.1)'",
        "cross-reference (7.1) is retained as printed only",
        "artificial and/or natural conditions",
        "clearly specified",
        "ordinal scale",
        "no intermediate even codes are printed",
        "do not interpolate",
        "invert",
        "interval measurements",
        "no plant stage is printed",
        "temperature threshold or duration",
        "reaction to higher temperature (9.2)",
        "reaction to drought (9.3)",
        "reaction to high soil moisture (9.4)",
    ],
    "reaction-to-higher-temperature-2004": [
        "reaction to higher temperature",
        "printed cross-reference '(7.2)'",
        "cross-reference (7.2) is retained as printed only",
        "artificial and/or natural conditions",
        "clearly specified",
        "ordinal scale",
        "no intermediate even codes are printed",
        "do not interpolate",
        "invert",
        "interval measurements",
        "no plant stage is printed",
        "temperature threshold or duration",
        "reaction to low temperature (9.1)",
        "reaction to drought (9.3)",
        "reaction to high soil moisture (9.4)",
    ],
    "reaction-to-drought-2004": [
        "reaction to drought",
        "printed cross-reference '(7.3)'",
        "cross-reference (7.3) is retained as printed only",
        "artificial and/or natural conditions",
        "clearly specified",
        "ordinal scale",
        "no intermediate even codes are printed",
        "do not interpolate",
        "invert",
        "interval measurements",
        "no plant stage is printed",
        "soil or container water regime",
        "reaction to low temperature (9.1)",
        "reaction to higher temperature (9.2)",
        "reaction to high soil moisture (9.4)",
    ],
    "reaction-to-high-soil-moisture-2004": [
        "reaction to high soil moisture",
        "printed cross-reference '(7.4)'",
        "cross-reference (7.4) is retained as printed only",
        "artificial and/or natural conditions",
        "clearly specified",
        "ordinal scale",
        "no intermediate even codes are printed",
        "do not interpolate",
        "invert",
        "interval measurements",
        "no plant stage is printed",
        "soil moisture threshold or measurement method",
        "reaction to low temperature (9.1)",
        "reaction to higher temperature (9.2)",
        "reaction to drought (9.3)",
    ],
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Expand044Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.baseline = load(REPORT / "EXPANSION-BASELINE.json")
        cls.manifest = load(BASE / "manifest.json")
        cls.records = [load(BASE / rel) for rel in cls.manifest["record_files"]]

    def test_counts_slugs_and_id_continuity(self):
        # Append-only: later missions may grow the pack; 044 assertions pin
        # the mission-era suffixes <= 424.
        self.assertGreaterEqual(len(self.manifest["record_files"]), 424)
        self.assertEqual(self.baseline["before_records"], 384)
        self.assertEqual(self.baseline["after_records"], 424)
        self.assertEqual(self.baseline["before_distinct_trait_slugs"], 96)
        self.assertEqual(self.baseline["after_distinct_trait_slugs"], 106)
        self.assertEqual(self.baseline["before_trait_records"], 96)
        self.assertEqual(self.baseline["after_trait_records"], 106)
        self.assertEqual(self.manifest["source_files"], ["sources/ipgri2004.json"])
        era = [r for r in self.records if int(r["id"].split("-")[-1]) <= 424]
        self.assertEqual(len(era), 424)
        slugs = {
            r["local_code"].removesuffix("-trait")
            for r in era if r["kind"] == "trait"
        }
        self.assertEqual(len(slugs), 106)
        self.assertTrue(NEW_TRAITS.issubset(slugs))
        new = [r for r in self.records if MARKER in r["provenance"]["created_by"]]
        self.assertEqual(len(new), 40)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in new)
        self.assertEqual(suffixes, list(range(385, 425)))
        self.assertTrue(all(r["id"].startswith(ID_PREFIX) for r in new))
        self.assertTrue(all(r["namespace"] == NAMESPACE for r in new))
        self.assertEqual(
            {r["local_code"].rsplit("-", 1)[0] for r in new}, NEW_TRAITS
        )
        by_slug = {}
        for r in new:
            by_slug.setdefault(r["local_code"].rsplit("-", 1)[0], set()).add(
                r["kind"]
            )
        for code in NEW_TRAITS:
            self.assertTrue(code.endswith("-2004"), code)
            self.assertIn(code, slugs, code)
            self.assertEqual(
                by_slug[code], {"trait", "method", "scale", "variable"}, code
            )
        new_rels = [
            rel for rel in self.manifest["record_files"]
            if MARKER in load(BASE / rel)["provenance"]["created_by"]
        ]
        self.assertEqual(len(new_rels), 40)
        for n, rel in zip(range(385, 425), new_rels):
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
        self.assertEqual(len(self.baseline["before_hashes"]), 384)
        self.assertEqual(
            sha(BASE / "sources/ipgri2004.json"),
            self.baseline["source_file_sha256"],
            "source file changed",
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
            src["title"], "Descriptors for sesame (Sesamum spp.) (2004)"
        )
        self.assertEqual(src["url"], "https://hdl.handle.net/10568/72609")
        self.assertIn("Full PDF read", src["evidence_locator"])
        self.assertIn("8.1.2", src["evidence_locator"])
        self.assertEqual(self.baseline["source"]["sha256"], SHA)
        self.assertEqual(self.baseline["source"]["release"], RELEASE)
        self.assertTrue(self.baseline["source"]["sha_match"])
        self.assertIn(
            "re-verified 2026-12-24", self.baseline["source"]["retrieved_via"]
        )
        self.assertIn("CGSPACE", self.baseline["source"]["retrieved_via"])
        self.assertEqual(self.baseline["mission"], MARKER)
        self.assertEqual(self.baseline["start_commit"], START_COMMIT)
        self.assertEqual(self.baseline["foundation"]["branch"], "main")
        self.assertEqual(
            self.baseline["foundation"]["commit"], START_COMMIT
        )
        self.assertIsNone(self.baseline["foundation"]["pull_request"])
        self.assertTrue(self.baseline["foundation"]["direct_to_main"])
        self.assertEqual(
            self.baseline["co_workbook"]["status"],
            "absent: no local sesame workbook in tracked CO_320-CO_374 registry (38 workbooks)",
        )
        self.assertIn("385-424", self.baseline["pre_existing_metadata_note"])
        self.assertIn("384 remain byte-unchanged",
                      self.baseline["pre_existing_metadata_note"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.records}
        report = load(BASE / "report.json")
        added_by_code = {x["trait"]: x for x in self.baseline["added"]}
        self.assertEqual(len(added_by_code), 10)
        for r in self.records:
            if MARKER not in r["provenance"]["created_by"]:
                continue
            code = r["local_code"].rsplit("-", 1)[0]
            meta = TRAITS[code]
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertEqual(
                r["evidence_class"], "verified-primary", r["local_code"]
            )
            self.assertEqual(r["source_ids"], [SOURCE_ID], r["local_code"])
            self.assertEqual(r["namespace"], NAMESPACE, r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            dumped = json.dumps(r, ensure_ascii=False).lower()
            self.assertNotIn("review", dumped, r["local_code"])
            self.assertNotIn("approval", dumped, r["local_code"])
            self.assertEqual(
                r["provenance"]["source_release"], RELEASE, r["local_code"]
            )
            self.assertEqual(
                r["provenance"]["accessed_date"], "2026-12-24", r["local_code"]
            )
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(SHA, loc, r["local_code"])
            self.assertIn("PDF sha256", loc, r["local_code"])
            self.assertIn("Descriptors for sesame", loc, r["local_code"])
            self.assertIn("2004", loc, r["local_code"])
            locator_head = (
                f"{meta['descriptor_type']} descriptor "
                f"{meta['descriptor']} {meta['name']}"
            )
            self.assertIn(locator_head, loc, r["local_code"])
            self.assertIn(f"printed p.{meta['page']}", loc, r["local_code"])
            if "scale_extra" in meta:
                self.assertIn(meta["scale_extra"], loc, r["local_code"])
            self.assertEqual(
                r["scope"]["taxon"], "Sesamum indicum L.", r["local_code"]
            )
            self.assertEqual(
                r["scope"]["anatomy"], meta["anatomy"], r["local_code"]
            )
            if "stage" in meta:
                self.assertEqual(
                    r["scope"]["stage"], meta["stage"], r["local_code"]
                )
            else:
                self.assertNotIn("stage", r["scope"], r["local_code"])
            if r["kind"] == "trait":
                self.assertEqual(
                    r["details"]["documentation_level"], "D2", r["local_code"]
                )
                self.assertEqual(
                    r["details"]["trait_domains"], meta["domains"], r["local_code"]
                )
                for domain in r["details"]["trait_domains"]:
                    self.assertIn(
                        domain, report["coverage_domains"], r["local_code"]
                    )
            if r["kind"] == "variable":
                for field, expected_kind in (
                    ("trait_ref", "trait"),
                    ("method_ref", "method"),
                    ("scale_ref", "scale"),
                ):
                    ref = r["details"][field]
                    self.assertIn(
                        (ref["id"], ref["version"]), by_key, r["local_code"]
                    )
                    target = by_key[(ref["id"], ref["version"])]
                    self.assertEqual(target["kind"], expected_kind, r["local_code"])
                    self.assertEqual(
                        target["local_code"].rsplit("-", 1)[0], code,
                        r["local_code"],
                    )
                    self.assertEqual(
                        target["namespace"], NAMESPACE, r["local_code"]
                    )
                self.assertEqual(
                    r["details"]["experimental_verification"], "none",
                    r["local_code"],
                )
                self.assertEqual(
                    r["details"]["comparability"], "insufficient evidence",
                    r["local_code"],
                )
                self.assertEqual(
                    r["details"]["documentation_level"], "D2",
                    r["local_code"],
                )
        for code, meta in TRAITS.items():
            entry = added_by_code[code]
            self.assertEqual(entry["descriptor"], meta["descriptor"])
            self.assertEqual(entry["name"], meta["name"])
            self.assertEqual(entry["descriptor_type"], meta["descriptor_type"])
            self.assertEqual(entry["domains"], meta["domains"])
            self.assertEqual(entry["scale_type"], meta["scale_type"])
            if "allowed" in meta:
                self.assertEqual(entry["allowed_values"], meta["allowed"])
                self.assertEqual(
                    entry["value_meanings"], meta["value_meanings"]
                )
                self.assertNotIn("unit", entry)
                self.assertNotIn("minimum", entry)
            else:
                self.assertEqual(entry["minimum"], meta["minimum"])
                self.assertNotIn("maximum", entry, code)
                if "unit" in meta:
                    self.assertEqual(entry["unit"], meta["unit"])
                else:
                    self.assertNotIn("unit", entry, code)
            self.assertIn(
                f"{meta['descriptor_type']} descriptor "
                f"{meta['descriptor']} {meta['name']}",
                entry["locator"],
            )
            self.assertIn(f"printed p.{meta['page']}", entry["locator"])
            if "scale_extra" in meta:
                self.assertIn(meta["scale_extra"], entry["locator"])
            self.assertEqual(entry["source_id"], SOURCE_ID)

    def test_scales_units_and_bounds(self):
        for code, meta in TRAITS.items():
            doc = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            details = doc["details"]
            self.assertEqual(details["scale_type"], meta["scale_type"], code)
            domain = details["value_domain"]
            if meta["scale_type"] == "ordinal":
                self.assertEqual(domain["allowed_values"], meta["allowed"], code)
                self.assertEqual(
                    domain["value_meanings"], meta["value_meanings"], code
                )
                self.assertNotIn("minimum", domain, code)
                self.assertNotIn("maximum", domain, code)
                self.assertNotIn("unit", details, code)
            else:
                self.assertEqual(details["scale_type"], "continuous", code)
                if "unit" in meta:
                    self.assertEqual(details["unit"], meta["unit"], code)
                else:
                    self.assertNotIn("unit", details, code)
                self.assertEqual(domain["minimum"], meta["minimum"], code)
                self.assertNotIn("maximum", domain, code)
                self.assertNotIn("allowed_values", domain, code)
                self.assertNotIn("value_meanings", domain, code)
            desc = domain["description"].lower()
            for needle in SCALE_NEEDLES[code]:
                self.assertIn(needle.lower(), desc, f"{code}: missing {needle!r}")

    def test_scope_stages_and_anatomy(self):
        staged = {
            code: meta["stage"]
            for code, meta in TRAITS.items()
            if "stage" in meta
        }
        self.assertEqual(
            staged,
            {"seed-dormancy-2004": "physiologically matured seeds/capsules"},
        )
        for code, meta in TRAITS.items():
            trait = next(load(p) for p in BASE.glob(f"records/*-{code}-trait.json"))
            scale = next(load(p) for p in BASE.glob(f"records/*-{code}-scale.json"))
            method = next(load(p) for p in BASE.glob(f"records/*-{code}-method.json"))
            self.assertEqual(trait["scope"]["anatomy"], meta["anatomy"], code)
            if "stage" in meta:
                self.assertEqual(trait["scope"]["stage"], meta["stage"], code)
                self.assertEqual(method["scope"]["stage"], meta["stage"], code)
                self.assertEqual(scale["scope"]["stage"], meta["stage"], code)
            else:
                self.assertNotIn("stage", trait["scope"], code)
                self.assertNotIn("stage", method["scope"], code)
                self.assertNotIn("stage", scale["scope"], code)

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
        self.assertGreaterEqual(total_records, 4274)
        self.assertGreaterEqual(total_sources, 158)

    def test_pack_report_locks_and_docs(self):
        report = load(BASE / "report.json")
        self.assertGreaterEqual(report["records_candidate"], 424)
        self.assertEqual(report["sources_checked"], 1)
        for domain in (
            "phenology", "morphology", "reproductive", "quality",
            "yield-components", "seed", "harvestability", "biomass",
            "seedling", "roots", "abiotic-stress",
        ):
            self.assertIn(domain, report["coverage_domains"])
        unresolved = " ".join(report["unresolved"]).lower()
        for needle in (
            "pack-expand-044",
            "7.6.16", "7.6.17", "8.2.2", "8.2.4", "8.2.5", "8.3.2",
            "9.1", "9.2", "9.3", "9.4",
            "40 candidate records", "106 trait slugs / 424 records",
            "385-424", "byte-unchanged",
            "section 7.6 (7.6.1-7.6.17) and evaluation section 8.2 (8.2.1-8.2.5) are now fully represented",
            "8.3.3 analysis of anti-nutritional factors",
            "remaining manual descriptors not started",
            "continuous 7.6.16 seeds per capsule",
            "continuous 7.6.17 seed dormancy in days",
            "no bracketed unit printed",
            "continuous 8.2.2 amino acid composition in printed µg/g dw",
            "continuous 8.2.4 oil composition as a dimensionless ratio",
            "recorded with repository unit label ratio because no unit is printed",
            "continuous 8.2.5 oil stability in printed %",
            "continuous 8.3.2 micronutrients content",
            "no unit printed",
            "ordinal 9.1-9.4 reaction to low temperature",
            "section 9 abiotic stress susceptibility states [1,3,5,7,9]",
            "lower score means lower susceptibility",
            "no intermediate even codes printed",
            "stage is printed and retained only for 7.6.17",
            "'physiologically matured seeds/capsules'",
            "no stage is asserted for the other nine 044 descriptors",
            "five randomly selected capsules from five different plants",
            "no printed cross-reference",
            "fao 1991",
            "oleic-linoleic fatty acids",
            "sesamin, sesamolin, lignans",
            "manganese, zinc, copper",
            "printed cross-reference (4.2.20)",
            "printed cross-reference (6.3.2)",
            "printed cross-reference (6.3.3)",
            "printed cross-references (7.1)-(7.4)",
            "38 co_*.xlsx workbooks",
            "no local sesame crop-ontology workbook",
            "no co mapping is accepted",
            "accessed_date 2026-12-24",
            "remaining manual descriptors not started",
            "section 9.5 reaction to soil salinity",
        ):
            self.assertIn(needle, unresolved, needle)
        self.assertIn("PACK-EXPAND-044", report["validation"]["notes"])
        locks = load(BASE / "record-locks.sha256.json")["files"]
        self.assertEqual(set(locks), set(self.manifest["record_files"]))
        for rel in self.manifest["record_files"]:
            self.assertEqual(locks[rel], sha(BASE / rel), rel)
        for rel, expected in self.baseline["before_hashes"].items():
            self.assertEqual(locks[rel], expected, f"old lock changed: {rel}")
        readme = (BASE / "README.md").read_text(encoding="utf-8")
        for needle in (
            "PACK-EXPAND-044", "PACK-EXPAND-043", "PACK-EXPAND-042",
            "PACK-EXPAND-007", "Mission 030",
            "424 records", "106 source-specific",
            "384 records", "96 source-specific",
            "344 records", "86 source-specific",
            "7.6.16", "7.6.17", "8.2.2", "8.2.4", "8.2.5", "8.3.2",
            "9.1", "9.2", "9.3", "9.4",
            "continuous `seeds per capsule`", "continuous `days`",
            "continuous `µg/g DW`", "continuous dimensionless `ratio`",
            "continuous `%`", "no printed unit",
            "ordinal `[1, 3, 5, 7, 9]`",
            "printed cross-reference `(4.2.20)`",
            "`(6.3.2)`", "`(6.3.3)`", "`(7.1)`–`(7.4)`",
            "section 9 abiotic stress susceptibility scale",
            "physiologically matured seeds/capsules",
            "only 044 descriptor with a printed stage",
            "No stage is asserted",
            "no intermediate even codes are printed",
            "no bracketed unit printed",
            "No CO mapping is accepted",
            "candidate only",
        ):
            self.assertIn(needle, readme, needle)
        crosswalk = (BASE / "ONTOLOGY-CROSSWALK.md").read_text(encoding="utf-8")
        self.assertIn("PACK-EXPAND-043 candidate additions", crosswalk)
        self.assertIn("PACK-EXPAND-044 candidate additions", crosswalk)
        lowered = crosswalk.lower()
        for needle in (
            "7.6.16", "7.6.17", "8.2.2", "8.2.4", "8.2.5", "8.3.2",
            "9.1", "9.2", "9.3", "9.4",
            "no local co index for sesame", "index absent, not searched",
            "continuous seeds per capsule", "continuous days",
            "continuous µg/g dw", "continuous dimensionless ratio",
            "continuous %", "no unit printed",
            "ordinal `[1, 3, 5, 7, 9]`",
            "printed cross-reference (4.2.20)",
            "printed cross-reference (6.3.2)",
            "printed cross-reference (6.3.3)",
            "printed cross-reference (7.1)",
            "printed cross-reference (7.2)",
            "printed cross-reference (7.3)",
            "printed cross-reference (7.4)",
            "stage physiologically matured seeds/capsules",
            "no stage printed",
            "no mapping is accepted and no equivalence is claimed",
        ):
            self.assertIn(needle, lowered, needle)


if __name__ == "__main__":
    unittest.main()
