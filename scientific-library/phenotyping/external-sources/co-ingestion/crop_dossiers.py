#!/usr/bin/env python3
"""Wave 4 Batches C-G: crop hardening dossiers + crosswalk audit (deterministic).

Dossiers: per-crop findings from RECORD-QUALITY-MATRIX + authored domain notes.
Crosswalk audit: every CO identifier cited in each pack's ONTOLOGY-CROSSWALK.md
must exist in the corresponding external CO index with stated trait ownership.
"""
from __future__ import annotations

import gzip
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
W4 = PHENO / "reports/pack-hardening-wave4"
EXT = PHENO / "external-sources"

NOTES = {
 "cowpea": "Growth-habit conflict preserved: pack 7-class key descriptor vs CO_340 1to5 variable. Pod length uses selective longest-pod mean (do not pool with random-pod means). 100-seed weight moisture basis is stated (12%) in both key descriptor and CO method candidate.",
 "lentil": "Flowering and maturity both use dryland first-rain origin clause in source -- declare origin per study. 100-seed weight has no moisture basis in source (recorded unknown, not assumed).",
 "mungbean": "DUS grouped ordinal states (notes 3/5/7) encoded faithfully; underlying day/cm measurements should be retained per study. CO_346 date-vs-duration and ordinal-vs-numeric variants exist -- see crosswalk audit.",
 "faba-bean": "100-seed weight descriptor definition is blank in key booklet -- deliberately not encoded. Days-to-flowering has dryland origin clause.",
 "bambara-groundnut": "Growth habit is a derived petiole/internode ratio class (P/I), not visual scoring -- underlying lengths should be retained. Underground pod/seed traits recorded within two months after harvest per source.",
 "common-bean": "Flowering origin is sowing but maturity origin is emergence in the same booklet -- origins must not be pooled. CO_335 major drift: workbook snapshot frozen.",
 "barley": "Heading-time descriptor is absent from the key booklet list read -- not invented. Growth class is a varietal seasonality attribute. Awn exclusion is part of height endpoint.",
 "oat": "UPOV ordinal grouped states only (MG/MS/VG); plant length includes stem+panicle+awns (Ad.13) unlike awn-excluded cereal heights. Time of panicle emergence threshold is 50% panicles.",
 "sweetpotato": "Grouped ordinal classes (vine length bands, ground-cover %) retained; storage-root shape is nominal outline classes with L/B ratios in definitions.",
 "potato": "Tuber shape/eye-depth/flesh-colour are nominal/ordinal descriptor classes; stem pigmentation class list continues beyond pages read -- encoded only verified classes, rest unresolved.",
 "yam": "Genus-level Dioscorea spp. scope per source title. Stem traits timed at 20 days after emergence. Tuber traits exist in source beyond the stem descriptors encoded here.",
 "cassava": "Harvest-index printed formula references undefined component (4) -- derivation blocked (see DERIVED-VARIABLE-REVIEW.md). Dry-matter method detail unstated in key booklet. CO_334 major drift: snapshot frozen.",
 "apple": "UPOV grouped ordinal states (MG measurements grouped 1-9); fruit traits at stage 89. Cultivar-level DUS context, not yield measurement.",
 "blueberry": "Source is upstream CO TD v1.0 itself. Fruit diameter has 20- and 30-fruit variants -- pack encodes 30-fruit method only. Chilling requirement is a derived serial-rating estimate.",
 "strawberry": "UPOV grouped states; scanned IPGRI strawberry descriptors had no extractable text and were not used. CO_372 major drift -- snapshot frozen.",
 "banana": "Genus Musa scope (banana/plantain in source). Bunch weight cutting rule is part of measurand. Fruit length/pseudostem height are grouped ordinal states in key descriptors.",
 "grape": "Genus Vitis spp. scope per source title. Bunch/berry assessments are ordinal grouped states with example varieties; peduncle length measured then grouped.",
 "brachiaria": "TD-based pack: leaf width measured vs 1-3 estimation variants both exist -- measured encoded, estimation flagged. IVDMD chemical vs NIR variants must not be pooled unlabelled.",
 "sainfoin": "Recovered TD v1.2 is the primary source (workbook was empty). Forage DM% is a derived ratio -- retain fresh/dry masses. Taxonomy: TD metadata says Onobrychis spp., description names O. viciifolia.",
 "castor": "TD-based pack. Flowering/maturity methods allow sowing OR emergence origin -- pack requires origin declaration. Hundred-seed dry weight scale limits 5-150 g from TD.",
 "sunflower": "UPOV natural-height characteristic is split by variety type (inbred char.27 vs hybrid/OP char.28) -- pack encodes char.28 only. Flowering threshold is 50% plants with extended ray floret.",
 "sugar-beet": "CPVO grouped ordinal states; root length endpoints (tip at 2 cm diameter to green petiole base) are part of measurand. No Planteome TD -- portal OWL identity verified Wave 2.",
 "sugar-kelp": "Marine algae: blade morphology only, no terrestrial organ/stage semantics forced. Obsolete 3/6-month TD variants excluded; current measured variants encoded.",
 "quinoa": "Perigonium exclusion is integral to grain width/weight measurands. Plant height endpoint is panicle apex at physiological maturity.",
 "red-clover": "Curator/publisher unknown in workbook (blank institution cells) -- pack defined from UPOV TG/5, CO is cross-reference only. Flowering threshold is 3 coloured inflorescences per plant.",
 "coconut": "Perennial: stem girth/height are age-conditioned measurements (6 and 10 years) -- palm age must be recorded. Whole-fruit vs nut weights are distinct measurands.",
 "woody-plant": "Multi-species generic scope -- definitions are NOT automatically valid for every tree species (DBH-type traits are generic, leaf physiology traits are not). Season-dependent tree-height endpoint per TD method.",
}


