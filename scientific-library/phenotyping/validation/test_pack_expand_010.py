#!/usr/bin/env python3
"""PACK-EXPAND-010 regression tests: Phase C-2 screening-protocol integrity.

Offline/deterministic: pre-existing records unchanged in content (lock
hashes at start commit a8b4979 embedded); every pre-Wave-10 trait record is
in the Wave-8 claim audit or marked PACK-EXPAND-008/009; new records
(PACK-EXPAND-010 marker) continue each pack's ID sequence after its
pre-existing maximum suffix; locators carry protocol tokens + source SHAs
computed on re-fetch. Groundnut gains no records (incidence equation
image-only, deferred). No approvals.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
R8 = PHENO / "reports/pack-expansion-008"
R2 = PHENO / "reports/pack-expansion-010"
# pack -> (new traits, after_records, after_distinct_slugs, after_trait_records, before_records)
EXPECTED = {"rice": (5, 156, 32, 32, 136), "sorghum": (4, 104, 29, 29, 88),
            "pigeonpea": (1, 80, 20, 20, 76), "wheat": (1, 84, 17, 19, 80)}
EXPECTED_SHA = {
    "rice": ["1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002"],
    "sorghum": ["b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585"],
    "pigeonpea": ["f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312"],
    "wheat": ["c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9"],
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
        "records/100-tillering-ability-ses-variable.json": "1e9a8e76e5e1e548d4c9dfe81eab072fa65936eda358cd4a593d64f1adecac8e",
        "records/101-lodging-incidence-ses-trait.json": "adc939283847779123fefa84b144e45d129580b0aac6fcb5a9791e1700c3c077",
        "records/102-lodging-incidence-ses-method.json": "2e3ac17081a53a6d0c10c934be6f71fdf38c1110eea47d3b0dcb2d2bb0cb744f",
        "records/103-lodging-incidence-ses-scale.json": "40f9ee85e8287907609865c6efe9744c82607c2c7b064aaa6294ac27b846fd9c",
        "records/104-lodging-incidence-ses-variable.json": "68b8519dfab508ca7eef7cac2ebd9a861833c23f5559ef9216881018f0c496b4",
        "records/105-maturity-days-ses-trait.json": "152e86581ede6e2e3c249c00ffdbc0655b264d270758f491853d4bd8ecf9113a",
        "records/106-maturity-days-ses-method.json": "8406e0bd1ddc343882dcf33b542677bcaf2ce4b3a1a4281697798c143da65a5b",
        "records/107-maturity-days-ses-scale.json": "170ac157b63800168b256ba3c470fc2c360d5838d001e18b1597456ff99d1427",
        "records/108-maturity-days-ses-variable.json": "30968105cd6f1aca9e20f80c1d771305a8d3ea21406595a09fe7b74ba3d46dfd",
        "records/109-panicle-exsertion-ses-trait.json": "e1ece57b7b0a7a115ecdb9777fa3cb3b98a7d26283d3dc6271ce44dea931fb7e",
        "records/110-panicle-exsertion-ses-method.json": "3c3cb1a3191ace2c3291623a2f303590108fdd905a430dd6106b005de1292541",
        "records/111-panicle-exsertion-ses-scale.json": "fd97c3fdc6160a8cf39628d44a5aadc614919d57230d3002c42ea5ee93bad0dd",
        "records/112-panicle-exsertion-ses-variable.json": "8246e6deef87fda6c51332a84c5ac0e010b6a112b4f5c7d75ea1dbb9a1d97dcf",
        "records/113-salt-injury-ses-trait.json": "9a59e213d62c51a1fde96b34cc993ab91ac3fb71219cf739ce15a1a21680f514",
        "records/114-salt-injury-ses-method.json": "4c540197773f688115f5341e6539da2d8e99ed1b7ab4491b2e85b5e4c42a2445",
        "records/115-salt-injury-ses-scale.json": "5c0e7666e113875d6bbe609c527683a77fcdc52835087721c6f512b702b137e9",
        "records/116-salt-injury-ses-variable.json": "903162cbe0f53c47ba80c36ad7ed9689bbb55e8c07ab0e47e525d15fb789e741",
        "records/117-brown-spot-ses-trait.json": "bc82f81839cbbc82e1732da177514aef44b31ad66adf893f925bf07897836bb8",
        "records/118-brown-spot-ses-method.json": "d5b5e8cd3c2c97699e7eee5579ddb06e1736175b5a6db2115d7862014ba6e5c4",
        "records/119-brown-spot-ses-scale.json": "53fa190859dd73d8c6c043779838ccaf4f8f12385d30203bc3ded63bcbe1e4aa",
        "records/120-brown-spot-ses-variable.json": "0f56dd306c0c80da053173754c35d104ea97670188cce042a8cfb86312bdc1da",
        "records/121-bacterial-leaf-streak-ses-trait.json": "597a04098548cd3b8b8807de524cb2ea29a2ab7eab8889eb4c3b220131d235d6",
        "records/122-bacterial-leaf-streak-ses-method.json": "9b4120b4de59d5efb648ac57697a2a01ac45770fb4db908c431bf25fb68dde41",
        "records/123-bacterial-leaf-streak-ses-scale.json": "943ce42c7f9840c1c722c8c30d68a6da34d0da83d6943e3d0069d56ccfd66757",
        "records/124-bacterial-leaf-streak-ses-variable.json": "8f9622bcd65fed05a63cdd0c49e7e8f4583e0f2c9692a53e356ca4d51101feb5",
        "records/125-green-leafhopper-ses-trait.json": "7d53d61d54c8c482e11be619d377dbf698a6df2111b282b4d842e790a0ed080c",
        "records/126-green-leafhopper-ses-method.json": "0a2a932e5bea7f4ba13b1e0ae7b26a814a5b648071f9db118b136e6c6e0ee17c",
        "records/127-green-leafhopper-ses-scale.json": "fd2d7eba9e0bb416b7fd06c8bb680f7d3601b1d288b50645cbf31e7056a975d4",
        "records/128-green-leafhopper-ses-variable.json": "ab2d1f019b42f27846532df3a9feb42fb6293cba61479504e003082dfca6889a",
        "records/129-stem-borer-deadhearts-ses-trait.json": "fa4cb89d7b409681de0c6bb253dee13a3f0f54b4ab56e8834203b91d81e9800d",
        "records/130-stem-borer-deadhearts-ses-method.json": "c0708d787fa8916612db26af3bb3e6edb7e915fc6ba80b51160a444d686a5d90",
        "records/131-stem-borer-deadhearts-ses-scale.json": "bbd39020e8b7ff3df53f950419fd5268c95d514e1fe8df75efc5285445c98e9a",
        "records/132-stem-borer-deadhearts-ses-variable.json": "b7a5939f4fa7e152525f3a048845b01f98e5d0befaf9996f10b6f1a8f7495e23",
        "records/133-cold-tolerance-seedling-ses-trait.json": "50682baa82b8841f890beeccc555e248f44f0afb2839a906dc72a62379a548e4",
        "records/134-cold-tolerance-seedling-ses-method.json": "6722bef33e695810dce3875abc81772c70c269621c4056175b0c3269d851a4f1",
        "records/135-cold-tolerance-seedling-ses-scale.json": "cb1c025b53db629a40769df5d5916e674dac4ffde3bdb23aa6140bdf52c79005",
        "records/136-cold-tolerance-seedling-ses-variable.json": "c93172ea4d58b43b63b5408297dd450fc097b32d9dce9ab15b7c62810c02b3ee",
        "records/93-seedling-vigour-ses-trait.json": "d4402608d3088a6cf4307fe673950a114e794aa9fe34cd2352775fa7260dbfe4",
        "records/94-seedling-vigour-ses-method.json": "406c40e3771e0b4c36aa94ae15e0cb7bbe100a9465e0eac12c30f6faee4430c8",
        "records/95-seedling-vigour-ses-scale.json": "a5bf524546592deefd693109f51a19abaf46149d933312a022b200a4b8341460",
        "records/96-seedling-vigour-ses-variable.json": "1245a608aec345f50331805ce0ea77b5af12c396055f20a28f64dec10b87c284",
        "records/97-tillering-ability-ses-trait.json": "e2d982ed3ca6472e4f4903cb90355013bdc1b41c7d57b81a59e9ab1880c636d3",
        "records/98-tillering-ability-ses-method.json": "2a001b515b2cd79bfc0f8aef92d7749c26183eb2af1ce6622f8d93af346e41f2",
        "records/99-tillering-ability-ses-scale.json": "a868db12abe375347445b7d5745f7dbb233ee224e4397ab29d07d9c65f3f9080",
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
        "records/49-leaf-midrib-colour-1993-trait.json": "e34c93ae0a4e438fb3c32795b9633a268139608e833e019d46a0435af96710f1",
        "records/50-leaf-midrib-colour-1993-method.json": "c32c0cd82fb2811ab7cc551d423ec44798290b0d6e212ac9b0f8bc4cba65a39c",
        "records/51-leaf-midrib-colour-1993-scale.json": "61a8e664b033ddd0aa52bdca50a02af2f952ab7cd434f1522878baae60f8c92b",
        "records/52-leaf-midrib-colour-1993-variable.json": "e7fdf6f190ffd9e2a3b80859d9a3cbfbc8bf6de0cb67ac020967e62836b45fda",
        "records/53-waxy-bloom-1993-trait.json": "5ced0bbf85792f887932e8ddd224d531178bf6647e1c62432165af8d32d1e9e2",
        "records/54-waxy-bloom-1993-method.json": "eb4961e9fc4ddab75c6f1363de3ec046da2046a57d35d6340d03fd63ce4498dd",
        "records/55-waxy-bloom-1993-scale.json": "2ac9e4a14bc147c7e1f0bd531208f7b3b009792c9ab1e0647f77e0efd350d136",
        "records/56-waxy-bloom-1993-variable.json": "d496a2620c29e2a0c39874f01e2beb41d30cf783f1621c0e3fbf04be5bd1c625",
        "records/57-grain-covering-1993-trait.json": "6664374d70b6533bf1f7392d28392f9cb2fe955aac7f4eb647dfeac89b1afa7d",
        "records/58-grain-covering-1993-method.json": "384023011aa49ca261d25eef4400294a45c7102a9c4ee8bf39f14c0a3acf8aaa",
        "records/59-grain-covering-1993-scale.json": "23cd14a64b24c70480421bf81a3bb9068e0ecec8dd1437f0819e842958871b83",
        "records/60-grain-covering-1993-variable.json": "ae2a452017ba38b17a44c166f09734ee411446d7e6752584464fd0ce79b828b5",
        "records/61-shattering-1993-trait.json": "96d5718ad29a84c2905f3358cb8f04a1fae9815b41044b95f8789a07005e38c6",
        "records/62-shattering-1993-method.json": "d5e991aedae547a69fad5f3c9bbb194d38a0e7f5aa99e837f75bafc6ca66d972",
        "records/63-shattering-1993-scale.json": "373cd225eefb5182f631c0c21429e2e2feb5caf9fed8c8fbdf35eb6a8656be62",
        "records/64-shattering-1993-variable.json": "e6347ba3bdb8f4bfca9e5e778c6dd3c710838602b62caaa3cb8277c8f5f16521",
        "records/65-seedling-vigour-1993-trait.json": "0b54dbf314c5901ea16bc79d08930995f3780d81a4a0242b2542234c67f32470",
        "records/66-seedling-vigour-1993-method.json": "084b81b1efe5958db9192da48085460e1a7a281a25f58ac772b23431bba7158a",
        "records/67-seedling-vigour-1993-scale.json": "e0f206852a7f2d40a8189b60e16fa0b1931785d0c06998715733dcf0822b2b63",
        "records/68-seedling-vigour-1993-variable.json": "5b2d39287e9524a33914d5223c0a6a2a84c45d6e5c179ac3d7777428b98b924e",
        "records/69-lodging-susceptibility-1993-trait.json": "22a643a65a6f74131e90c932ad4826a17bfe89684995ecdfe5d0e9a07bd99f83",
        "records/70-lodging-susceptibility-1993-method.json": "66f5484ba965da8f5f0e5f53c29949e72b197ff3cb837dcfee832dd959ab0951",
        "records/71-lodging-susceptibility-1993-scale.json": "dc3e61f99a80740ae570af42b78ed4713bba17029e2f50f5c77a97e0e7b4db48",
        "records/72-lodging-susceptibility-1993-variable.json": "d79e60ffc1e2b25671e6cd4aa60905e1035c2c25ab25c4c4ee8904f8349fe63d",
        "records/73-stem-borer-leaf-feeding-1992-trait.json": "97210f73e2b6e51bf806827e64ee0c7e34067fbe4d191f7d30ab7a3e8f7916b3",
        "records/74-stem-borer-leaf-feeding-1992-method.json": "e2cd4c0571a942094137c836727535bdf31c86b7533b1b5fcdde8e2b76dfac6c",
        "records/75-stem-borer-leaf-feeding-1992-scale.json": "001222203f32cb3d412bd569bb13b1926386a383048c308cde912119f33a2d53",
        "records/76-stem-borer-leaf-feeding-1992-variable.json": "6cc85644294cb572a0beced80e1b7b9732c24f3603d9a3e5b4bdade953a924b7",
        "records/77-midge-chaffy-spikelets-pct-1992-trait.json": "9697fe45a9f95883c84d727fbfc8afe1b81b829862fd4492ff669d652196118b",
        "records/78-midge-chaffy-spikelets-pct-1992-method.json": "e687f270d356b741830731667df57f31eff7a5f23d35216fdb8a8d0cce5f4799",
        "records/79-midge-chaffy-spikelets-pct-1992-scale.json": "0e981efaad28691e7b101c928faac81b3f07acfaa61818e71e78bb14731d03b7",
        "records/80-midge-chaffy-spikelets-pct-1992-variable.json": "9459b06376d6eee42d3c213c1888926ee60f63ce05e5ea5a64b5758775e2475b",
        "records/81-midge-visual-damage-1992-trait.json": "96582d9924495e000b63ae16091474a673c2f6cd9246a7d9eb550d6ac5e0cf8a",
        "records/82-midge-visual-damage-1992-method.json": "768a8b253ad66718d9d365e5eb82028c9e0a65657087e12088b4a6aa65105f5d",
        "records/83-midge-visual-damage-1992-scale.json": "ac1d946598fa217a31b60be6cc47d0e8a80c11e5f0e9c063db1cb7054a4022b8",
        "records/84-midge-visual-damage-1992-variable.json": "8161a54dc0ce3d500fa0b6ca4f86fb315eb77f9db03579a12035dd1f1342f173",
        "records/85-grain-mold-pgmr-2006-trait.json": "0bdc711b76e92129bbcec1cd27cd8073fb14f5e8e57e185c36e7cc278f9bec7f",
        "records/86-grain-mold-pgmr-2006-method.json": "e7c0d8dbf9a643a66fc4508fcfc06201d9443c0146f5c268bb1b023181174cbc",
        "records/87-grain-mold-pgmr-2006-scale.json": "e191f1eb91e5499cea1086d911fc8795c407b896a798ed6aa9a577b960e8fb28",
        "records/88-grain-mold-pgmr-2006-variable.json": "367dabf5ec4c71ea55292fca2d236a2edd986a4653defb2b9e0f01f4cabf52f8",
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
        "records/37-plant-height-1993-trait.json": "5b85769826877ad2d6493c66095f582bf9ac4692dadc3cb4f831e8b1367e5deb",
        "records/38-plant-height-1993-method.json": "dd0b86a70c9c059cfd5ca392bc852a6bc560862d442978b07159c3cdfffcd498",
        "records/39-plant-height-1993-scale.json": "55123751739f69c9d0a5ae8fc2b16f2cfaa023813a85fd347e5eb367e7eec717",
        "records/40-plant-height-1993-variable.json": "aeffced34e286b844ab0615d321b78a8efc55a5d819345c2736c33dd54edd008",
        "records/41-stem-colour-1993-trait.json": "ae89da7fc4a617f5a921ac4966f02ad251c83ea7181d5d2707acb35f05666496",
        "records/42-stem-colour-1993-method.json": "168dd40087297a5ec63efeddecc4f065f4c277ab50310e19fc30188974a43501",
        "records/43-stem-colour-1993-scale.json": "0f352327fb71d6c3712d57dbd9222de7de85b32a65c60cf362411403bd7b1b8e",
        "records/44-stem-colour-1993-variable.json": "2a398a935efb8bc99f1f3bff5d2d0df78fc42d8d6aefa40fd5fcc16cceee5cf5",
        "records/45-leaflet-shape-1993-trait.json": "959fd716d51770ffa712d8a80416f382b779dd0f597a6c3a1fd70d070f39654c",
        "records/46-leaflet-shape-1993-method.json": "8b98e6ad09785e33b028622d914e0291fa86c4b3d230c3d5bc09acbd51224962",
        "records/47-leaflet-shape-1993-scale.json": "6daced4cadc3562a75aa4f3fe48fcfd4f3e3612f4344c1da5ddaa90f5964393d",
        "records/48-leaflet-shape-1993-variable.json": "7d6d99743b2c8b371850d2c5613e75c7c7bfe6dea7f5b064a86454936a813251",
        "records/49-base-flower-colour-1993-trait.json": "051aa1456a29f2c246c718a8258a88c02ee807fbc0a99e230b2b707890a19049",
        "records/50-base-flower-colour-1993-method.json": "ae1096035e011c2df12d132692674088243519a7668829640baa6205c080111d",
        "records/51-base-flower-colour-1993-scale.json": "d343934fe757cde73a1eff7a88c71d97c9306949382816841947a81ba390bf73",
        "records/52-base-flower-colour-1993-variable.json": "f8acabae08e9b2495b6dc7c61477f705faca7ae7dc9b7269b30587d55870b712",
        "records/53-pod-colour-1993-trait.json": "7de9cc21eebf50cb1d49a07fe8c9d0f35755a6330143dbac215806f1de02fc4a",
        "records/54-pod-colour-1993-method.json": "fdd82e6a8ce7a31e1a7be25c3afa1f3a1ef5dc2e6e5aa5d590f2d9f3ac5e7921",
        "records/55-pod-colour-1993-scale.json": "d8767d8a8048d05c16d9aa140b7fc6e05078f9bd1c276632fcc68d52a5120200",
        "records/56-pod-colour-1993-variable.json": "dc5a953a8753de3265c136a465a4e7021439f1215424d6bd7771dbfbd2b04994",
        "records/57-base-seed-colour-1993-trait.json": "98788f4d0804a0bb7622a4e2e8ebf1d4d119f4b5bcf8274f28be5f1bf1a9ed2d",
        "records/58-base-seed-colour-1993-method.json": "46ec00e23ca6c2d468896801307d137d47711b16f44a0e4b401f2ae06b5fc2bc",
        "records/59-base-seed-colour-1993-scale.json": "e3db0a769c2e51b18d7801b10fcd121cda2998155346d694db043e88ef97fab7",
        "records/60-base-seed-colour-1993-variable.json": "01fb5afcd0999a15d13469fa1127008b2fbfab5ded81ce3917cf16e053ef31cb",
        "records/61-seed-shape-1993-trait.json": "45fa2a731d838ceb24f64f49d65b0c733ee87e6f87781662fd0adad601dfb973",
        "records/62-seed-shape-1993-method.json": "7167874f3d96a83c125891edf2611f10017f96a14fe7300d39b1d1f41f3eb9c1",
        "records/63-seed-shape-1993-scale.json": "873a837795ac8f39711b0670fa536ce075a5d8e0ac21788def401972dd3569ce",
        "records/64-seed-shape-1993-variable.json": "376e2312473e98bbd7005d745270aa70ed515a315d981e354254c11cd88aa60e",
        "records/65-wilt-reaction-1981-trait.json": "55b3fe5eecc58c1f6786e5f18e14168c55f18873dbaaff978e9994d5196772b4",
        "records/66-wilt-reaction-1981-method.json": "f247e53dbf901932b1dbad9bf5e43b71086e9ff0f390c25a9e7684d888997237",
        "records/67-wilt-reaction-1981-scale.json": "5f58955e05cb5a31fd8e6f8f2efd9babd886de9b3a8a220e2edcb3044bda2a44",
        "records/68-wilt-reaction-1981-variable.json": "e641b5f1a68bffee3a5742a4b16acadeb4abffd8f40c571b56638e5521583ab4",
        "records/69-phytophthora-blight-reaction-1981-trait.json": "369cb35f2a65c8e84cc974a6175c3750a6f6e7e9f39dd22f8a4edb39d3111ff7",
        "records/70-phytophthora-blight-reaction-1981-method.json": "8bc94885f49b054804c0412807858e0dedca3426cb0dc770a9ffe433788a0085",
        "records/71-phytophthora-blight-reaction-1981-scale.json": "d3ddac63906c87f5d96da964618252269f6f73bb2e984bb82122c559072fedf4",
        "records/72-phytophthora-blight-reaction-1981-variable.json": "0d1d5b80b9dbfb27938291040fe15c5804e4125b32bc619d46d7e6b231aa8c73",
        "records/73-sterility-mosaic-reaction-1981-trait.json": "9fcd71f31ef980a2199f9a86a112e77e3a7a7903a1cb56ba4ac26e50f5906714",
        "records/74-sterility-mosaic-reaction-1981-method.json": "307418dcbc18ab19c264e66d74339cc3f3dfebdd5b2cea91ef90862f98f412e4",
        "records/75-sterility-mosaic-reaction-1981-scale.json": "adae192f77933b6665533cd17324b7e11128bbc5b9fdc51f97c2b665cf6e3cf5",
        "records/76-sterility-mosaic-reaction-1981-variable.json": "af20c7794892a16cc5e72ce2b1ca42bdcde095e72149f11a14d673bd9a236b76",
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
        "records/31-seed-colour-upov-trait.json": "f40b41150bf5ac78df4bc2866ee6b34691f568ef1ce72971ba2704b7faf1330b",
        "records/32-seed-colour-upov-method.json": "59c7ed8996b487a72b56ecb076ffd437da9762400696993a289bb47084b5ae35",
        "records/33-seed-colour-upov-scale.json": "bea339c982a32d65c821f34129b7ad49a2f58982a0193483890fdbaefc64e270",
        "records/34-seed-colour-upov-variable.json": "f6862936e7110a9204b88449bcb8c5c5662af6e6866c509e6c540cbac490a704",
        "records/35-coleoptile-anthocyanin-upov-trait.json": "b43b5ba76d6c28f00ca0b5e3af2cfadb8c6bf206e6dd81737f572578bf1006fa",
        "records/36-coleoptile-anthocyanin-upov-method.json": "623cd9e6177830dd3fac92dc971125ea0f2485e8bf5c7d9f4cd3b5172963a6fa",
        "records/37-coleoptile-anthocyanin-upov-scale.json": "2a4034644748c3387f9b9ba5d37e0942683dc0517934661432f4cb94352f305a",
        "records/38-coleoptile-anthocyanin-upov-variable.json": "79709295986f8dc7453a6edba8d13154ed834fb87febd17505e84dfc0aefc14c",
        "records/39-plant-growth-habit-upov-trait.json": "1e1dccf9be74de09636d59eb03a2b5c1c26065bb467d8ada1729b6994719388b",
        "records/40-plant-growth-habit-upov-method.json": "07e477b4f095428510fab6ecc4ec1718d16df56c85808af8eef19a06979c73f4",
        "records/41-plant-growth-habit-upov-scale.json": "bd9405b5200940ef1ed888b8d91ab8f704b70c45195daa134a9b856312b7c9fe",
        "records/42-plant-growth-habit-upov-variable.json": "18505b28635b08f6f7bd27db5f89d8a23e4ec5c10a8e260fb2629873ba2b6d7c",
        "records/43-flag-leaf-sheath-glaucosity-upov-trait.json": "56421ca9a586cd4326586cd16f27f61be044eff92e13c6cd415744a3d1e1e957",
        "records/44-flag-leaf-sheath-glaucosity-upov-method.json": "4286774709f0efd228577a0245fcea974a34c6d927c75ba6452fcdbdf8a9d494",
        "records/45-flag-leaf-sheath-glaucosity-upov-scale.json": "03cf858cec179e18e002f917922e0561385f560d1fbcbb1ce587edd86390d68e",
        "records/46-flag-leaf-sheath-glaucosity-upov-variable.json": "991d06fb1a651d1b3234de78d028cc998986db31620ff04d4003bde341e6eefa",
        "records/47-plant-length-upov-trait.json": "d3e32356d63d1a627cbc19777ebc229d10184cb546b56f285c264c413b723c50",
        "records/48-plant-length-upov-method.json": "87778a39a218287a8cee70e73e2cfa29b1844dd6367bbae97d52bce68f8fb283",
        "records/49-plant-length-upov-scale.json": "e953edb95a437c6275d2f5d672f6d8aa9a220981071c31117ed34883b7007a8c",
        "records/50-plant-length-upov-variable.json": "3f69e8be75b307ae278822cf1d380aa8f96888d08aa95210c8d6ac7415581629",
        "records/51-ear-density-upov-trait.json": "f09fedfb5d2b22dbe191f7f6286881678a22ad3debf0e098d43ad1b2060f656e",
        "records/52-ear-density-upov-method.json": "e03ac6cddf266a0c1435169ad5e15a7137f7ac98f4614be9ad952557b9e6df13",
        "records/53-ear-density-upov-scale.json": "b7f0b779913a4324cb8d3f9597c24124a251c10de53e1ec9932eeffc2a1d6238",
        "records/54-ear-density-upov-variable.json": "5b6a67269adf59bd976dfd2efe68381bc6706ea09662f972c19fd442021ba690",
        "records/55-ear-scur-or-awn-upov-trait.json": "88ac2697fd31567bc652851147af6ead715d9b9e2c52802f41410a41cef2d9eb",
        "records/56-ear-scur-or-awn-upov-method.json": "bddc7c1d0485e8582c085d2b5c2ab13e79b2dbe6aa93edfe0691d38cd3cb8159",
        "records/57-ear-scur-or-awn-upov-scale.json": "ca0467c8df3d3f927cad38e8455634429badf935768ae21ea0369d6b0ea52e0f",
        "records/58-ear-scur-or-awn-upov-variable.json": "bc26ec61bcddafefd8dc2d427676460d64df0737757145a5894867ce7fe8d1ac",
        "records/59-seasonal-type-upov-trait.json": "8c61e1acdb5c881f75e625cf8ad38ab6c972019191ec888c19e4238bf8d7d23a",
        "records/60-seasonal-type-upov-method.json": "daffb10ef8ccc49cf5acce6d411045ba88f0519cda4b941612c07688fdd228a3",
        "records/61-seasonal-type-upov-scale.json": "ba695f8cb0c428667425ce0b1e7c3191c699af473bc10a29fdc0e5008f97809d",
        "records/62-seasonal-type-upov-variable.json": "3286018bd6fb91ba0cc375f44f0e3af739c7c831d4d6c4352ba93c9e150e7b0a",
        "records/63-spike-tipping-proportion-2012-trait.json": "da951cced181e39bac3fb96f0da2ce223217cdcdf322bf05d4e3a93a9b12b984",
        "records/64-spike-tipping-proportion-2012-method.json": "a1822c191d1f1595cc60a4c665f10f912289f8ab28d5ce5fd0557cebce72c287",
        "records/65-spike-tipping-proportion-2012-scale.json": "3db4aafb3a6396191c234c8002f6b2cf4f83599864a8001f2422aa447c650ea2",
        "records/66-spike-tipping-proportion-2012-variable.json": "a276f42ca1e10bab8879d9a9edb378b76ee11779a763affb74d909b30ac22ff3",
        "records/67-lodging-proportion-2012-trait.json": "4a2da05f708a67a8c1f17c0ef9ebdda6f0afd518aab4eabb3244e36b9f099add",
        "records/68-lodging-proportion-2012-method.json": "1300b333c3b233941a6aa4a5d2c9cbeecf9897409c32717d3f76822618ccc5b4",
        "records/69-lodging-proportion-2012-scale.json": "6240eacee1335e1053391f7b0b79484b8e6857d2391505d3584c9ca60d853c03",
        "records/70-lodging-proportion-2012-variable.json": "e44df223f91ebcf619054021b14f61f7ba2b1f43486eff13109b28b714ee9e54",
    },
}
MARKER = "PACK-EXPAND-010"
MARKER8 = "PACK-EXPAND-008"
MARKER9 = "PACK-EXPAND-009"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


def is_prior_wave(r):
    cb = r.get("provenance", {}).get("created_by", "")
    return MARKER8 in cb or MARKER9 in cb


class Expand010Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        for pack, (n_new, n_files, n_slugs, n_trait_recs, n_before) in EXPECTED.items():
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            self.assertEqual(len(man["record_files"]), n_files, pack)
            recs = [load(base / rel) for rel in man["record_files"]]
            slugs = {r["local_code"].removesuffix("-trait") for r in recs if r["kind"] == "trait"}
            self.assertEqual(len(slugs), n_slugs, pack)
            self.assertEqual(sum(1 for r in recs if r["kind"] == "trait"), n_trait_recs, pack)
            self.assertEqual(baseline["crops"][pack]["after_records"], n_files, pack)
            self.assertEqual(baseline["crops"][pack]["before_records"], n_before, pack)
            new_recs = [r for r in recs if is_new(r)]
            old_recs = [r for r in recs if not is_new(r)]
            self.assertEqual(len(old_recs), n_before, pack)
            self.assertEqual(len([r for r in new_recs if r["kind"] == "trait"]), n_new, pack)
            prev_max = max(int(r["id"].split("-")[-1]) for r in old_recs)
            new_suffixes = sorted(int(r["id"].split("-")[-1]) for r in new_recs)
            self.assertEqual(new_suffixes, list(range(prev_max + 1, prev_max + 4 * n_new + 1)), pack)
            self.assertTrue({r["local_code"] for r in new_recs}.isdisjoint({r["local_code"] for r in old_recs}), pack)
            rep = load(base / "report.json")
            self.assertEqual(rep["records_candidate"], n_files, pack)
            locks = load(base / "record-locks.sha256.json")["files"]
            for rel in man["record_files"]:
                expect = hashlib.sha256((base / rel).read_bytes()).hexdigest()
                self.assertEqual(locks[rel], expect, rel)

    def test_prewave10_traits_audited_or_prior_wave(self):
        audit = load(R8 / "CLAIM-AUDIT-008.json")
        audited = {(r["pack"], r["record_id"], r["version"]) for r in audit["rows"]}
        for pack in EXPECTED:
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            recs = [load(base / rel) for rel in man["record_files"]]
            for r in recs:
                if r["kind"] == "trait" and not is_new(r):
                    self.assertTrue((pack, r["id"], r["version"]) in audited or is_prior_wave(r),
                                    (pack, r["local_code"]))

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
                self.assertRegex(loc, r"(descriptor \d|traits? \d|Table \d|printed pp?\.\d|Chapter \d)", r["local_code"])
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
