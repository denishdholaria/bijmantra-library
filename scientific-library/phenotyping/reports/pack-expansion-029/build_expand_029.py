#!/usr/bin/env python3
"""PACK-EXPAND-029: remaining oat primary-grain descriptors.

Adds the final 6 unused characteristics from the existing oat source 01
(UPOV TG/20/11 Oats, 2018-10-30), completing all 22 Table of Characteristics:

 16  Primary grain: hairiness of back of lemma (brown/black lemma only)
 17  Primary grain: hairiness of base
 18  Primary grain: length of basal hairs
 19  Primary grain: frequency of awns
 20  Primary grain: length of lemma
 21  Primary grain: length of rachilla

All six carry key (a) (A. sativa only) and none is asterisked. Pre-existing
64 records and source 01 are byte-unchanged. New records continue the pack ID
and file sequence (suffixes 65-88, 24 new records). Candidate status only; no
scientific, licence or publication approval.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops" / "oat" / "0.1.0"
RUN = "PACK-EXPAND-029 remaining oat primary-grain descriptors (agent)"
DATE = "2026-12-23"
START_COMMIT = "034f27573698be5513b0e853e016ef0891d545c2"
MARKER = "PACK-EXPAND-029"
NAMESPACE = "bm-oat-wave3"
ID_PREFIX = "c3500001-0000-4000-8000-"
SOURCE_ID = "c3500000-0000-4000-8000-000000000001"
SHA = "6ac996e932121334a19803f218c9ff6003ed2a772fcd58d47b70aeb71c766db4"
RELEASE = "TG/20/11, 2018-10-30"
CITATION = "UPOV TG/20/11 Oats (2018-10-30)"
TAXON = "Avena sativa L.; Avena nuda L."


def scale_description(states, values):
    return "UPOV states: " + "; ".join(
        f"{value} {state}" for value, state in zip(values, states)
    ) + "."


TRAITS = [
    dict(
        code="primary-grain-lemma-back-hairiness-upov20",
        label=(
            "Primary grain lemma back hairiness (oat, UPOV TG/20/11 "
            "char. 16, brown/black lemma only, A. sativa only)"
        ),
        characteristic="16",
        name="Primary grain: hairiness of back of lemma",
        table_page="13",
        explanation_page="18",
        explanation="Ad. 16 printed p.18",
        upov_type="QL",
        assessment="VG|A",
        plus=True,
        stage="80-92",
        condition="Seed colour of lemma brown or black",
        domains=["morphology"],
        scope={
            "stage": "80-92",
            "anatomy": "primary grain lemma (back)",
        },
        trait_definition=(
            "Hairiness of the back of the lemma of the primary grain, "
            "encoded from UPOV QL states absent (1) or present (9), only "
            "for varieties with brown or black seed lemma colour (UPOV "
            "characteristic 16, QL)."
        ),
        method_definition=(
            "At stages 80-92 (A. sativa varieties only, key (a)), for "
            "varieties whose seed lemma colour is brown or black, classify "
            "hairiness of the back of the primary-grain lemma into UPOV QL "
            "states 1 absent or 9 present (TG characteristic 16; Ad. 16 "
            "printed p.18)."
        ),
        procedure=(
            "At stages 80-92, on A. sativa varieties only and only for "
            "varieties whose seed lemma colour is brown or black "
            "(characteristic 1), examine the back of the primary-grain "
            "lemma against Ad. 16 (printed p.18) and assign state 1 absent "
            "or 9 present."
        ),
        sampling_unit=(
            "primary grains at stages 80-92, A. sativa varieties with "
            "brown or black seed lemma only (VG|A, key (a))"
        ),
        assumptions=[
            "QL states encoded exactly as printed 1 absent and 9 present (nominal); do not recode to 0/1 or collapse into other scales in pooling.",
            "Conditional descriptor: printed only for varieties with Seed: color of lemma brown or black (TG characteristic 16 and Ad. 16 printed p.18); record the underlying lemma colour (characteristic 1) and do not apply to varieties with white or yellow lemma. Char. 16 is not asterisked (*) in the Table of Characteristics.",
            "Key (a) printed in Explanations 8.1 p.15 restricts observations to Avena sativa L. only; the pack taxon also names A. nuda L., so declare species and do not apply this variable to A. nuda without a separate sourced method. Ad. 16 p.18 diagrams states 1 absent and 9 present. Declare sample number, grain position, viewing conditions, magnification if used and scoring basis.",
            "Keep distinct from seed lemma colour (characteristic 1), primary-grain lemma glaucosity (characteristic 12), hairiness of primary-grain base (characteristic 17) and length of basal hairs (characteristic 18).",
        ],
        scale_type="nominal",
        values=[1, 9],
        states=["absent", "present"],
    ),
    dict(
        code="primary-grain-base-hairiness-upov20",
        label=(
            "Primary grain base hairiness (oat, UPOV TG/20/11 char. 17, "
            "A. sativa only)"
        ),
        characteristic="17",
        name="Primary grain: hairiness of base",
        table_page="13",
        explanation_page="18",
        explanation="Ad. 17 printed p.18",
        upov_type="QN",
        assessment="VG|A",
        plus=True,
        stage="80-92",
        domains=["morphology"],
        scope={
            "stage": "80-92",
            "anatomy": "primary grain base",
        },
        trait_definition=(
            "Hairiness of the base of the primary grain in UPOV states "
            "absent or weak, medium or strong (UPOV characteristic 17, QN)."
        ),
        method_definition=(
            "At stages 80-92 (A. sativa varieties only, key (a)), classify "
            "hairiness of the base of the primary grain into UPOV states 1 "
            "absent or weak, 3 medium or 5 strong (TG characteristic 17; "
            "Ad. 17 printed p.18)."
        ),
        procedure=(
            "At stages 80-92, on A. sativa varieties only, examine the base "
            "of the primary grain against Ad. 17 (printed p.18) and assign "
            "state 1 absent or weak, 3 medium or 5 strong."
        ),
        sampling_unit=(
            "primary grains at stages 80-92, A. sativa varieties only "
            "(VG|A, key (a))"
        ),
        assumptions=[
            "Grouped ordinal states 1-3 (printed values 1, 3, 5); do not convert to hair counts, density or length measurements without a declared measurement and sampling basis.",
            "Key (a) printed in Explanations 8.1 p.15 restricts observations to Avena sativa L. only; the pack taxon also names A. nuda L., so declare species and do not apply this variable to A. nuda without a separate sourced method. Char. 17 is not asterisked (*) in the Table of Characteristics and Ad. 17 p.18 diagrams states 1, 3 and 5. Declare sample number, grain position, viewing conditions, magnification if used and scoring basis.",
            "Keep distinct from hairiness of the back of the lemma (characteristic 16), length of basal hairs (characteristic 18), primary-grain lemma glaucosity (characteristic 12), glume glaucosity (characteristic 9), stem uppermost-node hairiness (characteristic 7) and leaf/sheath hairiness (characteristics 3 and 4).",
        ],
        scale_type="ordinal",
        values=[1, 3, 5],
        states=["absent or weak", "medium", "strong"],
    ),
    dict(
        code="primary-grain-basal-hair-length-upov20",
        label=(
            "Primary grain basal hair length (oat, UPOV TG/20/11 char. 18, "
            "A. sativa only)"
        ),
        characteristic="18",
        name="Primary grain: length of basal hairs",
        table_page="13",
        explanation_page="18",
        explanation="Ad. 18 printed p.18",
        upov_type="QN",
        assessment="VG|A",
        plus=True,
        stage="80-92",
        domains=["morphology"],
        scope={
            "stage": "80-92",
            "anatomy": "primary grain basal hairs",
        },
        trait_definition=(
            "Length of the basal hairs of the primary grain in UPOV states "
            "short, medium or long (UPOV characteristic 18, QN)."
        ),
        method_definition=(
            "At stages 80-92 (A. sativa varieties only, key (a)), classify "
            "the length of the basal hairs of the primary grain into UPOV "
            "states 1 short, 3 medium or 5 long (TG characteristic 18; "
            "Ad. 18 printed p.18)."
        ),
        procedure=(
            "At stages 80-92, on A. sativa varieties only, examine the "
            "basal hairs of the primary grain against Ad. 18 (printed p.18) "
            "and assign state 1 short, 3 medium or 5 long; record measured "
            "hair length alongside where taken."
        ),
        sampling_unit=(
            "primary grains at stages 80-92, A. sativa varieties only "
            "(VG|A, key (a))"
        ),
        assumptions=[
            "Grouped ordinal states 1-3 (printed values 1, 3, 5); no numeric length cut-offs or unit are printed; do not convert to millimetres or micrometres without a declared measurement and sampling basis.",
            "Key (a) printed in Explanations 8.1 p.15 restricts observations to Avena sativa L. only; the pack taxon also names A. nuda L., so declare species and do not apply this variable to A. nuda without a separate sourced method. Char. 18 is not asterisked (*) in the Table of Characteristics and Ad. 18 p.18 diagrams states 1, 3 and 5. Declare sample number, grain position, viewing conditions, magnification if used and scoring basis.",
            "Keep distinct from hairiness of the back of the lemma (characteristic 16), hairiness of the base (characteristic 17), primary-grain lemma length (characteristic 20) and rachilla length (characteristic 21).",
        ],
        scale_type="ordinal",
        values=[1, 3, 5],
        states=["short", "medium", "long"],
    ),
    dict(
        code="primary-grain-awn-frequency-upov20",
        label=(
            "Primary grain awn frequency (oat, UPOV TG/20/11 char. 19, "
            "A. sativa only)"
        ),
        characteristic="19",
        name="Primary grain: frequency of awns",
        table_page="13",
        explanation_page="18",
        explanation="Ad. 19 printed p.18",
        upov_type="QN",
        assessment="VG|B",
        plus=True,
        stage="80-92",
        domains=["morphology"],
        scope={
            "stage": "80-92",
            "anatomy": "primary grain awns",
        },
        trait_definition=(
            "Frequency of awns on the primary grain in UPOV states absent "
            "or low, medium or high (UPOV characteristic 19, QN)."
        ),
        method_definition=(
            "At stages 80-92 (A. sativa varieties only, key (a)), classify "
            "the frequency of awns on the primary grain into UPOV states 1 "
            "absent or low, 3 medium or 5 high (TG characteristic 19; Ad. "
            "19 printed p.18)."
        ),
        procedure=(
            "At stages 80-92, on A. sativa varieties only, observe the mean "
            "number of awned grains in the panicle as directed in Ad. 19 "
            "(printed p.18) and assign state 1 absent or low, 3 medium or "
            "5 high."
        ),
        sampling_unit=(
            "primary grains and panicles at stages 80-92, A. sativa "
            "varieties only (VG|B, key (a))"
        ),
        assumptions=[
            "Grouped ordinal states 1-3 (printed values 1, 3, 5); Ad. 19 p.18 directs observing the mean number of awned grains in the panicle; no numeric awn-count, percentage or frequency cut-offs are printed. Do not convert states to counts or percentages without a declared measurement, sample basis and calculation.",
            "Key (a) printed in Explanations 8.1 p.15 restricts observations to Avena sativa L. only; the pack taxon also names A. nuda L., so declare species and do not apply this variable to A. nuda without a separate sourced method. Char. 19 is not asterisked (*) in the Table of Characteristics and Ad. 19 p.18 directs the observation as printed. Declare sample number, panicle and grain sampling, observation timing, counting or visual method and scoring basis.",
            "Keep distinct from glume length (characteristic 11), panicle length (characteristic 14), primary-grain lemma length (characteristic 20), rachilla length (characteristic 21) and lemma/glume glaucosity (characteristics 12 and 9).",
        ],
        scale_type="ordinal",
        values=[1, 3, 5],
        states=["absent or low", "medium", "high"],
    ),
    dict(
        code="primary-grain-lemma-length-upov20",
        label=(
            "Primary grain lemma length (oat, UPOV TG/20/11 char. 20, "
            "A. sativa only)"
        ),
        characteristic="20",
        name="Primary grain: length of lemma",
        table_page="14",
        explanation_page=None,
        explanation="no Ad. 20 printed",
        upov_type="QN",
        assessment="MG|A/MS|A",
        plus=False,
        stage="92",
        domains=["morphology"],
        scope={
            "stage": "92",
            "anatomy": "primary grain lemma",
        },
        trait_definition=(
            "Length of the lemma of the primary grain in UPOV states very "
            "short, short, medium, long or very long (UPOV characteristic "
            "20, QN)."
        ),
        method_definition=(
            "At stage 92 (A. sativa varieties only, key (a)), classify the "
            "length of the primary-grain lemma into UPOV states 1 very "
            "short, 3 short, 5 medium, 7 long or 9 very long (TG "
            "characteristic 20; no Ad. 20 printed)."
        ),
        procedure=(
            "At stage 92, on A. sativa varieties only, measure or visually "
            "assess the length of the primary-grain lemma and assign state "
            "1 very short, 3 short, 5 medium, 7 long or 9 very long; record "
            "measured length alongside where taken."
        ),
        sampling_unit=(
            "primary grains at stage 92, A. sativa varieties only "
            "(MG|A/MS|A, key (a))"
        ),
        assumptions=[
            "Grouped ordinal states 1-5 (printed values 1, 3, 5, 7, 9); no numeric length cut-offs or unit are printed; do not convert states to millimetres or centimetres without a declared measurement and sample basis.",
            "Key (a) printed in Explanations 8.1 p.15 restricts observations to Avena sativa L. only; the pack taxon also names A. nuda L., so declare species and do not apply this variable to A. nuda without a separate sourced method. Char. 20 is not asterisked (*) in the Table of Characteristics, prints no (+), is assessed at stage 92 and has no individual explanation Ad. 20 printed. Declare measurement method or visual basis, sample number, grain position and scoring basis.",
            "Keep distinct from glume length (characteristic 11), rachilla length (characteristic 21), basal hair length (characteristic 18), plant length (characteristic 13) and panicle length (characteristic 14).",
        ],
        scale_type="ordinal",
        values=[1, 3, 5, 7, 9],
        states=["very short", "short", "medium", "long", "very long"],
    ),
    dict(
        code="primary-grain-rachilla-length-upov20",
        label=(
            "Primary grain rachilla length (oat, UPOV TG/20/11 char. 21, "
            "A. sativa only)"
        ),
        characteristic="21",
        name="Primary grain: length of rachilla",
        table_page="14",
        explanation_page="18",
        explanation="Ad. 21 printed p.18",
        upov_type="QN",
        assessment="VG|A",
        plus=True,
        stage="92",
        domains=["morphology"],
        scope={
            "stage": "92",
            "anatomy": "primary grain rachilla",
        },
        trait_definition=(
            "Length of the rachilla of the primary grain in UPOV states "
            "short, medium or long (UPOV characteristic 21, QN)."
        ),
        method_definition=(
            "At stage 92 (A. sativa varieties only, key (a)), classify the "
            "length of the primary-grain rachilla into UPOV states 1 short, "
            "3 medium or 5 long (TG characteristic 21; Ad. 21 printed "
            "p.18)."
        ),
        procedure=(
            "At stage 92, on A. sativa varieties only, observe the rachilla "
            "of the primary grain against Ad. 21 (printed p.18) and assign "
            "state 1 short, 3 medium or 5 long; record measured length "
            "alongside where taken."
        ),
        sampling_unit=(
            "primary grains at stage 92, A. sativa varieties only "
            "(VG|A, key (a))"
        ),
        assumptions=[
            "Grouped ordinal states 1-3 (printed values 1, 3, 5); no numeric length cut-offs or unit are printed; do not convert to millimetres or centimetres without a declared measurement and sampling basis.",
            "Key (a) printed in Explanations 8.1 p.15 restricts observations to Avena sativa L. only; the pack taxon also names A. nuda L., so declare species and do not apply this variable to A. nuda without a separate sourced method. Char. 21 is not asterisked (*) in the Table of Characteristics and Ad. 21 p.18 diagrams states 1, 3 and 5. Declare sample number, grain orientation, viewing conditions, magnification if used and scoring basis.",
            "Keep distinct from lemma length (characteristic 20), glume length (characteristic 11), basal hair length (characteristic 18), plant length (characteristic 13) and panicle length (characteristic 14).",
        ],
        scale_type="ordinal",
        values=[1, 3, 5],
        states=["short", "medium", "long"],
    ),
]


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path: Path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def record(kind, suffix, code, label, definition, provenance, scope, details):
    return {
        "schema_version": "0.1.0",
        "id": f"{ID_PREFIX}{suffix:012d}",
        "version": 1,
        "kind": kind,
        "namespace": NAMESPACE,
        "local_code": f"{code}-{kind}",
        "label": label if kind == "trait" else f"{label} — {kind}",
        "definition": definition,
        "status": "candidate",
        "origin": "bijmantra",
        "evidence_class": "verified-primary",
        "source_ids": [SOURCE_ID],
        "provenance": provenance,
        "scope": scope,
        "details": details,
    }


def build_locator(trait):
    plus = ", (+)" if trait["plus"] else ""
    details = (
        f"{trait['upov_type']}, {trait['assessment']}{plus}, "
        f"key (a) A. sativa only, stage"
        f"{'s' if trait['stage'] == '80-92' else ''} {trait['stage']}"
    )
    if trait.get("condition"):
        details += (
            f"; conditional only for varieties with {trait['condition']}"
        )
    if trait["explanation_page"]:
        explanation = (
            f" and Ad. {trait['characteristic']} p.{trait['explanation_page']}"
        )
    else:
        details += f"; no Ad. {trait['characteristic']} printed"
        explanation = ""
    return (
        f"{CITATION}, Table of Characteristics characteristic "
        f"{trait['characteristic']} ({details}), printed "
        f"p.{trait['table_page']}{explanation}; key (a) definition printed "
        f"p.15. PDF sha256 {SHA}."
    )


def main():
    manifest = load(PACK / "manifest.json")
    assert len(manifest["record_files"]) == 64, len(manifest["record_files"])
    assert len(manifest["source_files"]) == 1, len(manifest["source_files"])
    assert manifest["source_files"] == ["sources/01-source.json"]
    for rel in manifest["record_files"]:
        assert MARKER not in load(PACK / rel)["provenance"]["created_by"]

    before_hashes = {rel: sha(PACK / rel) for rel in manifest["record_files"]}
    source_rel = manifest["source_files"][0]
    source_before_hash = sha(PACK / source_rel)
    locks_path = PACK / "record-locks.sha256.json"
    locks = load(locks_path)
    for rel, expected in before_hashes.items():
        assert locks["files"][rel] == expected, f"pre-existing lock mismatch: {rel}"

    added = []
    new_files = []
    suffix = 65
    file_number = 65

    for trait in TRAITS:
        locator = build_locator(trait)
        provenance = {
            "created_by_type": "agent",
            "created_by": RUN,
            "accessed_date": DATE,
            "evidence_locator": locator,
            "source_release": RELEASE,
        }
        scope = {"taxon": TAXON}
        scope.update(trait["scope"])
        trait_rec = record(
            "trait", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            {
                "trait_domains": trait["domains"],
                "research_purposes": [
                    "source-specific fingerprinting and experimental phenotyping"
                ],
                "documentation_level": "D2",
            },
        )
        new_files.append((f"{file_number}-{trait['code']}-trait.json", trait_rec))
        trait_id = trait_rec["id"]
        suffix += 1
        file_number += 1

        method_rec = record(
            "method", suffix, trait["code"], trait["label"],
            trait["method_definition"], provenance, scope,
            {
                "procedure": trait["procedure"],
                "sampling_unit": trait["sampling_unit"],
                "assumptions": trait["assumptions"],
            },
        )
        new_files.append((f"{file_number}-{trait['code']}-method.json", method_rec))
        method_id = method_rec["id"]
        suffix += 1
        file_number += 1

        values = list(trait["values"])
        assert len(values) == len(trait["states"]), trait["code"]
        scale_details = {
            "scale_type": trait["scale_type"],
            "value_domain": {
                "description": scale_description(trait["states"], values),
                "allowed_values": values,
            },
        }
        scale_rec = record(
            "scale", suffix, trait["code"], trait["label"],
            trait["trait_definition"], provenance, scope,
            scale_details,
        )
        new_files.append((f"{file_number}-{trait['code']}-scale.json", scale_rec))
        scale_id = scale_rec["id"]
        suffix += 1
        file_number += 1

        variable_rec = record(
            "variable", suffix, trait["code"], trait["label"],
            "Source-specific combination of trait, method and scale: "
            + trait["label"] + ".",
            provenance, scope,
            {
                "trait_ref": {"id": trait_id, "version": 1},
                "method_ref": {"id": method_id, "version": 1},
                "scale_ref": {"id": scale_id, "version": 1},
                "documentation_level": "D2",
                "experimental_verification": "none",
                "comparability": "insufficient evidence",
            },
        )
        new_files.append((f"{file_number}-{trait['code']}-variable.json", variable_rec))
        suffix += 1
        file_number += 1

        added.append({
            "trait": trait["code"],
            "label": trait["label"],
            "characteristic": trait["characteristic"],
            "name": trait["name"],
            "locator": locator,
            "source_id": SOURCE_ID,
            "domains": trait["domains"],
            "scale_type": trait["scale_type"],
            "allowed_values": values,
        })

    assert suffix == 89 and file_number == 89
    for name, obj in new_files:
        lowered = json.dumps(obj).lower()
        assert "review" not in lowered, name
        assert "approval" not in lowered, name
        dump(PACK / "records" / name, obj)

    new_rel = [f"records/{name}" for name, _ in new_files]
    manifest["record_files"].extend(new_rel)
    dump(PACK / "manifest.json", manifest)

    for rel in new_rel:
        locks["files"][rel] = sha(PACK / rel)
    dump(locks_path, locks)

    report = load(PACK / "report.json")
    assert report["sources_checked"] == 1, report["sources_checked"]
    assert report["records_candidate"] == 64, report["records_candidate"]
    assert report["coverage_domains"] == [
        "UPOV grouped states must not be converted to cm/days without study measurement.",
        "quality",
        "morphology",
        "phenology",
    ], report["coverage_domains"]
    report["records_candidate"] = len(manifest["record_files"])
    report["unresolved"].extend([
        "PACK-EXPAND-029 adds the remaining 6 unused oat primary-grain characteristics from TG/20/11 (chars. 16, 17, 18, 19, 20, 21) as 24 candidate records (suffixes 65-88). Char. 16 is QL encoded nominal with printed notes 1 absent and 9 present; chars. 17, 18, 19 and 21 are QN grouped ordinal scales with printed values 1, 3 and 5; char. 20 is QN grouped ordinal with printed values 1, 3, 5, 7 and 9. No numeric hairiness, hair-length, awn-frequency or lemma/rachilla-length units or cut-offs are printed for these grouped scales. Oat now has 22 trait slugs / 88 records and covers all 22 characteristics of the UPOV TG/20/11 Table of Characteristics.",
        "PACK-EXPAND-029 preserves printed key, species and stage constraints: all six additions (chars. 16-21) carry key (a), printed in Explanations 8.1 p.15, so observations are on Avena sativa L. only; the pack taxon also names A. nuda L. and the species must be declared. Chars. 16, 17, 18 and 19 are recorded at stages 80-92; chars. 20 and 21 at stage 92. Char. 16 is conditional only for varieties with Seed: color of lemma brown or black (char. 1), a condition repeated in Ad. 16. None of chars. 16-21 is asterisked (*) in the Table of Characteristics.",
        "PACK-EXPAND-029 state semantics: char. 16 is QL nominal with states 1 absent and 9 present and Ad. 16 p.18 diagrams those two states; char. 17 has ordinal states 1 absent or weak, 3 medium and 5 strong (Ad. 17 p.18 diagrams 1/3/5); char. 18 has ordinal states 1 short, 3 medium and 5 long (Ad. 18 p.18 diagrams 1/3/5); char. 19 has ordinal states 1 absent or low, 3 medium and 5 high (Ad. 19 p.18 directs observing the mean number of awned grains in the panicle); char. 20 has ordinal states 1 very short, 3 short, 5 medium, 7 long and 9 very long with no (+) and no Ad. 20 printed; char. 21 has ordinal states 1 short, 3 medium and 5 long (Ad. 21 p.18 diagrams 1/3/5). The table entries are printed p.13 for chars. 16-19 and p.14 for chars. 20-21.",
        "PACK-EXPAND-029 caveats: QL char. 16 uses allowed values 1 and 9 exactly as printed; do not recode to 0/1 or collapse it in pooling. QN chars. 17, 18, 19 and 21 are grouped ordinal 1-3 states (printed values 1, 3, 5) and char. 20 is grouped ordinal 1-5 states (printed values 1, 3, 5, 7, 9). Do not invent numeric hair counts, hair-length cut-offs or millimetres, awn-count or percentage cut-offs, or lemma/rachilla length units or thresholds. Char. 16 applies only to A. sativa varieties with brown or black lemma; Ad. 19 specifies the panicle mean of awned grains; no Ad. 20 is printed. Declare species, sample number, grain/panicle sampling, grain position, viewing conditions, magnification if used, measurement method if measured and scoring basis. Keep hairiness of lemma back (16), hairiness of base (17) and length of basal hairs (18) distinct; keep awn frequency (19), lemma length (20) and rachilla length (21) distinct from glume length (11), plant length (13), panicle length (14) and lemma glaucosity (12).",
        "PACK-EXPAND-029 CO_350 lookup: full local oat workbook CO_350.xlsx (328 variables, 211 traits) inspected on 2026-12-23. No mapping accepted. Searches for hair, awn, lemma, rachilla, glume, basal, pubescence, trichome and beard returned no matching variable or trait name or description. Nearest terms are incompatible or different organs/measures: Grain color CO_350:0000183/trait CO_350:0000069 and Hull color CO_350:0005053/trait CO_350:0005414 measure colour rather than hairiness; Grain plumpness CO_350:0000160/trait CO_350:0000066 and thousand-grain weight CO_350:0000251/trait CO_350:0000078 are post-harvest quality measures; Groat length trait CO_350:0000129 and Kernel length trait CO_350:0000138 measure other organs in mm (or workbook mm2) rather than grouped lemma/rachilla length states at stage 92; Groat width trait CO_350:0000133 and groat/kernel ratios measure dimensions/ratios, not hairiness, awns or rachilla; panicle/spikelet variables CO_350:0005054 and CO_350:0005057 count other structures. None is a candidate for chars. 16-21.",
        "PACK-EXPAND-029 legacy and prior-mission metadata: all 64 pre-existing records (Wave 3 records 01-16 with legacy short locators without a PDF SHA and source_release '2010'; PACK-EXPAND-003 records 17-64 with full PDF SHA-256 locators, source_release 'TG/20/11, 2018-10-30' and accessed date 2026-12-14) and source 01 remain byte-unchanged. New 029 records use full PDF SHA-256 locators, source_release 'TG/20/11, 2018-10-30', accessed date 2026-12-23 and local-code token '-upov20-'.",
    ])
    report["validation"]["notes"] = (
        report["validation"]["notes"].rstrip()
        + " PACK-EXPAND-029 (2026-12-23) added 6 candidate oat primary-grain descriptors from TG/20/11 (chars. 16, 17, 18, 19, 20, 21); pre-existing 64 records unchanged; oat now has 22 trait slugs / 88 records; see reports/pack-expansion-029/."
    )
    dump(PACK / "report.json", report)

    assert sha(PACK / source_rel) == source_before_hash
    baseline = {
        "mission": MARKER,
        "start_commit": START_COMMIT,
        "foundation": {
            "branch": "main",
            "commit": START_COMMIT,
            "pull_request": None,
            "review_status": "direct-to-main workflow authorized by repository owner on 2026-12-21; no independent review claimed",
        },
        "crop": "oat",
        "before_records": len(before_hashes),
        "before_distinct_trait_slugs": 16,
        "before_trait_records": 16,
        "after_records": len(manifest["record_files"]),
        "after_distinct_trait_slugs": 22,
        "after_trait_records": 22,
        "before_hashes": before_hashes,
        "source_file_sha256": source_before_hash,
        "added": added,
        "source": {
            "id": SOURCE_ID,
            "title": "Guidelines for the Conduct of Tests for Distinctness, Uniformity and Stability: Oats TG/20/11",
            "publisher": "International Union for the Protection of New Varieties of Plants (UPOV)",
            "release": RELEASE,
            "sha256": SHA,
            "retrieved_via": "local 30-page copy re-verified 2026-12-23 against source 01 recorded SHA-256; UPOV TG/20/11 URL retained in source metadata",
            "url": "https://www.upov.int/documents/d/upov/tg-documents-en-tg020.pdf",
            "sha_match": True,
        },
        "pre_existing_metadata_note": "Records 1-16 (Wave 3 pending-packs) use short locators without a PDF SHA and source_release '2010'; records 17-64 (PACK-EXPAND-003) include full PDF SHA-256 locators and source_release 'TG/20/11, 2018-10-30'. All 64 remain byte-unchanged. PACK-EXPAND-029 records use full SHA-256 locators, local_code token '-upov20-', accessed date 2026-12-23 and source_release 'TG/20/11, 2018-10-30'.",
    }
    dump(HERE / "EXPANSION-BASELINE.json", baseline)
    print(f"PACK-EXPAND-029: wrote {len(TRAITS)} traits, {len(new_files)} records")


if __name__ == "__main__":
    main()
