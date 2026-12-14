#!/usr/bin/env python3
"""PACK-EXPAND-006 regression tests: sugar-kelp specialized expansion.

Offline/deterministic: v1 records (Wave-4 matrix ids 1-16) unchanged in
identity AND content (lock hashes at start commit 697c278 embedded);
new records (PACK-EXPAND-006 marker) continue ID sequence 17-64; no
Obsolete TD variable is encoded (current-method variants only, per
roadmap + pack design); refs resolve; locators carry CO_360 variable
tokens + TD SHA; no approvals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-006"
PACK = "sugar-kelp"
SK_SHA = "bf4ccc240dbe87fef98c181796fac913de27aba55d306e22ff97ca4af376bbb2"
MARKER = "PACK-EXPAND-006"
PREEXISTING_LOCKS = {
        "records/01-blade-length-td-trait.json": "fd1b91d36b0e02a85b4dd7f0ae0129d253b88aad22274a20c07c7a552b9ca607",
        "records/02-blade-length-td-method.json": "8727e60e8d13e0d81e487faaebb48199db5332369d4c00d62bd990175b631e21",
        "records/03-blade-length-td-scale.json": "e59775cb79bdb40515fbed12812a5ae08b29b21afabcf67783d8993136cf270e",
        "records/04-blade-length-td-variable.json": "cac44b5c22c56d978e02df1e06fd51aec405cdd48ec8e9d0931a040205e8a4a2",
        "records/05-blade-width-widest-td-trait.json": "45f1c05f77b0dbebf5b8140dbb4ab7638e37f63d24c316b19066e441be853d43",
        "records/06-blade-width-widest-td-method.json": "3d5deb82cb6ae6ee6eff8361e790a0959be75100f4c879cdd5227e9d400dbd77",
        "records/07-blade-width-widest-td-scale.json": "e768c10d1467ae6d02531c835b441759198d492f69b7e81f3c2a43d0fe444062",
        "records/08-blade-width-widest-td-variable.json": "ac5455aeca252a6044b2ce2f069415a7db4099e12429afdb71487a4e9c86ea31",
        "records/09-blade-thickness-td-trait.json": "b55757edea4cb94c4cbc0755ea9270303048dc7422e8bbd486818af87b5167dd",
        "records/10-blade-thickness-td-method.json": "d10579d6c1cff71c2b8594f24d476ca708155d2b54e77ee026427e025aa6cbbe",
        "records/11-blade-thickness-td-scale.json": "d7dca0c49eec315cde86b7ba1f54ecac38754443efe9ebd34602c58d70d8c4c7",
        "records/12-blade-thickness-td-variable.json": "e9f6c8979e7620f2e1517aeb127163cd6ab57a3dd9c6413c81ce633e6dc20794",
        "records/13-blade-count-per-plot-td-trait.json": "bf1824950d9508f423986fdf75839da5a24fae7d3f31c4b15fe8d21d989f7a65",
        "records/14-blade-count-per-plot-td-method.json": "ad62c1485f83a57586264903667d5fed1e21e2cd8f09e1c1da405329d8e40dc7",
        "records/15-blade-count-per-plot-td-scale.json": "063e2a90b432baff0798a335ec5336111a8dfc5ba46d67c2b45698a3492bba03",
        "records/16-blade-count-per-plot-td-variable.json": "4efe84e664cd1c691c117a600bad5aeedc315c1d3a0753f997f1eceacd408bc9",
}
OBSOLETE_IDS = {"CO_360:0000003", "CO_360:0000007", "CO_360:0000011", "CO_360:0000015",
                "CO_360:0000019", "CO_360:0000023", "CO_360:0000027", "CO_360:0000031",
                "CO_360:0000039", "CO_360:0000143"}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


class Expand006Tests(unittest.TestCase):
    def setUp(self):
        self.base = PHENO / "crops" / PACK / "0.1.0"
        self.man = load(self.base / "manifest.json")
        self.recs = [load(self.base / rel) for rel in self.man["record_files"]]

    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), {PACK})
        self.assertEqual(len(self.man["record_files"]), 64)
        suffixes = sorted(int(r["id"].split("-")[-1]) for r in self.recs)
        self.assertEqual(suffixes, list(range(1, 65)))
        slugs = {r["local_code"][:-len("-trait")] for r in self.recs if r["kind"] == "trait"}
        self.assertEqual(len(slugs), 16)
        self.assertEqual(baseline["crops"][PACK]["after_traits"], 16)
        self.assertEqual(baseline["crops"][PACK]["after_records"], 64)
        self.assertEqual(len([r for r in self.recs if is_new(r) and r["kind"] == "trait"]), 12)
        rep = load(self.base / "report.json")
        self.assertEqual(rep["records_candidate"], 64)
        locks = load(self.base / "record-locks.sha256.json")["files"]
        for rel in self.man["record_files"]:
            expect = hashlib.sha256((self.base / rel).read_bytes()).hexdigest()
            self.assertEqual(locks[rel], expect, rel)

    def test_v1_identity_vs_wave4_and_no_duplicates(self):
        w4 = load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]
        v1_ids = {(x["record_id"], x["version"]) for x in w4 if x["pack"] == PACK}
        live_v1 = {(r["id"], r["version"]) for r in self.recs if int(r["id"].split("-")[-1]) <= 16}
        self.assertEqual(live_v1, v1_ids)
        codes = [r["local_code"] for r in self.recs]
        self.assertEqual(len(codes), len(set(codes)))
        w4_codes = {x["local_code"] for x in w4 if x["pack"] == PACK}
        new_codes = {r["local_code"] for r in self.recs if is_new(r)}
        self.assertTrue(new_codes.isdisjoint(w4_codes))

    def test_preexisting_content_unchanged(self):
        for rel, expect in PREEXISTING_LOCKS.items():
            got = hashlib.sha256((self.base / rel).read_bytes()).hexdigest()
            self.assertEqual(got, expect, f"{rel} pre-existing record changed")

    def test_no_obsolete_variables_encoded(self):
        for r in self.recs:
            if not is_new(r):
                continue
            loc = r["provenance"]["evidence_locator"]
            for oid in OBSOLETE_IDS:
                self.assertNotIn(oid, loc, r["local_code"])
            self.assertNotIn("OBSOLETE", r["label"], r["local_code"])
            self.assertNotIn("OBSOLETE", r["definition"], r["local_code"])

    def test_new_records_sound(self):
        by_key = {(r["id"], r["version"]): r for r in self.recs}
        srcs = {}
        for rel in self.man["source_files"]:
            s = load(self.base / rel)
            srcs[s["id"]] = s
        for r in self.recs:
            if not is_new(r):
                continue
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
            self.assertEqual(len(r["source_ids"]), 1, r["local_code"])
            src = srcs[r["source_ids"][0]]
            self.assertEqual(src["licence_status"], "unverified", r["local_code"])
            self.assertFalse(src["redistribution_allowed"], r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn("sha256", loc, r["local_code"])
            self.assertIn(SK_SHA, loc, r["local_code"])
            self.assertRegex(loc, r"CO_360:\d{6}", r["local_code"])
            if r["kind"] == "variable":
                for f in ("trait_ref", "method_ref", "scale_ref"):
                    self.assertIn((r["details"][f]["id"], r["details"][f]["version"]), by_key, r["local_code"])
            if r["kind"] == "scale":
                d = r["details"]
                if d["scale_type"] in ("ordinal", "nominal"):
                    self.assertTrue((d.get("value_domain") or {}).get("allowed_values"), r["local_code"])
                if d["scale_type"] in ("integer", "continuous"):
                    self.assertTrue(d.get("unit"), r["local_code"])


if __name__ == "__main__":
    unittest.main()
