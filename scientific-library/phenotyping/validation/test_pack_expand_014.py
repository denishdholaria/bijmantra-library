#!/usr/bin/env python3
"""PACK-EXPAND-014 regression tests: little-millet source closure + audit.

Offline/deterministic: little-millet records unchanged in content (lock
hashes at start commit 3a5836e embedded; only its 2021 source metadata and
pack report notes were updated); source 1 now carries the verified SHA-256
and §2.2.1 re-verification note; COVERAGE-AUDIT-014.json slug counts match
live manifests for all 45 packs. No new trait records this wave.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
R2 = PHENO / "reports/pack-expansion-014"
LM_SHA = "4677c8c379512453a92743b3e8fab5fba38deef19c8198a8b4a06011c34fb71b"
PREEXISTING_LOCKS = {
    "little-millet": {
        "records/01-days-to-fifty-percent-flowering-2021-trait.json": "55625efff200809e3408db5ef772ee5691f61a6a6b3d3873cce383bf41d457f8",
        "records/02-days-to-fifty-percent-flowering-2021-method.json": "3315c26ec4f412c481cbcda09815d3893aa2271e4da60e40d951dcfe47a646fc",
        "records/03-days-to-fifty-percent-flowering-2021-scale.json": "ac3d3060790c05b83fcba9bf294e33b7a53f0b682be1736bb5711468ab7bbb15",
        "records/04-days-to-fifty-percent-flowering-2021-variable.json": "d1593b0fb55f4c9bb470d8314a54854c1f3ef329dc4621274b4c7b1c3afc7b84",
        "records/05-plant-height-2021-trait.json": "3d3da6d6b44e187d9249540db7d1c7c95cb8e18a75533270dc61fc4e0049e04e",
        "records/06-plant-height-2021-method.json": "6be39317ce451c38f7a95f722879599324887946db7695ca1653064250f022f4",
        "records/07-plant-height-2021-scale.json": "8a380caea13906492d4849ec5072ff52d71b6e55a8aee9a6e3f19ae3808a39b5",
        "records/08-plant-height-2021-variable.json": "772176749c91eae65885e308865d5917496d8ad771d76ec8d139780b961a885d",
        "records/09-basal-tillers-number-2021-trait.json": "728ece70d61c6d92122d2e42920c5d958236f385ab427ec5ddadadd335398719",
        "records/10-basal-tillers-number-2021-method.json": "b69c0f3f94bd7b553fd2a69884a61120a1510a1a40f158575dc12e2f12d50441",
        "records/11-basal-tillers-number-2021-scale.json": "6a6ebac14cd3574fec092e1ada29c57038f66916aa7bf0ec170f4437f45d1792",
        "records/12-basal-tillers-number-2021-variable.json": "db7af95149f9f5ae096e3df1f0a334ceb00bfa4d8e2cf7009011e854ea9938f9",
        "records/13-hundred-seed-weight-2021-trait.json": "727ac5869437d11d53cdcdefaed55f4e0b1b37c15427f03e5b18e273c7d031af",
        "records/14-hundred-seed-weight-2021-method.json": "5b266a982d7601c0fc4c64243907e01ab4ba75759b1034364e3ab108dc6c362c",
        "records/15-hundred-seed-weight-2021-scale.json": "3a0ae93be386ff1be7a9ee85f6b13b47219b61f851eb6e8dda66f9e89a378e06",
        "records/16-hundred-seed-weight-2021-variable.json": "8d5ac3d073d0a696adcdb09a5a851c994baffbbe7dc48db906f769cf4a5a155e",
        "records/17-plant-pigmentation-1985-trait.json": "fb5f642c540ce967752e25106a6dfd467381d0cd625b91dae72416ab538397c2",
        "records/18-plant-pigmentation-1985-method.json": "929354338751ff1cb64eec988b6f4fb0f8f378ea8b611dd814a6de17166d1b4a",
        "records/19-plant-pigmentation-1985-scale.json": "040c612a5c743a7cd1e593b86d8d3246facce87fd4ef32f1ba177620cb3553ce",
        "records/20-plant-pigmentation-1985-variable.json": "709e0da60cc265dbee362ef83e1a4a8cd84a022d70c6035bbd06667990f2f812",
        "records/21-culm-branches-1985-trait.json": "e98ab87e75aeb44d985776d178e6ae2c7b8ea61ae65e66655800c7f3885deebc",
        "records/22-culm-branches-1985-method.json": "9ad48979493881746887f94d3f750145994fa7040dd4f3b182435d58d908448f",
        "records/23-culm-branches-1985-scale.json": "909f20bd7bbca0b1e50a043916d1488a7e88cc22161f3468d256615d0db0630f",
        "records/24-culm-branches-1985-variable.json": "178190e0336de0173b14db7077f615b84ebc89af3443f6e9424f0d266b76607e",
        "records/25-flag-leaf-blade-length-1985-trait.json": "50bf9622b879445b44c87fffc1d421c98c24bb80a53e094ebe2dfe8d62955070",
        "records/26-flag-leaf-blade-length-1985-method.json": "725bdaec06c297658b2c1943146b102f41a3278567d810900244a8ed097b4691",
        "records/27-flag-leaf-blade-length-1985-scale.json": "db2e8d50e836f8bde1ef01a7cf1695159edaf9fc019ddc07e6643f264b1d7127",
        "records/28-flag-leaf-blade-length-1985-variable.json": "82cac33cf6c9833918ab66d6eeb0d841ee636a6cb2756aee70bee10748d85092",
        "records/29-flag-leaf-blade-width-1985-trait.json": "4b430452f03ff9ec72c0bf901088a2d29a4fd497fc57d03f527ac21b15a9a986",
        "records/30-flag-leaf-blade-width-1985-method.json": "6120f33ea6078caf25b3850f196e202d9493b562f6db32f47851bde0f845d183",
        "records/31-flag-leaf-blade-width-1985-scale.json": "d2a17b47b931a0aa67087808ea327c459be6008f845f32592648ad2144789c5f",
        "records/32-flag-leaf-blade-width-1985-variable.json": "26a2cb4535d64dfaacecb1a3842fbf5a55dbe4afcfc7e4bf97549f5ac193da69",
        "records/33-blade-pubescence-1985-trait.json": "5f554d482b3f9cc414d48d62a0c74b93bcb45f25a7b230cc52bfa54138f9e259",
        "records/34-blade-pubescence-1985-method.json": "4d679d715bda5655e2aeece83f9c6d405b7c70789e8209f9dab5060f568aff77",
        "records/35-blade-pubescence-1985-scale.json": "994252cff3f0c5f38fd68e4eff0ffb2ed2a621fe358b873281abe3ff305727a2",
        "records/36-blade-pubescence-1985-variable.json": "055cb0383cb7f8202b46be21673c8219a6a62fedef65c60a957237add1275b0c",
        "records/37-lodging-at-maturity-1985-trait.json": "6f2f77dbcd2b4fd5fbf25ba64d34cbe90d515c3bb667201484659fba796b94cd",
        "records/38-lodging-at-maturity-1985-method.json": "b7dc73a26f44bc5853c640171d25ebbca5543a77c06c1ac61ceeafe8387f50ac",
        "records/39-lodging-at-maturity-1985-scale.json": "0554c2b66d85867e35cdac8744afc9a33dd7963ecb33f122a9846401b8f2a1e5",
        "records/40-lodging-at-maturity-1985-variable.json": "f46f2dbc7a983160c24e89ffcfd19013fc6765eafddb87323de0852fa839100c",
        "records/41-peduncle-length-1985-trait.json": "d24eb269e1812c0e5f9b17e8efef43eaaefdfba5e77bc71386d2e7a7a98f9906",
        "records/42-peduncle-length-1985-method.json": "3cb509dfa4bd95ee758c63272f9579b620f54ae9a239701e6ee4864970ea421e",
        "records/43-peduncle-length-1985-scale.json": "f86ad9a5364aeb41a0800da5052c45e55d59c1dc2e3183f14faf88f177593fe5",
        "records/44-peduncle-length-1985-variable.json": "345080d88de0829b038f7f20cd67c38114e1d4cc9487ec9082219002a8a02f81",
        "records/45-peduncle-exsertion-1985-trait.json": "53d2e7e9b586ddf88075d6fcfa91da3c8ef948c6cc3cb158df6eb6f452771534",
        "records/46-peduncle-exsertion-1985-method.json": "2137d06e26c3960f2ee3d1810503826b3d96c611a27ea8d2838c39e517eb7801",
        "records/47-peduncle-exsertion-1985-scale.json": "a846e8d07513006ece76a64f82abba0a60b24171d6b565f6b3d0d1b2fe558e35",
        "records/48-peduncle-exsertion-1985-variable.json": "5d128f1daa506e4cd766abe10081a5c0dd4337d6be0e06b8f06b06b418d42dc6",
        "records/49-nodes-per-primary-axis-1985-trait.json": "16039e4651299a7ae922cbd6520c6059681128e425dde81d112669b60136f5e0",
        "records/50-nodes-per-primary-axis-1985-method.json": "be58facae1a45c916566611cc65e9057e6e3129b734cc82c1c344d33074ae9f3",
        "records/51-nodes-per-primary-axis-1985-scale.json": "3524adfc05097f81f73033ba9786baa1f9b79ec195cbcb28dfc22bb5a2622538",
        "records/52-nodes-per-primary-axis-1985-variable.json": "eff64f678ef905a243ec0eee70a3dac2e1e8f38f59d35867f98148a2c62af250",
        "records/53-inflorescence-shape-1985-trait.json": "982777836953e3d09fb81ae3783e21d27bdebbb890c651edff42de9955d6cf7c",
        "records/54-inflorescence-shape-1985-method.json": "5b536a1bcdb91afba965bbada6131cfcaa9b1622b092af8ff4c5e65f04071496",
        "records/55-inflorescence-shape-1985-scale.json": "4bf65774f7e6531cf404d18f3d0e70dc466b2c341e1975d6d26cb87535254ab0",
        "records/56-inflorescence-shape-1985-variable.json": "eb56812f42485cfc6107588e03bf6d999ad242fdbc56bd11887d72ec59e74d18",
        "records/57-inflorescence-compactness-1985-trait.json": "bcb85090969b47555d6617339b389d2b8d5ba5721c0f09857812d3f6507142e2",
        "records/58-inflorescence-compactness-1985-method.json": "2cb2f8e255a16dec478865c5cb15819233b16ff8bbf22ca17a68aa2edb26a685",
        "records/59-inflorescence-compactness-1985-scale.json": "adfaa8e45ce863416c1161659db5ee50eec7282ae36e46b3ac01e2bdda912d12",
        "records/60-inflorescence-compactness-1985-variable.json": "ea223f2b1075c3fd55606a10ceaca50da6537fb51914b63a50e56cc2bfdecef4",
        "records/61-shattering-1985-trait.json": "70f34c4ae0939a002f78da66b6a35e2aa7670588ca65e016da8764a89d8e0d16",
        "records/62-shattering-1985-method.json": "a0a7d505d4bb291b4a5ab28a5b886591ab7b85df9f5e386c4a3dbf6a7b5c3177",
        "records/63-shattering-1985-scale.json": "ca849f6333d4ec508cb1ae75c039b20185e514768fe866fdd7388e70d9e74a59",
        "records/64-shattering-1985-variable.json": "f6589c41d8903e298f378df252c24b464541fd1a1c4a153d28f078b29915b39d",
    },
}
BASE = PHENO / "crops/little-millet/0.1.0"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


class Expand014Tests(unittest.TestCase):
    def test_little_source_sha_closed(self):
        man = load(BASE / "manifest.json")
        src = load(BASE / man["source_files"][0])
        self.assertEqual(src.get("sha256"), LM_SHA)
        self.assertIn(LM_SHA, src["evidence_locator"])
        self.assertIn("PACK-EXPAND-014", src["notes"])
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])
        rep = load(BASE / "report.json")
        self.assertIn("PACK-EXPAND-014", rep["validation"].get("notes", ""))
        # unresolved day-zero caveat retained (paper still does not restate it)
        self.assertTrue(any("Day-zero" in u for u in rep.get("unresolved") or []))

    def test_little_records_unchanged(self):
        man = load(BASE / "manifest.json")
        self.assertEqual(len(man["record_files"]), 64)
        locks = load(BASE / "record-locks.sha256.json")["files"]
        for rel, expect in PREEXISTING_LOCKS["little-millet"].items():
            got = hashlib.sha256((BASE / rel).read_bytes()).hexdigest()
            self.assertEqual(got, expect, f"little-millet/{rel} changed")
            self.assertEqual(locks[rel], expect, rel)

    def test_coverage_audit_matches_live(self):
        # The audit is a PACK-EXPAND-014 snapshot. Later append-only missions
        # may grow a listed pack (015 completed three legumes; 016 completed
        # sweetpotato; 018 completed banana evaluation; 019 completed maize
        # deferred descriptors; 020 completed grape evaluation descriptors;
        # 021 completed quinoa evaluation/stress descriptors; 022 completed
        # bambara-groundnut vegetative evaluation descriptors; 023 completed
        # sesame evaluation and seed-quality descriptors; 024 completed apple
        # characterization descriptors; 027 completed strawberry stolon/leaf
        # descriptors; 029 completed remaining oat primary-grain descriptors);
        # all other packs must match the snapshot.
        post_014_growth = {"common-bean", "cowpea", "faba-bean", "sweetpotato", "banana", "maize", "grape", "quinoa", "bambara-groundnut", "sesame", "apple", "strawberry", "oat"}
        audit = load(R2 / "COVERAGE-AUDIT-014.json")
        self.assertEqual(audit["pack_count"], 45)
        self.assertEqual(set(audit["packs"]), {d.name for d in (PHENO / "crops").iterdir() if (d / "0.1.0/manifest.json").exists()})
        for pack, info in audit["packs"].items():
            man = load(PHENO / "crops" / pack / "0.1.0/manifest.json")
            slugs = set()
            trait_recs = 0
            for rel in man["record_files"]:
                r = load(PHENO / "crops" / pack / "0.1.0" / rel)
                if r["kind"] == "trait":
                    trait_recs += 1
                    slugs.add(r["local_code"].removesuffix("-trait"))
            if pack in post_014_growth:
                self.assertGreaterEqual(len(slugs), info["distinct_trait_slugs"], pack)
                self.assertGreaterEqual(trait_recs, info["trait_records"], pack)
                self.assertGreaterEqual(len(man["record_files"]), info["total_records"], pack)
            else:
                self.assertEqual(len(slugs), info["distinct_trait_slugs"], pack)
                self.assertEqual(trait_recs, info["trait_records"], pack)
                self.assertEqual(len(man["record_files"]), info["total_records"], pack)
        below = sorted(p for p, v in audit["packs"].items() if v["distinct_trait_slugs"] < 16)
        self.assertEqual(below, ["common-bean", "cowpea", "faba-bean"])


if __name__ == "__main__":
    unittest.main()
