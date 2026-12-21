#!/usr/bin/env python3
"""PACK-EXPAND-002 regression tests: roots & tubers expansion integrity.

Offline/deterministic: v1 records (Wave-4 matrix ids 1-16 per pack) unchanged
in identity AND content (lock hashes at start commit 7cbf7e8 embedded below);
cassava pre-existing Batch-M records (HI v2, aboveground set, HI derivation)
likewise content-locked. New records continue ID sequences; potato stem-
pigmentation v2 and cassava DM% v2 reuse v1 IDs at version 2 with
predecessor links. SG derivation arithmetic evaluated deterministically.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-002"
# pack -> (new trait concepts, total record files, max ID suffix, distinct trait slugs)
EXPECTED = {"sweetpotato": (12, 64, 64, 16), "potato": (12, 68, 64, 16),
            "yam": (12, 64, 64, 16), "cassava": (5, 51, 43, 10)}
SP_SHA = "89df4cf4fcc14620ffb197775f91dea5bb9e6df54a54c09a6b20b2a45e2e0a52"
PO_SHA = "fa60475b612ac9b507acf84e7bd638c9f0d57023398f224975f45a0931940975"
YAM_SHA = "020dda38c60933e774302dd47fe708ab72e9940a5dbd26209e51495dcec18223"
FUK_SHA = "314c5aecdf71c8261afde3adfb83ecd2b0d4b775430de9e6d8159a49ef67ffe1"
CAS_KEY_SHA = "f93780e1b6ec297a2b7821fd5e522170b2c993aeca80d3b962cfba4822bce759"
EXPECTED_SHA = {
    "sweetpotato": SP_SHA, "potato": PO_SHA, "yam": YAM_SHA, "cassava": FUK_SHA,
}
# Lock hashes of every pre-existing record file at start commit 7cbf7e8
# (sweetpotato/potato/yam v1 ids 1-16; cassava v1 + Batch-M HI-v2/aboveground/
# HI-derivation, 25 files). Any in-place change to a pre-existing record —
# even with a regenerated lock — fails test_preexisting_content_unchanged.
PREEXISTING_LOCKS = {
    "sweetpotato": {
        "records/01-plant-growth-habit-2010-trait.json": "960ed66919adc08b6cba12170e2df639009d20e023bd4814d8d778b13f114ee4",
        "records/02-plant-growth-habit-2010-method.json": "815d9e81633bfa272da20781f48f3e6704e51f091db2b5df3d997135c17e8246",
        "records/03-plant-growth-habit-2010-scale.json": "d52efed2892f841c431c9fa7b4810a087b97fee590f0a8cb17b224b0fcab7962",
        "records/04-plant-growth-habit-2010-variable.json": "128ee7bbf3a90a6606c4517b99a1876aed33ef8c73b0e3e0b837baeeabd3434e",
        "records/05-ground-cover-2010-trait.json": "67b76d26be6896559243b80cbded02747a88a1c9c9cb5cf23fb9f901a0833f06",
        "records/06-ground-cover-2010-method.json": "fe57aade2db7c0f77c5853189869e6b5a569b3c8bf52bcc4e2089be2fdc40f36",
        "records/07-ground-cover-2010-scale.json": "8560b6c321bbc419d38064dba7ab3a81e8182268f10575a245a98cf487a6f5f5",
        "records/08-ground-cover-2010-variable.json": "8609dac42f0a8dd51444b7ac22fd410fd629ebc2ceac6b2e81151428af3849ee",
        "records/09-vine-internode-length-2010-trait.json": "4bf51925cea331fd9359e89bdc61f749700ae9345fe11f9ece4107e0a1b4a988",
        "records/10-vine-internode-length-2010-method.json": "6c3cf1e4d00365c36e8c9b20c1634a84ed16137f60cdf134ce9f5e117a14db55",
        "records/11-vine-internode-length-2010-scale.json": "7628631b8e6e0a1709d3870226d0a94e3fa46fd620dbdc22ee70f28dfea5b1d5",
        "records/12-vine-internode-length-2010-variable.json": "5c937bb909f111b9475ad56864cedbaf62ab685d63c25f892a31583b61ea9c66",
        "records/13-storage-root-shape-2010-trait.json": "2b65646cb25b77645bcabcf6d3391cb1504d5600383cdb0f14bebcd36e687c81",
        "records/14-storage-root-shape-2010-method.json": "1bb2dd64d8f28d858ac3052503c4c88b53c09f590d5b0c15e53982a253cdc23f",
        "records/15-storage-root-shape-2010-scale.json": "25cb079b4f7875be6b3a4ce922505105cc124d16822ea2c11c44a9f8159d409f",
        "records/16-storage-root-shape-2010-variable.json": "0712c9305a6fdaa4deec16291729cca72503ffa50bb0ba68e9cf0663b7678517",
    },
    "potato": {
        "records/01-tuber-outline-shape-2010-trait.json": "6544e886773c68e01b9adab7685af8fc5d4c7fc42bc80f91c0cfc48c8d19a04c",
        "records/02-tuber-outline-shape-2010-method.json": "fe04cc9f34237f48e474d0a20e7b6faa4215a8e14bb2c8ff99819469b033d922",
        "records/03-tuber-outline-shape-2010-scale.json": "0b14131c2ce3503da9b2240e5806ae7d37fb7bd8ad5aa47b7d61af3632dfdaf7",
        "records/04-tuber-outline-shape-2010-variable.json": "e5a3f4b367fc2c3683ddaf9e9280317ea113749efcc6098cb637b5c8622e8f8d",
        "records/05-depth-of-tuber-eyes-2010-trait.json": "647c7822c2421efc117caad9c3fa46b0e8701eea72418300b9512fa45ad5d1d4",
        "records/06-depth-of-tuber-eyes-2010-method.json": "df01fcb6142fb23fca88548d87c028bf7152abdff36976876c6344e14bb11a49",
        "records/07-depth-of-tuber-eyes-2010-scale.json": "12669fae1fd63f58e564f27bdde3daeec63079081b22d9942f61a33e62d32714",
        "records/08-depth-of-tuber-eyes-2010-variable.json": "444994a322390bcbb84c8f0eb11feab4971bb659603271b6bee70846bd3ecc4b",
        "records/09-predominant-tuber-flesh-colour-2010-trait.json": "3423f57779326b5e0230f8a1b145a1d5db97d7ad3d0844449b2702484c689954",
        "records/10-predominant-tuber-flesh-colour-2010-method.json": "a9564ecd03c44a7f03de5ec72a5b1527b6a2a91c444e7b7f75fca1955ee40f9a",
        "records/11-predominant-tuber-flesh-colour-2010-scale.json": "60fdf3dde1e45c15a60206f5fb9361a8187ada3397f2c7caf2249fffc66e0488",
        "records/12-predominant-tuber-flesh-colour-2010-variable.json": "d037f42118aabfc9672922e0d7706df2116d69726371f02ec7705de136e81842",
        "records/13-stem-pigmentation-2010-trait.json": "d79808e62259dd148350fdbc0eebd9850046b65547147ffce81996f2eed57140",
        "records/14-stem-pigmentation-2010-method.json": "ea1b3395c52ddca3a80a4c11b5eacf6be243bb8b9ffd543bcdb8b8c185bcb65d",
        "records/15-stem-pigmentation-2010-scale.json": "96bdd4dadbe1b80cebeb1dadd5f2f5acdc084115b3910bd30a70b51f8f020a2b",
        "records/16-stem-pigmentation-2010-variable.json": "4045bd727d36ed942bbb824639e2e9c84822727f405ae134571199ee9d726846",
    },
    "yam": {
        "records/01-days-to-emergence-1997-trait.json": "4cb09ac4cce2d132188f1337c2a8cb99a53d5cd5beb571e67aee255e9d04dd2b",
        "records/02-days-to-emergence-1997-method.json": "abe58f1182e8fd4dc0afcbb52da02de09b6543a1ab63f0008ef28e2dc34fc917",
        "records/03-days-to-emergence-1997-scale.json": "09273a24967e17fe065d69f234d3830d19daa7170ab8f4fffabf449d4b2da6bb",
        "records/04-days-to-emergence-1997-variable.json": "16aade84dfafe0600d440f63983474342c561e0846150b68182e04fde3971627",
        "records/05-stem-length-20dae-1997-trait.json": "ef675827e5519d353a2e9e1f8f0ebff8a1ca48927039a686d7514335cb24d344",
        "records/06-stem-length-20dae-1997-method.json": "d344ca37550571d98158e37dcf956a82a1d49cac7b1dc249b55bd1edd4556522",
        "records/07-stem-length-20dae-1997-scale.json": "16bc98ffadc89280b9e2c409e6158287881b8d6d8f1bf1f348f958ac37c5b28f",
        "records/08-stem-length-20dae-1997-variable.json": "b1103d15189fbe391a45f75038892b744f66f5b115ed06fce3ec13dbd66c9714",
        "records/09-internode-number-1997-trait.json": "04cb049d15269a930262ce0d3f8c614b96050135ad52f3343802ca17c77f31d9",
        "records/10-internode-number-1997-method.json": "5be2f0c75bddbfc09adfb5d76ae4f679f4e1485f900bcbfff6b1b89e9e3dcebe",
        "records/11-internode-number-1997-scale.json": "c2036fcc222bcf2eaf3ea79582ebbd00158d6ef310405567fa44b321944255c5",
        "records/12-internode-number-1997-variable.json": "ffd2ac185769af820571207be7adf5662acf579d67360854fb364c8e0c2454ee",
        "records/13-plant-type-1997-trait.json": "7a6ca7255e44ec2b6acb45f8c04611a2e649cb972cf12496fdba2b72cd7a923d",
        "records/14-plant-type-1997-method.json": "96d12ea4cb320a0a1f035bce7aead036493f0253b82b33b2e7676f798e7a984b",
        "records/15-plant-type-1997-scale.json": "843f55a4c2b40724fef21ded11c9499a2a1d4528d339d100d3034405e8ace254",
        "records/16-plant-type-1997-variable.json": "e514b2a900e089495ba8e307e5ab474732751487b60883a2ff8d8d65669bf037",
    },
    "cassava": {
        "records/01-storage-root-dry-matter-pct-2010-trait.json": "8bc8004248d7782d78f5e4a8f33f455e26ac18e14d2447df5a4815e9fca69d92",
        "records/02-storage-root-dry-matter-pct-2010-method.json": "ac419063e3da87f1c4a52293ff1c9265d484fef4404438d43a150c4b6ff4c12f",
        "records/03-storage-root-dry-matter-pct-2010-scale.json": "7ee605bcad8a50379b62e28f90e189626f702c44de1f7554ecb9074396ac67af",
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
    },
}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def pack_records(pack):
    base = PHENO / "crops" / pack / "0.1.0"
    man = load(base / "manifest.json")
    return base, man, [load(base / rel) for rel in man["record_files"]]


class Expand002Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        for pack, (n_new, n_files, max_suffix, n_traits) in EXPECTED.items():
            base, man, recs = pack_records(pack)
            # Wave-13 scoping (2026-12-16): cassava later gained Fukuda-2010
            # completion traits (suffix >43); era-002 asserts suffix <=43.
            era = [r for r in recs if pack != "cassava" or int(r["id"].split("-")[-1]) <= 43]
            # PACK-EXPAND-016 later grew sweetpotato; era-002 asserts suffix <=64.
            if pack == "sweetpotato":
                era = [r for r in era if int(r["id"].split("-")[-1]) <= 64]
            self.assertEqual(len(era), n_files, pack)
            suffixes = sorted({int(r["id"].split("-")[-1]) for r in era})
            self.assertEqual(suffixes, list(range(1, max_suffix + 1)), pack)
            slugs = {r["local_code"][: -len("-trait")] for r in era if r["kind"] == "trait"}
            self.assertEqual(len(slugs), n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_traits"], n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_records"], n_files, pack)
            rep = load(base / "report.json")
            self.assertEqual(rep["records_candidate"], len(man["record_files"]), pack)
            locks = load(base / "record-locks.sha256.json")["files"]
            for rel in man["record_files"]:
                expect = hashlib.sha256((base / rel).read_bytes()).hexdigest()
                self.assertEqual(locks[rel], expect, rel)

    def test_v1_identity_vs_wave4_and_no_duplicates(self):
        w4 = load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]
        for pack in EXPECTED:
            base, man, recs = pack_records(pack)
            v1_ids = {(x["record_id"], x["version"]) for x in w4 if x["pack"] == pack}
            live_v1 = {(r["id"], r["version"]) for r in recs
                       if int(r["id"].split("-")[-1]) <= 16 and r["version"] == 1}
            self.assertEqual(live_v1, v1_ids, pack)
            # (id, version) pairs unique; local_codes unique within a version set
            # (v2 chains legitimately reuse v1 local_codes at version 2).
            pairs = [(r["id"], r["version"]) for r in recs]
            self.assertEqual(len(pairs), len(set(pairs)), pack)
            by_version = {}
            for r in recs:
                by_version.setdefault(r["version"], []).append(r["local_code"])
            for ver, codes in by_version.items():
                self.assertEqual(len(codes), len(set(codes)), f"{pack} v{ver}")

    def test_preexisting_content_unchanged(self):
        for pack, files in PREEXISTING_LOCKS.items():
            base = PHENO / "crops" / pack / "0.1.0"
            for rel, expect in files.items():
                got = hashlib.sha256((base / rel).read_bytes()).hexdigest()
                self.assertEqual(got, expect, f"{pack}/{rel} pre-existing record changed")

    def test_new_records_sound(self):
        for pack in EXPECTED:
            base, man, recs = pack_records(pack)
            by_key = {(r["id"], r["version"]): r for r in recs}
            srcs = {}
            for rel in man["source_files"]:
                s = load(base / rel)
                srcs[s["id"]] = s
            for r in recs:
                suffix = int(r["id"].split("-")[-1])
                is_new = suffix > 16 or r["version"] == 2
                if pack == "sweetpotato" and suffix > 64:
                    is_new = False  # PACK-EXPAND-016 records; covered by test_pack_expand_016
                if pack == "cassava":
                    if suffix > 43:
                        is_new = False  # Wave-13 records; covered by test_pack_expand_013
                    # Batch-M records (HI v2 suffixes 9-12 v2, aboveground
                    # 17-20, derivation 21) are pre-existing, not new here.
                    if r["local_code"].startswith("harvest-index-2010") and r["version"] == 2:
                        is_new = False
                    if suffix in (17, 18, 19, 20, 21):
                        is_new = False
                    if suffix <= 16 and r["version"] == 1:
                        is_new = False
                if not is_new:
                    continue
                self.assertEqual(r["status"], "candidate", r["local_code"])
                self.assertNotIn("review", r, r["local_code"])
                self.assertNotIn("approval", json.dumps(r).lower(), r["local_code"])
                for sid in r["source_ids"]:
                    self.assertEqual(srcs[sid]["licence_status"], "unverified", r["local_code"])
                    self.assertFalse(srcs[sid]["redistribution_allowed"], r["local_code"])
                loc = r["provenance"]["evidence_locator"]
                self.assertIn("sha256", loc, r["local_code"])
                self.assertIn(EXPECTED_SHA[pack], loc, r["local_code"])
                if r["kind"] == "variable":
                    for f in ("trait_ref", "method_ref", "scale_ref"):
                        self.assertIn((r["details"][f]["id"], r["details"][f]["version"]), by_key, r["local_code"])
                if r["kind"] == "scale":
                    d = r["details"]
                    if d["scale_type"] in ("ordinal", "nominal"):
                        self.assertTrue((d.get("value_domain") or {}).get("allowed_values"), r["local_code"])
                    if d["scale_type"] in ("integer", "continuous"):
                        self.assertTrue(d.get("unit"), r["local_code"])
                if r["version"] == 2:
                    self.assertEqual(r["predecessor"]["id"], r["id"], r["local_code"])
                    self.assertEqual(r["predecessor"]["version"], 1, r["local_code"])
                    self.assertIn((r["id"], 1), by_key, r["local_code"])

    def test_potato_stem_v2_completion(self):
        _, _, recs = pack_records("potato")
        v2scale = [r for r in recs if r["local_code"] == "stem-pigmentation-2010-scale" and r["version"] == 2]
        self.assertEqual(len(v2scale), 1)
        self.assertEqual(v2scale[0]["details"]["value_domain"]["allowed_values"], [1, 2, 3, 4, 5, 6, 7, 99])
        v1scale = [r for r in recs if r["local_code"] == "stem-pigmentation-2010-scale" and r["version"] == 1]
        self.assertEqual(v1scale[0]["details"]["value_domain"]["allowed_values"], [1, 2, 3])

    def test_cassava_sg_derivations(self):
        _, _, recs = pack_records("cassava")
        by_code = {(r["local_code"], r["version"]): r for r in recs}
        dm = by_code[("storage-root-dry-matter-pct-fukuda2010-derivation", 1)]
        st = by_code[("starch-content-fukuda2010-derivation", 1)]
        self.assertEqual(dm["details"]["formula"], "158.3 * sg - 142")
        self.assertEqual(st["details"]["formula"], "112.1 * sg - 106.4")
        self.assertEqual(dm["details"]["zero_policy"], "not-computable")
        self.assertEqual(dm["details"]["missing_policy"], "not-computable")
        self.assertEqual(st["details"]["zero_policy"], "not-computable")
        self.assertEqual(st["details"]["missing_policy"], "not-computable")
        # arithmetic evaluated directly from the recorded formulas
        self.assertAlmostEqual(eval(dm["details"]["formula"], {}, {"sg": 1.10}), 32.13, places=2)
        self.assertAlmostEqual(eval(st["details"]["formula"], {}, {"sg": 1.10}), 16.91, places=2)
        # SG fraction orientation (physical form Wa/(Wa-Ww)): Wa=5.0kg, Ww=0.455kg -> SG ~1.10
        wa, ww = 5.0, 0.4545
        sg = wa / (wa - ww)
        self.assertAlmostEqual(sg, 1.10, places=2)
        self.assertAlmostEqual(eval(dm["details"]["formula"], {}, {"sg": sg}), 32.13, delta=0.05)
        self.assertAlmostEqual(eval(st["details"]["formula"], {}, {"sg": sg}), 16.91, delta=0.05)
        # missing/zero-denominator inputs -> not-computable policies (simulated engine)
        def compute(formula, inputs):
            if any(v is None for v in inputs.values()):
                return None  # missing_policy: not-computable
            return eval(formula, {}, inputs)
        self.assertIsNone(compute(dm["details"]["formula"], {"sg": None}))
        self.assertIsNone(compute(st["details"]["formula"], {"sg": None}))
        with self.assertRaises(ZeroDivisionError):
            _ = wa / (wa - wa)  # Wa == Ww: zero denominator, SG not computable
        # DM% v2 chain resolves and SG input ref points at the SG variable
        sg_var = by_code[("specific-gravity-fukuda2010-variable", 1)]
        self.assertEqual(dm["details"]["input_refs"][0]["variable_ref"],
                         {"id": sg_var["id"], "version": 1})
        self.assertEqual(st["details"]["input_refs"][0]["variable_ref"],
                         {"id": sg_var["id"], "version": 1})
        dmv2 = by_code[("storage-root-dry-matter-pct-2010-variable", 2)]
        self.assertEqual(dm["details"]["output_variable_ref"], {"id": dmv2["id"], "version": 2})
        self.assertIn(CAS_KEY_SHA, dmv2["provenance"]["evidence_locator"])
        self.assertIn(FUK_SHA, dmv2["provenance"]["evidence_locator"])
        # HI derivation (Batch-M, pre-existing) intact and still resolves
        hi = by_code[("harvest-index-2010-derivation", 1)]
        self.assertEqual(hi["details"]["formula"], "root_wt / (root_wt + above_wt)")


if __name__ == "__main__":
    unittest.main()
