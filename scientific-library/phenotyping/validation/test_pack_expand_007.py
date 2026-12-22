#!/usr/bin/env python3
"""PACK-EXPAND-007 regression tests: Phase B thin-packs expansion integrity.

Offline/deterministic: v1 records (Wave-4 matrix, version 1) unchanged in
identity AND content (lock hashes at start commit 66e7cd1 embedded);
new records (PACK-EXPAND-007 marker) continue each pack's own ID
sequence/prefix to suffix 64; refs resolve; locators carry
descriptor/characteristic tokens + source SHAs computed on re-fetch;
no approvals. All nine packs reach 16 traits / 64 records.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
PHENO = HERE.parent
W4 = PHENO / "reports/pack-hardening-wave4"
R2 = PHENO / "reports/pack-expansion-007"
# pack -> (new traits, total records, max ID suffix, distinct trait slugs)
EXPECTED = {"chickpea": (12, 64, 64, 16), "sesame": (12, 64, 64, 16),
            "indian-mustard": (12, 64, 64, 16), "barnyard-millet": (12, 64, 64, 16),
            "foxtail-millet": (11, 64, 64, 16), "soybean": (12, 64, 64, 16),
            "kodo-millet": (12, 64, 64, 16), "little-millet": (12, 64, 64, 16),
            "proso-millet": (12, 64, 64, 16)}
# PACK-EXPAND-007 snapshot. Later append-only missions may grow a listed pack
# without rewriting the 007-era records (PACK-EXPAND-023 added sesame
# evaluation/quality records from suffix 65); only listed packs may grow.
POST_007_GROWTH = {"sesame"}
EXPECTED_SHA = {
    "chickpea": "ecedfcf9f0978ba8abd1bcca2d540a21b0f3f0e37093234f2752317923d044d3",
    "sesame": "b7d5d8da8e7dc1c21b2e4667fb4b61649df901822cdac8d12facfb91e95affe9",
    "indian-mustard": "1658b374e02905a80c988e011f9f7bcffb5dca4c8fab99cd2d651a15fff51b9e",
    "barnyard-millet": "86aefec5c0719ac310dec55cd5b35912b5c3c0a4e1f0d5373d918ac172d6895a",
    "foxtail-millet": "a9bfbf8ea1874017f2d2fb8da2ed9429bb2b988d4b05af6ba28d0ff4fd06a5cf",
    "soybean": "cbfd0951074b94fe8e6ae71f5418ddaf2c733c0b62e753f0402257d6cdbf0aa6",
    "kodo-millet": "4813027ee68be3d393af2ca1f4a7c5fc77a93c1e0822dbad4331233fe20d9b26",
    "little-millet": "1e158445826b5b5098008981c600f2fa9cdce86244445b14f6c4e77e647ce652",
    "proso-millet": "1e158445826b5b5098008981c600f2fa9cdce86244445b14f6c4e77e647ce652",
}
PREEXISTING_LOCKS = {
    "chickpea": {
        "records/01-co-variety-group-trait.json": "5a0470941c8695605a3e5ff10770cdd3e3e4e9ab52ce3446efae0d2beb85eb48",
        "records/02-co-variety-group-method.json": "2860de8cafd460ad3e79c08ef4de0fb161986e24bcb9c797fb10905912ace63d",
        "records/03-co-variety-group-scale.json": "5d89bc418d036fbc2df04189be28536f52116c52bdcf54c1bc8f258decbc26b4",
        "records/04-co-variety-group-variable.json": "819327d1d41099dc20c4793a217b8ec57906197cb9b1712b14e305ffe6bd3067",
        "records/05-dus07-flowering-threshold-trait.json": "9cdb5bd4021ee687197610cf00d3689177fbd9d682904d00f08e4cc73459d2f5",
        "records/06-dus07-flowering-threshold-method.json": "077e0764ea0eb182cae7e4118200e70eef6a88a60ed49685919d6ad3cf296529",
        "records/07-dus07-flowering-time-scale.json": "3a6fd6a0e1a17e13eb6c6380abbf429c8d7c59dc87b984e8d10769cd8319101c",
        "records/08-dus07-flowering-time-variable.json": "f6d999083b7716127311d5586a2be7df1bc59927d3ce25be62844603bc613b87",
        "records/09-dus07-hundred-seed-mass-trait.json": "b959c922a45a41d3f7e94bcfdea92e66aeabea99e061c3e3afcc2ad80c3ecffe",
        "records/10-dus07-hundred-seed-mass-method.json": "2c81589ff1ca8a28d9469b56cc7e33e0ab2df77ab1c13813dc340e22f30e04f8",
        "records/11-dus07-hundred-seed-mass-scale.json": "cb1589959b6a421016d58e68b041c86a8947b153aa206585bd1c7f9801931653",
        "records/12-dus07-hundred-seed-mass-variable.json": "8623511915dee53d5a9a63eeeb6422d5b06f1b3f3e506878b195f8b38286becc",
        "records/13-dus07-seed-type-trait.json": "fc853bca847bb1ab4c9feccee1b5fee563f9a04b46e4ffc974ca059c71fd94ac",
        "records/14-dus07-seed-type-method.json": "056c73fcf97f84affb662d6480efb664dcf3c83076be49284c5a99c2f03576e5",
        "records/15-dus07-seed-type-scale.json": "9d1f7662ecd5f73ed2f0ba7f7328e19fe7e1bbcb3d27a73281cbb34a7971c985",
        "records/16-dus07-seed-type-variable.json": "2d9bf4ccb32d7955598fa48f23e1aff246aa7eda8c340ba2220020600087e367",
    },
    "sesame": {
        "records/01-days-to-fifty-percent-flowering-2004-trait.json": "5c26f043375288dc4f9b918c626aaddbf111cfd0b0333e51f21bd72c2804c114",
        "records/02-days-to-fifty-percent-flowering-2004-method.json": "81d5793043c24688435dcb8b0b2d58847758182c21526c6750a4b487adf78c1c",
        "records/03-days-to-fifty-percent-flowering-2004-scale.json": "4d2422668c9f30d683387e96a6bb2ae76b9ac80ce4fca5529a49df098a3a95fd",
        "records/04-days-to-fifty-percent-flowering-2004-variable.json": "8041963e516519e50c6b8f4132bda1fc60affd34d9fdb7e7e3f7d5f949ece7bd",
        "records/05-plant-height-at-flower-initiation-2004-trait.json": "09de2589abd49b4fc104631c8c49203935e18e472b0d482e06f8118d1e5d62ea",
        "records/06-plant-height-at-flower-initiation-2004-method.json": "a34624b07184a5ee0dd385e518c84336d07b5a27c68e8d0ba245ae11dddfeb6d",
        "records/07-plant-height-at-flower-initiation-2004-scale.json": "14f2f1aa9d4d173c9812b7bc3c7ad2955902f096c19c6addba0ddcc749732963",
        "records/08-plant-height-at-flower-initiation-2004-variable.json": "c12e16fb303f22769daf03aeb5f688397f5873ca32dc2e012f3b3f52ffc763b4",
        "records/09-capsule-dehiscence-2004-trait.json": "5b722046e346457774f9106d619ac6f319e2f2d338fd50659d2e86b4f945af1e",
        "records/10-capsule-dehiscence-2004-method.json": "8fc831c3f1cf679f81311322a88e77c041822e5e16608ac7403dc6981538c223",
        "records/11-capsule-dehiscence-2004-scale.json": "a1ffca4c6ee5c1bc31c059722dce344491721e40dfd00526e63f2cbefa2e71c2",
        "records/12-capsule-dehiscence-2004-variable.json": "422baf6983fd4ff72623e602669b395fdbc74f12eb76407ab916566341356ed5",
        "records/13-days-to-physiological-maturity-2004-trait.json": "0202dea3f59d8cd4536b2c752dda05028b089c557b9062fefb12adf339b79b97",
        "records/14-days-to-physiological-maturity-2004-method.json": "bcced2eb01f5a1e2b6eccc1ee61348134400c5b653f99f67e7e9dc390f1e2011",
        "records/15-days-to-physiological-maturity-2004-scale.json": "17d2290c8c2542fdbc1033fcea73f1ed1675bcbfab9df98a81143cff13369c3b",
        "records/16-days-to-physiological-maturity-2004-variable.json": "d6147162a43d73adba090c1a11b51da25f0ee4c5f0949a1724bdaac10459add2",
    },
    "indian-mustard": {
        "records/01-flowering-time-band-juncea-trait.json": "b1090f8c3d87815d13ea97fba32d89a4037c5bd1ffe1c59696e978d4329af761",
        "records/02-flowering-time-band-juncea-method.json": "98a3fb589a43e4b24d9c6983b64b17e02c27599aafcc20a59ac8a5c879e8dc49",
        "records/03-flowering-time-band-juncea-scale.json": "b19660dab301a732215058d65146c432aeff23dba34821148fc03875688ac730",
        "records/04-flowering-time-band-juncea-variable.json": "a38c781e5354a9c83e9cd01efdfc84df3967b071dedb9eae02c12ac1c7919db2",
        "records/05-plant-height-band-juncea-trait.json": "26787e1fb7f3c461a38f477c083e912dfd201777a9df04baefe6edce477702d5",
        "records/06-plant-height-band-juncea-method.json": "d711410324dfb7358971f5dc73ff2974e8b9b22f1c37c1c829cd36c55aab79e6",
        "records/07-plant-height-band-juncea-scale.json": "645df626368e6cab94deb42e2b629cfa444ca38665c747b5c7e3fb0757f7e826",
        "records/08-plant-height-band-juncea-variable.json": "f634e123db2f4ee2625615e52bfb3f5b7f270c416349d743e50eaa0c8939130b",
        "records/09-siliqua-length-band-juncea-trait.json": "4922a5a6838bf995d211321fa1db4e262719704269dd0176bb020ae45469a73c",
        "records/10-siliqua-length-band-juncea-method.json": "182ad02bef084477f00397ffe6b65220c58cef74ee39751580c721fd4afc72b0",
        "records/11-siliqua-length-band-juncea-scale.json": "fd71f3e822c8c983f4c16ec474067b3725f554db337ee285ddc3eb1739d47209",
        "records/12-siliqua-length-band-juncea-variable.json": "984687def99a539fe9fb96669f06c259bc64bbe603c712ef49772020b9d22310",
        "records/13-maturity-period-band-juncea-trait.json": "de6bfc6cd1042576198d57e263a72051ee59fc9892c420942d3f281a08c3cf2b",
        "records/14-maturity-period-band-juncea-method.json": "7e15eec30a54407286208199d5a50f638f01f840af1ca9deddc0a9294aebff15",
        "records/15-maturity-period-band-juncea-scale.json": "acab7c1d97bea7f392b0cbbbcacead96012fe5cdf2eb6699bbc2d878788d252b",
        "records/16-maturity-period-band-juncea-variable.json": "4f615a786591b94aadbae0f5377197c1cc8ea16e2f0ef88ec9532579355cbc1b",
    },
    "barnyard-millet": {
        "records/01-days-to-flowering-1983-trait.json": "fe78f24e3b32b7ed7fd07bc2203dad340dceb923ac90258a96dc5b612cced14e",
        "records/02-days-to-flowering-1983-method.json": "a85038c2cbecebb4c565a0346a9c45fa60f95b2ec844dd48c9f3baddd7540608",
        "records/03-days-to-flowering-1983-scale.json": "0fad94e818554110645fc8ce499aba05b051fb99f9bb43380d907881ce1c32ac",
        "records/04-days-to-flowering-1983-variable.json": "3cbf839207bec0353e998cf467891fe9aaabdbeb8117b98185571acd2ff3a51a",
        "records/05-plant-height-1983-trait.json": "91fe7c875a3ca03592f92e1d6eea46eeabdde12816b647929e0a8d9e8c793c39",
        "records/06-plant-height-1983-method.json": "cd6be0b4410a2c3786fd1e2c125966e486b80e452f336cc22df3b4435bdcd3e8",
        "records/07-plant-height-1983-scale.json": "c9fcb8e34b34aa101a627b7cf9739f34490db47e6ef5ad347d83cc85d4ce3869",
        "records/08-plant-height-1983-variable.json": "b24b8b74e8f95b598f3864832f2f48b721d2f0fd98a79a3b6f10c0a70849964d",
        "records/09-inflorescence-shape-1983-trait.json": "f00f22a37b673cdd21e7f71ded49670012b62774c495e2836b7b5984421d7328",
        "records/10-inflorescence-shape-1983-method.json": "87337f64bc56ffb3e4818d6243f6915e8cd8f8d61d968f94e4d8aeb5dd714bb5",
        "records/11-inflorescence-shape-1983-scale.json": "cfa00d2353f2b1b50726ac1c10416bf5a301c6d2e74aded83292e8fb816b1901",
        "records/12-inflorescence-shape-1983-variable.json": "7e2d3dbf062d3caa18e233283eb135025a4825a8063882c64c61848422cc1ef1",
        "records/13-inflorescence-compactness-1983-trait.json": "f2362141fdd63cd4267aedad9180c145aa10ec6ae8b698fa65ead42f8f9c3eb6",
        "records/14-inflorescence-compactness-1983-method.json": "967d580d2a2d385d08f492cb875b37f1895a5dfa8e2d9bdac3efd8f27fa8f6b4",
        "records/15-inflorescence-compactness-1983-scale.json": "7fc78f4e0b4b5513695a82b9520ded88169547f4c4edb1373e7e85d368f250c8",
        "records/16-inflorescence-compactness-1983-variable.json": "a4c4615aac6262af1a2e1cb724cc5da411b9df074252fb64b52985bd69f53494",
    },
    "foxtail-millet": {
        "records/01-days-to-fifty-percent-flowering-2023-trait.json": "69359c12008b51a1e3ffa03036f4152019af36b29eb3e9d16980156f412daa7d",
        "records/02-days-to-fifty-percent-flowering-2023-method.json": "b3ce818c26825c6ca16bad08224f6dbf40032ceb9d83ff49a3993c30fc3987b5",
        "records/03-days-to-fifty-percent-flowering-2023-scale.json": "fbc146550e5f3e2c7355800ec649434e04be5771898b5e3a399b85d7adc7ba8e",
        "records/04-days-to-fifty-percent-flowering-2023-variable.json": "4579668c4b3ef059bdf55975a64cdd5f956a28ac360152d61c579b07cca3d965",
        "records/05-plant-height-2023-trait.json": "84f7247d87ea99b785e994a05319289f61ea381e9c61a6ea2e6b486751558370",
        "records/06-plant-height-2023-method.json": "8f86b6f085517af329cf83f2dfdfc9c1aa8e8eae0deaaf0426b9affd53709ec1",
        "records/07-plant-height-2023-scale.json": "f6bebe36c942651887aad024a7a292a6d8e9a3303845d596f75320a7d3b14611",
        "records/08-plant-height-2023-variable.json": "4a29d399b0e14a28dee39e8d0f3209981b0c18753e93a7c1afac94bdaed8d94b",
        "records/09-basal-tiller-number-2023-trait.json": "a1a7371ffa380e3fa8426d76c4d20ecfef345f4723a5d8dc32a20e47b880647f",
        "records/10-basal-tiller-number-2023-method.json": "acf798a414b19502a6dd95e085bdb782efb850b675fb12d5c3f0d23a17016242",
        "records/11-basal-tiller-number-2023-scale.json": "4123a1ae93fb6ef81cd6997caed36e36ff8a83df4f0406cb4f00d013f15dc207",
        "records/12-basal-tiller-number-2023-variable.json": "80668524f7956409d82cdf1eee0a5fe691bb10b44592218691c071c62407d8d6",
        "records/13-growth-habit-2023-trait.json": "37dd41ba6d9f7b1c5e1458ee6c3cd344a1b649076a135f2f61b86143b4c0db93",
        "records/14-growth-habit-2023-method.json": "61ca1b9c8fe93e8ff6d5369e96c7df205709517d2e52447f7be7177b648ebcd4",
        "records/15-growth-habit-2023-scale.json": "f868b5e71a95fd84632ff2e358a3f1ec20122770bdf6775b32d97c9eff11efd5",
        "records/16-growth-habit-2023-variable.json": "f69ee6ed05e07d45a66f587c45e098236d7b1cc6920d6ffb9deff6cd43a2896d",
        "records/17-inflorescence-compactness-2023-trait.json": "45f2038f8bddf2a685e33c1b72458ec7a8d5e9502a8a904f9178df95fa69290b",
        "records/18-inflorescence-compactness-2023-method.json": "6bd2cbaf6bf24fb25b59c3cecb40f7a1c827426ff9a7d34502e6301b8a69bbd4",
        "records/19-inflorescence-compactness-2023-scale.json": "9ab3c6f51f16322b35444a3de62b92db43aa8d175592b2a7d8a4e7553199b123",
        "records/20-inflorescence-compactness-2023-variable.json": "4b94c762e8b2b90c2f9d431948d7afb4333378c31aa467a4159585c1e55a5c80",
    },
    "soybean": {
        "records/01-days-to-flowering-r1-1984-trait.json": "aa1d01fb7fe9b62e7a0a6a5102eb70a0fc95d91848f2776a58901208b9130e58",
        "records/02-days-to-flowering-r1-1984-method.json": "63138f1bf56c756fbd8b9761988e27380b094f4a35b0810d8f1e2f9cb9e99286",
        "records/03-days-to-flowering-r1-1984-scale.json": "7780670b3e32ac421e73ec48126149bbad0b60792158bdf8e4396f017c1ee57f",
        "records/04-days-to-flowering-r1-1984-variable.json": "8d28d9195dc770ef6edcbdcdf7e78fe0ed4407effd7173661e6e30155bd728c0",
        "records/05-plant-height-at-r1-1984-trait.json": "4b6410b20520fdf558b0f35c5f2277f29bb3b6492e8948ff051e3dd8acaf1c8b",
        "records/06-plant-height-at-r1-1984-method.json": "fc3f718751e989b6ae60886151762bbfb5436c818ef274405e4c97391a554915",
        "records/07-plant-height-at-r1-1984-scale.json": "efe2da3fb14f9e81f64d8670e90f0f5381dfea4ed821f554bb197ce752def142",
        "records/08-plant-height-at-r1-1984-variable.json": "2db2e25b1437dd5d0105aebdc823b412317b0aef82f12f19266cb55cb0a6204e",
        "records/09-stem-determination-1984-trait.json": "97dfa690ff703be2a235f5c69287b982f1c8b16ec6f3021b47e53c6ff68f2538",
        "records/10-stem-determination-1984-method.json": "26b98eacf55d1a49374d30b2700cb588532af2e54725531b4ab5e08f640f7f78",
        "records/11-stem-determination-1984-scale.json": "9badf2203108906263894d48d4dc02006a6b8e0da18cf3bcdacdb7156a0e8239",
        "records/12-stem-determination-1984-variable.json": "30ea94b4305e4a560bf4f5cf9f0fab99dfd9d182f07d05b91bbfa8a91f422b84",
        "records/13-hundred-seed-weight-1984-trait.json": "08bcce43eb67fd599018fab93617e6a89356608d6059308e11aaa4d3e23d0195",
        "records/14-hundred-seed-weight-1984-method.json": "691ed8d2aa1657643f38a09c47774022e486ff1ced33ad33907482a81c52c109",
        "records/15-hundred-seed-weight-1984-scale.json": "7f182b3593c0dd8876e6e4a32e25ade90d1325b0083c76f01b2af4f4b515031e",
        "records/16-hundred-seed-weight-1984-variable.json": "67004303343283779bab9911dadcdd18e262e6c0889b3eb31264ea6ed6c17f7f",
    },
    "kodo-millet": {
        "records/01-days-to-flowering-1983-trait.json": "f853b6f503aeb494326059df7fc9374ab705808de6309cce0abc7bb93a3e6ac3",
        "records/02-days-to-flowering-1983-method.json": "6448baa3fdb889ca73655575a5570a0274cff8d4206b1964584628bf65c23a39",
        "records/03-days-to-flowering-1983-scale.json": "65d42dd1483947f0bfcdd89ad04e0b40039ec72af2a62aa1f2bbcd3c83141261",
        "records/04-days-to-flowering-1983-variable.json": "ffeb7348cce2083406530450cd30955992bef87fd773ebb6304fa9d5a21aba98",
        "records/05-plant-height-1983-trait.json": "598849aba3aaeafe452beb9f8fc24a5223ada3b05eb41bd1fb464d4d92532fa5",
        "records/06-plant-height-1983-method.json": "ac8a12e95a1c69a302dfc2785d4195871239a78c02edd163d8c3d4ffd04a1e52",
        "records/07-plant-height-1983-scale.json": "68d07cb39d7989af21e94418e7cb3113b17014598753de593cce236b497227fc",
        "records/08-plant-height-1983-variable.json": "930d3045b0229f1c300964da67cbc5bd7ea6e145f6ad5d96d1f325c5ecc612ee",
        "records/09-growth-habit-1983-trait.json": "8a6da156240345f64a767e66b27385440596683c17bf26f686a420f1271438db",
        "records/10-growth-habit-1983-method.json": "eb859df033865fbb57f7fab12b869729cf9f2e54b1d44ecd07c94212aa5cc431",
        "records/11-growth-habit-1983-scale.json": "9f50d3b6f0437688f50f9d268bbd8a409b09f9df442a169d4a560f31f1950f77",
        "records/12-growth-habit-1983-variable.json": "f2e34e3cdcd80bc19f360f7f65d88dfbdd156581095bae4c08932fd2f5789700",
        "records/13-inflorescence-length-1983-trait.json": "29480eb6ca678d74b5972956a4e2b4f9b9737747d4494253fcc9d844a955dda5",
        "records/14-inflorescence-length-1983-method.json": "4129d0adcc79336f20de28ee163e99024a57f58798295b314e8392c2bb0a9d95",
        "records/15-inflorescence-length-1983-scale.json": "e083d3c232615bcb4ff536c9ad6bd13142b00b488828990886baf80ed3a236a3",
        "records/16-inflorescence-length-1983-variable.json": "9b9ef763cf2ab2d01b8c4f4e5ff1629b913168ebad782f545b6ce94e55a3e683",
    },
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
    },
    "proso-millet": {
        "records/01-days-to-flowering-1985-trait.json": "11391968a25421c6d43592efead195c00c3f6510e30e377548a17ce740a02ef9",
        "records/02-days-to-flowering-1985-method.json": "e9ed9914ec6b95bb219b68676d064a8f394987c7c414e6d108a3c1c6e771026d",
        "records/03-days-to-flowering-1985-scale.json": "61ccad2c5b258f05ea32684f56bc94f0883fb29284c051bec381fb504318fa8a",
        "records/04-days-to-flowering-1985-variable.json": "127a4a85398969330e3d952d3ff4d95ccd40b2c203fc1d010fba6e215b622b2c",
        "records/05-plant-height-1985-trait.json": "8882a18392b6811554b99175ac4a55325394c440fc0b8e828fdcbac20eb9db8b",
        "records/06-plant-height-1985-method.json": "27923c5e1c1c8f36798e55dc49a48941a531a9759ad8b035502c373bbea63a2b",
        "records/07-plant-height-1985-scale.json": "fc0f90f95b9bcd7b27cee5fecc0f0384a729f9f7912c3c4cfd35560654f6ddb5",
        "records/08-plant-height-1985-variable.json": "3ec0777184f2c07eca4d14842cecf5d8f75ab3973ef5440db5e6993bbcd181cd",
        "records/09-growth-habit-1985-trait.json": "c6847d97b94529484079fd52c05c3c1b5e9b257842d07490b807bda22c90a501",
        "records/10-growth-habit-1985-method.json": "f9c0affa88ff9dda1626c1e3ae91a3b8e37632d262900d683ad093af2c201673",
        "records/11-growth-habit-1985-scale.json": "365f4321c6f43732f200236a9bd794746e74f0658500966445d4b1babffedbd1",
        "records/12-growth-habit-1985-variable.json": "8ed5b679456b3b075d7b2966c347a29a856f44b48f7275b6812c6302081b7136",
        "records/13-inflorescence-compactness-1985-trait.json": "323138354c70fa7bba488c98ed2787e21f15d00c324c43b044ac890d5eff6694",
        "records/14-inflorescence-compactness-1985-method.json": "dd3c5da31fc7fbdde20cbf2cf301e5bd752080e0f66ab894c3c2a450b8300ca3",
        "records/15-inflorescence-compactness-1985-scale.json": "22ddf489aff396c5471ad813103d6e4f215ee05e051a2bdcc7c1a39c4b2a19f9",
        "records/16-inflorescence-compactness-1985-variable.json": "f71d281be82eb44f119e165032168b91a4e61f97281dc29d0b395ccce1138a43",
    },
}
MARKER = "PACK-EXPAND-007"


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def is_new(r):
    return MARKER in r.get("provenance", {}).get("created_by", "")


class Expand007Tests(unittest.TestCase):
    def test_counts_and_id_continuity(self):
        baseline = load(R2 / "EXPANSION-BASELINE.json")
        self.assertEqual(set(baseline["crops"]), set(EXPECTED))
        for pack, (n_new, n_files, max_suffix, n_traits) in EXPECTED.items():
            base = PHENO / "crops" / pack / "0.1.0"
            man = load(base / "manifest.json")
            if pack in POST_007_GROWTH:
                self.assertGreaterEqual(len(man["record_files"]), n_files, pack)
            else:
                self.assertEqual(len(man["record_files"]), n_files, pack)
            recs = [load(base / rel) for rel in man["record_files"]]
            suffixes = sorted(int(r["id"].split("-")[-1]) for r in recs)
            if pack in POST_007_GROWTH:
                self.assertGreaterEqual(suffixes[-1], max_suffix, pack)
                self.assertEqual(suffixes, list(range(1, suffixes[-1] + 1)), pack)
            else:
                self.assertEqual(suffixes, list(range(1, max_suffix + 1)), pack)
            slugs = {r["local_code"][:-len("-trait")] for r in recs if r["kind"] == "trait"}
            if pack in POST_007_GROWTH:
                self.assertGreaterEqual(len(slugs), n_traits, pack)
            else:
                self.assertEqual(len(slugs), n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_traits"], n_traits, pack)
            self.assertEqual(baseline["crops"][pack]["after_records"], n_files, pack)
            new_traits = [r for r in recs if is_new(r) and r["kind"] == "trait"]
            self.assertEqual(len(new_traits), n_new, pack)
            rep = load(base / "report.json")
            if pack in POST_007_GROWTH:
                self.assertGreaterEqual(rep["records_candidate"], n_files, pack)
            else:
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
                       if r["version"] == 1 and int(r["id"].split("-")[-1]) <= (20 if pack == "foxtail-millet" else 16)}
            if v1_ids:
                self.assertEqual(live_v1, v1_ids, pack)
            else:
                # Thin (Mission-era) packs have no Wave-4 matrix rows; their
                # v1 integrity is proven by test_preexisting_content_unchanged
                # lock hashes. Assert the pre-existing record count here.
                baseline = load(R2 / "EXPANSION-BASELINE.json")
                preexisting = [r for r in recs if not is_new(r)]
                if pack in POST_007_GROWTH:
                    # Ignore append-only growth after 007 (suffix above the
                    # mission-era boundary for that pack).
                    boundary = 20 if pack == "foxtail-millet" else 16
                    preexisting = [r for r in preexisting
                                   if int(r["id"].split("-")[-1]) <= boundary]
                self.assertEqual(len(preexisting), baseline["crops"][pack]["before_records"], pack)
            pairs = [(r["id"], r["version"]) for r in recs]
            self.assertEqual(len(pairs), len(set(pairs)), pack)
            codes = [r["local_code"] for r in recs]
            self.assertEqual(len(codes), len(set(codes)), pack)
            w4_codes = {x["local_code"] for x in w4 if x["pack"] == pack}
            new_codes = {r["local_code"] for r in recs if is_new(r)}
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
                if pack == "indian-mustard":
                    self.assertRegex(loc, r"(characteristic|char\.) \d+", r["local_code"])
                else:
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
