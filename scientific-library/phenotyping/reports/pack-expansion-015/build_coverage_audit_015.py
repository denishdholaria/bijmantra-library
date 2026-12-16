#!/usr/bin/env python3
"""PACK-EXPAND-015 programme coverage audit (post legume completion).

Recomputes distinct trait slugs and heuristic domain coverage (roadmap
PACK-EXPAND-001 §1 method: 15 domains mapped by keywords over trait
label+definition; indicative, not exact) after PACK-EXPAND-015 completed the last three packs below 16 slugs.
Also records raw trait_domains vocabulary. Output: COVERAGE-AUDIT-015.json.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
CROPS = PHENO / "crops"

DOMAINS = {
    "MOR morphology/architecture": ["morpholog", "habit", "shape", "colour", "color", "pigment", "pubescen", "awn", "glume", "rachilla", "lemma", "leaf", "stem", "culm", "architecture", "plant type", "height", "lodging is harvestability"],
    "PHE phenology": ["flower", "matur", "heading", "emergence", "anthesis", "silking", "phenolog", "cycle", "photoperiod", "seasonal", "growth class", "days to"],
    "BIO biomass/vegetative": ["biomass", "fodder", "straw yield", "forage"],
    "REP reproductive": ["reproduct", "pollinat", "pollen", "stigma", "fertility", "spikelet", "inflorescence", "panicle", "raceme", "hermaphrodite", "protogyn", "seed set"],
    "YLD yield/components": ["yield", "grain mass", "1000", "thousand", "hundred-seed", "seed weight", "number of hands", "fruits per", "grains per", "component"],
    "QUA quality": ["quality", "taste", "protein", "starch", "oil content", "sugar", "brix", "flavour", "flavor", "aroma", "milling", "cooking"],
    "GER germination/vigour": ["germinat", "seedling vigour", "seedling vigor", "vigour", "vigor", "dormancy"],
    "BIOt biotic stress": ["disease", "rust", "blast", "blight", "wilt", "mosaic", "smut", "mildew", "insect", "borer", "aphid", "hopper", "midge", "shootfly", "shoot fly", "striga", "pest", "pathogen", "virus", "bacterial"],
    "ABI abiotic stress": ["drought", "salinity", "salt", "cold", "heat", "frost", "submergence", "flooding", "acidity", "aluminium", "iron toxicity", "phosphorus deficiency", "zinc deficiency", "alkali", "low temperature", "winter kill"],
    "PHY physiology": ["physiolog", "photosynth", "canopy temperature", "senescence", "stay-green", "stay green", "stomatal", "relative water", "wilting", "leaf firing", "transpiration"],
    "NUT nutrient": ["nutrient", "iron", "zinc", "calcium", "mineral", "nitrogen", "phosphorus", "potassium", "lysine", "micronutrient"],
    "ROT roots/belowground": ["root", "tuber", "belowground", "rhizosphere"],
    "HAR harvestability/lodging": ["lodging", "shatter", "harvestability", "threshab", "dehiscence"],
    "POST postharvest/storage": ["postharvest", "post-harvest", "deterioration", "malting", "processing", "peeling", "dhal"],
    "SPE specialized": ["kelp", "juice", "ethanol", "sori", "stipe", "sporophyte"],
}
# drop the non-keyword helper phrase accidentally embedded above
DOMAINS["MOR morphology/architecture"] = [k for k in DOMAINS["MOR morphology/architecture"] if k != "lodging is harvestability"]


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def main():
    packs = {}
    domain_pack_counts = Counter()
    below16 = []
    for crop_dir in sorted(p for p in CROPS.iterdir() if p.is_dir()):
        base = crop_dir / "0.1.0"
        if not (base / "manifest.json").exists():
            continue
        man = load(base / "manifest.json")
        trait_by_slug = {}
        trait_records = 0
        raw_domains = Counter()
        for rel in man["record_files"]:
            r = load(base / rel)
            if r["kind"] != "trait":
                continue
            trait_records += 1
            slug = r["local_code"].removesuffix("-trait")
            for d in (r["details"].get("trait_domains") or []):
                raw_domains[d] += 1
            if slug not in trait_by_slug:
                trait_by_slug[slug] = r
        present = set()
        for slug, r in trait_by_slug.items():
            text = f"{r.get('label','')} {r.get('definition','')} {slug}".lower()
            for dom, kws in DOMAINS.items():
                if any(k in text for k in kws):
                    present.add(dom)
        for d in present:
            domain_pack_counts[d] += 1
        packs[crop_dir.name] = {
            "distinct_trait_slugs": len(trait_by_slug),
            "trait_records": trait_records,
            "total_records": len(man["record_files"]),
            "heuristic_domains_present": sorted(present),
            "heuristic_domains_missing": sorted(set(DOMAINS) - present),
            "raw_trait_domain_vocabulary": dict(sorted(raw_domains.items())),
        }
        if len(trait_by_slug) < 16:
            below16.append(crop_dir.name)
    out = {
        "mission": "PACK-EXPAND-015",
        "method": "Distinct trait slugs from live manifests; heuristic 15-domain keyword mapping over first trait record per slug (label+definition+slug), indicative per roadmap §1 method. Raw trait_domains vocabulary recorded verbatim.",
        "pack_count": len(packs),
        "packs_below_16_slugs": sorted(below16),
        "domain_pack_counts": dict(sorted(domain_pack_counts.items())),
        "packs": packs,
    }
    p = HERE / "COVERAGE-AUDIT-015.json"
    p.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("packs:", len(packs))
    print("below16:", sorted(below16))
    print("domain pack counts:", dict(sorted(domain_pack_counts.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
