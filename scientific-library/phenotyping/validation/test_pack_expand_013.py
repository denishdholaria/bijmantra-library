#!/usr/bin/env python3
"""PACK-EXPAND-013 regression tests: cassava Fukuda completion integrity.

Offline/deterministic: pre-existing records unchanged in content (lock
hashes at start commit 38153b6 embedded); every pre-Wave-13 trait record is
in the Wave-4 matrix, a version-2 chain record, or a post-Wave-4 addition;
new records (PACK-EXPAND-013 marker) continue the ID sequence at suffix
44+; locators carry Fukuda descriptor tokens + the SHA-256 recomputed from
the CassavaBase open copy (identical file to the CGSpace Limited-Access
pack source). No approvals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-013"
EXPECTED = (6, 75, 16, 18, 51)  # new traits, after_records, slugs, trait_records, before_records
FUK_SHA = "314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1"
KEY_SHA = "f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759"
PREEXISTING_LOCKS = {
    "cassava": {
        "records/01-storage-root-dry-matter-pct-2010-trait-v2.json": "3977a0307a577a5d0f51022c84ae7b192ce05486fa0bff716a809f1f1754e484",
        "records/01-storage-root-dry-matter-pct-2010-trait.json": "8bc8004248d7782d78f5e4a8f33f455e26ac18e14d2447df5a4815e9fca69d92",
        "records/02-storage-root-dry-matter-pct-2010-method-v2.json": "73b9739a5ab2507dc970780b48741201efd0af6c7439e70bbc67581f2b26405f",
        "records/02-storage-root-dry-matter-pct-2010-method.json": "ac419063e3da87f1c4a52293ff1c9265d484fef4404438d43a150c4b6ff4c12f",
        "records/03-storage-root-dry-matter-pct-2010-scale-v2.json": "9b6d78772678c41fef97025f1f6310e2817455f6ebb32c77f39f1c1ef2639a5e",
        "records/03-storage-root-dry-matter-pct-2010-scale.json": "7ee605bcad8a50379b62e28f90e189626f702c44de1f7554ecb9074396ac67af",
        "records/04-storage-root-dry-matter-pct-2010-variable-v2.json": "6e51d2699a5cb44237cadfb9d5801bc9522e1c1fdf09dabcfc205abc5f75bbd5",
        "records/04-storage-root-dry-matter-pct-2010-variable.json": "ad1e4db2e34564d3d32c467ea531ef93d889ffac75ce9ebc13c84c7a46fa681a",
        "records/05-fresh-storage-root-weight-per-plant-2010-trait.json": "168aa79d8fbec14cdfe83a055908d4d78978332f9bf45852a932e1e286edd496",
        "records/06-fresh-storage-root-weight-per-plant-2010-method.json": "0eec65076af5c4c39d5633cd03fe92e16b51d493ccc7cb67e799c07f7b379b0c",
        "records/07-fresh-storage-root-weight-per-plant-2010-scale.json": "4548d5efc3de013636d7fa4511f02cf9cbdfe15cc52d13203239913b28ef00c7",
        "records/08-fresh-storage-root-weight-per-plant-2010-variable.json": "02751a245ed46471f7df4b7899e22bd5da43c59debd94e6a53fc24f194bf33ce",
        "records/09-harvest-index-2010-trait-v2.json": "6dc9e981726adcd786915df0af9753b9d1dff9f6d317693d137944b13e4917c9",
        "records/09-harvest-index-2010-trait.json": "ee18e1fb3b7871b3fd5af753d6f3c11aad7d66bdacd36e3e661b42f5a415fd8a",
        "records/10-harvest-index-2010-method-v2.json": "0c9be577a0ce81345ef156f29e205e8f28f6843c5fda1aedc8afe6ddcd679c22",
        "records/10-harvest-index-2010-method.json": "983bb6597402aa2bd52f59a25c019a2a0363c1bd74a20192a2a29074e592702d",
        "records/11-harvest-index-2010-scale-v2.json": "1ad6cc4ce1c1a1e9eedc8bfe3c9569573245deca78dc2008178490c0c111ac17",
        "records/11-harvest-index-2010-scale.json": "b13b67fe617c2d05f9738af11b9e0a1c0d1cc61bdadb58138c90bca10d72f53a",
        "records/12-harvest-index-2010-variable-v2.json": "2f514bec28cc87eb38efc0e465fb87ad2748fdb7a8a963be8fecf3edb0380fbb",
        "records/12-harvest-index-2010-variable.json": "273f943fcafc44f6e817dee7e070d65507b7242d7d10bf613398955338360b3f",
        "records/13-hcn-class-2010-trait.json": "7382af8f452a2a7eb58dfa008b50041cffe17ea9b996723a2b9faf5471736fc7",
        "records/14-hcn-class-2010-method.json": "364b4cb4244e3e783e90b2c29e3f3c2bd1bdef6ed8f69bba26760b6a0fad7604",
        "records/15-hcn-class-2010-scale.json": "d6c6fc0931ba9d8130f1ea4f3e7b837daac33329916459683b2cec8994c51dfe",
        "records/16-hcn-class-2010-variable.json": "7301179f77321d5bbfe3a28f1c2fbff11eaa890df796b12e0dd92a9c34916c5c",
        "records/17-aboveground-fresh-biomass-per-plant-trait.json": "0f5c3070a28f924f4db907c6a030e8d08bce1f4e25aac3bc76b0a3db1e014015",
        "records/18-aboveground-fresh-biomass-per-plant-method.json": "25da8236faef618fb9cccaef3b4bfd0b3cc1296e8b54809de8445ba5c74db9b8",
        "records/19-aboveground-fresh-biomass-per-plant-scale.json": "1914ddd3daae1d9259a2d609306b3c8e47029e14b84d175781d5b087e96d1c5b",
        "records/20-aboveground-fresh-biomass-per-plant-variable.json": "cb5a85d1c10b9e9189f40be44718dcee6dc319b8a39f63e3547bf8e5c152eef3",
        "records/21-harvest-index-2010-derivation.json": "d027dd6b17a9d2d4bb8c1855d69962b88fd849ccdef6308c2c84a3f8f4cd497f",
        "records/22-leaf-retention-fukuda2010-trait.json": "aa6d21733cfeb583bf603f8b4259961d6b2cba91ba888fe0bc40fe476f17d43d",
        "records/23-leaf-retention-fukuda2010-method.json": "768ea5744cc89ac519ec5a972c8131a02c79c98e0f7022f829065c2ace00f408",
        "records/24-leaf-retention-fukuda2010-scale.json": "0d55252db4e25431bd6ef7d73cfecb34196d266df804e7bcfbf55ed06ea2a4ac",
        "records/25-leaf-retention-fukuda2010-variable.json": "10c651a404e346a8047a4da1eae5256b4135c63580cf9da17552de4fcc29638d",
        "records/26-plant-height-at-harvest-fukuda2010-trait.json": "7f41587a396cf8e9d313e44c491bf116974df3dbed5592684373a727a9f2326a",
        "records/27-plant-height-at-harvest-fukuda2010-method.json": "1ebf699040069a896afcad89e5c3d5cf5b7d6fef9e04aca89970c7808f7a758f",
        "records/28-plant-height-at-harvest-fukuda2010-scale.json": "c903113a4be033b8d31650f009fbd1094c57d95c68c56251379cb8f41946fe2e",
        "records/29-plant-height-at-harvest-fukuda2010-variable.json": "99eade1dfeb7f16f78280451c4d31160b2f7d78f0ecca09a7dafe4d1914328cd",
        "records/30-height-to-first-branching-fukuda2010-trait.json": "dd6965a5d5f43e7c7456fcaa0a869c69a6823c7959dcf0cfe4ad78f44c8de555",
        "records/31-height-to-first-branching-fukuda2010-method.json": "b7789dc0511a60a9ace91368d071b3a3bee9cba8bdf41f627fff844db791473e",
        "records/32-height-to-first-branching-fukuda2010-scale.json": "d9321e9a614bcb005db9dba758465c2ebf1e0138c87e1a5634c4a2ad209893b9",
        "records/33-height-to-first-branching-fukuda2010-variable.json": "fbef3728cc4fac557e704ce72c583bb671451542e343b16a5e5f95000b4c9320",
        "records/34-specific-gravity-fukuda2010-trait.json": "941522308294418ac2db72ced886477324515c64755a22e6d5251d76405a1858",
        "records/35-specific-gravity-fukuda2010-method.json": "67b55e3fc5f81ef6abe832417b36d3382d39fc5677fdef9d7ea35c689a6a8a8e",
        "records/36-specific-gravity-fukuda2010-scale.json": "8c68b9dad041902e45acbca86dd6bb356b3db65ace37b4f17a0c8ea92c623d90",
        "records/37-specific-gravity-fukuda2010-variable.json": "1af3166246df13483131c865fd35a089d2edc54576934c858ab780ef2ea49c3f",
        "records/38-starch-content-fukuda2010-trait.json": "b5cc187c1710737fd9335475cd52c6b393494ce662a81b1ae99b2920f2c2b7eb",
        "records/39-starch-content-fukuda2010-method.json": "e9940ab778fe121e3952ebac34238da24c15a738ed0392fa22d122e0b90d1d1d",
        "records/40-starch-content-fukuda2010-scale.json": "df75b0e95c2e321246009999adece67487c137d1576ff90b9d745174f4995d2f",
        "records/41-starch-content-fukuda2010-variable.json": "342bb2e69b96e40082090714ec61fa1b4c43068fc566361dd5665950aaad04ab",
        "records/42-storage-root-dry-matter-pct-fukuda2010-derivation.json": "77be2de4827079be82256202310124e30f86ad53eb19bddb754d9bf67842e9b2",
        "records/43-starch-content-fukuda2010-derivation.json": "4bf762513d56921d0575474df316a8828db6943729e0444c0f8a18ca69f1ca44",
    },
}
MARKER = "PACK-EXPAND-013"
BASE = PHENO / "crops/cassava/0.1.0"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


class Expand013Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        n_new, n_files, n_slugs, n_trait_recs, n_before = EXPECTED
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(baseline["crops"]["cassava"]["after_records"], n_files)
        self.assertEqual(baseline["crops"]["cassava"]["before_records"], n_before)
        man = load(BASE / "manifest.json")
        self.assertEqual(len(man["record_files"]), n_files)
        self.assertEqual(len(man["source_files"]), 2)
        recs = [load(BASE / rel) for rel in man["record_files"]]
        slugs = {r["local_code"].removesuffix("-trait") for r in recs if r["kind"] == "trait"}
        self.assertEqual(len(slugs), n_slugs)
        self.assertEqual(sum(1 for r in recs if r["kind"] == "trait"), n_trait_recs)
        new_recs = [r for r in recs if is_new(r)]
        old_recs = [r for r in recs if not is_new(r)]
        self.assertEqual(len(old_recs), n_before)
        self.assertEqual(len([r for r in new_recs if r["kind"] == "trait"]), n_new)
        new_suffixes = sorted(int(r["id"].split("-")[-1]) for r in new_recs)
        self.assertEqual(new_suffixes, list(range(44, 44 + 4 * n_new)))
        self.assertTrue({r["local_code"] for r in new_recs}.isdisjoint({r["local_code"] for r in old_recs}))
        rep = load(BASE / "report.json")
        self.assertEqual(rep["records_candidate"], n_files)
        locks = load(BASE / "record-locks.sha256.json")["files"]
        for rel in man["record_files"]:
            expect = hashlib.sha256((BASE / rel).read_bytes()).hexdigest()
            self.assertEqual(locks[rel], expect, rel)

    def test_prewave13_traits_known(self):
        w4 = load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]
        w4_ids = {(x["record_id"], x["version"]) for x in w4 if x["pack"] == "cassava"}
        man = load(BASE / "manifest.json")
        recs = [load(BASE / rel) for rel in man["record_files"]]
        for r in recs:
            if r["kind"] == "trait" and not is_new(r):
                suffix = int(r["id"].split("-")[-1])
                self.assertTrue((r["id"], r["version"]) in w4_ids or suffix > 16 or r["version"] == 2,
                                r["local_code"])

    def test_preexisting_content_unchanged(self):
        for rel, expect in PREEXISTING_LOCKS["cassava"].items():
            got = hashlib.sha256((BASE / rel).read_bytes()).hexdigest()
            self.assertEqual(got, expect, f"cassava/{rel} pre-existing record changed")

    def test_new_records_sound(self):
        man = load(BASE / "manifest.json")
        src_fukuda = load(BASE / man["source_files"][1])
        self.assertIn(KEY_SHA, load(BASE / man["source_files"][0]).get("evidence_locator", ""))
        recs = [load(BASE / rel) for rel in man["record_files"]]
        by_key = {(r["id"], r["version"]): r for r in recs}
        for r in recs:
            if not is_new(r):
                continue
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
            self.assertEqual(r["source_ids"], [src_fukuda["id"]], r["local_code"])
            self.assertEqual(src_fukuda["licence_status"], "unverified", r["local_code"])
            self.assertFalse(src_fukuda["redistribution_allowed"], r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(FUK_SHA, loc, r["local_code"])
            self.assertIn("CassavaBase", loc, r["local_code"])
            self.assertRegex(loc, r"descriptor \d", r["local_code"])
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
