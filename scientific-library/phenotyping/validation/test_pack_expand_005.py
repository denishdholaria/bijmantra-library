#!/usr/bin/env python3
"""PACK-EXPAND-005 regression tests: forage & industrial expansion integrity.

Offline/deterministic: v1 records (Wave-4 matrix, version 1) unchanged in
identity AND content (lock hashes at start commit 77745f8 embedded,
including sainfoin's two pre-existing method-v2 records); new records
(identified by the PACK-EXPAND-005 created_by marker) continue ID
sequences; refs resolve; locators carry variable/characteristic tokens +
source SHAs; no approvals. Sainfoin totals 66 files (64 ID suffixes plus
its 2 pre-existing method-v2 duplicates).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-005"
# pack -> (new traits, total record files, max ID suffix, distinct trait slugs)
EXPECTED = {"brachiaria": (12, 64, 64, 16), "sainfoin": (12, 66, 64, 16),
            "castor": (12, 64, 64, 16), "sunflower": (12, 64, 64, 16),
            "sugar-beet": (12, 64, 64, 16), "red-clover": (12, 64, 64, 16)}
EXPECTED_SHA = {
    "brachiaria": "125985077f7cfb77ce6c661e673d34008d924d9c1230be17aa76dec596566f61",
    "sainfoin": "bc054085b54c2225a76aa5c2c664cb73e0eb2436113f6a4e156271bad0f0114a",
    "castor": "a0f9d4eb27fb04cd3e7c6ec05524fe469db78e73114302a72df5e03982e96885",
    "sunflower": "f6983cf2f2818e092d7f2951704fc01f04696cdb9a8b3c2a30ac371754f4571f",
    "sugar-beet": "ab4bbbd520972cac62c58b2a54ed5191a1946f5bfda5aa1efd3f77113efa6043",
    "red-clover": "11ec8413530d39c1e664045e023b9cade8b0a23c91fefa6cb49b26459053aabb",
}
PREEXISTING_LOCKS = {
    "brachiaria": {
        "records/01-plant-height-td-trait.json": "4f4ebb210bb0739875d34d47178c11d817bf6f72a4677e17f09956839fea4747",
        "records/02-plant-height-td-method.json": "c44568de7e1b4f5bc9e50905fe3022985ba2115c15349aa15d76158e0946e828",
        "records/03-plant-height-td-scale.json": "e728ea333354e544769b0b5974cff2a8ee8b569b1a33e5b7ad8120a2e7ad8798",
        "records/04-plant-height-td-variable.json": "84d58ee8fa55c60c8cb2394cf3a659a7527078bd85f8b4a2da9d0bc64a3db88d",
        "records/05-leaf-length-td-trait.json": "a6abc7086800f7a5ce78e322fa348c08de7b3f8d9406a48ce3b63d392e719f9d",
        "records/06-leaf-length-td-method.json": "857794eea85bd9190bfb874a3233357d88cbe287bc84924279fc37f6665fbcaa",
        "records/07-leaf-length-td-scale.json": "128e7cb0330991d3103e7219f932bc1a895f9aa57ff6a8c3806a2117ec05bb0b",
        "records/08-leaf-length-td-variable.json": "f53ad39536ac4971b97f8e8fd8b1662bd291c02579d95750e4d8ffe8c0af58ec",
        "records/09-leaf-width-td-trait.json": "c317944f3a9540b2bc04418ec2ada3ee14475882bc6c2b47f9bb732011e230b6",
        "records/10-leaf-width-td-method.json": "92e6727ef4f08f90e86942731ed94eef392d8f501ae6818ac609b8597852159c",
        "records/11-leaf-width-td-scale.json": "5e1a4d03d9e7445b5458101493e93b3214d3c6e3402002ae0434f093e20e94eb",
        "records/12-leaf-width-td-variable.json": "8df76d5915d09e37a0db101970177540669453634573e4805e2fc738165294be",
        "records/13-ivdmd-chemical-td-trait.json": "9d4d67bf5d81628bd8d57047de01e7f9ef76fb3d34d140d7ab1f22720013b7f4",
        "records/14-ivdmd-chemical-td-method.json": "5d7d574bf966066faa2225672c8b9805e0b20db011e0ce11f55453beb1a8414f",
        "records/15-ivdmd-chemical-td-scale.json": "2c1342f32fc2e01722f65aa3ac91058c454c183c99853327b3d970ea7412e509",
        "records/16-ivdmd-chemical-td-variable.json": "ceeb6c4ddb3dc80a7bc93a1e1240e90b872556f851a0b38f93394b27938bb486",
    },
    "sainfoin": {
        "records/01-canopy-height-td-trait.json": "1aecfc26837faafd34a7154da9047b60d68f19e030b82f7725bab32d1cb855b0",
        "records/02-canopy-height-td-method-v2.json": "bd9f74246d5d8cd18912ca2178b706b7f476337d90ffa133eea02af15331e3af",
        "records/02-canopy-height-td-method.json": "6dfb6fdeaea9d23c5ce9c376bbd5e6d9e5787e8d799eb55c073e1ffa9abbe36f",
        "records/03-canopy-height-td-scale.json": "6a96498a27c754a6092a12cc1850083cbf3d83f05ee9153740027c145ff8c42f",
        "records/04-canopy-height-td-variable.json": "e58b0b14dd6b7dd4e0e6dfe5d9cbb8d5b1813e4f002507d3a872d0a5afc75750",
        "records/05-leaflet-length-td-trait.json": "972446a84339923cff9a49b7da971feb0fa8328844e8f5dc6e9d2596c44fe538",
        "records/06-leaflet-length-td-method-v2.json": "108b97e42c6b7d569ae927d9f72b9a83c9409d1031a60e2586dda68b0b959f07",
        "records/06-leaflet-length-td-method.json": "a7d0cf8406d3f0822967fcdba91644001dc7e59cae1a7aa72a7cfbc6d7c3d222",
        "records/07-leaflet-length-td-scale.json": "60d250994131e9ceb708cc29253d5c0642bd504a93f1faeea552bd4ef4fd8094",
        "records/08-leaflet-length-td-variable.json": "d72806877a4f7038cd0c8b04a3f5ba69583ef207073b87d0fc9ae0b25b1fadef",
        "records/09-forage-dry-matter-pct-td-trait.json": "dc4e55d0e42e55331132de8862dd444da6390dc1281ce28d4108a5d8e4f97f66",
        "records/10-forage-dry-matter-pct-td-method.json": "5571599134d3385516a7735901fcc97e70e0d77c24ed89d1a28f853a7edfe567",
        "records/11-forage-dry-matter-pct-td-scale.json": "43b5183d0b7ea39b756ed1cc9b2c1cca451c1a07805a06052564368696b9ee78",
        "records/12-forage-dry-matter-pct-td-variable.json": "b601f875c9a7edc5556a8198886f7e0968b8cc403f1899eed3d6a39049e46aa6",
        "records/13-seed-yield-per-area-td-trait.json": "ea4817378131035584a8eab2d5cd04be0d95594f49a7d155d72e048758eb29a9",
        "records/14-seed-yield-per-area-td-method.json": "d07f653e3cb906127063f28bb688ee04d1cc586c2c06e93366b9b2cbd55615cd",
        "records/15-seed-yield-per-area-td-scale.json": "42db3f42abb27ccc3b58f51a02ae28a8e7d04b2e8bb50688f2bf09e85d25807e",
        "records/16-seed-yield-per-area-td-variable.json": "a92f6e4a256b5bc57f29037fb4a78c2ffb0f1f6653b7748e50f6be1b40766a33",
    },
    "castor": {
        "records/01-plant-height-td-trait.json": "fd9a5b90da6b112322e65c64eb7b7399160ae2dc322e9a39a0aa82efd2ff6a8d",
        "records/02-plant-height-td-method.json": "533f38b18092b90f9d9c431812de0504d0ed93fdf1c027dbc1cda4ebd69a6d74",
        "records/03-plant-height-td-scale.json": "f46bb8e19a322d947c27ddf9bdf924ad7fddb8e48de389e371e6a9254bb2faf8",
        "records/04-plant-height-td-variable.json": "f8578508f63c01fffc04178fddd3fbff99cce3c1f8f8d1c613d2f114ec41ff36",
        "records/05-days-to-first-flowering-td-trait.json": "4a55cbaf01eaed1bffc8cc39ebc59b86375442460a289402cccf4a04eeb74621",
        "records/06-days-to-first-flowering-td-method.json": "65826b9fee353be99ed081d27235f583a2c894618c6f7e9d270839f870ce9f2e",
        "records/07-days-to-first-flowering-td-scale.json": "bc0e76a823e203894128af581d845b1aa726407b94bb77a94ae734e9ae4174e3",
        "records/08-days-to-first-flowering-td-variable.json": "8d9826fb306b7b9563cb07e401ca7dd6795cc228fc3bc54aa9cc9544b43fedc8",
        "records/09-hundred-seed-dry-weight-td-trait.json": "1cdc3a55fc5000d094d84d60f38b06998d47bca416293a26e01ee8e8cb38ca6a",
        "records/10-hundred-seed-dry-weight-td-method.json": "163609740a3bfd789e1057f94bb291e256146484caec3fac837e471b41291d29",
        "records/11-hundred-seed-dry-weight-td-scale.json": "93a709d4f24eebf6d1a95eaf004010758d40613e86ad67d9d74c76c655b13d1f",
        "records/12-hundred-seed-dry-weight-td-variable.json": "fa83ec0b0f7f3e21612425a292021bc366556abc21688dcda4859f375fad3d6f",
        "records/13-days-to-maturity-td-trait.json": "1873409c12b9587a6c3704cb65cef411461e031a42598f842616e3775851fe20",
        "records/14-days-to-maturity-td-method.json": "4a996f613c62e7ed8a12ae1044d25443b4ca37acfae874b8da0824993936af96",
        "records/15-days-to-maturity-td-scale.json": "ad6cecdb973f739742fe0de96cfb438eeac312502280fa4bcbc9599c7a3bda65",
        "records/16-days-to-maturity-td-variable.json": "085f7c9ed515c541092129ca43326d38e6df2bda461baabb2e381efc9e4ea2f2",
    },
    "sunflower": {
        "records/01-time-of-beginning-flowering-upov81-trait.json": "27abb40ea72c7567ab5f37e787ce4253912375182120d381bf978679a623ad5a",
        "records/02-time-of-beginning-flowering-upov81-method.json": "460d100d4978908fda44be5c50e064968d186fbe3ee92fe79988aa8d9bd68a92",
        "records/03-time-of-beginning-flowering-upov81-scale.json": "9159e662d6d87d7b8629b799d6c5885100c465e9588d00a6db34ba1fa4fc2d54",
        "records/04-time-of-beginning-flowering-upov81-variable.json": "6f3b5740925a28d51ddabd712dda9d299ee4a6d31d597a99ed11d8522d71eb9d",
        "records/05-plant-natural-height-hybrid-upov81-trait.json": "865a2f601434c472e0ac687942733ae5d8927b6f08cee15aeb1a6aca3e9b5982",
        "records/06-plant-natural-height-hybrid-upov81-method.json": "a61fed3228cd5532a18fd432a35a8aa625d26cd2ebc06a87690781ea17780ad1",
        "records/07-plant-natural-height-hybrid-upov81-scale.json": "9ebeb9c8012b63fbba7cf6c4b8ddb8dae6e69dbfabfadc6fe1a13d5b812412c8",
        "records/08-plant-natural-height-hybrid-upov81-variable.json": "3ddbb9f75ab21657360f5864ba4817ae0421ab73f3009b8678d99d38395b19cc",
        "records/09-head-diameter-upov81-trait.json": "f4e10dd5764d4636aed1159631d67887c22dd2b6b01f8d0fe2c089d00b332330",
        "records/10-head-diameter-upov81-method.json": "a557c591c53450fe0941fc48cd3682f887758676236505d6b43a33b705760947",
        "records/11-head-diameter-upov81-scale.json": "365300ded57037a90dd45ab2cb29b0a16d094538edcbe18560a16d2e7375bd89",
        "records/12-head-diameter-upov81-variable.json": "c39ecff4a206761803754a04c3ccf4227f78b221969fd3d9af4aa8a4010faf41",
        "records/13-seed-thickness-relative-width-upov81-trait.json": "f8e1225ea134b0b8b35526d95b68cb3e803ebb1ee5d1f61009666f50e90598aa",
        "records/14-seed-thickness-relative-width-upov81-method.json": "5c8acedc4b6e47482b9a7e2e3fb9d6c45dd3407ccc1d0e963a86ba3827df4f0a",
        "records/15-seed-thickness-relative-width-upov81-scale.json": "447854b7185a47477e27308d9fd70bc0f40b385e8d54928f5d0ee016b0b84d28",
        "records/16-seed-thickness-relative-width-upov81-variable.json": "e05d34ac450b9a04137c0a66a5178284423c5c45cdbda8ac740af067f59b3427",
    },
    "sugar-beet": {
        "records/01-plant-height-cpvo-trait.json": "33bbcb93ba7b12e87ed2293886decef885a2562fa814838deb88290c96a7a0b3",
        "records/02-plant-height-cpvo-method.json": "d9ebad7acab6b9d9a7682d9cfb26b0ed1e860c4a848d8862e6cd8ed0ff5a4431",
        "records/03-plant-height-cpvo-scale.json": "75fc1dc86f2bee3fd4962a222373e69634efca3de38c9d73bd91f385ca1e51b2",
        "records/04-plant-height-cpvo-variable.json": "c757500cdfbd762c6c5971588db1ee9e8013aec28cad85ebe471c3c6ab9d3018",
        "records/05-leaf-blade-length-cpvo-trait.json": "198ed5c99b4f2a6cfed5a2549588e960fa81e7ca1e8dc6075a0149c484458f43",
        "records/06-leaf-blade-length-cpvo-method.json": "160faeebe88cc5bb373f83b4904eaea1cfa9219f8448ffaabbf29477c439a4b9",
        "records/07-leaf-blade-length-cpvo-scale.json": "bb7b7605ce238c0cae63d1816c3fc282789b6fead360754344776de099f615db",
        "records/08-leaf-blade-length-cpvo-variable.json": "0e85105bcd9dee6868316b72e30e25bb822680275f58e36cb79c6127aa2c5d0d",
        "records/09-root-position-in-soil-cpvo-trait.json": "705f684d26afd2e3ba923a13809a023dcce21c462c06aae989e7a021c0995549",
        "records/10-root-position-in-soil-cpvo-method.json": "81889725edecd9f624d50f6ca4ba7562c33d536b8d1523325158469ca6b17291",
        "records/11-root-position-in-soil-cpvo-scale.json": "d24cde8155bb039d82b7d57970f789a0f2c61b0e2c0224d66cfd5f0c891d81fb",
        "records/12-root-position-in-soil-cpvo-variable.json": "cc42341821b0ba5b48d3ff8484033df5d0bcfbf69bcaae80410fb0de66480b40",
        "records/13-root-length-cpvo-trait.json": "cba444653155625b5826ef8a573a52519a05a73246515acdea56f431ea47d87d",
        "records/14-root-length-cpvo-method.json": "bd4c7ceb2efbba2f11652fd48c7441c069f3bc7663dd43fb5f39d6f8b42d84c8",
        "records/15-root-length-cpvo-scale.json": "d5668482da571bc88ecccb1a037f7c36406c65f4f394f98e8c393af9d7a2d5af",
        "records/16-root-length-cpvo-variable.json": "7db6437e1391e5a1d47dd239c2aebb9a0c8eca653e99069e1be04a56d87280ac",
    },
    "red-clover": {
        "records/01-plant-natural-height-no-vernalization-upov5-trait.json": "a2180f561748bfd209453ab5e7e19e1daee1b2cf647b650b36c127e4722e8d97",
        "records/02-plant-natural-height-no-vernalization-upov5-method.json": "95da530bdb8e7e869c7f76d360087dc5b6c2fdf720e4311efdee2dfe9342706a",
        "records/03-plant-natural-height-no-vernalization-upov5-scale.json": "fbd72109d181d356860ca94b098d2bd32781c7181aa09a031d6999897883d2f5",
        "records/04-plant-natural-height-no-vernalization-upov5-variable.json": "f6fc54b6104e07571cb4139e8ad169b76f66f88f44c2e31a2512fd5a937bd88f",
        "records/05-cotyledon-length-upov5-trait.json": "c98d51c21a604e321d3b8139a0456e7aea381d0e158d52473ca68f745d66c0b1",
        "records/06-cotyledon-length-upov5-method.json": "d9ecf679bd235beaeb144e3cf02b32b52fc6a900525f68d1c32386fd578e0b87",
        "records/07-cotyledon-length-upov5-scale.json": "c24a55be07024736362fe42cb163ea32a9969de6e268939b89899fa0df3d1adc",
        "records/08-cotyledon-length-upov5-variable.json": "2ebfd3c7471430958acae1cfc8de78e1e63bb3348dfe15edb4c9a4129bbf1649",
        "records/09-time-of-flowering-upov5-trait.json": "39b8118eea4473ae2f23799577dfe0b0fabdbedd8af53535a256532dc30b3c37",
        "records/10-time-of-flowering-upov5-method.json": "31e54608a5300684b446bfd0694e68b3bdf5ff4171bdd830a1c3870a70b6dffb",
        "records/11-time-of-flowering-upov5-scale.json": "1d8403b99fc15915f459f54d92802fd93c1cd7642eeb72c43654c33a3a2f6226",
        "records/12-time-of-flowering-upov5-variable.json": "16dc5b15050af9dc72e8821213eb9461cf18f390840ec110bd03f5d65cde6ea2",
        "records/13-stem-length-upov5-trait.json": "90abb51f49031dd03fe1aa49d7e88f19d9409ee1fb1aa9252e63cca4e3736c51",
        "records/14-stem-length-upov5-method.json": "69836c7582fa09cc08919404506951fa3c17f8536f0cdece0edebeb2e4a37b6e",
        "records/15-stem-length-upov5-scale.json": "e7f3191732a213a41d271d18aba50ff52fb3715c7620a294411626c74ad7d20e",
        "records/16-stem-length-upov5-variable.json": "62609782cb0828cbc291c7ce7f01fbc32968334b86dc3d92daa71053b18d41ea",
    },
}
MARKER = "PACK-EXPAND-005"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


class Expand005Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        for pack, (n_new, n_files, max_suffix, n_traits) in EXPECTED.items():
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            self.assertEqual(len(man["record_files"]), n_files, pack)
            recs = [load(base / rel) for rel in man["record_files"]]
            suffixes = sorted({int(r["id"].split("-")[-1]) for r in recs})
            self.assertEqual(suffixes, list(range(1, max_suffix + 1)), pack)
            slugs = {r["local_code"][:-len("-trait")] for r in recs if r["kind"] == "trait"}
            self.assertEqual(len(slugs), n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_traits"], n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_records"], n_files, pack)
            new_traits = [r for r in recs if is_new(r) and r["kind"] == "trait"]
            self.assertEqual(len(new_traits), n_new, pack)
            rep = load(base / "report.json")
            self.assertEqual(rep["records_candidate"], n_files, pack)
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
            live_v1 = {(r["id"], r["version"]) for r in recs
                       if r["version"] == 1 and int(r["id"].split("-")[-1]) <= 16}
            self.assertEqual(live_v1, v1_ids, pack)
            pairs = [(r["id"], r["version"]) for r in recs]
            self.assertEqual(len(pairs), len(set(pairs)), pack)
            by_version = {}
            for r in recs:
                by_version.setdefault(r["version"], []).append(r["local_code"])
            for ver, codes in by_version.items():
                self.assertEqual(len(codes), len(set(codes)), f"{pack} v{ver}")
            w4_codes = {x["local_code"] for x in w4 if x["pack"] == pack}
            new_codes = {r["local_code"] for r in recs if is_new(r)}
            self.assertTrue(new_codes.isdisjoint(w4_codes), pack)
        # sainfoin pre-existing method-v2 records intact (ids 2 and 6, version 2)
        base = PHENO / "crops" / "sainfoin" / "0.1.0"
        man = load(base / "manifest.json")
        recs = [load(base / rel) for rel in man["record_files"]]
        v2_methods = sorted(r["id"][-3:] for r in recs if r["version"] == 2)
        self.assertEqual(v2_methods, ["002", "006"])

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
                self.assertIn(EXPECTED_SHA[pack], loc, r["local_code"])
                if pack in ("brachiaria", "castor"):
                    self.assertRegex(loc, r"CO_34[57]:\d{6}", r["local_code"])
                elif pack == "sainfoin":
                    self.assertRegex(loc, r"CO_369:\d{6}", r["local_code"])
                elif pack in ("sunflower", "red-clover"):
                    self.assertRegex(loc, r"characteristic \d+", r["local_code"])
                elif pack == "sugar-beet":
                    self.assertRegex(loc, r"characteristic \d+", r["local_code"])
                if r["kind"] == "variable":
                    for f in ("trait_ref", "method_ref", "scale_ref"):
                        self.assertIn((r["details"][f]["id"], r["details"][f]["version"]), by_key, r["local_code"])
                if r["kind"] == "scale":
                    d = r["details"]
                    if d["scale_type"] in ("ordinal", "nominal"):
                        self.assertTrue((d.get("value_domain") or {}).get("allowed_values"), r["local_code"])
                    if d["scale_type"] in ("integer", "continuous"):
                        self.assertTrue(d.get("unit"), r["local_code"])

    def test_upov_cpvo_grouped_not_numeric(self):
        # New sunflower/sugar-beet/red-clover characteristics stay grouped.
        for pack in ("sunflower", "sugar-beet", "red-clover"):
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            for r in recs:
                if not is_new(r) or r["kind"] != "scale":
                    continue
                d = r["details"]
                self.assertIn(d["scale_type"], ("ordinal", "nominal"), r["local_code"])
                self.assertNotIn(d.get("unit"), ("cm", "days", "mm"), r["local_code"])

    def test_sunflower_height_variety_types_separate(self):
        # Char. 27 (inbred) and packed char. 28 (hybrid/OP) are distinct
        # traits with distinct slugs/scopes — never pooled.
        base = PHENO / "crops" / "sunflower" / "0.1.0"
        man = load(base / "manifest.json")
        recs = [load(base / rel) for rel in man["record_files"]]
        slugs = {r["local_code"][:-len("-trait")] for r in recs if r["kind"] == "trait"}
        self.assertIn("plant-natural-height-inbred-upov81", slugs)
        self.assertIn("plant-natural-height-hybrid-upov81", slugs)


if __name__ == "__main__":
    unittest.main()
