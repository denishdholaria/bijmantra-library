#!/usr/bin/env python3
"""PACK-EXPAND-003 regression tests: cereals MVP expansion integrity.

Offline/deterministic: v1 records (Wave-4 matrix ids 1-16 per pack) unchanged
in identity AND content (lock hashes at start commit ea98c09 embedded);
new records continue ID sequences without duplicates; refs resolve;
locators carry descriptor/characteristic tokens + source SHAs; no approvals.
Barley is bounded by its key booklet at 9 traits (4 v1 + 5 new); oat and
quinoa reach 16 traits.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-003"
# pack -> (new traits, total records, distinct trait slugs after)
EXPECTED = {"barley": (5, 36, 9), "oat": (12, 64, 16), "quinoa": (12, 64, 16)}
EXPECTED_SHA = {
    "barley": "ff632a9cafda895eb7d71ca0e7c10323a2af7300ec5b0ba9366291ad2c0ab8ee",
    "oat": "6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4",
    "quinoa": "ec435f5a979446a68b014d76b77caaf3fa9ea1b29a44e57f977a0ac85d185f2d",
}
# Lock hashes of every pre-existing (v1) record file at start commit ea98c09.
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
    },
    "oat": {
        "records/01-time-of-panicle-emergence-upov20-trait.json": "9233f9673459d51b8a9f15a50ccb4ab927fd17406d1731efd53b1a4f68d1c99a",
        "records/02-time-of-panicle-emergence-upov20-method.json": "5a7675e650e464037b29d36144bc96166bbdd3aa9d5c03358eb7284534c04e94",
        "records/03-time-of-panicle-emergence-upov20-scale.json": "176473f3db16122a23f347a5b6ae4b9ffa71a0556b7c810baa15d37a41629f91",
        "records/04-time-of-panicle-emergence-upov20-variable.json": "0723317cb62daea49a6d7adabc482d4a505d0d03c4a4b6de7117634448fb6708",
        "records/05-plant-length-upov20-trait.json": "f1a926f85638f67083838e1f043357e637b456b1b7fc6c5f82fbab160e45503d",
        "records/06-plant-length-upov20-method.json": "97351c10e49fd7fac02fffa973e02ff4e4cdd90d8d7408ab89b0105ed251f340",
        "records/07-plant-length-upov20-scale.json": "dc6859ef31d1e02fceabc3f1ae6b57dcba580b55e5b75a94daa12abd53220bac",
        "records/08-plant-length-upov20-variable.json": "e4b2860285a2e4cff939bc535a04c08a4675da732da65c5708723c22518e11bb",
        "records/09-panicle-length-upov20-trait.json": "c65e68be7ecc102811004e07b0936c2ccfc6e210d1f1ba89bef2fa47b095da16",
        "records/10-panicle-length-upov20-method.json": "93ef4c9220eb1a5af99050a4beaea80885528275f17247c5ecc453fada15041c",
        "records/11-panicle-length-upov20-scale.json": "d871143f30c25e4f53ba7ada57f472738d9e963bc2814d704453ae2154047040",
        "records/12-panicle-length-upov20-variable.json": "56f7eecc481a0d2c1333a2f84aaff8b4d5e1965d13fa1efe6b13cab82dd4f378",
        "records/13-grain-husk-upov20-trait.json": "d5276419b3250d93dedd95fa4a1dcc9825a823aec3136ecd5062c6faeb81bef5",
        "records/14-grain-husk-upov20-method.json": "2711c6377b62bbed77e2f9dd57c231dd2514d4efbab09dcf325c3042f32b54d4",
        "records/15-grain-husk-upov20-scale.json": "ce6ec2bef6c4f572088174285aa74a5d16c910b117000ad413d3a45575ef4144",
        "records/16-grain-husk-upov20-variable.json": "209aa2041020c573f747d7b347bf999835b77909674b4ee4490cc27958f47127",
    },
    "quinoa": {
        "records/01-plant-height-2010-trait.json": "c11138c6263bb3da57bca41a666e86403fe41ff18445ac5eb063cd1110222a77",
        "records/02-plant-height-2010-method.json": "b4a7aee54a566892fcbde5622cd9388a842998ebe5fbca041bb1a295da459cc5",
        "records/03-plant-height-2010-scale.json": "7d62db919d1a1165a2372030f6bdb6cc9592580025b6d525c9c65aa825ada673",
        "records/04-plant-height-2010-variable.json": "9c9a39c9d04341ac32cd0e96db3dc4611b9ec22aa2c9a578e0558354d02ce3e8",
        "records/05-grain-width-2010-trait.json": "595bf30b8a76dd83dbd07463fe4faac49143832ce98868c3a51823d8febbaa63",
        "records/06-grain-width-2010-method.json": "b00e3d75dbd87b6c669f2e610869664a2e255d4b7f0d4ef3eb5ed101865b4038",
        "records/07-grain-width-2010-scale.json": "6a92728cb0375bcfc2feba1062b0c528bd0179a75bd9eac379f0eec1308813fd",
        "records/08-grain-width-2010-variable.json": "ff79f91e5be5923810e36825b32bc9bf0b9218731fdc1ebaea33257ce0a7b7df",
        "records/09-thousand-grain-weight-2010-trait.json": "dc8af4dc4f0c3c9790dcbd79cf31c944f38c073b9257080d3b8d8cc16466c4f8",
        "records/10-thousand-grain-weight-2010-method.json": "b4dffd64181aa9460a42fe9b73733eecd5b31da916df2dde2f599f8eb50f33e2",
        "records/11-thousand-grain-weight-2010-scale.json": "5dff296a321c36233cac806a987a0be112775461cff2136556cb2823d45f39ab",
        "records/12-thousand-grain-weight-2010-variable.json": "9c5e44bf733a0b119987b15ed87d2c33529f881c118da2275cc0b40bfc9dff6e",
        "records/13-seed-yield-per-plant-2010-trait.json": "1622bf659d21a6c44a3a4ff08d436d9682e4aaa4f14b159d18505fb701113234",
        "records/14-seed-yield-per-plant-2010-method.json": "57bef61371090223594744a8e492c8fa3745c5604ec4d6158929c8a38b413e11",
        "records/15-seed-yield-per-plant-2010-scale.json": "65ae782966a327b8c98b7c581588442a83471fc27c53e9e733eb8f22b9a89b57",
        "records/16-seed-yield-per-plant-2010-variable.json": "c2e54a4002aea994e6d05b2615aa8af03f9232d2c9d842299e1a2d2dd42cfd88",
    },
}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


class Expand003Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        for pack, (n_new, n_records, n_traits) in EXPECTED.items():
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            # Wave-11/021 scoping: barley later gained full-manual traits
            # (suffix >36); quinoa later gained evaluation/stress
            # descriptors (suffix >64) and oat later gained remaining
            # TG/20/11 primary-grain traits (suffix >64); era-003
            # assertions scope to those cutoffs.
            cutoff = {"barley": 36, "quinoa": 64, "oat": 64}.get(pack)
            era = [
                r for r in recs
                if cutoff is None or int(r["id"].split("-")[-1]) <= cutoff
            ]
            self.assertEqual(len(era), n_records, pack)
            suffixes = sorted(int(r["id"].split("-")[-1]) for r in era)
            self.assertEqual(suffixes, list(range(1, n_records + 1)), pack)
            slugs = {r["local_code"][:-len("-trait")] for r in era if r["kind"] == "trait"}
            self.assertEqual(len(slugs), n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_traits"], n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_records"], n_records, pack)
            rep = load(base / "report.json")
            self.assertEqual(rep["records_candidate"], len(man["record_files"]), pack)
            locks = load(base / "record-locks.sha256.json")["files"]
            for rel in man["record_files"]:
                expect = hashlib.sha256((base / rel).read_bytes()).hexdigest()
                self.assertEqual(locks[rel], expect, rel)

    def test_v1_identity_vs_wave4_and_no_duplicates(self):
        w4 = load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]
        for pack in EXPECTED:
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            v1_ids = {(x["record_id"], x["version"]) for x in w4 if x["pack"] == pack}
            live_v1 = {(r["id"], r["version"]) for r in recs if int(r["id"].split("-")[-1]) <= 16}
            self.assertEqual(live_v1, v1_ids, pack)
            codes = [r["local_code"] for r in recs]
            self.assertEqual(len(codes), len(set(codes)), pack)
            w4_codes = {x["local_code"] for x in w4 if x["pack"] == pack}
            new_codes = {r["local_code"] for r in recs if int(r["id"].split("-")[-1]) > 16}
            self.assertTrue(new_codes.isdisjoint(w4_codes), pack)

    def test_preexisting_content_unchanged(self):
        for pack, files in PREEXISTING_LOCKS.items():
            base = PHENO / "crops" / pack / "0.1.0"
            for rel, expect in files.items():
                got = hashlib.sha256((base / rel).read_bytes()).hexdigest()
                self.assertEqual(got, expect, f"{pack}/{rel} pre-existing record changed")

    def test_new_records_sound(self):
        for pack in EXPECTED:
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            by_key = {(r["id"], r["version"]): r for r in recs}
            srcs = {}
            for rel in man["source_files"]:
                s = load(base / rel)
                srcs[s["id"]] = s
            for r in recs:
                if int(r["id"].split("-")[-1]) <= 16:
                    continue
                if pack == "barley" and int(r["id"].split("-")[-1]) > 36:
                    continue  # Wave-11 manual records; covered by test_pack_expand_011
                self.assertEqual(r["status"], "candidate", r["local_code"])
                self.assertNotIn("review", r, r["local_code"])
                self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
                self.assertEqual(len(r["source_ids"]), 1, r["local_code"])
                src = srcs[r["source_ids"][0]]
                self.assertEqual(src["licence_status"], "unverified", r["local_code"])
                self.assertFalse(src["redistribution_allowed"], r["local_code"])
                loc = r["provenance"]["evidence_locator"]
                self.assertIn("sha256", loc, r["local_code"])
                self.assertIn(EXPECTED_SHA[pack], loc, r["local_code"])
                if pack == "barley":
                    self.assertIn("7.", loc, r["local_code"])  # descriptor token
                if pack == "oat":
                    self.assertRegex(loc, r"characteristic \d+", r["local_code"])
                if pack == "quinoa":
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

    def test_barley_booklet_slugs_retained(self):
        # Superseded bound (PACK-EXPAND-011, 2026-12-15): the key booklet's
        # 9 slugs must be retained, and heading time is now sourced from the
        # full IPGRI 1994 manual (descriptor 7.2.2) — no invented trait.
        base = PHENO / "crops" / "barley" / "0.1.0"
        man = load(base / "manifest.json")
        recs = [load(base / rel) for rel in man["record_files"]]
        slugs = {r["local_code"][:-len("-trait")] for r in recs if r["kind"] == "trait"}
        booklet = {"growth-class-2009", "plant-height-2009", "row-number-2009",
                   "kernel-covering-2009", "lemma-awn-hood-2009", "lemma-awn-barbs-2009",
                   "rachilla-hair-length-2009", "lemma-colour-2009", "aleurone-colour-2009"}
        self.assertTrue(booklet.issubset(slugs))
        self.assertIn("days-to-flowering-1994", slugs)

    def test_oat_grouped_scales_not_numeric(self):
        # UPOV grouped characteristics must stay grouped (ordinal/nominal
        # allowed_values), never silently converted to cm/days units.
        base = PHENO / "crops" / "oat" / "0.1.0"
        man = load(base / "manifest.json")
        recs = [load(base / rel) for rel in man["record_files"]]
        for r in recs:
            if int(r["id"].split("-")[-1]) <= 16 or r["kind"] != "scale":
                continue
            d = r["details"]
            self.assertIn(d["scale_type"], ("ordinal", "nominal"), r["local_code"])
            self.assertNotIn(d.get("unit"), ("cm", "days"), r["local_code"])


if __name__ == "__main__":
    unittest.main()