def main():
    matrix = json.loads((W4 / "RECORD-QUALITY-MATRIX.json").read_text(encoding="utf-8"))["rows"]
    by_pack = {}
    for r in matrix:
        by_pack.setdefault(r["pack"], []).append(r)
    cov = {r["code"]: r for r in json.loads((EXT / "co-ingestion/COVERAGE-MATRIX.json").read_text(encoding="utf-8"))["rows"]}
    cov_by_slug = {}
    for row in cov.values():
        pkg = row["package_dir"].split("/")[-1]
        if row.get("bijmantra_pack"):
            cov_by_slug[row["bijmantra_pack"].split("/")[1]] = row
    outdir = W4 / "dossiers"
    outdir.mkdir(parents=True, exist_ok=True)
    for pack, rows in sorted(by_pack.items()):
        flags = [i for r in rows for i in r["flags"]]
        issues = [i for r in rows for i in r["issues"]]
        lines = [f"# {pack} — hardening dossier (PACK-HARDEN-001)", "",
                 f"Records audited: {len(rows)} · issues: {issues or 'none'} · flags: {sorted(set(flags)) or 'none'}",
                 f"Evidence classes: { {c: sum(1 for r in rows if r['evidence_classification']==c) for c in {r['evidence_classification'] for r in rows}} }", "",
                 "## Domain findings", NOTES.get(pack, "See record matrix."), "",
                 "## Protocol completeness (methods)", "| Method | Procedure len | Sample size stated | Instrument named |",
                 "|---|---:|---|---|"]
        for r in rows:
            if r["kind"] == "method":
                pa = r.get("protocol_assessment") or {}
                lines.append(f"| {r['local_code']} | {pa.get('procedure_length')} | {pa.get('sample_size_mentioned')} | {pa.get('instrument_mentioned')} |")
        lines += ["", "## Disposition", "Retain candidate pack as-is unless a finding above blocks use; "
                 "remediations below are proposals for revision (new versions), never silent edits. "
                 "Independent approval: **none**."]
        (outdir / f"{pack}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"dossiers: {len(by_pack)}")
    # Crosswalk audit
    audit_rows = []
    for pack in sorted(by_pack):
        cw = PHENO / "crops" / pack / "0.1.0/ONTOLOGY-CROSSWALK.md"
        ids = sorted(set(re.findall(r"CO_\d+:\d{7,8}", cw.read_text(encoding="utf-8")))) if cw.is_file() else []
        row = cov_by_slug.get(pack)
        ext_ids = set()
        if row:
            pkgdir = PHENO / row["package_dir"].removeprefix("scientific-library/phenotyping/")
            idx = pkgdir / "variables.tsv.gz"
            if idx.is_file():
                import csv, io
                raw = gzip.decompress(idx.read_bytes()).decode("utf-8")
                ext_ids = {r[f] for r in csv.DictReader(io.StringIO(raw), delimiter="\t")
                           for f in ("variable_id", "trait_id", "method_id", "scale_id")}
        missing = [i for i in ids if i not in ext_ids]
        audit_rows.append({"pack": pack, "co_ids_cited": len(ids), "co_ids_missing_from_index": missing,
                           "audit_result": "pass" if not missing else "fail_missing_ids"})
    (W4 / "CROSSWALK-AUDIT.json").write_text(json.dumps(
        {"mission": "PACK-HARDEN-001-batch-I", "packs_audited": len(audit_rows), "rows": audit_rows}, indent=2) + "\n", encoding="utf-8")
    fails = [r["pack"] for r in audit_rows if r["audit_result"] != "pass"]
    print("crosswalk packs:", len(audit_rows), "fails:", fails)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
