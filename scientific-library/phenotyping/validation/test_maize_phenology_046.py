#!/usr/bin/env python3
"""Mission 046 focused tests: maize anthesis/silking/ASI invariants (s.13, 15 items)."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
PACK = PHENO / "crops/maize/0.1.0"
REPORT = PHENO / "reports/maize-phenology-046"
BASE = "e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81"
sys.path.insert(0, str(PHENO / "knowledge-operations"))
sys.path.insert(0, str(REPORT))

TARGETS = [f"{i:03d}-" for i in range(1, 16)] + ["056-"]


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def git_show(rel):
    r = subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=PHENO.parents[1], capture_output=True)
    if r.returncode != 0:
        raise unittest.SkipTest(f"base unavailable: {r.stderr.decode()[:200]}")
    return r.stdout


class TestMission046(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.man = load(PACK / "manifest.json")
        cls.recs = {rel: load(PACK / rel) for rel in cls.man["record_files"]}
        cls.register = load(REPORT / "SCIENTIFIC-CORRECTION-REGISTER.json")
        cls.locks = load(PACK / "record-locks.sha256.json")["files"]
        import build_046
        cls.b = build_046

    def v(self, code, ver):
        for r in self.recs.values():
            if r["local_code"] == code and r["version"] == ver:
                return r
        self.fail(f"missing {code} v{ver}")

    # 1+2 immutability
    def test_v1_byte_identical_and_locks_unchanged(self):
        base_locks = json.loads(git_show(
            "scientific-library/phenotyping/crops/maize/0.1.0/record-locks.sha256.json"))["files"]
        self.assertEqual(len(base_locks), 56)
        for rel, h in base_locks.items():
            self.assertEqual(self.locks[rel], h, rel)
            self.assertEqual((PACK / rel).read_bytes(),
                             git_show(f"scientific-library/phenotyping/crops/maize/0.1.0/{rel}"), rel)

    # 3 references real
    def test_register_references_real_records_sources(self):
        srcs = {load(PACK / r)["id"] for r in self.man["source_files"]}
        keys = {(r["id"], r["version"]) for r in self.recs.values()}
        for row in self.register["dispositions"]:
            self.assertIn((row["id"], 1), keys)
            self.assertTrue(set(self.v(row["local_code"], 2)["source_ids"]).issubset(srcs))

    # 4 unique identities
    def test_identities_unique(self):
        keys = [(r["namespace"], r["local_code"], r["version"]) for r in self.recs.values()]
        self.assertEqual(len(keys), len(set(keys)))
        for r in self.recs.values():
            if r["version"] == 2:
                self.assertEqual(r["predecessor"], {"id": r["id"], "version": 1})

    # 5 concept preserved (kind/label/taxon; silking anatomy correction is the one scoped change)
    def test_concept_preserved(self):
        for row in self.register["dispositions"]:
            v1, v2 = self.v(row["local_code"], 1), self.v(row["local_code"], 2)
            self.assertEqual(v1["kind"], v2["kind"], row["local_code"])
            self.assertEqual(v1["label"], v2["label"], row["local_code"])
            self.assertEqual(v1["scope"]["taxon"], v2["scope"]["taxon"])
        self.assertNotIn("uppermost", self.v("silking-50-trait", 2)["scope"]["anatomy"])

    # 6 variable refs resolve to v2
    def test_variable_and_protocol_refs_v2(self):
        for code in ("anthesis-50-variable", "silking-50-variable", "asi-50-variable"):
            d = self.v(code, 2)["details"]
            for ref in (d["trait_ref"], d["method_ref"], d["scale_ref"]):
                self.assertEqual(ref["version"], 2, code)
                self.assertIn((ref["id"], 2), {(r["id"], r["version"]) for r in self.recs.values()})
        for code in ("anthesis-50-protocol", "silking-50-protocol", "asi-50-protocol"):
            self.assertEqual(self.v(code, 2)["details"]["variable_ref"]["version"], 2)

    # 7 derivation pins intended versions
    def test_derivation_pins_v2_inputs(self):
        d = self.v("asi-50-derivation", 2)["details"]
        self.assertEqual(d["formula"], "sd - ad")
        self.assertEqual(d["output_variable_ref"]["version"], 2)
        pins = {i["symbol"]: i["variable_ref"]["version"] for i in d["input_refs"]}
        self.assertEqual(pins, {"sd": 2, "ad": 2})
        ids = {i["symbol"]: i["variable_ref"]["id"] for i in d["input_refs"]}
        self.assertEqual(ids["ad"], self.v("anthesis-50-variable", 2)["id"])
        self.assertEqual(ids["sd"], self.v("silking-50-variable", 2)["id"])
        self.assertEqual(d["zero_policy"], "not-computable")
        self.assertEqual(d["missing_policy"], "not-computable")

    # 8-12 ASI behaviour (synthetic calculator, test-only)
    def test_asi_sign_zero_negative(self):
        c = self.b.compute_asi
        self.assertEqual(c(ad=55, sd=58, ad_plot="P", sd_plot="P")["asi"], 3)
        self.assertEqual(c(ad=58, sd=55, ad_plot="P", sd_plot="P")["asi"], -3)
        self.assertEqual(c(ad=55, sd=55, ad_plot="P", sd_plot="P")["asi"], 0)

    def test_asi_missing_never_zero(self):
        r = self.b.compute_asi(ad=None, sd=58, ad_plot="P", sd_plot="P")
        self.assertEqual((r["status"], r["asi"]), ("not_computable", None))
        r = self.b.compute_asi(ad=55, sd=None, ad_plot="P", sd_plot="P")
        self.assertEqual((r["status"], r["asi"]), ("not_computable", None))
        r = self.b.compute_asi(ad=55, sd=58, ad_plot="P", sd_plot="P", sd_censored=True)
        self.assertEqual(r["status"], "not_computable")

    def test_asi_incompatible_inputs_rejected(self):
        c = self.b.compute_asi
        self.assertEqual(c(ad=55, sd=58, ad_plot="P1", sd_plot="P2")["status"], "rejected")
        self.assertEqual(c(ad=55, sd=58, ad_plot="P", sd_plot="P", sd_origin="emergence")["status"], "rejected")
        self.assertEqual(c(ad=55, sd=58, ad_plot="P", sd_plot="P", sd_threshold=0.75)["status"], "rejected")
        # normalized origins are the only accepted cross-origin path
        self.assertEqual(c(ad=55, sd=58, ad_plot="P", sd_plot="P", sd_origin="emergence",
                           origins_normalized=True)["asi"], 3)
        # interval-censored -> bounds, never exact
        r = c(ad=55, sd=58, ad_plot="P", sd_plot="P", ad_interval=(54, 56))
        self.assertEqual((r["status"], r["asi"], r["asi_interval"]), ("interval", None, [2, 4]))
        # first-threshold rule on repeated observations
        self.assertEqual(self.b.first_threshold_day([(54, 4, 10), (55, 5, 10)]), 55)
        self.assertIsNone(self.b.first_threshold_day([(54, 4, 10)]))
        # negative mutation: swapped subtraction must not pass as correct
        self.assertNotEqual(self.b.compute_asi(ad=55, sd=58, ad_plot="P", sd_plot="P")["asi"], 55 - 58)

    # 13 anthesis/silking never equivalent
    def test_anthesis_silking_never_equivalent(self):
        import comparability as kcomp, index as kidx
        idx = kidx.build_index()
        for a, b in [("maize:anthesis-50-trait:1", "maize:silking-50-trait:1"),
                     ("maize:anthesis-50-variable:2", "maize:silking-50-variable:2"),
                     ("maize:anthesis-50-trait:1", "maize:asi-50-trait:1"),
                     ("maize:anthesis-50-trait:1", "wheat:anthesis-gs61-trait:1")]:
            self.assertNotEqual(kcomp.compare(idx, a, b)["verdict"], "reviewed_equivalent", f"{a} vs {b}")
        manual = load(REPORT / "COMPARABILITY-DECISIONS.json")["manual_pairs_source_justified"]
        self.assertTrue(any("tassel" in m["comparison"] for m in manual))

    # 14 rights not upgraded
    def test_source_rights_unchanged(self):
        # Only sources present at BASE are compared byte-identical; sources
        # added additively after BASE (PACK-EXPAND-008 maize source 8) are
        # rights-checked below without a base comparison (2026-12-15 fix).
        base_man = json.loads(git_show(
            "scientific-library/phenotyping/crops/maize/0.1.0/manifest.json"))
        base_sources = set(base_man["source_files"])
        for rel in self.man["source_files"]:
            if rel not in base_sources:
                src = load(PACK / rel)
                self.assertEqual(src["licence_status"], "unverified", rel)
                self.assertFalse(src["redistribution_allowed"], rel)
                continue
            src = load(PACK / rel)
            self.assertEqual(src["licence_status"], "unverified", rel)
            self.assertFalse(src["redistribution_allowed"], rel)
            self.assertEqual(src, json.loads(git_show(
                f"scientific-library/phenotyping/crops/maize/0.1.0/{rel}")), rel)

    # 15 reproducibility
    def test_reports_reproducible(self):
        self.assertEqual(self.b.register(), self.register)
        self.assertEqual(self.b.completeness(), load(REPORT / "MEASUREMENT-COMPLETENESS.json"))
        self.assertEqual(self.b.comparability(), load(REPORT / "COMPARABILITY-DECISIONS.json"))
        self.assertEqual(self.b.asi_validation(), load(REPORT / "ASI-DERIVATION-VALIDATION.json"))
        for famkey, fam in self.b.FAM.items():
            for name in fam["files"]:
                v1 = load(PACK / "records" / name)
                self.assertEqual(self.b.make_v2(v1, famkey, fam),
                                 load(PACK / "records" / self.b.fname(name)), name)
        dv1 = load(PACK / "records/056-derivation-asi-50.json")
        self.assertEqual(self.b.make_derivation_v2(dv1),
                         load(PACK / "records/056-derivation-asi-50-v2.json"))


if __name__ == "__main__":
    unittest.main()
