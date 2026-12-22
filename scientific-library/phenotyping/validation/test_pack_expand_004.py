#!/usr/bin/env python3
"""PACK-EXPAND-004 regression tests: fruit & perennial expansion integrity.

Offline/deterministic: v1 records (Wave-4 matrix ids 1-16 per pack) unchanged
in identity AND content (lock hashes at start commit 757f541 embedded);
new records continue ID sequences; refs resolve; locators carry
descriptor/characteristic/variable tokens + source SHAs; no approvals.
Banana is bounded by its key booklet at 13 traits; other packs reach 16.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-004"
# pack -> (new traits, total records, distinct trait slugs after)
EXPECTED = {"apple": (12, 64, 16), "strawberry": (12, 64, 16),
            "banana": (9, 52, 13), "grape": (12, 64, 16),
            "blueberry": (12, 64, 16), "coconut": (12, 64, 16),
            "woody-plant": (12, 64, 16)}
EXPECTED_SHA = {
    "apple": "905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16",
    "strawberry": "f8cbe8ff5b598e30e5b105cc2dc70ef02297a4a002c3d104054a1770e5f0539f",
    "banana": "5b68698213a27ea724afdef292835b452251d57013a99545e7f41dd559719a10",
    "grape": "9015771bcfb270f0bdcc3493de6d70741d4d5ca65bb1ea52782f910b427cf74a",
    "blueberry": "d5cffe152aea7970154f76be2a11652ff11ab94be79bf8296b74d3ef23db7f9d",
    "coconut": "066333c7cc7653b8f381396b369fda5bf3585b0a618d93868cf369a17211be11",
    "woody-plant": "396ca1e2e66667104b3be308f50ce97b03551856d2b869d80fd5dbcbd9756296",
}
PREEXISTING_LOCKS = {
    "apple": {
        "records/01-tree-vigor-upov14-trait.json": "d2e6a07799cf8970431b74421fc41c435f3ac29cabbb617402fd8622ae283e5e",
        "records/02-tree-vigor-upov14-method.json": "f7a9acd2c7b7d87a05da1c1b29f946c00d0f0d338c4543a65cb98b0858d9ea3f",
        "records/03-tree-vigor-upov14-scale.json": "81eb78de1d74fdbe8f46c58040192233b36a1ae575514b6248e8b3c968351786",
        "records/04-tree-vigor-upov14-variable.json": "d8aa0085173aa4d1ed318da4e6ed6e8143809398cf5c9be747317253125461f7",
        "records/05-fruit-weight-upov14-trait.json": "8abf5ca8a166b126d33136458a1d55de928fb9b125951ed42c2cbe54785b5ffb",
        "records/06-fruit-weight-upov14-method.json": "cea10695dd6ec645fc28f6d6ee5f97a9c5993d3cae9459a0f33e1593dbac1bb5",
        "records/07-fruit-weight-upov14-scale.json": "0907d11dc5878d8ff894a9f0219cc52ec50c1ed1bbedb9b7b1d961c511d5216d",
        "records/08-fruit-weight-upov14-variable.json": "2b89a076b7fa4d05a5ad80fc8299fb1db20f688bcc047981880bf65d9e1a4ffa",
        "records/09-fruit-height-upov14-trait.json": "4dba9e7ba876c3a2cf6fc3bbc3f2372c5b389f529d58373a20588c5db1a92762",
        "records/10-fruit-height-upov14-method.json": "02a8d93ce768837e47847d070df377071ae25c3836dc6fb4385652f804e11b29",
        "records/11-fruit-height-upov14-scale.json": "e2f6a68ab5c9b9a8a14b745db8e2b37ded94de60a6d0627557bc4cbd2a9b2292",
        "records/12-fruit-height-upov14-variable.json": "18ef3a50153014063f0b281837bf8e71f25df80f909743de61df697fa23799c7",
        "records/13-fruit-diameter-upov14-trait.json": "f9fdeba5aa916ae8ca87dc4bdd97d7b067f51d6ee3329b0861d33a359ce392c9",
        "records/14-fruit-diameter-upov14-method.json": "25fdd0cfce9da57d24a922e61f2169d5112234a43b76199f56001aa533399b29",
        "records/15-fruit-diameter-upov14-scale.json": "32fab156bd3b522882065b79b82661fb5c6d8a08504ca6bf09ca91740474e444",
        "records/16-fruit-diameter-upov14-variable.json": "7261ad652b097767916dfab222d7844c1f27dd1e4186ca0d1b0142f23e3410ea",
    },
    "strawberry": {
        "records/01-plant-growth-habit-upov22-trait.json": "d85b85cada33cd6e2473231fe59084031ddc9dba66fba6047f5f1c96edbec051",
        "records/02-plant-growth-habit-upov22-method.json": "bf41cc778f98e180b453d1bec2d3d64925bf0633e6ea1a6dfa254a33045410ba",
        "records/03-plant-growth-habit-upov22-scale.json": "94e1fbaf0f926fcc5465d526250602c70ad372b7eee127644519b007e164b90b",
        "records/04-plant-growth-habit-upov22-variable.json": "07321c8ab9cb4bfe4f0f2704c3b9e94bff40db943b0a3195bee9185eb510e0b4",
        "records/05-plant-vigor-upov22-trait.json": "c72174fa79e49a982ee815fd39af59d208d8124aa285254bacb2f08021375e82",
        "records/06-plant-vigor-upov22-method.json": "67e8b9e60fb60edc95657d2a13f5e8c9478e8a5c36fa3239f4e8ae3ad3cbcdc3",
        "records/07-plant-vigor-upov22-scale.json": "7cb832af61977391081c5313d5de8c28e9724af3c617f51a53ff7ff3613cb8e5",
        "records/08-plant-vigor-upov22-variable.json": "fcf793007d60ba4a3ec8ec5dc598371bc9bad3b34c16c6a331e2fc5ef92feb8b",
        "records/09-fruit-length-width-ratio-upov22-trait.json": "2010cfdb121d34105f025f6976325c09909b1855b3c025429341121b952f95d8",
        "records/10-fruit-length-width-ratio-upov22-method.json": "8fbdf16fd7980bc315b0607414c60208d040d772404e69020319c7e1048f970c",
        "records/11-fruit-length-width-ratio-upov22-scale.json": "5760093f9c075344bac9c8eca0c90ab0e7959bfe0ea3a5a3700ff87102a75de9",
        "records/12-fruit-length-width-ratio-upov22-variable.json": "ee6ff5ebc25b807027c251e8df61e840a5dba06eb7e009248b4ad1b51b77e196",
        "records/13-fruit-size-upov22-trait.json": "ed966b7a4aa772cf3598f4c3b56a9cd70722d9d5b756a73fb1c25d9c8b019c6c",
        "records/14-fruit-size-upov22-method.json": "f61c7f4b566083da26ca944e1f3df72a6b64ee1ddfc93b53e944e671f971db09",
        "records/15-fruit-size-upov22-scale.json": "fe55fa074635e8970723e72b38692613f1450aa853c175f0927aa94008b3d064",
        "records/16-fruit-size-upov22-variable.json": "5130bca5e8485ae74511a6222b280ac8e8562125a045f0b2548733822928c495",
    },
    "banana": {
        "records/01-pseudostem-height-2010-trait.json": "48b4664c8ae0a0d31c87691444f774f99f74cea954132bb4cc77f26fef3ff700",
        "records/02-pseudostem-height-2010-method.json": "c691a1669746959a7d6854cafdb934f2b4047f965c73456f44bc29243a9e368c",
        "records/03-pseudostem-height-2010-scale.json": "a790c407d10bc0c965668bd6388bbc0b0183c29d7f2ebf7bcfa9403752876c79",
        "records/04-pseudostem-height-2010-variable.json": "b62cdafa551b63a7adc9545c374878ac274f33acb5b9053b9af82a03bb67fa4c",
        "records/05-fruit-length-2010-trait.json": "3c7f2998b121fe2ac881fc5462aedeca1d819e69d9a448d14adf0d747f209980",
        "records/06-fruit-length-2010-method.json": "f3887c52686083795eed477666bd9f06ba8a263e220e7db8883c37024b77b6d8",
        "records/07-fruit-length-2010-scale.json": "1ec9ec9414c932b612b25e96d77bec190d2b7421a6f6be420f57dbec982bf7dd",
        "records/08-fruit-length-2010-variable.json": "c1a4983e917c462cfd5383da2db16760778572ede6c7251caaf10f203bfbf768",
        "records/09-plant-crop-cycle-2010-trait.json": "2ddd8da7aa779b9f67677c3ffb71368c1eeed745d7c6444acd77c86528c80266",
        "records/10-plant-crop-cycle-2010-method.json": "c8eeacd9fc06449e6806692cdcd161fc8f9f57cdeb3dec6584de38d62d51071e",
        "records/11-plant-crop-cycle-2010-scale.json": "8fbfbba8c991fb264edfb5fbfef3249a86e3702d14581f39642bd5ee1c02d047",
        "records/12-plant-crop-cycle-2010-variable.json": "66f6d8b156b683a2251e6e265bcfede7470a76bc62564e360149f8f1a2cc8258",
        "records/13-bunch-weight-2010-trait.json": "8d97f498773fd32258041170304136c37dc67d504647da5098f5b245bc1f5336",
        "records/14-bunch-weight-2010-method.json": "d676f95312de24a6135d524c1e29b7f146f97bc1054c87f61cc1b50d564400d7",
        "records/15-bunch-weight-2010-scale.json": "0c78db324196e7173858e5bbeb4f86d7374bc6069e6b868f80f1f8eadf171ad0",
        "records/16-bunch-weight-2010-variable.json": "802bc3dc622505c87111e3242a4f0a3ea515af10a6b003dc5e417734cd0de29d",
    },
    "grape": {
        "records/01-bunch-size-1997-trait.json": "da370bdc14e6db199f2d04049200d383ab1c8211b82282b89dff2a366f6db754",
        "records/02-bunch-size-1997-method.json": "dd6fc89ade4989d5a59c13cd8b97169d0b0b1c045bac19924cfabf804300a6cc",
        "records/03-bunch-size-1997-scale.json": "e4d27cc00ab8c1cbf7794ae321d176a2cf8e5c80265aa688e0d5e78b1ccb2fbd",
        "records/04-bunch-size-1997-variable.json": "a2c377c40b21a2df591f361e00b518b45e69181682062e6383365d6ef2f71e2a",
        "records/05-bunch-density-1997-trait.json": "dfac3480f3f912d638b1cb961906663c942c6cc2c35de3e46d057371ad8f8aab",
        "records/06-bunch-density-1997-method.json": "14486a8111ecaf2539e3be9840843f41b4344585bafe0062690a43642a98c297",
        "records/07-bunch-density-1997-scale.json": "58060b24c62877c145b8f569b635287bc3782f5b7931e1b1c749f5591189929b",
        "records/08-bunch-density-1997-variable.json": "f97eedcf5bccb763dbfc4ab4d4d0096f6748c658e8369e5e380dda50fb311d9e",
        "records/09-berry-size-1997-trait.json": "8915fed0326d5afcde9ae575dbe19d1f4c3f0b42063e124f0b22fcdd08256f57",
        "records/10-berry-size-1997-method.json": "f003376d145d19c90312826412716c3426bb9ba3e1036e2ae559236950691dcf",
        "records/11-berry-size-1997-scale.json": "5c7570e0dafb94742c699a06378fbe6d202f0df4cdcf4f3f60ec47f721fd814b",
        "records/12-berry-size-1997-variable.json": "0e56f5293ac077cba82a142a31939236ee0874f05aea1b38600912f3e673be02",
        "records/13-bunch-peduncle-length-1997-trait.json": "5abcc710891f5a09680f923a33b7149ae654b0bcee50756234a8f1f150a573d7",
        "records/14-bunch-peduncle-length-1997-method.json": "bb984d74bcdd757e7a81800afe064aa16317f8a2822c411ea6979d773d1444f6",
        "records/15-bunch-peduncle-length-1997-scale.json": "836e50bbf280ae58d01e6544587b7db5f3761cc2388dca09ebf7bb759fce6d05",
        "records/16-bunch-peduncle-length-1997-variable.json": "c460afe44fec1038f030154e42915c395f3dee2f937593df73dfb09f00bf4e80",
    },
    "blueberry": {
        "records/01-fruit-weight-td-trait.json": "9ed6c245760370cb38ced3c564ce60c83c113fd94de5cfddb2ecaceb1a857c1b",
        "records/02-fruit-weight-td-method.json": "1742bfadae74048fe5f23b7a298b401ea3c297ec55876c0bd65057a2e27f29ef",
        "records/03-fruit-weight-td-scale.json": "324224f0b690eef6b729985119206d8f5035de828d10aeaef3460e1710d04c6f",
        "records/04-fruit-weight-td-variable.json": "fb41535af0864dc92fa75bce40aec23e12b13cf42e2c6f35dc23929699a55d03",
        "records/05-fruit-diameter-td-trait.json": "6513941a1988c792529c3ca097198fbaaacef985f12ef114d481a471e3b81055",
        "records/06-fruit-diameter-td-method.json": "5b741f6c4338de978b3e1013c55a96781717a65ac3dfcd0977ffc7b243619772",
        "records/07-fruit-diameter-td-scale.json": "2203062bcef8f7c272da6ed056db47eeeb4a966993814689c9b1e1e21db4c506",
        "records/08-fruit-diameter-td-variable.json": "d1cd3d1f3690d8a84274afd05b36b4ece3afb83cd7286a5c074822da6c6c4d84",
        "records/09-plant-height-td-trait.json": "54310266428a5fa6426bc7352d4903fcc003db97047d1841b6871c46f5596e2c",
        "records/10-plant-height-td-method.json": "42bf2cf4116cf488ba4f29b6dd6d52f426e790d4aaeff31568e61a9502382680",
        "records/11-plant-height-td-scale.json": "97cc9ad2458aad167b94a446fb2365dc78f4e18208d4c37314b003087e1e34c7",
        "records/12-plant-height-td-variable.json": "f9d9a05584da602a7db3ee9cc8c0f5f3c2f45f5d55a5b29d501d3956376777dd",
        "records/13-bud-chilling-requirement-td-trait.json": "696076333acebce0443d71fbfae086c1103b509d4e5fabd6c2e5d97c238c1bbf",
        "records/14-bud-chilling-requirement-td-method.json": "2f16ba82f49e3bbd4b5486bf16cc9a073d1d92d45331cccf6b6110d89f3bc217",
        "records/15-bud-chilling-requirement-td-scale.json": "6359d6a1ab99f0f5be4f87c9ffaaa80c7e2be0e3f0cda398aedc4fb13c7bbbf3",
        "records/16-bud-chilling-requirement-td-variable.json": "7ad210a64bfff7234aa8184c264b2d4c08103f54a8039db00bbee45735310849",
    },
    "coconut": {
        "records/01-stem-girth-20cm-2009-trait.json": "e6ba9794c31fd048a73a99aaee19698b5640ea6c8f0869b2a34106639ed17524",
        "records/02-stem-girth-20cm-2009-method.json": "248a4e2b259235ac5764a2166b5618700b95b51f505ce9f181c063f46b22d3de",
        "records/03-stem-girth-20cm-2009-scale.json": "f111f6f517ecde0866e0d480cbfc05b542242cf63fe290de8dfc9e87e7ca50f4",
        "records/04-stem-girth-20cm-2009-variable.json": "dd702397910a8ffe35da74d3bd60f77907423bf387c3b769149de8556a2cb3cc",
        "records/05-stem-height-2009-trait.json": "6599b820336031a44ebb589999422aecb05dd343baf3288316c933be2875b54a",
        "records/06-stem-height-2009-method.json": "d4e100799b4f641eb249dc767fc0a1f2845674b616c9f592daab729d1fced866",
        "records/07-stem-height-2009-scale.json": "32b81d710f97f34e73e664bc02cf36dc21c82320201379b9f6dfe9166996a069",
        "records/08-stem-height-2009-variable.json": "e8519f4c7ac11757f604480a4fa0a3a6629e90fd0d013c3d640bc8b26a9ef32a",
        "records/09-fruit-weight-2009-trait.json": "84703d999dadcbb21fcf159c8d0d4ad75f7bb6580a002b263013b804e4fdf5ba",
        "records/10-fruit-weight-2009-method.json": "c24b56e5ba8c360343785715a3e57a0b6d06707e350b20a0b8ad4edaec535d59",
        "records/11-fruit-weight-2009-scale.json": "fc716daaf7a3cc7ffdf99e6d4decef929bee358d1a6f099c5bbc4da15a77ea24",
        "records/12-fruit-weight-2009-variable.json": "611567c851ccd148cc628866193dcbc1e607fdd1533f948efb7f54a3805ccae8",
        "records/13-nut-weight-2009-trait.json": "569ad41713bf47a6d34e2d194d0d6f786f31a760adacba0fd04546b04c737296",
        "records/14-nut-weight-2009-method.json": "ddc620554b01b20093ba70baf00ad496401f0d1fc3317c2823adf81799523906",
        "records/15-nut-weight-2009-scale.json": "a2818e1ab1aad640aeb7f224a83e5e8dc7aa6f9f67c61d2e2f54da05229ed440",
        "records/16-nut-weight-2009-variable.json": "085a09570f43b29fa01f009509584128e1cb9c66d6aed73d380fb4a708631d97",
    },
    "woody-plant": {
        "records/01-tree-height-357-trait.json": "b05d9a2e3453c1d4bbd8efb395d95a3394b45b94d93b43861e46b10f4ad31538",
        "records/02-tree-height-357-method.json": "41f3e7086eaf898116fe7007d1053fc32d19ce3000c00659a3b4cea0fff6650f",
        "records/03-tree-height-357-scale.json": "11b5fb2e4d98855f2af9c711e0640c724e7112f22d5d2ac00be05bb5beaedc5e",
        "records/04-tree-height-357-variable.json": "4bfb354aabe28c49fb67bfbba98c2dbbca805fb72f29d24ed2157ddab12df42b",
        "records/05-stem-diameter-dbh-357-trait.json": "d2f82ca90b572f0b53ee96df8c26eddcda405f60c28e69bb6fc5e89b4707e847",
        "records/06-stem-diameter-dbh-357-method.json": "d8c059f8b7a39f770781570acd498c74eae3776b986577e6922a0a32de963c00",
        "records/07-stem-diameter-dbh-357-scale.json": "6cdd8224347c0bfc1c2458b7b04c47e49feb16729862874a92cca96afa8f2c2f",
        "records/08-stem-diameter-dbh-357-variable.json": "1bccd8ac2c4d5d291c1c1bea1831f3956539d19edf61d8539ae2134843452cad",
        "records/09-tree-circumference-357-trait.json": "1a2e58ad10e9c4ce6540df7d155dcfcba2f4cbd70c4e34b224fd1298e9e1c861",
        "records/10-tree-circumference-357-method.json": "d2958f108bd3ffe4390d4de80fbe0fb871be1c6fe49aca9a935402125ec443d8",
        "records/11-tree-circumference-357-scale.json": "d5202e16f37747a28f7fcbce87adb0470da22b4dbab95a2c9ef318595ecc3a35",
        "records/12-tree-circumference-357-variable.json": "074667ea835acc53651efd8ea99b9c9b8997a6d0eca03e8e0c79a9cdf10e4ba7",
        "records/13-specific-leaf-area-357-trait.json": "92f1896d144a0adff51b5648b4ecf3bd8f787a9b4a56156d41987875a826ae3e",
        "records/14-specific-leaf-area-357-method.json": "8e819929f834f70d16a94f2358052b3911506e14ae68b4d35dcda731a094068c",
        "records/15-specific-leaf-area-357-scale.json": "26bf81ab44c881672b1ba55b92722f4362495b660829c3cb23720e3b978c6ebb",
        "records/16-specific-leaf-area-357-variable.json": "b50bc5d7a356530bfa1e6f4165b02d6e9709c0e37b14af33043693281e5225d2",
    },
}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


class Expand004Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        for pack, (n_new, n_records, n_traits) in EXPECTED.items():
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            # Wave-12/020/024/027 scoping: apple gained characterization records
            # after suffix 64 (PACK-EXPAND-024), banana later gained
            # full-manual traits (suffix >52), grape later gained evaluation
            # descriptors (suffix >64) and strawberry later gained stolon/leaf
            # descriptors (suffix >64, PACK-EXPAND-027); era-004 assertions
            # scope to those cutoffs.
            cutoff = {"apple": 64, "banana": 52, "grape": 64, "strawberry": 64}.get(pack)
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
                if pack == "banana" and int(r["id"].split("-")[-1]) > 52:
                    continue  # Wave-12 manual records; covered by test_pack_expand_012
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
                if pack in ("apple", "strawberry"):
                    self.assertRegex(loc, r"characteristic \d+", r["local_code"])
                elif pack == "banana":
                    self.assertRegex(loc, r"descriptor \d", r["local_code"])
                elif pack == "grape":
                    self.assertRegex(loc, r"descriptor \d", r["local_code"])
                elif pack == "blueberry":
                    self.assertRegex(loc, r"CO_371:\d{6}", r["local_code"])
                elif pack == "coconut":
                    self.assertRegex(loc, r"descriptor \d", r["local_code"])
                elif pack == "woody-plant":
                    self.assertRegex(loc, r"CO_357:\d{6}", r["local_code"])
                if r["kind"] == "variable":
                    for f in ("trait_ref", "method_ref", "scale_ref"):
                        self.assertIn((r["details"][f]["id"], r["details"][f]["version"]), by_key, r["local_code"])
                if r["kind"] == "scale":
                    d = r["details"]
                    if d["scale_type"] in ("ordinal", "nominal"):
                        self.assertTrue((d.get("value_domain") or {}).get("allowed_values"), r["local_code"])
                    if d["scale_type"] in ("integer", "continuous"):
                        self.assertTrue(d.get("unit"), r["local_code"])

    def test_banana_booklet_slugs_retained(self):
        # Superseded bound (PACK-EXPAND-012, 2026-12-15): booklet's 13 slugs
        # must be retained; full-manual additions are covered by test 012.
        base = PHENO / "crops" / "banana" / "0.1.0"
        man = load(base / "manifest.json")
        recs = [load(base / rel) for rel in man["record_files"]]
        slugs = {r["local_code"][:-len("-trait")] for r in recs if r["kind"] == "trait"}
        booklet = {"pseudostem-height-2010", "fruit-length-2010", "plant-crop-cycle-2010",
                   "bunch-weight-2010", "peduncle-hairiness-2010", "bunch-position-2010",
                   "bunch-shape-2010", "fruits-on-second-hand-2010", "general-fruit-shape-2010",
                   "fruit-apex-2010", "floral-relicts-at-apex-2010", "predominant-taste-2010",
                   "number-of-hands-2010"}
        self.assertTrue(booklet.issubset(slugs))
        self.assertIn("pseudostem-colour-1996", slugs)

    def test_upov_grouped_scales_not_numeric(self):
        # New apple/strawberry UPOV characteristics stay grouped
        # (ordinal/nominal, no cm/days units) — never converted.
        for pack in ("apple", "strawberry"):
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            for r in recs:
                if int(r["id"].split("-")[-1]) <= 16 or r["kind"] != "scale":
                    continue
                d = r["details"]
                self.assertIn(d["scale_type"], ("ordinal", "nominal"), r["local_code"])
                self.assertNotIn(d.get("unit"), ("cm", "days", "mm"), r["local_code"])


if __name__ == "__main__":
    unittest.main()
