#!/usr/bin/env python3
"""PACK-EXPAND-008 regression tests: Phase B deep-packs expansion integrity.

Offline/deterministic: pre-existing records unchanged in content (lock
hashes at start commit 8a56440 embedded); claim-audit register covers every
pre-existing trait record; new records (PACK-EXPAND-008 marker) continue
each pack's own ID sequence after its pre-existing maximum suffix; refs
resolve; locators carry descriptor/characteristic/trait tokens + source
SHAs computed on re-fetch; maize gained exactly one new source (1991
descriptor book). No approvals.

Wave-9/10 scoping (2026-12-15): PACK-EXPAND-009/010 later expanded some of
these packs additively. Era-008 assertions below therefore scope live records
to pre-Wave-9 records (records not marked PACK-EXPAND-009/010); later-wave
integrity is covered by their own tests. No Wave-8 assertion is weakened for
pre-Wave-9 records.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
R2 = PHENO / "reports/pack-expansion-008"
# pack -> (new traits, after_records, after_distinct_slugs, after_trait_records, before_records)
EXPECTED = {"rice": (6, 116, 22, 22, 92), "sorghum": (6, 72, 21, 21, 48),
            "pearl-millet": (6, 77, 25, 25, 53), "groundnut": (8, 67, 16, 16, 35),
            "pigeonpea": (7, 64, 16, 16, 36), "wheat": (8, 72, 14, 16, 40),
            "maize": (6, 96, 17, 20, 72), "cotton": (6, 74, 25, 25, 50),
            "finger-millet": (4, 87, 30, 36, 71)}
EXPECTED_SHA = {
    "rice": ["1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002"],
    "sorghum": ["0b0658debb61a5bc7026328f2e4813e806589cdd10a463a5a5dfa329815431a9"],
    "pearl-millet": ["168954a31e09f04314ff3ae68ea28fd3829776eb2e1bbde38aa2e63fcb59b3a9"],
    "groundnut": ["725b8d421bc0779d93dd05d7f098f0bc4de348763498095f6828f20a145628f9",
                  "7abf0719e7f7ce11bd68a038433debdabf689b7db76ead9df6a025380270e8fb"],
    "pigeonpea": ["d761300f5fe2f68b3b98e2de033b00ade9fdf3fe1468b0e0f3929620d9500812"],
    "wheat": ["e6c1e9ef3555a210f6112fca8bc96952f08c4c755a86b6d9de680c7da52699cf"],
    "maize": ["bc82372cef2eb9c5660ac72460a8d159e1b6da4608a3e564f38e309cd0004d8e"],
    "cotton": ["b155585d1326c0d1af8347194510012f63472b0161419d588e34eef34d494c5d"],
    "finger-millet": ["9066cc82871ddad0fe457a04dde3d408eeb942dcc536c0df4dccd5f9ac1f512e"],
}
PREEXISTING_LOCKS = {
    "rice": {
        "records/001-trait-plant-height.json": "adf92cefcc5fa3f2538ce00c3d86521657fefeba1adc0d261836172d01e48a36",
        "records/002-method-method-height.json": "058816b3ae6ae0261cccedbc8039d5f918bfe0835bbf05db63f13d01e6a1e33e",
        "records/003-scale-scale-height.json": "e7840f619e6a5731cdf99eb910a67ac0a642c9ee4b6e2b81e7e1f8dacf751723",
        "records/004-variable-variable-height.json": "411f59050432142c8deed79172be0446db6c3a226b5f5edd4c8867ae1aecd68b",
        "records/005-protocol-protocol-height.json": "2176b636befe431738472002a193d8841aec6ec1b2872cdbc8cfc898705f9709",
        "records/006-trait-grain-yield.json": "498df8bfb3d74bd012586c558c4e92e77172efcb2c3a4d729ae6c70caea84e89",
        "records/007-method-method-paddy-yield.json": "60eb6f8eae54bcac7259e398ec9ec7a32df473eee1715af6c62ebee8c316eec1",
        "records/008-scale-scale-paddy-yield.json": "459f71f39537c848b0df7ead17879430cee8e75fda1dabc42b8341120f67dd8d",
        "records/009-variable-variable-paddy-yield.json": "a4c216001b0bdf9868df3a522901b2dd7805ab4b7a217f783ca34a7060a5a00f",
        "records/010-protocol-protocol-paddy-yield.json": "15904dc50f9027adcb4059c7b19640624a67290ea1504f1003fc6d3344aadc31",
        "records/011-trait-leaf-blast.json": "38154f18bdadd754d95bfbdc895c96d27aa6dc24b041cea254096aac05ce5ca2",
        "records/012-method-method-blast-nursery.json": "33a6f487b179e9ebdc06489dee979a60b8a78602026d3bcb8e1ae42460dffd7a",
        "records/013-scale-scale-blast-nursery.json": "02cd544bcb1247b74b2cb10732155ea12dfe9a518ac0c23b0e3008e340eda8db",
        "records/014-variable-variable-blast-nursery.json": "c91591dfde3e6115e1eaca1eaafc806b11aaa7c0d8faaa30c1469724ca0cb306",
        "records/015-protocol-protocol-blast-nursery.json": "efb923fb865b7b11aa4e10786d198baba0a7d537d50d50a60e9c6703ffdf0a26",
        "records/016-method-method-blast-field.json": "1a7cd43cf840fbff4998c18ef8e3b1b729b9ab1074765c8533efb89cadeae73f",
        "records/017-scale-scale-blast-field.json": "973e9960444791bdc82e77025c2468bb1b031ea4f5c935efd1877bc9c14b3b23",
        "records/018-variable-variable-blast-field.json": "83a6e8cd528efa6b1704970622bc17f5815ffd0d69042664c38cbcc29a81ada7",
        "records/019-protocol-protocol-blast-field.json": "e60dbecb620caf96f6acc3657bd127d443bbe1c527c24dc0ecf61c3e7152571e",
        "records/020-trait-bacterial-blight.json": "4e61dd0ef137057b29b1c5f68857c41713daab2d2f5312ac16ca2c0de8122ce4",
        "records/021-method-method-bacterial-greenhouse.json": "f46d15cfe898c292e913e952866b79f6d3c0b9d7e38eed8cf1f5213ddf6ac7fd",
        "records/022-scale-scale-bacterial-greenhouse.json": "693e46e27759d456bb34fc924fc83498fc0a6bc47a60e7543b66de0423bb6b41",
        "records/023-variable-variable-bacterial-greenhouse.json": "2508b2083507f6b6c30284d6f2ff08c639565167d8cb1d9399af5869a2b981cd",
        "records/024-protocol-protocol-bacterial-greenhouse.json": "f97189dfed9f1f39d97d181e0ac9bc860f811b738fb86a80b255edb107ca66c0",
        "records/025-method-method-bacterial-field.json": "6e8636ac08c5c98db9a5b34c07c772a6d9c68aaed4957c858fe9efeae7d828a2",
        "records/026-scale-scale-bacterial-field.json": "21070498abb62683f3d7baadf565c46ad8cb5641bcdbc3cae1457565ca102477",
        "records/027-variable-variable-bacterial-field.json": "9ddc838fdbeb06154e99ea86f0ef98ad1f866207f8d6de5958752159628b9a22",
        "records/028-protocol-protocol-bacterial-field.json": "105296aa8b0fe4af546c80b41816fd90166237d689c8c9199ac9177081cdebe8",
        "records/029-trait-drought-injury.json": "824b147cf27d17455b4687b55f720ea46557ac88bed35fc832eff791fff9a596",
        "records/030-method-method-drought-rolling.json": "6cd0fac51e1b65d8f33ae7c3efe58cba0d982a19322d58fd0342ff6438430517",
        "records/031-scale-scale-drought-rolling.json": "441a7f576205d2dee3586ce12a867466ca3bb9fe68cf9a35c24982cb1527ecb6",
        "records/032-variable-variable-drought-rolling.json": "f43a9980f96364daddbfacf4259e87b41b003fc98751ac5045b20838ea89aeab",
        "records/033-protocol-protocol-drought-rolling.json": "ee58459d63b6ce613d79e68536f21011912f2780c036e1850cacff14773c080a",
        "records/034-trait-drought-recovery.json": "2f5ca3bd97c722c0b3095fa257b26885aa1c9d66b0b95d25b1671a1bd911a582",
        "records/035-method-method-drought-recovery.json": "726bb43ab969b742f0f07f6bc11c8f86184331c6ab336b3c8aff651974795e0d",
        "records/036-scale-scale-drought-recovery.json": "45e0d75a2bcffb580c7085104d595c11adb289ba74812ff3b7bd6568e966f485",
        "records/037-variable-variable-drought-recovery.json": "56a585e9a41371b24ca27eb691b50cab00b265290873c939a46ec7f6e6e29c97",
        "records/038-protocol-protocol-drought-recovery.json": "928372bce37cf6b32a8463e6f01a61f138d339bbfaf552f7e812938454f38b78",
        "records/039-trait-submergence-survival.json": "276d159b3daceae938b6308eabe7710579e52787b1ca3a6a0f0af63d1e348ee0",
        "records/040-method-method-submerge-greenhouse.json": "d02c3070c8211bc7c4ba0526f549fd18a05ced3b0e67df08dd7274b37c6af11b",
        "records/041-scale-scale-submerge-greenhouse.json": "ecb09830106f5d9a7c5c4bc254134188d65e0eed70ed01720f664a96c48da7f1",
        "records/042-variable-variable-submerge-greenhouse.json": "9c2de72a5c0c076675f7bfbbf9dbb9f6f5f51c39455ffec6332f2f1b9d4b3e32",
        "records/043-protocol-protocol-submerge-greenhouse.json": "ad65d0db82bdf9c7478421035b9daa7bbc68a545eaac8cc7c20e58aa4f33f0f1",
        "records/044-method-method-submerge-field.json": "cd3554db41b5a864ca563dd8c501af5b18cc5ce7ff2bdba7030356b2ab7994c3",
        "records/045-scale-scale-submerge-field.json": "a0c5670badb475d4b7f11402ab315cac3fee3b7c748677652ec43cf8b34f0f72",
        "records/046-variable-variable-submerge-field.json": "dabc1abf292c7b7450484a0a1f194b1c6cfd7d88d3d9a39e3f58a29cf1ab7f0c",
        "records/047-protocol-protocol-submerge-field.json": "2cd068fa916643bb4fbc74db97621edc4eb95f14ee2af7fb12af5f560c217f5f",
        "records/048-trait-spikelet-fertility.json": "d136596f6413434b177ed3c6e7e8e41cae09f6e741e41b7c3f982fa6e9c6e76c",
        "records/049-method-method-spikelet-fertility.json": "d07bea4474450b9be94c791e9778d823cf6be11664902e3a6afbd6dd59b2d739",
        "records/050-scale-scale-spikelet-fertility.json": "48c18222124413384456efa976cc42b41b0cf4c66f920442fbd28394762c413b",
        "records/051-variable-variable-spikelet-fertility.json": "bfd56975b61c1e9877f0df8b82e729ca947f750ec065b3258c5f92dc83d92f7d",
        "records/052-protocol-protocol-spikelet-fertility.json": "9a420cedd7a3f4ebf292fa1764a289b7fb16a1fe5ff2b555e0548405fb0fbcdd",
        "records/053-trait-grain-length.json": "23b0023a0f1b09d2fad4704c97cf1e032015022392f9a1a96e2af3d1f45c46f2",
        "records/054-method-method-paddy-grain-length.json": "c31076f42321c5fc40ef2a2c95ff75ec6a6e01ea511172b94ad4ebc359d65974",
        "records/055-scale-scale-paddy-grain-length.json": "ca5b34ed13e8c9ad17a34f1dbbb2837eebfa97360dd088801e1eabad6fabc277",
        "records/056-variable-variable-paddy-grain-length.json": "8cd8d0655791c7ba047eee08c82ef4130caf6a85a81420dcce7d55a32d887800",
        "records/057-protocol-protocol-paddy-grain-length.json": "aabc4a3ee8b73a7c7f6a267be93444612bed7515558f58da9703df06a01df387",
        "records/058-trait-grain-width.json": "2134b42ee7b974e0042dd20ee4594a64dfe7ab936b2af8b7178b898b192140df",
        "records/059-method-method-paddy-grain-width.json": "90b1d2865ef58f4584c40958d657d025b7e8f1537b2b562612b1e534b29a765f",
        "records/060-scale-scale-paddy-grain-width.json": "3ee1d26991179c09b00dc4723fa4bbf611f7035a9d8c304c28d310e10676d002",
        "records/061-variable-variable-paddy-grain-width.json": "6d401e81cf09932ff6a0e4db6f21be516172ce67037a05c1bd523b30443a202b",
        "records/062-protocol-protocol-paddy-grain-width.json": "1e24f5a6291529116a81232b92c8f0d913d348eae258761c3cf956174e0c7477",
        "records/063-trait-grain-weight.json": "ff944b81bd4f6bdfcc323d09ef498a4cb1d59ec13d425a70b9a0f4ba8be32450",
        "records/064-method-method-hundred-grain-weight.json": "7b4e7b5a75637911fd3de53e0205bdee263bcfe932c4a783afa1aa6d6ae83548",
        "records/065-scale-scale-hundred-grain-weight.json": "402addeec4346646f6e09a1332df9f668fad4277f4346cb944e65d4262458e98",
        "records/066-variable-variable-hundred-grain-weight.json": "b46db97b5dcf0ef4d78eaa2572a8dbe530c580c2d02f490d819defb351f916f7",
        "records/067-protocol-protocol-hundred-grain-weight.json": "e50c3e75812aba2e0f238d37f5bbc21c7f3005f3b24a85ac3e2132487c9869bc",
        "records/068-trait-chalkiness.json": "50ae243aaccc9012937a4b01abbcfe1890018e2da8946a8d836344e766ec9e6b",
        "records/069-method-method-milled-chalkiness.json": "198ca51e8ee77c399cc95c4eb4be4ccd981493b286dc167c9f23e46fdf78a313",
        "records/070-scale-scale-milled-chalkiness.json": "834a861ba79f2ca59d1745ff26d5828901469debdc352df3e571f4296722f037",
        "records/071-variable-variable-milled-chalkiness.json": "4fbd4de2e59aeea6692c63dd4c9711937fa07c9e0997d30729cb96ea8ef511d0",
        "records/072-protocol-protocol-milled-chalkiness.json": "d9c081ac36d603e5295b49e4d693caaad3b330d8a9f94b50e5fd28ec71edc3db",
        "records/073-trait-brown-kernel-length.json": "8bc0453e50ffdba6ff8ce4b4ff0ff9976aae3863b92152177da1342c899b70f9",
        "records/074-method-method-brown-rice-length.json": "1248cb6a7054169642e96edaa5bfcd24d9708869bd0e24c0559f1d821e19a45f",
        "records/075-scale-scale-brown-rice-length.json": "7e32a40139447abc88d7cd91252f9771bec28a6eb658834197b28c1a23f75ca3",
        "records/076-variable-variable-brown-rice-length.json": "8bf6e5fc804ef7ccd60204419a5dce6162a57da803973b24623fec3d957f8e86",
        "records/077-protocol-protocol-brown-rice-length.json": "8afe98e7cdd954007c23ed4b320e4c82a9702753b791e3127c2c8c6f8c4a5dc1",
        "records/078-trait-culm-strength.json": "e4d5d6810db21551b612308e82b319e6505695291a914c9d67267b862a1eb11e",
        "records/079-method-method-culm-strength.json": "6c9d8886749a104aedd517c76e70d88f7db1951b78fcb68b789b7673f874cb14",
        "records/080-scale-scale-culm-strength.json": "13273b19ad9ea100c8cfd50d8079829f5dbf9966d0a085ce997e4cfc87caaa8d",
        "records/081-variable-variable-culm-strength.json": "819d103ed6efdf8e69bd561027e5acded5ddee2d4296720239d4c8653592d247",
        "records/082-protocol-protocol-culm-strength.json": "1cbcf67c47d4566df0886614e01bcb67625970f09437b53da06db753effe0e62",
        "records/083-trait-leaf-senescence.json": "5f7e599fa7d33877a2d24d4a0b6c64063712974f984281f0494cac9118658ef1",
        "records/084-method-method-senescence.json": "8daf7544b3d9d03244b43a2fddedeb8a7c3c513c203b597c50668bce01393b40",
        "records/085-scale-scale-senescence.json": "87aac46b470b8b09c12f9808e4b774a33e55a0de1b0461ab6985802a258a91a0",
        "records/086-variable-variable-senescence.json": "c49db6ac161ce72524c2dc3f55afab9bd84859835a964841d8b9bee6cbea34f4",
        "records/087-protocol-protocol-senescence.json": "bb31f7afa603ba3e28839a0caa644728f2e54281e9904b90774da3791d2d8ac7",
        "records/088-trait-heat-injury.json": "4e22baff2f7eb5ea03ad47520c23c19e0f1b758f3e5b6f7c4ae1cb616d8de010",
        "records/089-method-method-heat-fertility.json": "104cd2247e274ff9563b432c73449ea75333af3849ee3769a0d9df8bab4f5ee2",
        "records/090-scale-scale-heat-fertility.json": "79cee76412c073d5c66be48e851363b27b78681960ee699d7c575479abbf6814",
        "records/091-variable-variable-heat-fertility.json": "cbffa4a836ef1c9f93a84bdd3f1c61ee6ab9176e06c90abf72e21190d12d05d5",
        "records/092-protocol-protocol-heat-fertility.json": "73b4497fc3d8d1cd19f7c7ada8237e1a7ee3d1d521be641806934268d4507d93",
    },
    "sorghum": {
        "records/001-days-to-fifty-percent-flowering.json": "dafce1ef17e7c423dd2794b98548eeb2aee511eb9df66962b4be350c89246436",
        "records/002-days-to-fifty-percent-flowering-method.json": "b0473e6b1d48d08915db7e2be3ebcba1f31c39ad93ec49bb77f5b2022627ea9e",
        "records/003-days-to-fifty-percent-flowering-scale.json": "9072a91ff1425f9085032e0c4471058885af45ac977fd6a55efe780321a60189",
        "records/004-days-to-fifty-percent-flowering-variable.json": "7ba8c697241530090d0e2187754d54498ba1f73d40fdf3ef3bce4687adeb1429",
        "records/005-main-stalk-height-at-flowering.json": "a8d18e7af8de767e793c96ad18b81002aeca4b07e747e253b7cbdc90cec71f24",
        "records/006-main-stalk-height-at-flowering-method.json": "4229b2627ee1f9c2aea62a8864fb386d8727cca4be432df0e7a767a3ba558433",
        "records/007-main-stalk-height-at-flowering-scale.json": "795c3384311bff8674923d9d08268d27f1f88dcf77885c5da5b6770dbbdff662",
        "records/008-main-stalk-height-at-flowering-variable.json": "175217ffdc4385b74d40e7da7de469c0161dd30fbbcf5a7bf91e629aee6f8b8e",
        "records/009-panicle-compactness-and-shape-1993.json": "ad12b9106bdfb8ecaa80898ce81e774ed78c065d21916195147b3a39e558e4cb",
        "records/010-panicle-compactness-and-shape-1993-method.json": "f08ec11cc84c21beddf321aa00d5afc9c1653eee3595d50ad45923486c14cff2",
        "records/011-panicle-compactness-and-shape-1993-scale.json": "7bedea8a40d721866e46eb6ea1a1527dcfd7f3fcdecf83fd2d203f876a6e9832",
        "records/012-panicle-compactness-and-shape-1993-variable.json": "fe4ec62515ccb41108742ebf094280a312f4a18c64c63b395fc39e017272598d",
        "records/013-grain-maturity-senescence-1993.json": "7321d2e768db6a0e41f1aed6452613ce0e76ecda526c8e94575b22ab2aa466b7",
        "records/014-grain-maturity-senescence-1993-method.json": "3f24806a2e955d388291078902e85313e9075bab1e573d0d35c8c4a9465ba31f",
        "records/015-grain-maturity-senescence-1993-scale.json": "7c4e706cc8706983d79963367b4077b8481558636f7de813f032b4811751ad06",
        "records/016-grain-maturity-senescence-1993-variable.json": "27e3ee3a8d7322106381cf30895028ee5db153c17fce3c59978797d853af3fdd",
        "records/017-hundred-seed-mass-twelve-percent.json": "2c3ec2bbeb213bbceca917ccbdabc589044b962b512aa88c062831c88e716a99",
        "records/018-hundred-seed-mass-twelve-percent-method.json": "94ea72563317a39b7ed4f962914ded20e798d6bcdf674aa2a983cd86457b442b",
        "records/019-hundred-seed-mass-twelve-percent-scale.json": "8918074318521044f0a315479887c9c97b5a80584733fdb845895c65f848906c",
        "records/020-hundred-seed-mass-twelve-percent-variable.json": "481e31a020d0bff31ab7e55ed8023ae5733e312cd740589a696bc60d8dae502f",
        "records/021-grain-number-per-panicle-five.json": "ab538bade500e4036d04207905c15887afbd520dd7ac40e24c98933a093a1eae",
        "records/022-grain-number-per-panicle-five-method.json": "e40a300f2a5cb63b3f986abb5b62c1a236da255088641fd7db3226d2224821f1",
        "records/023-grain-number-per-panicle-five-scale.json": "c741dcd28696a65bb04fac9d3230d6530ff0667ae69fbf09a50355f285a1c99b",
        "records/024-grain-number-per-panicle-five-variable.json": "c473ef2229e65f624a550ec768e95bb53f10aecfccd6f2626af800519e2f17d4",
        "records/025-inflorescence-length-five-plants.json": "f3dc5ce11b47ba293aca00db21b2f978d68fb0444962c04c6aabd408f24d2108",
        "records/026-inflorescence-length-five-plants-method.json": "b2530534fd25d9ebeafc6beb72450aa78b74e3d8c99023a08b034ba7f54b71f0",
        "records/027-inflorescence-length-five-plants-scale.json": "c8c6a0285947c8d32e480aeb4e2837cfaefaf38a535e5fea3c16d4af69d629bc",
        "records/028-inflorescence-length-five-plants-variable.json": "3dc615147313d8783294d5002113d780abe055e942b9231ed0e0bdbf4851cacc",
        "records/029-shootfly-deadheart-incidence-28dae.json": "c413d0bd3591866afcda66b7acf67cc5e3941f93905272e20c77ae05907905ed",
        "records/030-shootfly-deadheart-incidence-28dae-method.json": "3141157dc97fd7171620efccc36234160222bf707d4f3f37ba7a15ab76226d71",
        "records/031-shootfly-deadheart-incidence-28dae-scale.json": "2dc1a62c702c3f6b940cd5b7a2e679f9fce664ba22f0d18a72f137e95604643b",
        "records/032-shootfly-deadheart-incidence-28dae-variable.json": "e5bd7361182dea2fadf96a1a2a2356a351df25ecb580da203dae45b86f017498",
        "records/033-grain-yield-per-plant-ten-2021.json": "e79c82cb558e47c71843d945ac5a5c67851cad868e6b9ba8bcb1b0a056975bbf",
        "records/034-grain-yield-per-plant-ten-2021-method.json": "87721f5a1756289b709dbacc42e6ed24ab8c448bcfb1cf20a80f7640ffee1fa0",
        "records/035-grain-yield-per-plant-ten-2021-scale.json": "0eb4549abf17f8264cbbdcc477208a02496181fdf42ad484ffe2b23464d4721d",
        "records/036-grain-yield-per-plant-ten-2021-variable.json": "4d42a5d562fa5f690fdb5d3aa3703c9762d33970affc93af2e973abef7c11e54",
        "records/037-plant-height-physmaturity-2021.json": "0ed216976c719e6cf9f7710bdbc64b4e2d4706ab6196fadcf9a9ed319d692f48",
        "records/038-plant-height-physmaturity-2021-method.json": "a9991facac4e66c8eaeb6cf125c29ed4b0d7d301673c8da2d3ee00a64af7181b",
        "records/039-plant-height-physmaturity-2021-scale.json": "ba3ca9f6031736317ed76471ecbbfc87af1cac42b5dc29bfe2e38a877a9ca1ae",
        "records/040-plant-height-physmaturity-2021-variable.json": "5a4f88752ccbbffb81606b13b482fa3c80f3fc93453ec6437ff96b56675ec496",
        "records/041-postflowering-green-leaf-area-duration.json": "71a266d62543436099f178e42c6f4fb9cd7d4f68bbea5cdaff6250d7b3ae2223",
        "records/042-sweet-stalk-soluble-solids.json": "7b47ea98d16a7e80cd2a2b86eff233cf8a6c5b67c01c3cf6f9e95226021a0ee9",
        "records/043-striga-emergence-count.json": "a5e3ac862778d6a8578530192135b9805d01994595d1008561a193719eb0a70d",
        "records/044-grain-mould-visual-symptoms.json": "6febf5eb04b78a87c1a0ccf1c930f405f43cdbe84a9dea41601bc116a3f72b63",
        "records/045-spectral-canopy-greenness-index.json": "9208b4ec416a4edace6b43b2910b7179c7ba1bdcb6b5db156928c657738c5291",
        "records/046-shootfly-28dae-protocol.json": "de02e99634c7fd0205e1beb9158e70f5ab6a9bc5fc7573bc2df4abbfda48f394",
        "records/047-flowering-threshold-candidate-protocol.json": "cc7678a08307c80e699482af2ae92667c9b12533e6d1120765402925960f2bed",
        "records/048-height-ten-plant-candidate-protocol.json": "41eb3fa6a52137cb4bdc53987c7ca8b4e4de509ebab4cb823e1d3e80abc7803a",
    },
    "pearl-millet": {
        "records/001-female-flowering-fifty-percent.json": "6d8a6f81cc3d1f87e8c09050ca14b3635258d5ead183b83e37aa2489fe50936b",
        "records/002-female-flowering-fifty-percent-method.json": "e5d5c037789ec199f915104b43c5ee65c47f38abe2f92a67bc1e3d90e16cbf6f",
        "records/003-female-flowering-fifty-percent-scale.json": "69a2ab9caf727bbfa694f34a1c506e817f80f52420cba2c04c6be4d270251fa1",
        "records/004-female-flowering-fifty-percent-variable.json": "33d64c3cf78590e526488f8fc4e2d3445236ab79efaaff022781a18aef74b930",
        "records/005-plant-height-at-dough.json": "3d0109e5a29736da0f639caa061300823306ad689833fce237f1d7891e3368c6",
        "records/006-plant-height-at-dough-method.json": "9b902e37fbd3bf9f2e63779692b1dc3c8e196a2f6a025d5ec7cb0a150b8f2bf1",
        "records/007-plant-height-at-dough-scale.json": "52b3e7f6170a13ac553fc2f2e2535df24aa503560bfa8ccec211ba06625b5e39",
        "records/008-plant-height-at-dough-variable.json": "98f55f98bb5994e377a0e26bf2c8db00e73e604230cb989cedd43902094133e1",
        "records/009-seedling-vigour-18-days.json": "1e50743590e2e7d1dea0afbe8720c87c5638f27658d1f4c8e3fb39b4cc10231d",
        "records/010-seedling-vigour-18-days-method.json": "0430f2442250032b3d7d7f1229adc983ba1147c5ec6f5185eb12ffd4ad263550",
        "records/011-seedling-vigour-18-days-scale.json": "2f958ed80e644f73c2ba51803c0b9e0ada78b423a8ebc32e83cbe56949b4dc17",
        "records/012-seedling-vigour-18-days-variable.json": "8d07001c4976d4e264c6bf1a1c6e38e05ed1260a6cd1512341144f8b7ce824e8",
        "records/013-productive-spikes-at-dough.json": "cb91f9dcd370b35a2935e7375fabdca5df9adc16cd0d329e7071fbae526c0724",
        "records/014-productive-spikes-at-dough-method.json": "79444053be3b52469aff34673cd9a535e2b06239c86703aaaa8910a55189e2e5",
        "records/015-productive-spikes-at-dough-scale.json": "ef9268569bc5d658b6335ff320ebdc1274bb778ddfab26cca94b3557a88a3373",
        "records/016-productive-spikes-at-dough-variable.json": "c1032b0d511acd9cc98a7c9a49170cc987a956ce931e35469274220c2f27afa1",
        "records/017-maximum-spike-thickness.json": "1336a8dc7fe65e1e799c1ebe71156d2510c294465eeef6ce3cf61b562d609346",
        "records/018-maximum-spike-thickness-method.json": "f15787798e5e7afa775573e30493685d65e2d9db65e90c98d8a35fb9cbc5e508",
        "records/019-maximum-spike-thickness-scale.json": "195f333cfe1fe55ef75b8a4d548b3c7480d872ef05c83a351d0a706ac66cdb89",
        "records/020-maximum-spike-thickness-variable.json": "aa8bab74509dab37a9bec1f6cb1b77767faaa90c6886d695f4768f22d8db2f95",
        "records/021-spike-density-at-maturity.json": "702c62b1c0ae1222bc3324e3b03820b2d7adaef1758c9864426397efc47da31e",
        "records/022-spike-density-at-maturity-method.json": "110fc397479f05ddc025935c62e8edba5b26a40c5b1b5fe34a0a96707d3e1aff",
        "records/023-spike-density-at-maturity-scale.json": "3e8693c956889e093c1fb9a0d8547fe8e7f23a1228fea01e1f82c5173f595d09",
        "records/024-spike-density-at-maturity-variable.json": "cfa04cdff326e44a439d50726c398d77e342e6fe29be98ccbfde1f7e052a9722",
        "records/025-thousand-seed-weight-twelve-percent.json": "84ef576a0b7a645d7db32cf6e83b32997f6769112a91de0ef423306cb56ee5b3",
        "records/026-thousand-seed-weight-twelve-percent-method.json": "1ae5a2f7abaec9ae64f43e54e2d8ec8911e0c17723ae0ef7b80808770b32a217",
        "records/027-thousand-seed-weight-twelve-percent-scale.json": "b52ed98066a7c19589ab072880a82a6bce36746b7a06c6a441bba589f50ae90c",
        "records/028-thousand-seed-weight-twelve-percent-variable.json": "73b05896119dedac17bbc233e60424b123fd721fcc56bd07cfeb6c51a07409b5",
        "records/029-a1-male-sterility-restoration.json": "78c66fb72c5f717cc0a73a1481be574e15c9ce39186e75a6d98de016afc69f4d",
        "records/030-a1-male-sterility-restoration-method.json": "ac32e31a548cdc199617632e731bb9d70bc76f8ba0c9733d2707f1d92ad22eb5",
        "records/031-a1-male-sterility-restoration-scale.json": "8d46affe63bee0c8c138ac27f238df7f0691243dc560c83b5e94aef00d349e34",
        "records/032-a1-male-sterility-restoration-variable.json": "51ad506cda8bc6a25c54fa65cee2c98aa5a0178043709f6abcdbeab5cfb28abd",
        "records/033-panicle-harvest-index.json": "0dd5347a639ec15455c40614cfb5344d4ebcc3ff0192ce17536334bce9ec80cf",
        "records/034-panicle-harvest-index-method.json": "23395e7392b643471d5166ab48ed6a6e69e288d451759bc9ee52788501d6ee90",
        "records/035-panicle-harvest-index-scale.json": "d440eeeee451ec69a82418ad89f55b40a43b026d6dd81fa523740ae8deffab3e",
        "records/036-panicle-harvest-index-variable.json": "daf05c5b9378000b387cf1bb616a1f56da090c7475fa5a368da55aaa5d610a7c",
        "records/037-grain-iron-by-xray-fluorescence.json": "1b1dd8333bd375dae3be033f58274538047f1e32ef179f479fca5f5111a22004",
        "records/038-grain-iron-by-xray-fluorescence-method.json": "22b78e74bdf156153b2f2afe06498c385dfb6b0001f708ca8653b89e1f73d395",
        "records/039-grain-iron-by-xray-fluorescence-scale.json": "17c6535f3b8b8d441a5a9b8ba799ac5eca3c020650f44c5f5ddefa34374f8404",
        "records/040-grain-iron-by-xray-fluorescence-variable.json": "abbac3c9b3e55f0dad58f0aad5f34f0c1ddeaef70f14feb1a08775d39fab99a4",
        "records/041-grain-zinc-by-xray-fluorescence.json": "35f395e3f02b9e9c8cc6e77d215f8b0ff37765ef64e9c7b82059f03181258258",
        "records/042-grain-zinc-by-xray-fluorescence-method.json": "f431b89e8c6800ef19c13ca1abbe323c8f6a4542bd8907173a5d82af16326143",
        "records/043-grain-zinc-by-xray-fluorescence-scale.json": "b7def38260ca59a84b03bd8172b496edff84d83f1854cdec0e31a552d0102aae",
        "records/044-grain-zinc-by-xray-fluorescence-variable.json": "e5cfd04fd8b13239fb512661f36c8ad6b41cffc5370243c1b78a8ed1c674dee4",
        "records/045-first-stigma-emergence.json": "e2f2e0ac79669c4247287700a17e5300f5b27d6e69d918d4c0e50129edb67c43",
        "records/046-onset-of-pollen-shedding.json": "722e2e9cee95f088e8858e40ea9fcd0bfcde2c685c3b788301c348907cbe8d61",
        "records/047-protogyny-interval.json": "2eef465e67c7a75f1ab8a228e1825ce2ef5f18b9da2b53f9d8e4627e07ebd45e",
        "records/048-downy-mildew-incidence.json": "b673458eede69ac70650a06e6d132b56cd83d8a43c12454cbd39e6f92871519c",
        "records/049-infector-row-downy-mildew-response.json": "132d16797b1cb2817170ebb55b5ea58722b7c3991f8dce4b9206ca22f17d8201",
        "records/050-stigma-receptivity-assay.json": "7a1c99301c2f78c9aafb763c00a20860cc74acfac5cb5fea7b92cb1b0c4be849",
        "records/051-grain-yield-per-area.json": "dc37e0ee00cd57a80dca6c7980ba9c2376aa15294a8dc8a0993b4784eced72d0",
        "records/052-root-system-development.json": "021642c579f7477d1d1c86b440f9678afce9ec8a6f1ead3b2a2cc154dbee30fc",
        "records/053-female-flowering-fifty-percent-protocol.json": "e70e9b9956ee164b0b23919fa22a20e4d21192ea4dd4c13e1f4aad5adc86f453",
    },
    "groundnut": {
        "records/01-main-stem-height-1992-trait.json": "9b6dda283dad7fb684026e12281cc84da77dcd241cdde841222fd534d931a030",
        "records/02-main-stem-height-1992-method.json": "a53ae4bb6a2c94bf2b67f756c02a0abfdc89a573e93057c9748d88e643e928b7",
        "records/03-main-stem-height-1992-scale.json": "e11ec94ed45bf40053106e510e09ff6b7db6d01df2cc267846dd41b6e8e4c082",
        "records/04-main-stem-height-1992-variable.json": "1d748976728a9ff340aa4ee39150dacf31da1f27a689f9ba75bd9cc504d48c7d",
        "records/05-plant-spread-1992-trait.json": "4f8d31332b80d84722f3c9c5fe83b5e87cf0e5376827ea0106922d85b5f5a932",
        "records/06-plant-spread-1992-method.json": "9abdd439393f6881f553d50e5d07c7333eddd44634d68ab041504eaf22379f68",
        "records/07-plant-spread-1992-scale.json": "6f7f73e11a4750c09ca54a555fe9986b5ff58c532c9f2bcf3d7cf615be4bd8f1",
        "records/08-plant-spread-1992-variable.json": "2b860f0d772f86e29294e715691a466c2b315a40f020668cc4ad10db05d06734",
        "records/09-mature-pod-length-1992-trait.json": "7358f9ad85bcb5157e90d7c72b4bd09fd6e1a377a9cd3dc76a51f469c2432179",
        "records/10-mature-pod-length-1992-method.json": "0c0785e185d7055c383e11df35fb9a4d27db5deeaf7392d8a80acbf5f775c854",
        "records/11-mature-pod-length-1992-scale.json": "7995393de385c7443d895b26a7213989ae2b1e053b303ef1b726346c32cc5ead",
        "records/12-mature-pod-length-1992-variable.json": "7a9a868031d559a141f22f9ed444e689890fb6846ccd59e3d959bd59d2a6001a",
        "records/13-hundred-seed-mass-1992-trait.json": "0d4e4e2573c94f9bb8b5ab3c21a040e2f22c330b64d73c0f4024df6759c9cea6",
        "records/14-hundred-seed-mass-1992-method.json": "dd3c399827bec2ef7fe7c551a6ac0c5c47027725fc1147f4ab45ae659df3d486",
        "records/15-hundred-seed-mass-1992-scale.json": "83038cebb3bf26199a90e3e17d87206fd96e7c1277517215971f081cb954c4ab",
        "records/16-hundred-seed-mass-1992-variable.json": "0b8dca83a89a5b2c3424cb9633c720a55024b71b600b55c3d5ff991f218dcb2f",
        "records/17-late-leaf-spot-modified-1995-trait.json": "1f41842664e18d95f089f29606685b5a70f17e3da8e57207344cca9b47767767",
        "records/18-late-leaf-spot-modified-1995-method.json": "39be9cb038b5292b92c4da60b36f5a5e50447d7ce6cfae27a05df34939b872c4",
        "records/19-late-leaf-spot-modified-1995-scale.json": "218f41aaa6cb1616c24f0efb043d4cc95a0925af23a7a75abe70dc52eba1f7c4",
        "records/20-late-leaf-spot-modified-1995-variable.json": "17d9b90e28c5a9eed412a273ba4a67bf930a0b252bb3b557aff83c22d9837dae",
        "records/21-tagged-flower-to-peg-2022-trait.json": "c302129f264d5a729ad98c998fafc6611d9bd745f6dfb98d2853550a6766a617",
        "records/22-tagged-flower-to-peg-2022-method.json": "40532802a4d2f089ee3e2be5f132af6ce2922f62a0d82978075bcfa93997119d",
        "records/23-tagged-flower-to-peg-2022-scale.json": "fe09d7b89e1390d9aad7f93d3f405e27267e375ec6280c97f6c33035cb1d1a00",
        "records/24-tagged-flower-to-peg-2022-variable.json": "a9734613db62fff9d8b0d80b398eec1f3b4a0693be5a1f86e2b6acaa644ea2b0",
        "records/25-whole-structure-peg-to-pod-2013-trait.json": "c0422f4e0f5353cb2a0edadbdd915dd79b8d337f2c39104b199dd4560eff9a41",
        "records/26-whole-structure-peg-to-pod-2013-method.json": "8b78d4721c77723ad978adde852fefdf2b9583338a0bd4ad2ffe61c305febfd0",
        "records/27-whole-structure-peg-to-pod-2013-scale.json": "8bf37acb8247f31846d12168d7cc136ba226ef2911ff5f371d515cbd3fcde3cf",
        "records/28-whole-structure-peg-to-pod-2013-variable.json": "e525f880a682a0641f46f90a23b9fe518399d2238dab7429b5c212349634cddd",
        "records/29-mature-pod-share-2013-trait.json": "e94a550ae8c70dac02b0592cab70c7e6d3f4ef6848edf5ae1dc55a28bbd63e57",
        "records/30-mature-pod-share-2013-method.json": "c2a5b38f91a6151191097fe2c8ca7ea48feb9d5c35fae25e9883fe55a1025b49",
        "records/31-mature-pod-share-2013-scale.json": "19815ab15bb072dd9f332db7da46a0f067b8c1de3c2832908250906dc3f45cb4",
        "records/32-mature-pod-share-2013-variable.json": "f400a00e48f48998ded30aa8379a315994d08c55258f0f31f33fb0818b6c4d1a",
        "records/33-flower-peg-tagging-protocol-2022.json": "2c667898a6be42a3cc28813be043832323945c69941747cf824d1972ee263f21",
        "records/34-whole-plant-peg-pod-harvest-protocol-2013.json": "d6899a86826c22d42fc3e24144fdcca5b2472f3fc295b98fab5a9dc3927d8ecc",
        "records/35-modified-leaf-spot-screen-1995.json": "35550c4655e03b037bc27c4703a50d7b8e985eec20b291a024a3ef17ad813179",
    },
    "pigeonpea": {
        "records/01-growth-habit-1993-trait.json": "5525ccf04113724bd95bd65afd4b6a2a74c298178120f49c4fb797311c1c2c11",
        "records/02-growth-habit-1993-method.json": "f1c1657a3382926474d002fff504cd6e20dd4b0d6afc09bfda0fd46db52a90ca",
        "records/03-growth-habit-1993-scale.json": "99aacca2c60cc1cb452958f0ec710b66cd71140d14e6dea925e12430592104ce",
        "records/04-growth-habit-1993-variable.json": "f94ebde5504e4c1ece87cd741871c1785057a41672c8f4cf52b4acd5a9cf6cb0",
        "records/05-flowering-pattern-1993-trait.json": "03baa51fab9f8af8ba91973a7ce1a1d1db2c15269b5837c6cbdb4cba7addc855",
        "records/06-flowering-pattern-1993-method.json": "b7b23b40e0baddf62cf7e5ab30c59b1b4dbf8d09b344b3a372c9ce3614fcecb0",
        "records/07-flowering-pattern-1993-scale.json": "43a705ea78b85ca2cd156093f75412e0ffb8e83b3ec8e477cb94c62517623386",
        "records/08-flowering-pattern-1993-variable.json": "2799f0c748705bdfe47637e5faad8a334b5eaebfe61b00f56f3d259edf9f28e6",
        "records/09-half-flowering-days-1993-trait.json": "a1d88c85a6466fa133749ea608b4a2e4c710ee248138d6e4a794375a926cbe32",
        "records/10-half-flowering-days-1993-method.json": "00906f3c1e37f170df3afdf64a00ba6809f08b968f90128c2281c1e06e06a830",
        "records/11-half-flowering-days-1993-scale.json": "fbed7e9ef1a8b94f85c79a3d3ae2344226ba88441507edf9da0cef484375e431",
        "records/12-half-flowering-days-1993-variable.json": "0eb3786c8c7a964ee80f605a86e7d20c717a5b7d2c963b9b350475ee92ad98e7",
        "records/13-maturity-75-days-1993-trait.json": "643cc8a12835412a37cebdbf6bdc793e1a84c376abb436dc51c7ce53fbe29f5a",
        "records/14-maturity-75-days-1993-method.json": "4cb78378ebdc38f6fba846cc06fe1a7e3f0eac0baf75c18b8557e74ff335c1bc",
        "records/15-maturity-75-days-1993-scale.json": "fb69b7e2f910e6dd4aedd5b386bfe00bcffdf195d008985479766642fca9e35e",
        "records/16-maturity-75-days-1993-variable.json": "f991b3e6580e09b4df43da9d706f5092bf965823e9a02b61abd7bbf2d0ed5a0d",
        "records/17-racemes-1993-trait.json": "a34bf18ce8e8d55d832e7b7b72cb5cd6fe5ad6c1d9f3b94b2ff4921f32bb8b4b",
        "records/18-racemes-1993-method.json": "e030c9528b836a09fc3367ce427a8beaa5555ad6f7fd56adf88c2c38ed6586fe",
        "records/19-racemes-1993-scale.json": "d39ec3c73a0f42cf15cdeb2d0150a74e9f2f339ced74aad0a875d4d1eef2d483",
        "records/20-racemes-1993-variable.json": "4a8c6a6065d18cf08738efa647caf9bb667973b72ba0b30ae4de7db387d76a53",
        "records/21-seeds-per-pod-1993-trait.json": "956a7a86fdeb413cde32f9e394472bb52fa370616904c01ca1dd8ea37261f66e",
        "records/22-seeds-per-pod-1993-method.json": "8b489cbf6ea06b1ec5f2786b62afdb197489b7442984e5468f1d61bc043a65bc",
        "records/23-seeds-per-pod-1993-scale.json": "34350afad1d3f2f5ffaa289fd5834fdbdb2ecb6f26d72ba11d409b25e09d7556",
        "records/24-seeds-per-pod-1993-variable.json": "2c54a88c2c908be569af4b05626232e5e397a3bbc4d13be4af71175eb78b560e",
        "records/25-hundred-seed-mass-1993-trait.json": "389a76bcc3bed0aee3b95c2b8f36ebfddcce3ceeec52406e65611f1e3f430b3e",
        "records/26-hundred-seed-mass-1993-method.json": "a955025044b6de352e42f9aa7cff859a5acea65d24e205ea6373fb0f5df6d8da",
        "records/27-hundred-seed-mass-1993-scale.json": "a6aa0a330f9691ff44334b90c99cde42a31f54772c44743233ce82665bf9aea2",
        "records/28-hundred-seed-mass-1993-variable.json": "d58fd504dfd433ec9dbd20023155cd6e6ac6dd5f5f192864c2d4f57a823482f6",
        "records/29-dus07-half-flowering-trait.json": "44c5c62f0cf09cff8f9c17c55ba73a5a890c735d5ff5c568765518ccdb332b12",
        "records/30-dus07-half-flowering-method.json": "5865112fadff89eae2ce5799debc541fa255fa31a7e5f73ced3587f376ceb7a3",
        "records/31-dus07-half-flowering-scale.json": "1ebd411b5b79ba470f48c185270374e07639bb70ff81fafc62db9e9016dae350",
        "records/32-dus07-half-flowering-variable.json": "14aafd5289e4ef0aafcdcfb1e77086975116a6ff34519f8d1fdf34d9b2982f68",
        "records/33-co-plant-vigour-trait.json": "94630341779eb2df11226e6fa14b46ecc1d7d7efc9f5d321614c0043c88a6309",
        "records/34-co-plant-vigour-method.json": "4edbda61cd1ab3548a055df08dfc20672f1c11032d5527cded162ac812becdd8",
        "records/35-co-plant-vigour-scale.json": "eff7547a92a78dfd197e214a990fc5720716f10bb963411fe303caa9f42f28fc",
        "records/36-co-plant-vigour-variable.json": "b8b3dccd012452c41efd2a11f5519df0defb7bc1074199bd55d8c20907c9d97a",
    },
    "wheat": {
        "records/001-trait-heading-gs55-v2.json": "7b8763a2c49f69e93397c16c3d23117436092691f89fd603dcd8f96ac5ef4c86",
        "records/001-trait-heading-gs55.json": "0189c909518e190c59f560508bb094459b69adc3fbf939896e00207d1591c651",
        "records/002-method-heading-gs55-v2.json": "3b47c162d10adc7076176ad1669cd70fae398cc5e4223dc33abf1d3916b32ae9",
        "records/002-method-heading-gs55.json": "b257256d016d9241ec69306e9fec2a10cc88bd52ec6fa070fe93cc49450ede22",
        "records/003-scale-heading-gs55-v2.json": "1652e3a845e68269f7dd90a183947902804d56af6e0eef0b50e06fa3a5ddf4e2",
        "records/003-scale-heading-gs55.json": "accc388698c9743c8bb652cc69a37775de274e83a2f2a1446f425894bdf54c3c",
        "records/004-variable-heading-gs55-v2.json": "d8f49f629d748ea47011fee2ca51776f53fb3575aa101d1054ab35277ecabe85",
        "records/004-variable-heading-gs55.json": "cb4e193728ca934af37a2d2d13016969169da930422cfbea9d8748a8a127da89",
        "records/005-protocol-heading-gs55-v2.json": "ec2fb98c407dc8a416f0297953c6bad9dce697c613106c2abfe8f0c098998e5d",
        "records/005-protocol-heading-gs55.json": "9d9fbedcd688453ce48a617b9b186da9e93f73445497791b1b25d277eb427715",
        "records/006-trait-anthesis-gs61-v2.json": "d788c99517fc17b01956367ad910c5fd18e36447c042dd5ab23f6812dacf3e70",
        "records/006-trait-anthesis-gs61.json": "2ae2894cd2de8182214f1f8e644fa29c71894e3f224f0422714dc1d1ba5df9ed",
        "records/007-method-anthesis-gs61-v2.json": "e2a64ac88aad0b7e4c13da76068755f4323a1a5572192719902a929222a7310d",
        "records/007-method-anthesis-gs61.json": "0ddf690217be6995b8cbe591de991534ba7f316969af3349b6ad9adbea0a22e3",
        "records/008-scale-anthesis-gs61-v2.json": "5247702071956484939bfa1e602850374df84268bb6aa4daf14cb7cbb1309034",
        "records/008-scale-anthesis-gs61.json": "238ea3fad13be5f2902a14087e18ae0a451b08692802275f07ba340e1db5d4a0",
        "records/009-variable-anthesis-gs61-v2.json": "5205025488a34d8f4e4d643039b4ac2a62fec40cca8dd981fa32bc81eb5873b4",
        "records/009-variable-anthesis-gs61.json": "c4fea1982e2c0622e1d0c8aa01e05c612bb36c88dfdff65635a45135111ea6e5",
        "records/010-protocol-anthesis-gs61-v2.json": "552c538255c4b605b11063ee63c8a63cbfeeb1488e5c41045e8d0ee7f9b79226",
        "records/010-protocol-anthesis-gs61.json": "d99d6aaa11193676b62740a296c32337c605aa9e7e659fa88129d638562c59df",
        "records/011-trait-maturity-gs87.json": "3145ece4d2cc7483ebab05353ad6b3e66c24e0c66b8e98ab487afc0ddd7e82c6",
        "records/012-method-maturity-gs87.json": "91892ecb9c75ecdf7a3f27c1f4bf78499a8c2deeae537d099558163496933030",
        "records/013-scale-maturity-gs87.json": "3d16708dc4d5c33a1f607e80e7cf1acc1e195c258ce9ac8d93e954c05fc071e2",
        "records/014-variable-maturity-gs87.json": "eb00cc667a3f973d9c58414fa6e22bcf72438a8166ef190b2c1ecc97c47b7dc5",
        "records/015-protocol-maturity-gs87.json": "d80d0fc3a14d881153fa5311282af3c65fa6674410d59cb9eaa1993599c70fa5",
        "records/016-trait-grain-yield-dry.json": "88240d93ad4152010f68a5569ffe9869d6302321690dc85dbac33228ebce98ce",
        "records/017-method-grain-yield-dry.json": "77f65b4530b805bd065889e27dd3b8957eea519dc9a522e33bdf89c0af0088c8",
        "records/018-scale-grain-yield-dry.json": "cfee09de64bb2ff7278926fafc601077b8a7b44f5602959aa08fb87590da2f03",
        "records/019-variable-grain-yield-dry.json": "7fe28ac9a3bdf740c520d832e763cee692c7a962f3a627aa771c6488bb874e36",
        "records/020-protocol-grain-yield-dry.json": "d54d624249f8578b8467a1a8e95afa57bbbb195336639a7249c549aa56ab453e",
        "records/021-trait-canopy-temperature.json": "b3bd058424bec951ce1afbcdbf67b2f921b47dd1a02db12c3a38decb3c77aed9",
        "records/022-method-canopy-temperature.json": "42f47151d4dd823339fb3cdcf99f34a5a1088506490c2464d5ab4edfbe25ac4d",
        "records/023-scale-canopy-temperature.json": "d931ae9fd5a07f9ea09058112bb457c0364828d0194eafcd88d08ba039f05274",
        "records/024-variable-canopy-temperature.json": "74cde124ed7e5d5cc608a7c0839f3d3d42d3e880f5b206c706f96b04a4f63661",
        "records/025-protocol-canopy-temperature.json": "78d2bad733223fa5e8ee5db260decd19617e9ac4846fb44e2a4f48a6557dc08c",
        "records/026-trait-rust-severity-cobb.json": "23baa28b60f31918e4bcc7b36686ccbc7824fa2f140b731aa47fb1b0ec6cea32",
        "records/027-method-rust-severity-cobb.json": "c6012e0787de7f75c56fba6ff21fcb69241a2ad301dc676bc929f42fbd42083c",
        "records/028-scale-rust-severity-cobb.json": "d457c67cbda618e512b97d42596c5ded2d7f4d16db7159e5633e5468942d5333",
        "records/029-variable-rust-severity-cobb.json": "8f444e789ad7ecc164684a3878adaea9d4c2d96ab7e1d6051a020a434bb2eff7",
        "records/030-protocol-rust-severity-cobb.json": "be17f085edd2e2f19947dd2d691909d8bc1430c32ac831de1063a8bbb5241e32",
    },
    "maize": {
        "records/001-trait-anthesis-50-v2.json": "0894388e209875d883c0d58f3b92a2770804f3c5768af061db18147c5b98d1aa",
        "records/001-trait-anthesis-50.json": "5355e2cbe9cf85a5890736a134eee8bb1726fe87975f29cdb1d430404f85a2ea",
        "records/002-method-anthesis-50-v2.json": "0845e6cc6e30cdd66a170d9bc2ba411f23f573ac0b707dd2ca6925462b1fb191",
        "records/002-method-anthesis-50.json": "6cc936f0c2b1590b16e416c02683de3e16524e009c9eb66b5772ce5543ed2ab9",
        "records/003-scale-anthesis-50-v2.json": "b45a909906c50a6ec46566bd3da6ac67777464c84752c748542baf4288a35b64",
        "records/003-scale-anthesis-50.json": "916d18ea052838f2aa07e7ff1fa6968700fb19e5906a4a8c3cf6187e8916b1fb",
        "records/004-variable-anthesis-50-v2.json": "c837aa6263498e6d804e28999ff1b2db1865158f30aa7749064a228b91b206ec",
        "records/004-variable-anthesis-50.json": "c59a45378bc05c1bd294bd1c891d6fe2ef5da760d3bd59bedc27425fd94c9779",
        "records/005-protocol-anthesis-50-v2.json": "cdb9bba30a1cea538996c315ffa51709005c20bb8348ea3c4ce7d656d300bf61",
        "records/005-protocol-anthesis-50.json": "9c173587b3ed77d8fdc2d0a89cd4a8f753b5a87682a2ab1f4177d37cb2239d7b",
        "records/006-trait-silking-50-v2.json": "c38e8499a5c2f5ef6cadbde4c0297d44e8bf86002d6fc83b2e466355daceea13",
        "records/006-trait-silking-50.json": "3577f093cc0116162f09a1832254f05bddaba508d04d22df6baec3da25cc34c7",
        "records/007-method-silking-50-v2.json": "6628b983ee53ddd8fb8e754ff8a9eea7568b6064e0a8cf39c5f7309259bbc47a",
        "records/007-method-silking-50.json": "e0335809a7c3fd31ae85b119f5f2d510ba8ddd02c4860d0644de82f17412fc66",
        "records/008-scale-silking-50-v2.json": "e0a92e99628e444c87887661cc7765bb6f88719534c89357374a763ae1e0dab8",
        "records/008-scale-silking-50.json": "dd3e657daf684fc60f739d3bba38251a4a920614b17fb5ddd787734892d5361f",
        "records/009-variable-silking-50-v2.json": "5f0e005092c40cdc3b8a635023be6571e07b5b1b5a6cd3f08b79f0a903d55b73",
        "records/009-variable-silking-50.json": "f7c85068da0af838ef4354a490520a018e366ba40d2ac31bec5967c73cdfde0c",
        "records/010-protocol-silking-50-v2.json": "adc0f185542cec562cfe65cf5238b6f32b78d9efc16119afb2686986f9762089",
        "records/010-protocol-silking-50.json": "ecda494b4478b9d9d19f72e95e701d7411f5bf0bb95ac61e8917c27cfe594ecb",
        "records/011-trait-asi-50-v2.json": "b8e34d09b259429d561b389bfa14b33b910e7753a86210224dcf15e2d73af126",
        "records/011-trait-asi-50.json": "c6d001a15b8387fde4a9858c383ef6b280474b2df01a38c7092e0063a53483b5",
        "records/012-method-asi-50-v2.json": "57c61b2e19649efcc57ce6a73741107d225eea185b91c5a85c1ab91cb524d5c3",
        "records/012-method-asi-50.json": "3162f925a4ae975e027b83e5256e366bf7eec554b4fedf93c873c4418a7e3c67",
        "records/013-scale-asi-50-v2.json": "ec1240e93a21df47ff606f70c029dbf35dcc1fc12ed1685f9da2c484bf119ce2",
        "records/013-scale-asi-50.json": "67768372b6a18f0425397dda65ee27cff162af20ab331405c015ef8d817fea19",
        "records/014-variable-asi-50-v2.json": "b69d7f1c89a2399749ee1463c0904cf26202d1e8d7416b39932b15e70ec125e1",
        "records/014-variable-asi-50.json": "e28b6ea466aba02d09c9e14249a386d137aa70d34cc6fbf70f9d67f8536280ed",
        "records/015-protocol-asi-50-v2.json": "fbae433d7ed9a081127b9d3d6ac9ac1d157e24d518c3ff097a64d9f7173103b8",
        "records/015-protocol-asi-50.json": "26ac7b3435d3d278617ad9984775c889bf5162f71db35758dce3cfed9457fcfb",
        "records/016-trait-plant-height.json": "e413b451592ab98427e79edac1493e32f886f0aa26577f8415a136b1be0a0be1",
        "records/017-method-plant-height.json": "bc749df542d5c4dca1f59fa6032f47449f138e720360d2a7c55dcfb55db4ecea",
        "records/018-scale-plant-height.json": "5b941592c608902bbf27ad2b62064d170bac8fa5399c4e62063ee5562fdc048f",
        "records/019-variable-plant-height.json": "d062a824e96b77bd8bb70dc0e4f265761da4d8c97ccf833a5f3314ebed01b548",
        "records/020-protocol-plant-height.json": "f6e21264e701c3bd303636af29cd1a622f1ee912bd90ed5b4d7641335edf4be4",
        "records/021-trait-ear-height.json": "7fabbb9d415c4c0c62fb31045b71dfb4f37e1d967c10b1c5a2d41fce1af2eb75",
        "records/022-method-ear-height.json": "0a576690586c6d05d6873a19149fe869fa351a3a04c8f257fbd8fbf5f79d1533",
        "records/023-scale-ear-height.json": "89ec5c05a6d1871ef8ebbcb9a28aedbc2d0319a8e40b3eb3a88f8582e4124219",
        "records/024-variable-ear-height.json": "6fe165a8d8cfd8ab82af8a2f63fc0c31e9cfd0b84c789620e0eb2c4f4e9ca9d0",
        "records/025-protocol-ear-height.json": "1d00027609f2351324448bbe04ab2120c3ff72dff93a3acab7170bbb0323d282",
        "records/026-trait-grain-mass-plot.json": "7c9a5d62def1ef2d91293798e4bd87d848ce1d82d6184fdd92629a3ac4d0ba79",
        "records/027-method-grain-mass-plot.json": "2048d471c5b6c05ded5740890e94733475bc651877f9d9a0493cdea93e9ccf28",
        "records/028-scale-grain-mass-plot.json": "3e53999bd635ff2c2fceaeb999d1d0cda9e07cc03a8841862dbd2ec222e79cff",
        "records/029-variable-grain-mass-plot.json": "91df56fe844798300387677e0a6c8e35ee6a5f15849b741b73b6cecae41a3d31",
        "records/030-protocol-grain-mass-plot.json": "8a18bf349ce3346c0f51235059a1eb29e7e0d45aadb64a055d3d30f2283ccffa",
        "records/031-trait-grain-moisture.json": "6809250f14ecfffead23ec5524cffcc7f0493c7a14dd9dc00c1017b27aa7687f",
        "records/032-method-grain-moisture.json": "869385d658196228efd64e9cc26417130b2db39c94a31d672f7e9f78b1e87be0",
        "records/033-scale-grain-moisture.json": "f01e0b6321991d6f5edf5727d5f9406677f6b04d1302579bae24bea6f96cf946",
        "records/034-variable-grain-moisture.json": "261a18fa8e9d3b9e18e76f290254d80c782d71f5d233b69064a9c73d730d7518",
        "records/035-protocol-grain-moisture.json": "b2ff67320a98071d45836bb8d486c9461fc2116ee15417dcedfd400ed8886cbb",
        "records/036-trait-kernels-per-ear.json": "89e08b3fc95341e449e8558f1046589809a2ad1db653ea1582f1d5ae99f9a4e4",
        "records/037-method-kernels-per-ear.json": "073a1858c1610c3e79f621844975b165972ac8a9a772233a48506aab4ffd1fe3",
        "records/038-scale-kernels-per-ear.json": "6cc00da6d581c09e0b92b24adf3c95dcf822e5e1bf9525805d6096ba39ac01d1",
        "records/039-variable-kernels-per-ear.json": "bda6fba580fa8e32d944444ce3c8d50866bdd235ddb93d454baf20ba4e6c4f06",
        "records/040-protocol-kernels-per-ear.json": "a675d82b6a02b96348bcb63013a906903db8e3f82064fa95d65476fc24932511",
        "records/041-trait-leaf-senescence.json": "280d293671b47c988fe4eb3db4f7003a94c0326d6a4f621fc151dad2609559f4",
        "records/042-method-leaf-senescence.json": "d3423725b2414bc825ba4436d5fa7a409f1a611d164f1035c3ca39e503aea2ed",
        "records/043-scale-leaf-senescence.json": "6c868f1df417e3aaa8de1d33d6f79247bd417d73f8e19a6860c501ee61b210d8",
        "records/044-variable-leaf-senescence.json": "78a7d488c36c417be297b5522cefe283b05dacabf97ee0921d2deaea59556db6",
        "records/045-protocol-leaf-senescence.json": "904ff64a944783f8946d8b4e8c791c4ba936eacdb1d10832b9de06b8322b15ab",
        "records/046-trait-leaf-firing.json": "7a82a9435d03e129fa7dbc18070eeb1e86e0628953802aa3c1cd896224e15317",
        "records/047-method-leaf-firing.json": "879f0c51cc70e4e50b1bb061994301104fa8fd9bdbfbe6e5b1a775a2210a5cc6",
        "records/048-scale-leaf-firing.json": "4183095421951bfd9a705224d1e1d8ad869b57886d6c7be57e2846ed1e8b2def",
        "records/049-variable-leaf-firing.json": "1931d951b60b2f626d39bcac925b4806ebd2b4e107613cf157016db4f4a2c184",
        "records/050-protocol-leaf-firing.json": "90d8916d112f24df17bd7ca6dbe7cee296c88176c9bb98929ab8d0dfbb11c1ff",
        "records/051-trait-tassel-blast.json": "e978c69f154d130b07f20be3c47cf967a61da65e832feeeeb0c2bc8c8e6a4819",
        "records/052-method-tassel-blast.json": "1786d8ce50377bd412289ae48318d2777590571733717cedb37470a6e0756913",
        "records/053-scale-tassel-blast.json": "527a1896d8c297d93c64c4a3a35cce6a1c7120b4bf1ca94ef0aaa96d4394b237",
        "records/054-variable-tassel-blast.json": "cc6c2988619b24302690a4091322afff3a2071e0a6f04b94dfa20907ae5cba89",
        "records/055-protocol-tassel-blast.json": "243d830140039caa8c76d7fe3251b1cb23b2071aa58e8661d1ce56307e062b28",
        "records/056-derivation-asi-50-v2.json": "2de087798341d856946dd1a7cf513bfd5486ada83838cf0358a1dd4028216bb2",
        "records/056-derivation-asi-50.json": "981620b24e4385241f3ef493c6c16d3b70ed0b8b29aaeeee0ddf086fee99ec58",
    },
    "cotton": {
        "records/001-half-plants-first-open-boll.json": "3621c44559df517004b51b8fed82345cad96ea8c164df1b16f6ae279ca5f1008",
        "records/002-boll-opening-habit-india.json": "ae84c4ba57159e9db9dac85e75e63d9f73f4caa86b13d65fb72909d1239be5ef",
        "records/003-open-bolls-sampled-section.json": "39abb75b90bb4ba9e6b65966743d3cecf539ffc8e6e69726c77277c2db350d28",
        "records/004-fibre-uhml.json": "10daa15434dd616bf38a91c519dd10e212cbbd8437cd9dce79dd389e279536a3",
        "records/005-fibre-2p5-span-length.json": "963cbc12295c5454053275f1dd52dad6ba300b4ee2b176f76415d9cacd82b061",
        "records/006-fibre-bundle-strength.json": "93729b79932989875339e9f287e283849aade5ff01ce684f58347e8ffb6c8cf2",
        "records/007-fibre-micronaire.json": "4a61459adbeb5063aecc206d833906943726caa8bbd2642f3159411c0887c05f",
        "records/008-ginning-lint-content.json": "1b9f292617daec017739cb1052965a676af00c141a64990c8fd3385ec69c51f4",
        "records/009-hundred-delinted-seed-mass.json": "0864660995110abdef3053feb927cf7916e6a54e6f4947624610f7303e30ee9b",
        "records/010-lint-yield.json": "e4f0c45ad3f4e68842046921d2859148c732dd3b7a04c034dea50b3947083b5a",
        "records/011-seed-yield.json": "0a714593ba050998f150a33442929b92c5c8dc5d1134671ef9c86a4c258eac73",
        "records/012-seed-cotton-boll-weight.json": "3035e23f75d20da72858f3e2f32aa9e318cad1f010ebe8060874a68890028ff7",
        "records/013-fibre-uniformity.json": "0d9a18ce781fa54dfd8289d380a4c038456f8a9a61fd4af5be3f692b59ddfdf8",
        "records/014-fibre-maturity.json": "b18893c0b32ef07d2cc4685a4f22d12213052ca568d1ac96a3d7153a175b506e",
        "records/015-half-plants-flowering.json": "62c1b32cf44e4f8c630cc81455c7b71c7880a972e900e2792e675e1fd9db558c",
        "records/016-cotton-trash-fraction.json": "c808ff6ad893ba5973a8631f718d08dee46dceabda43d551327b7858a82ebc95",
        "records/017-first-harvest-earliness.json": "61b4014467e8939b50d4b6d8a69a0429fd6fb318f8d5aecc30ebbd46d7a2eec9",
        "records/018-leaf-shape.json": "b2d0e3c5b33b9dc37fe03b4cb5048ef28898da3ea7c75cc952edcd0600d31d11",
        "records/019-plant-height.json": "a4ab90fb8cc5b70b591a3a1312570f771c878f91bd827b1f5859ec58cf492330",
        "records/020-upov-half-plants-census.json": "7ebd1bcf4f3f431a4f2a6b35587cceb4b9385dcc89b66aef51c456053f1cbc53",
        "records/021-india-opening-vg.json": "afeab3301b87a436832433578207a6b26f92f76a0505ef34bab5c63c0c1ae937",
        "records/022-north-carolina-boll-count.json": "b68eab2930c58e7f442204671aeaca3c983f6061b4424337409e940a280b6ff2",
        "records/023-usda-uhml-hvi.json": "31da206d7d4ec1893ee1f4279d331b682e569f81adf0ca73ff0d5a8c1cb50f5a",
        "records/024-india-span-hvi.json": "97950e2409583ec40315b893dfe28e5f1a97db8e3a46e0d7da9132d802180ea3",
        "records/025-usda-fibre-strength-hvi.json": "b5ecdba3693bcfa327f41c3c83f6d023ad7f5faafbc565ed69b6e5dafedde2a2",
        "records/026-india-micronaire-hvi.json": "cef72ab07c6acbc0ccdf8f56ea145f315d46e7292e257e7aae0f3b068eca6f6c",
        "records/027-upov-lint-mass-ratio.json": "8dafb7511cb523fb2fe3217619111b685da1e6f4d9401ec24a38eb59180ca55f",
        "records/028-india-hundred-seed-weigh.json": "aad1d6870705498df19a7f749af27b8d4581b0c711bce03c34365c6b50f94091",
        "records/029-percentage-0-100.json": "a3700aeea5f8b28d4785062b1c14b75d7def46586a628715cb1b35f366a212d6",
        "records/030-india-opening-code-3-5.json": "f38e90d00fe62f413f53cc5518d9d83b852cdbd4502c62e204c2dfd6dc50a35d",
        "records/031-length-mm.json": "0e15b159ebecd40a1f0906094d90a582139af6f4e817028773549759584cc976",
        "records/032-usda-length-hundredth-inch.json": "98ed69c5239ab976d80345a84d016c3451a55709c4cd35438e4d9d71272aec4a",
        "records/033-bundle-force-g-per-tex.json": "e275697cfa79c8a12a304921fc38149d5fc062e9f6189b4d9a721fddce82fd4c",
        "records/034-micronaire-index.json": "3c41b283f398ab54e8b012afa412a30527af82e9960615a2995c95762f2515e6",
        "records/035-mass-grams.json": "4ea72131d5a19461c2475209a2a895613f0119e176b7af7d6819fa936b8cf7ee",
        "records/036-upov-half-plants-open-percent.json": "34b3bab704d869e40e78e4e125abc7de691521fa3547e4d00ba78fae939bbf88",
        "records/037-india-boll-opening-code.json": "2641b55059d4a462411ede5450a48f44c8b796d95c445b1ec9cd9c4912a6a2ee",
        "records/038-north-carolina-open-boll-percent.json": "a40515fb0b0fd024c5b89898d8a91bdc83f91d43c6b29091bc8ee59e2c93109d",
        "records/039-usda-uhml-variable.json": "c7afb60cf4656b354de338f4ca720d6c8604643b4ddf6d00b8b918ce9d713a98",
        "records/040-india-2p5-span-variable.json": "bb51e4b0f247485fb821378bc3257b8e455f8f9ea4a87949c5f44a3a7245c9ee",
        "records/041-usda-fibre-strength-variable.json": "947ff1cc00d2966716dcb9a7095a4c9b9587be44fa1c41b4c44eecf97d3a3289",
        "records/042-india-micronaire-variable.json": "63a853e91a5a99c6c41e76e084eaa692b7d251015bd2a2deac045c5766793138",
        "records/043-upov-lint-content-variable.json": "e82df4c59ebdb5f754c9b93e6036848a80adb7926aa3f37de68c3c6a29018149",
        "records/044-india-hundred-seed-mass-variable.json": "1b6408747a82546ab62ab4c23a5aac8c7e123c0d56053b20c4ee277dc95f309a",
        "records/045-upov-half-plants-open-protocol.json": "70fd4237a51da71bdf44064cde85d6ec31d9c7dfd33be036e1c61b7254a4111c",
        "records/046-india-boll-opening-visual-protocol.json": "cb27c2a33f08b1a99a9e82e5eef0bc748688d4a8ec61bfd9de7c47434feeea28",
        "records/047-north-carolina-open-boll-census-protocol.json": "1e3b5b51440a1373bdcfa90ea5bb491666628daba9f6533d19535acbdf11d698",
        "records/048-indian-fibre-span-protocol.json": "d58b2f710312d35000b6f88f0069615380441b88d1dadeac538fb21a3e4113ba",
        "records/049-upov-lint-content-protocol.json": "3df046dc117af5cd5734d1ae93fd6fcd7c19a1852ecde6be9d78ea0f20d428f5",
        "records/050-india-seed-index-protocol.json": "02c2d7383fdddd481f4ea82420f7289370f83fd8ef4dde6544d63d3ef0accec9",
    },
    "finger-millet": {
        "records/001-fifty-percent-main-ear-emergence.json": "f45e2b94acd529af45414238e50f562c4d4e43c5673120edf6230f3c5f74fc00",
        "records/002-fifty-percent-main-ear-emergence-method.json": "491f80cabcc6ed3369eefeddcddaa0811d5fa801aae42ec6663a6b4210244608",
        "records/003-fifty-percent-main-ear-emergence-scale.json": "96bcb19f3709728387084bdaefb565ec76556b042ccbe41bb8b4d097257d8587",
        "records/004-fifty-percent-main-ear-emergence-variable.json": "09a76761bc87bb401e73cce14b266fc7f33f634e9a96287ba13228c00e49284d",
        "records/005-productive-basal-tiller-count.json": "8facf036b544d913c94bee82f2dc1c134690ee40543951a074fa4c62e5c2ed48",
        "records/006-productive-basal-tiller-count-method.json": "1b7e70f31d69f0776f71ddd2a559ca7e78b38e68ef7eb9817a8bbf7baa954ccb",
        "records/007-productive-basal-tiller-count-scale.json": "3d913910831966c3cb780138497a68e2fef001cb4bdc733a26229a0234514148",
        "records/008-productive-basal-tiller-count-variable.json": "c9f3e30f99c569c8a71a63e57bcac7db6ae1653fc1fa5c4615e3e87c97f7f966",
        "records/009-plant-height-dough-ear-tip.json": "ba0c2f40b874122de081a621a70e48058bba24e864f7c8173a7d58e778eac904",
        "records/010-plant-height-dough-ear-tip-method.json": "299f96711552ba10070cbf3cc8bedb076f601a7c941be81a33d2b15dc11a95d2",
        "records/011-plant-height-dough-ear-tip-scale.json": "5a55f0cc6819bd49cf3c86b5ca260ea113991215cdbb12dec0f4fe19379a53c4",
        "records/012-plant-height-dough-ear-tip-variable.json": "d8a0324eb791c190da90d639bedc9ea3328b1c2e40874495b21b5667224ab710",
        "records/013-ear-shape-2010.json": "2b5154d0abf65b2bb33d1b549b63c170fd1cc2f371e04c4297c7e2b5637a4069",
        "records/014-ear-shape-2010-method.json": "59829f5ae6947a015ad159551867d7824e17209f4768f9cdfcc41a406070cab6",
        "records/015-ear-shape-2010-scale.json": "9ce4eb39400a66c55699c2416fc4a4cf1a0bb4b08006080f4a78872e33ab4f5b",
        "records/016-ear-shape-2010-variable.json": "9ec12cfbbfca08923c70e8dbdf0908e4e17636ea7f75905387cf25d5e93a7c70",
        "records/017-finger-branching-2010.json": "f1d58dd319cf7fdc5465af8d2cd346bee9e549267c59854c6d4d9fcdaf61d3e4",
        "records/018-finger-branching-2010-method.json": "7d7577c2982e432ce6f9e8dc08150a044dc9f54b4de4273e0aa0d98386ff22da",
        "records/019-finger-branching-2010-scale.json": "543aa2f48515b997f8a46b946a20124c68a7ca55f6a3fff1b8522135a3bcef4e",
        "records/020-finger-branching-2010-variable.json": "90b1f38bc456d2e8c2e0c254845cb0efc87e81530d2227029668ae8c32153316",
        "records/021-longest-finger-length.json": "ba6406a083aa26fc84f5b5dee23a14776d52023855f791790dc0773e672be414",
        "records/022-longest-finger-length-method.json": "0e2913fd8c835b84cca0116096973f1154e8bea80db0ceb405950887dbc373fa",
        "records/023-longest-finger-length-scale.json": "3a56457083e05307b5240d2f1436f3c3eef884d441ce74767fe20d41f743f248",
        "records/024-longest-finger-length-variable.json": "9a2fb0f4a879e2b031a2831a962b0da1a3e4258672e96a59388cc6a375eef391",
        "records/025-finger-number-main-ear.json": "d19588a4349772bd8c8c17528a5076a090ca427477a02bb3d0db2a917c834292",
        "records/026-finger-number-main-ear-method.json": "92682eeda5d6f8348c179b48df9221de6b49b7fdbeb51930739b894519e80457",
        "records/027-finger-number-main-ear-scale.json": "1a96b71a46d9210f17c6e87a7cf988f697a9331bea348a3c61aec4b50087550f",
        "records/028-finger-number-main-ear-variable.json": "ac8a7bef203c085dff975c490b3c4e55d0db36be2351b74822f2d64af4909d91",
        "records/029-neck-blast-lesion-class-2012-v2.json": "d0f3822577185e0abbcb54cff80cf292b51100568d3fe4708e4ebf50f74aad3c",
        "records/029-neck-blast-lesion-class-2012.json": "8e3ad9fa63d4e0e842a65aa1b99eb564eb80061a399c7b703b6b5ae1b65e0bf3",
        "records/030-neck-blast-lesion-class-2012-method-v2.json": "30c7fcf44dd8c69fc4b005f463908e3e7838457874ee3dc7ffea8fae7cb82e30",
        "records/030-neck-blast-lesion-class-2012-method.json": "a3d6a4f2fa02ea8d47ccd2b289282555fad242c55bc480022e6faff446536429",
        "records/031-neck-blast-lesion-class-2012-scale-v2.json": "9bfbde972ad3efa582e2e42b805a7fd14fc27043936e6478e0960e9dee77fd6e",
        "records/031-neck-blast-lesion-class-2012-scale.json": "e9980262d1da58cfcf7b1dc8a57207e157b573d8029dba8d59080ab4602f946b",
        "records/032-neck-blast-lesion-class-2012-variable-v2.json": "856fe8962a7fe91873efe65cf02edd45cf51941430ae7b4ab00b799731c0b493",
        "records/032-neck-blast-lesion-class-2012-variable.json": "1a65dd69681730bc89b09575e8415c5719b4381c7ebef06a48045a58b77fa6ed",
        "records/033-relative-leaf-water-content-2018.json": "628779d20ff3ac85d93c0c6acbe71b15140fb4e36dfa1da47037897529995f6c",
        "records/034-relative-leaf-water-content-2018-method.json": "2e47f6a4867ee6663198ee08ea7bf4b60c2b33639577037455cf7d0cb67c8510",
        "records/035-relative-leaf-water-content-2018-scale.json": "f7a42e2cb8cd5114868683179ac4a3f6de0544573c8c836410d959e0441b5fef",
        "records/036-relative-leaf-water-content-2018-variable.json": "37098f6e276e24d75371fb2047cc4d74b311978ebd8bf9c92b8f055d2ca9a416",
        "records/037-ear-shape-indian-dus.json": "28f3e5504e3d952b5d805c36fd98c11fe4b466d2fcc103e7dba7a91a215d2638",
        "records/038-ear-shape-indian-dus-method.json": "b186c39e50252c1387e69adbd4cf1ced5e2234d41cb262502b9c1aa5c04dc2fc",
        "records/039-ear-shape-indian-dus-scale.json": "20c80042aa895631cbdf861de853bdfacf57ce439240eda460eadf1a67de7439",
        "records/040-ear-shape-indian-dus-variable.json": "7ae310f83a6d91e65750cd24eb9a1714428a51b9c91881bcbf1bc99bb218c671",
        "records/041-finger-width-longest.json": "3f79f6333f4fc5b21c080483a1e23ebc88faeec879a7fa06fe070a3163971662",
        "records/042-ear-head-length-dus-v2.json": "453427d2f0c7f484d390267eef2289e1cf1196104a058c96a0661bb7c1e9aa35",
        "records/042-ear-head-length-dus.json": "9987bfe7ed7156734b2ea855b630fbd3b2ee9684d89b62fa95d61cbbf67a9c86",
        "records/043-thousand-grain-mass.json": "83978bb7ea76313f40a0d52398be93cbcd098fd195a9483b694ae1ae426ace02",
        "records/044-grain-yield-five-plant-mean.json": "d775c6123496eb61e7038f75bafd30af2f13217d0d88bdd14f353914412d178e",
        "records/045-grain-calcium-dry-weight.json": "960d75eec6e36fa2b6d25110b9f3f7f120518d570cdba4fd7e1bab20a037e4a8",
        "records/046-grain-iron-concentration-v2.json": "7a9fd3757cab7f3a6a24965f58d082a95c75a9a1172294d1634aa20e89907213",
        "records/046-grain-iron-concentration.json": "705aaef507324e2b75c6466cc9a02e4077eadab15ebeccc6391c226d655794ca",
        "records/047-grain-zinc-concentration-v2.json": "45f59675cef32345681eac783841cb071bc66a4d29c4f69934aa19bb25cff8d1",
        "records/047-grain-zinc-concentration.json": "43b9a60942d49c6d58324f4739e8af62bcf47c3a7cd3fb045c206f8d8b1ebe98",
        "records/048-grain-phytic-acid.json": "7139f9dc79714a6e91061d5aa5323d7220a172fc89c84d9a2611332dc77d7440",
        "records/049-mineral-bioaccessibility-v2.json": "218538c31fba1ff186025327a8c59f1a2eb230186edfde457e0d333c0b41fe15",
        "records/049-mineral-bioaccessibility.json": "a37d4f98c152fb18cf945a10ea0abead9d0df697dd52158adbf8e3701fac891c",
        "records/050-leaf-blast-response.json": "c6c48c9a8d1e73521c7ece1de305ca4e658370811b712de5763f889c03823c2d",
        "records/051-finger-blast-percent-v2.json": "e6fe416c3359fb0a3a6ed48d745213a77d9a452cd8f94bc4463c298a584c1e75",
        "records/051-finger-blast-percent.json": "dc20dae9975ef341aeee7d3c9b43356de055103c2787a846c71e0d6de6ff975d",
        "records/052-grain-protein-dry-weight.json": "196de54cfd20ad16d79a410331a85b4f71d84fb5a0b14294e995083d7e663380",
        "records/053-days-to-main-ear-maturity.json": "ef4e1dfc16078273ce8df2ac2a7491bdd173621b1f21da8af0c855769873e43e",
        "records/054-spikelet-density-middle-rachis.json": "a3897a1df86da5c7b34d73c7076bd491f586f4aa4ea6045038f8d925d46fa188",
        "records/055-field-drought-exposure.json": "3be89ecdd65fe0ca2263b0517cd7c52f3a37c8afcadf471123b6c9bb109f9b2e",
        "records/056-finger-number-main-ear-protocol.json": "dabe205ab57a9842c478c3c72d15d3eb0c99642e1279a41c1cd20eaf8e775f2d",
        "records/057-neck-blast-field-score-skeleton-v2.json": "12e0889f1644c5f62a3627b0350b0e98231c23d726a8de53f0594183d424217f",
        "records/057-neck-blast-field-score-skeleton.json": "c5da2795986a873eea761fbebe093428fba162816a892f6c2402644541df305f",
        "records/058-finger-blast-floret-severity-2013.json": "fb685db0ccd0ccb49a656d65ce18c5441b49c0f1e1bd85d9405b5e6093096b48",
        "records/059-finger-blast-visual-florets-2013-method.json": "140276d26e7f9d5ed0e7268e071dac29667d658db518ef947b6a1a0623f241f2",
        "records/060-finger-blast-visual-florets-2013-scale.json": "4e7884f1cc521dae6f921a9fb8c155cb837e5090e8cb0291cea255a73a38e243",
        "records/061-finger-blast-visual-florets-2013-variable.json": "11a08042df820ec1964306561cc27f3f1277a05dbda278e5d4b53254f8974a62",
    },
}
MARKER = "PACK-EXPAND-008"
MARKER9 = "PACK-EXPAND-009"
MARKER10 = "PACK-EXPAND-010"
MARKER19 = "PACK-EXPAND-019"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


def is_wave9(r):
    return MARKER9 in r.get("provenance", {}).get("created_by", "")


def is_wave10(r):
    return MARKER10 in r.get("provenance", {}).get("created_by", "")


def is_wave19(r):
    return MARKER19 in r.get("provenance", {}).get("created_by", "")


def is_post008(r):
    return is_wave9(r) or is_wave10(r) or is_wave19(r)


class Expand008Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        audit = load(R2 / "CLAIM-AUDIT-008.json")
        self.assertEqual(len(audit["rows"]), 140)
        for pack, (n_new, n_files, n_slugs, n_trait_recs, n_before) in EXPECTED.items():
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            era008 = [r for r in recs if not is_post008(r)]
            self.assertEqual(len(era008), n_files, pack)
            slugs = {r["local_code"].removesuffix("-trait") for r in era008 if r["kind"] == "trait"}
            self.assertEqual(len(slugs), n_slugs, pack)
            self.assertEqual(sum(1 for r in era008 if r["kind"] == "trait"), n_trait_recs, pack)
            self.assertEqual(baseline["crops"][pack]["after_records"], n_files, pack)
            self.assertEqual(baseline["crops"][pack]["before_records"], n_before, pack)
            new_recs = [r for r in recs if is_new(r)]
            old_recs = [r for r in recs if not is_new(r) and not is_post008(r)]
            self.assertEqual(len(old_recs), n_before, pack)
            self.assertEqual(len([r for r in new_recs if r["kind"] == "trait"]), n_new, pack)
            prev_max = max(int(r["id"].split("-")[-1]) for r in old_recs)
            new_suffixes = sorted(int(r["id"].split("-")[-1]) for r in new_recs)
            self.assertEqual(new_suffixes, list(range(prev_max + 1, prev_max + 4 * n_new + 1)), pack)
            new_codes = {r["local_code"] for r in new_recs}
            old_codes = {r["local_code"] for r in old_recs}
            self.assertTrue(new_codes.isdisjoint(old_codes), pack)
            rep = load(base / "report.json")
            self.assertEqual(rep["records_candidate"], len(man["record_files"]), pack)
            locks = load(base / "record-locks.sha256.json")["files"]
            for rel in man["record_files"]:
                expect = hashlib.sha256((base / rel).read_bytes()).hexdigest()
                self.assertEqual(locks[rel], expect, rel)

    def test_audit_covers_preexisting_traits(self):
        audit = load(R2 / "CLAIM-AUDIT-008.json")
        audited = {(r["pack"], r["record_id"], r["version"]) for r in audit["rows"]}
        for pack in EXPECTED:
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            for r in recs:
                if r["kind"] == "trait" and not is_new(r) and not is_post008(r):
                    self.assertIn((pack, r["id"], r["version"]), audited, (pack, r["local_code"]))
            self.assertEqual(audit["packs"][pack]["trait_records"],
                             sum(1 for r in recs if r["kind"] == "trait" and not is_new(r) and not is_post008(r)), pack)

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
                self.assertTrue(any(sha in loc for sha in EXPECTED_SHA[pack]), r["local_code"])
                self.assertRegex(loc, r"(descriptor \d|characteristic \d|traits? \d|Table 3)", r["local_code"])
                if r["kind"] == "variable":
                    for f in ("trait_ref", "method_ref", "scale_ref"):
                        self.assertIn((r["details"][f]["id"], r["details"][f]["version"]), by_key, r["local_code"])
                if r["kind"] == "scale":
                    d = r["details"]
                    if d["scale_type"] in ("ordinal", "nominal"):
                        self.assertTrue((d.get("value_domain") or {}).get("allowed_values"), r["local_code"])
                    if d["scale_type"] in ("integer", "continuous"):
                        self.assertTrue(d.get("unit"), r["local_code"])

    def test_maize_new_source(self):
        base = PHENO / "crops" / "maize" / "0.1.0"
        man = load(base / "manifest.json")
        self.assertEqual(len(man["source_files"]), 8)
        src = load(base / man["source_files"][-1])
        self.assertIn("Descriptors for maize", src["title"])
        self.assertEqual(src["sha256"], EXPECTED_SHA["maize"][0])
        self.assertEqual(src["licence_status"], "unverified")
        self.assertFalse(src["redistribution_allowed"])


if __name__ == "__main__":
    unittest.main()
