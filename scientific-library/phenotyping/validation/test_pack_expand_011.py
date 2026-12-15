#!/usr/bin/env python3
"""PACK-EXPAND-011 regression tests: barley full-manual completion integrity.

Offline/deterministic: pre-existing records unchanged in content (lock
hashes at start commit 7d5441f embedded); every pre-Wave-11 trait record is
in the Wave-4 matrix or a Wave-3 addition (suffix > 16); new records
(PACK-EXPAND-011 marker) continue the pack ID sequence at suffix 37+;
locators carry descriptor 7.x tokens + the 1994 manual SHA-256 computed on
re-fetch; barley gained exactly one new source (IPGRI 1994 manual) and the
heading-time unresolved item is resolved. No approvals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-011"
EXPECTED = (7, 64, 16, 16, 36)  # new traits, after_records, slugs, trait_records, before_records
BA_SHA = "c921fa2d25e4d1be3f98d8afd4aff40b1e6530427ba89619b7cfc24d68fa9b65"
KEY_SHA = "ff632a9cafda895eb7d71ca0e7c10323a2af7300ec5b0ba9366291ad2c0ab8ee"
PREEXISTING_LOCKS = {
    "barley": {
        "records/01-growth-class-2009-trait.json": "080779b64d9b0acce800d39553b7fdfc8d934f2f7ea8c434cb2bf9322cffd040",
        "records/02-growth-class-2009-method.json": "0320ce87f762e1effd2e2936136959c336247b1ad8a2a0dc33226fc9d925754b",
        "records/03-growth-class-2009-scale.json": "57dfc213c5eb5d4e1ab3bcaa5dbf3b13de06558c48066242802ec1dafcf19490",
        "records/04-growth-class-2009-variable.json": "67e1fa079806e22180e3030c78cff155b93e4a9c01c77fa61cc575d653df9434",
        "records/05-plant-height-2009-trait.json": "647332172fe5de2db2894fc40f43c239c3633cc6340e40670fce474442b175ef",
        "records/06-plant-height-2009-method.json": "8e2f6bba88f1bc80ca0ed24dfb0194e0b2425396180bfe9474eb5e536e8c7270",
        "records/07-plant-height-2009-scale.json": "8183f87a0358031c6c3c8d4243b865e99bfd968bd0d8f8f8db73b70c49d3fec1",
        "records/08-plant-height-2009-variable.json": "2360bc898a5ed7f69db3568875e0a0566a2e955baef17d7bb288832920153b1c",
        "records/09-row-number-2009-trait.json": "8c009f7727815fb623625ba9dba370e843b9783399bc01f0fce2feab1980715f",
        "records/10-row-number-2009-method.json": "8c46a6ce20f8ffe73c17d4e1cf98e8c6af6aca728b9dc064cfea71e98eab843b",
        "records/11-row-number-2009-scale.json": "8cba46cf0b56575762bfc900c28ed9c3d7fd1b30347df67361eda1c6b0fbde11",
        "records/12-row-number-2009-variable.json": "9f7245308e0e9be62f9b18eecf94a3f61afbf37e0bcd247ecabb896525da9c27",
        "records/13-kernel-covering-2009-trait.json": "0e9aa2b2fb0696a618c943b3931593173011bc49cfa705f25a25554f33d6f301",
        "records/14-kernel-covering-2009-method.json": "043880ee8c9c2c13f9d86a4d760c388c6b0be5d2409dce27135fec0defac5ffa",
        "records/15-kernel-covering-2009-scale.json": "d60b9395c44bfa23c9b1663cd70a58120d4bf09a96b509c973c715f1ba915a3d",
        "records/16-kernel-covering-2009-variable.json": "cc69db629a0e9cf2e35550b026d8eb46c825944861c03cd3d8e6d75fc747e9a7",
        "records/17-lemma-awn-hood-2009-trait.json": "5583458812551e1435a0588fa5efd6113895c1112978d4333a2a24244ed53ac0",
        "records/18-lemma-awn-hood-2009-method.json": "975f14c4849a47008fac4fa5c81fff0c62b64236f68b424b06f215a2ededf434",
        "records/19-lemma-awn-hood-2009-scale.json": "b8e4204df79d1507638a30802094bf0787d606f266bd30d16093f7abd1500e49",
        "records/20-lemma-awn-hood-2009-variable.json": "ede568b6be1597e208372595a71de7bb5ea343853dc2b183fef5b8400adc0822",
        "records/21-lemma-awn-barbs-2009-trait.json": "a93b116fb84bb535e6677e95dd2e07b614347f36e330f9fcad160951b21799d0",
        "records/22-lemma-awn-barbs-2009-method.json": "10d4cb684c676030fe8f7bee34f99f63caa3c489da36f87b0306655552a0956c",
        "records/23-lemma-awn-barbs-2009-scale.json": "ec8433e361d148762bd82b1a08961797627290cfcb54cdefaaa1f6d8264a7822",
        "records/24-lemma-awn-barbs-2009-variable.json": "1e06de6d94d0209407dd4c5f845e259dfbc4ee6162545d457c34f7e459d711b5",
        "records/25-rachilla-hair-length-2009-trait.json": "b5760a37c838747e283c1cf04454a8b2349c1bdb6583f61c4b54bad5df16898a",
        "records/26-rachilla-hair-length-2009-method.json": "253bc0f3ac8f80173459d72de014b3ad65921f531958339b5fab03ed2ac9afdb",
        "records/27-rachilla-hair-length-2009-scale.json": "dc6e1413320ba3677cb2556b9e6049d78784352f3196b53edb7b1944664dec79",
        "records/28-rachilla-hair-length-2009-variable.json": "73d3d9b93067e326bc4d60eb82482c8dab69c5520ac3a3902474614858487599",
        "records/29-lemma-colour-2009-trait.json": "08b86f8d8665c885575eed4bd4ac59645aa078a163032126a8bacdd58a84a829",
        "records/30-lemma-colour-2009-method.json": "d48abaebf320af54751185f690b4cb76fdcbd429561ce80c51767fdc1c0081d9",
        "records/31-lemma-colour-2009-scale.json": "06b8f26a5f06d5ce9aa6ec7cd3ba6a567ab1683f12fa93da624bfb2eb91f62f0",
        "records/32-lemma-colour-2009-variable.json": "c1983bd1d6417c7d532ecf92b234f00a696d7397348aa0ec733dfe7b4d5e8581",
        "records/33-aleurone-colour-2009-trait.json": "7a4ef4f076a4b58509d5f3748f8341ff3f31d879f3e3fb5c42665a6e67bd9956",
        "records/34-aleurone-colour-2009-method.json": "682cfdbec83d024fe9ccfde6ffc56a34fbde358f8cb43f5942f9f5f8cd9851a6",
        "records/35-aleurone-colour-2009-scale.json": "865227eb5002aeb0ef363e5345eec05132a6ab2b0f11d27fd04adc2eb8a2f5af",
        "records/36-aleurone-colour-2009-variable.json": "74793f2d5d3fd122eefe71f7f3f0b276083148b5b257486454932b2aa394044e",
    },
}
MARKER = "PACK-EXPAND-011"
BASE = PHENO / "crops/barley/0.1.0"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


class Expand011Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        n_new, n_files, n_slugs, n_trait_recs, n_before = EXPECTED
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(baseline["crops"]["barley"]["after_records"], n_files)
        self.assertEqual(baseline["crops"]["barley"]["before_records"], n_before)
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
        self.assertEqual(new_suffixes, list(range(37, 37 + 4 * n_new)))
        self.assertTrue({r["local_code"] for r in new_recs}.isdisjoint({r["local_code"] for r in old_recs}))
        rep = load(BASE / "report.json")
        self.assertEqual(rep["records_candidate"], n_files)
        self.assertFalse(any("Heading-time descriptor is not in the key booklet" in u
                             for u in rep.get("unresolved") or []))
        locks = load(BASE / "record-locks.sha256.json")["files"]
        for rel in man["record_files"]:
            expect = hashlib.sha256((BASE / rel).read_bytes()).hexdigest()
            self.assertEqual(locks[rel], expect, rel)

    def test_prewave11_traits_in_wave4_or_wave3(self):
        w4 = load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]
        w4_ids = {(x["record_id"], x["version"]) for x in w4 if x["pack"] == "barley"}
        man = load(BASE / "manifest.json")
        recs = [load(BASE / rel) for rel in man["record_files"]]
        for r in recs:
            if r["kind"] == "trait" and not is_new(r):
                suffix = int(r["id"].split("-")[-1])
                self.assertTrue((r["id"], r["version"]) in w4_ids or suffix > 16, r["local_code"])

    def test_preexisting_content_unchanged(self):
        for rel, expect in PREEXISTING_LOCKS["barley"].items():
            got = hashlib.sha256((BASE / rel).read_bytes()).hexdigest()
            self.assertEqual(got, expect, f"barley/{rel} pre-existing record changed")

    def test_new_records_sound_and_new_source(self):
        man = load(BASE / "manifest.json")
        src_new = load(BASE / man["source_files"][-1])
        self.assertIn("Descriptors for barley", src_new["title"])
        self.assertEqual(src_new.get("sha256"), BA_SHA)
        self.assertEqual(src_new["licence_status"], "unverified")
        self.assertFalse(src_new["redistribution_allowed"])
        src_key = load(BASE / man["source_files"][0])
        self.assertIn(KEY_SHA, src_key.get("evidence_locator", ""))
        recs = [load(BASE / rel) for rel in man["record_files"]]
        by_key = {(r["id"], r["version"]): r for r in recs}
        for r in recs:
            if not is_new(r):
                continue
            self.assertEqual(r["status"], "candidate", r["local_code"])
            self.assertNotIn("review", r, r["local_code"])
            self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
            self.assertEqual(r["source_ids"], [src_new["id"]], r["local_code"])
            loc = r["provenance"]["evidence_locator"]
            self.assertIn(BA_SHA, loc, r["local_code"])
            self.assertRegex(loc, r"descriptor 7\.\d", r["local_code"])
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
