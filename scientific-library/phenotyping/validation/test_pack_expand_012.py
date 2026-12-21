#!/usr/bin/env python3
"""PACK-EXPAND-012 regression tests: banana full-manual completion integrity.

Offline/deterministic: pre-existing records unchanged in content (lock
hashes at start commit 4aac59d embedded); every pre-Wave-12 trait record is
in the Wave-4 matrix or a Wave-4-wave addition (suffix > 16); new records
(PACK-EXPAND-012 marker) continue the pack ID sequence at suffix 53+;
locators carry descriptor 6.x tokens + the 1996 manual SHA-256 computed on
re-fetch; banana gained exactly one new source (1996 manual). No approvals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-012"
EXPECTED = (3, 64, 16, 16, 52)  # new traits, after_records, slugs, trait_records, before_records
BN_SHA = "ddf54efc27a3945a7e2900b60c0b32e581c56837b080aadeac7bce2e25cb1f1c"
KEY_SHA = "5b68698213a27ea724afdef292835b452251d57013a99545e7f41dd559719a10"
PREEXISTING_LOCKS = {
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
        "records/17-peduncle-hairiness-2010-trait.json": "ad507463820a1d5b3f75c695accc1e12472f1be1e8d709c32f1710f14fba9ae8",
        "records/18-peduncle-hairiness-2010-method.json": "29d26662c67480a337a34d286636a33d13e329ef8c94275f1c661823087213dd",
        "records/19-peduncle-hairiness-2010-scale.json": "af06489b3b1c6a60b2813f3565dd685d2b702bffd494de50a774055155570a73",
        "records/20-peduncle-hairiness-2010-variable.json": "e97ed328f111d8d5066ee9d1a499ab130dab3b555b0a944cc21e78e62d0ea6dd",
        "records/21-bunch-position-2010-trait.json": "3765fb1186bc54e7dd02ba91a8ceb794bce17d306eb6558929ef9bd6f27b3b54",
        "records/22-bunch-position-2010-method.json": "ace43dbef0b42b5ab321ce88cbe94fcf6bfede94f082b76d4a9e259888383f87",
        "records/23-bunch-position-2010-scale.json": "ef5dad86edf574d4d28954c370d7af56410b6d072af7017bd388297fcbd54516",
        "records/24-bunch-position-2010-variable.json": "5cb492ca299107a5432dd766916777b4dd00185cdcbaadd217045f9bd45a51de",
        "records/25-bunch-shape-2010-trait.json": "7062178bf6fc0e6c432429a497b7a690e821d2db931cc4cc264ce0f4e7f6a211",
        "records/26-bunch-shape-2010-method.json": "a0bd2d3ba29c53dceb6f474c14af7744a85f915babefacb8e693e4c9ea303eff",
        "records/27-bunch-shape-2010-scale.json": "7021d633db09cfb5934ea29e549d82f6e65880e01254e82aa0cf39bd5eec88e1",
        "records/28-bunch-shape-2010-variable.json": "456121541db73c482651f1aaed5b52029335b71cdbc2c0cbf7fa1d4d2151acde",
        "records/29-fruits-on-second-hand-2010-trait.json": "3fab6cdfd7ca1d6b65187c0096864cdd876c95e2ee3d1f11fa21b3a13953a3e8",
        "records/30-fruits-on-second-hand-2010-method.json": "090a40a1967c9bf99e83b1acef66047382b9c6619f00f469c99121abf92f4004",
        "records/31-fruits-on-second-hand-2010-scale.json": "e7f20f4e12ea2910d83d29c964388e9c9044ea2d13abb6d29919e794f5de2e62",
        "records/32-fruits-on-second-hand-2010-variable.json": "edfe5d0b52fb49b46ebea32823a847e9e849313a0143a7bd1a7cdeda8da67336",
        "records/33-general-fruit-shape-2010-trait.json": "b39d51755400ee604792a1754326d6996dd205b0862e77fcb22a0deecfdade4b",
        "records/34-general-fruit-shape-2010-method.json": "45c5c9f777d0cb276a17f4c32408223312b5766aeb6c502efa53f14e71984fc6",
        "records/35-general-fruit-shape-2010-scale.json": "cd757d0ff346ff3532a153ff31801103a3af831d24317db26f8389b0ed5469f7",
        "records/36-general-fruit-shape-2010-variable.json": "ef32e32c16b348a8ecd6276cf0d28281573a0ed9c1d6b8faa71be6d5365c698c",
        "records/37-fruit-apex-2010-trait.json": "8de6e310ee963aed0ed329515144e9808bb81fd005f04816f5e8ab2575904245",
        "records/38-fruit-apex-2010-method.json": "e7fdfdfe60c65e13f21b9b1a33a6d14cec5f021d7d29b46acb2481e4283df062",
        "records/39-fruit-apex-2010-scale.json": "58177e4fdb785ab4767263c4c99a71e41b19fe58729e50db7015dfd0018806d2",
        "records/40-fruit-apex-2010-variable.json": "33c9586f1efcf87e7e6aab659792efdb6ba8370088f8f22fa8b4cdff8f761b3d",
        "records/41-floral-relicts-at-apex-2010-trait.json": "ba4c2cb72e8a184c12808d1cd6afe068f8b674d8e4621bc096a55bed19689504",
        "records/42-floral-relicts-at-apex-2010-method.json": "3fc2bdc936b2fa696c67f246ae06f12b7d455dc793de72b0080361c9f0956b9a",
        "records/43-floral-relicts-at-apex-2010-scale.json": "dacca30496dbc06c436ffc20ce371374a42d8b9e6d43d7fbdb098dcab4755dc3",
        "records/44-floral-relicts-at-apex-2010-variable.json": "93c33ecc4b93a607eb61ca411351a8c14637edee8edaae10389b4c9dfca099ac",
        "records/45-predominant-taste-2010-trait.json": "a2264633139ea38f516a41b50b29be43801899e4435b850040c2192c2f8eadc0",
        "records/46-predominant-taste-2010-method.json": "211aebe4519499115e7fdf62e0634b1717c7f459abe019e729de29c6cb5dfe63",
        "records/47-predominant-taste-2010-scale.json": "9bbe862450eaa99cdafac3ec7538dcadadbb5b14165120e0aa57274beca3f266",
        "records/48-predominant-taste-2010-variable.json": "885cf9f935f6b7be94fe38c94804e2ca40d40881730494811ec7c69601474cb0",
        "records/49-number-of-hands-2010-trait.json": "e5da720e814b33e007f8f5940eb530a8cd164284aa2cc450ac0a2d897d4193ae",
        "records/50-number-of-hands-2010-method.json": "cba70c60d08114f7a5c6307f5d018678fb4e855ed94b3aaaca48988e49e942d8",
        "records/51-number-of-hands-2010-scale.json": "cc000edd8e36a7d9e3b677cbbe3b7510e05e14a391f3dd567536b88566c86cfa",
        "records/52-number-of-hands-2010-variable.json": "70504f89f0cff1a69469c8f77a136501c5c4926ff558f7536569244b248a4f27",
    },
}
MARKER = "PACK-EXPAND-012"
BASE = PHENO / "crops/banana/0.1.0"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


class Expand012Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        n_new, n_files, n_slugs, n_trait_recs, n_before = EXPECTED
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(baseline["crops"]["banana"]["after_records"], n_files)
        self.assertEqual(baseline["crops"]["banana"]["before_records"], n_before)
        man = load(BASE / "manifest.json")
        # PACK-EXPAND-018 later appended section 7 evaluation records; the
        # 012-era counts below are scoped to ID suffix <= 64 (append-only).
        self.assertGreaterEqual(len(man["record_files"]), n_files)
        self.assertGreaterEqual(len(man["source_files"]), 2)
        recs = [load(BASE / rel) for rel in man["record_files"]]
        era = [r for r in recs if int(r["id"].split("-")[-1]) <= n_files]
        self.assertEqual(len(era), n_files)
        slugs = {r["local_code"].removesuffix("-trait") for r in era if r["kind"] == "trait"}
        self.assertEqual(len(slugs), n_slugs)
        self.assertEqual(sum(1 for r in era if r["kind"] == "trait"), n_trait_recs)
        new_recs = [r for r in era if is_new(r)]
        old_recs = [r for r in era if not is_new(r)]
        self.assertEqual(len(old_recs), n_before)
        self.assertEqual(len([r for r in new_recs if r["kind"] == "trait"]), n_new)
        new_suffixes = sorted(int(r["id"].split("-")[-1]) for r in new_recs)
        self.assertEqual(new_suffixes, list(range(53, 53 + 4 * n_new)))
        self.assertTrue({r["local_code"] for r in new_recs}.isdisjoint({r["local_code"] for r in old_recs}))
        rep = load(BASE / "report.json")
        self.assertGreaterEqual(rep["records_candidate"], n_files)
        locks = load(BASE / "record-locks.sha256.json")["files"]
        for rel in man["record_files"]:
            expect = hashlib.sha256((BASE / rel).read_bytes()).hexdigest()
            self.assertEqual(locks[rel], expect, rel)

    def test_prewave12_traits_in_wave4_or_wave4wave(self):
        w4 = load(W4 / "RECORD-QUALITY-MATRIX.json")["rows"]
        w4_ids = {(x["record_id"], x["version"]) for x in w4 if x["pack"] == "banana"}
        man = load(BASE / "manifest.json")
        recs = [load(BASE / rel) for rel in man["record_files"]]
        for r in recs:
            if r["kind"] == "trait" and not is_new(r) and int(r["id"].split("-")[-1]) <= 64:
                suffix = int(r["id"].split("-")[-1])
                self.assertTrue((r["id"], r["version"]) in w4_ids or suffix > 16, r["local_code"])

    def test_preexisting_content_unchanged(self):
        for rel, expect in PREEXISTING_LOCKS["banana"].items():
            got = hashlib.sha256((BASE / rel).read_bytes()).hexdigest()
            self.assertEqual(got, expect, f"banana/{rel} pre-existing record changed")

    def test_new_records_sound_and_new_source(self):
        man = load(BASE / "manifest.json")
        srcs = [load(BASE / rel) for rel in man["source_files"]]
        src_new = next(s for s in srcs if "Descriptors for banana" in s["title"])
        self.assertIn("Descriptors for banana", src_new["title"])
        self.assertEqual(src_new.get("sha256"), BN_SHA)
        self.assertEqual(src_new["licence_status"], "unverified")
        self.assertFalse(src_new["redistribution_allowed"])
        src_key = next(s for s in srcs if "Key access" in s["title"])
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
            self.assertIn(BN_SHA, loc, r["local_code"])
            self.assertRegex(loc, r"descriptors? 6\.\d", r["local_code"])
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
