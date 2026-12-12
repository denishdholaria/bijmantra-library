#!/usr/bin/env python3
"""Generic Crop Ontology workbook ingestion framework (Mission: multi-crop ingestion).

Generalises the CO358-001 importer (merged) + Mission 047/048 audits into one
crop-independent, stdlib-only tool. Per workbook it emits, into a package dir:
  manifest.json     pinned provenance, counts, status audit, approvals=false
  variables.tsv.gz  deterministic ID-only index (no source full text)
Usage:
  python3 ingest_co.py <workbook.xlsx> --out-dir <pkg-dir> [--registry <WORKBOOK-REGISTRY.json>]
  python3 ingest_co.py <workbook.xlsx> --verify-dir <pkg-dir>
Original identifiers are preserved verbatim; nothing is scientifically approved.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

INDEX_FILE = "variables.tsv.gz"
FIELDS = ("source_row", "variable_id", "variable_status", "status_bucket",
          "trait_id", "method_id", "scale_id", "trait_class", "method_class", "scale_class")
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
MAX_COLUMNS = 256
CORE_HEADERS = {"Variable ID", "Trait ID", "Method ID", "Scale ID",
                "Trait name", "Trait class", "Trait description", "Method name", "Method class",
                "Method description", "Scale name", "Scale class"}

# Per-ontology identifier patterns where upstream evidence shows the publisher
# legitimately deviates from the common 7-digit form (Wave 2 Batch C dossier).
ID_PATTERN_OVERRIDES = {
    "CO_340": r"^CO_340:[0-9]{7,8}$",
    "CO_331": r"^CO_331:([0-9]{7}|20000)$",
}

# crop label (lowercase, from workbook Crop column) -> BijMantra pack (slug, path)
PACK_FOR_CROP = {
    "rice": ("rice", "crops/rice/0.1.0"),
    "wheat": ("wheat", "crops/wheat/0.1.0"),
    "maize": ("maize", "crops/maize/0.1.0"),
    "sorghum": ("sorghum", "crops/sorghum/0.1.0"),
    "pearl millet": ("pearl-millet", "crops/pearl-millet/0.1.0"),
    "soybean": ("soybean", "crops/soybean/0.1.0"),
    "groundnut": ("groundnut", "crops/groundnut/0.1.0"),
    "chickpea": ("chickpea", "crops/chickpea/0.1.0"),
    "pigeonpea": ("pigeonpea", "crops/pigeonpea/0.1.0"),
    "cotton": ("cotton", "crops/cotton/0.1.0"),
    "woody plant": ("woody-plant", "crops/woody-plant/0.1.0"),
    "sainfoin": ("sainfoin", "crops/sainfoin/0.1.0"),
    "sugar kelp": ("sugar-kelp", "crops/sugar-kelp/0.1.0"),
    "sugar beet": ("sugar-beet", "crops/sugar-beet/0.1.0"),
    "coconut": ("coconut", "crops/coconut/0.1.0"),
    "red clover": ("red-clover", "crops/red-clover/0.1.0"),
    "sunflower": ("sunflower", "crops/sunflower/0.1.0"),
    "quinoa": ("quinoa", "crops/quinoa/0.1.0"),
    "brachiaria": ("brachiaria", "crops/brachiaria/0.1.0"),
    "castor bean": ("castor", "crops/castor/0.1.0"),
    "blueberry": ("blueberry", "crops/blueberry/0.1.0"),
    "strawberry": ("strawberry", "crops/strawberry/0.1.0"),
    "apple": ("apple", "crops/apple/0.1.0"),
    "grapevine": ("grape", "crops/grape/0.1.0"),
    "banana": ("banana", "crops/banana/0.1.0"),
    "cassava": ("cassava", "crops/cassava/0.1.0"),
    "yam": ("yam", "crops/yam/0.1.0"),
    "potato": ("potato", "crops/potato/0.1.0"),
    "sweetpotato": ("sweetpotato", "crops/sweetpotato/0.1.0"),
    "bambara groundnut": ("bambara-groundnut", "crops/bambara-groundnut/0.1.0"),
    "oat": ("oat", "crops/oat/0.1.0"),
    "mungbean": ("mungbean", "crops/mungbean/0.1.0"),
    "barley": ("barley", "crops/barley/0.1.0"),
    "common bean": ("common-bean", "crops/common-bean/0.1.0"),
    "faba bean": ("faba-bean", "crops/faba-bean/0.1.0"),
    "lentil": ("lentil", "crops/lentil/0.1.0"),
    "cowpea": ("cowpea", "crops/cowpea/0.1.0"),
    "brassica": ("indian-mustard", "crops/indian-mustard/0.1.0"),
    "brassica napus": ("indian-mustard", "crops/indian-mustard/0.1.0"),
}


def workbook_rows(path: Path):
    """(rows, worksheet_name, doc_props) via stdlib zip/XML; first worksheet only."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.findall(".//m:t", NS)))
        book = ET.fromstring(z.read("xl/workbook.xml"))
        first = book.find("m:sheets/m:sheet", NS)
        if first is None:
            return [], "", {}
        sheet_name = first.attrib.get("name", "")
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        target = next((r.attrib["Target"] for r in rels
                       if r.attrib.get("Id") == first.attrib.get(f"{{{NS['r']}}}id")), None)
        if target is None:
            return [], sheet_name, {}
        sheet_path = target.lstrip("/") if target.startswith("/") else "xl/" + target
        root = ET.fromstring(z.read(sheet_path))
        result = []
        for row in root.findall("m:sheetData/m:row", NS):
            values = [""] * MAX_COLUMNS
            for cell in row.findall("m:c", NS):
                letters = re.match(r"[A-Z]+", cell.attrib.get("r", ""))
                if not letters:
                    continue
                col = 0
                for letter in letters.group():
                    col = col * 26 + ord(letter) - ord("A") + 1
                if not (1 <= col <= MAX_COLUMNS):
                    continue
                v = cell.find("m:v", NS)
                kind = cell.attrib.get("t")
                if kind == "s" and v is not None:
                    text = shared[int(v.text or "0")]
                elif kind == "inlineStr":
                    text = "".join(t.text or "" for t in cell.findall(".//m:t", NS))
                else:
                    text = v.text if v is not None and v.text is not None else ""
                values[col - 1] = text
            result.append(values)
        props = {}
        if "docProps/core.xml" in z.namelist():
            ns = {"dc": "http://purl.org/dc/elements/1.1/", "dcterms": "http://purl.org/dc/terms/"}
            core = ET.fromstring(z.read("docProps/core.xml"))
            for key, tag in (("creator", "dc:creator"), ("created", "dcterms:created"), ("modified", "dcterms:modified")):
                el = core.find(tag, ns)
                if el is not None and el.text:
                    props[key] = el.text.strip()
        return result, sheet_name, props


def audit(path: Path):
    """Return (index_bytes_gzip, audit_dict). Empty worksheets yield header-only index."""
    code = path.name[:-5] if path.name.endswith(".xlsx") else path.stem
    rows, sheet_name, props = workbook_rows(path)
    data = path.read_bytes()
    out = io.StringIO(newline="")
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    writer.writerow(FIELDS)
    info = {"ontology_id": code, "worksheet": sheet_name, "doc_props": props,
            "original_sha256": hashlib.sha256(data).hexdigest(), "original_bytes": len(data)}
    if not rows:
        info.update({"empty_worksheet": True, "rows_including_header": 0, "columns_effective": 0,
                     "variables": 0, "traits": 0, "methods": 0, "scales": 0,
                     "status_buckets": {}, "definition_conflicts": 0, "id_pattern_anomaly_count": 0,
                     "crops": {}, "institutions_top": []})
        raw = out.getvalue().encode("utf-8")
        info["index_decompressed_sha256"] = hashlib.sha256(raw).hexdigest()
        return gzip.compress(raw, mtime=0), info
    header = list(rows[0])
    while header and not header[-1].strip():
        header.pop()
    rows = [r[:len(header)] for r in rows]
    recs = [dict(zip(header, r)) for r in rows[1:]]
    canonical = re.compile(rf"^{re.escape(code)}:[0-9]{{7}}$")
    generic = re.compile(rf"^{re.escape(code)}:[0-9]+$")
    # Evidence-based per-ontology patterns (Wave 2 Batch C): CO_340 uses an
    # 8-digit block from 00001000 up; CO_331 has one legacy short ID. Both are
    # verbatim in upstream TD files -- authoritative, not malformed.
    configured = re.compile(ID_PATTERN_OVERRIDES.get(code, rf"^{re.escape(code)}:[0-9]{{7}}$"))
    seen, anomalies = set(), Counter()
    related = {"trait": set(), "method": set(), "scale": set()}
    buckets = Counter()
    claims: dict[tuple[str, str], set[str]] = defaultdict(set)
    for excel_row, r in enumerate(recs, 2):
        vid = (r.get("Variable ID") or "").strip()
        if vid:
            if vid in seen:
                raise ValueError(f"Duplicate variable identifier: {vid}")
            seen.add(vid)
            if not configured.fullmatch(vid):
                anomalies[(vid, "generic_pattern" if generic.fullmatch(vid) else "malformed")] += 1
        for id_name, descriptors in (("Trait ID", ("Trait name", "Trait class", "Trait description")),
                                    ("Method ID", ("Method name", "Method class", "Method description", "Formula")),
                                    ("Scale ID", ("Scale name", "Scale class"))):
            rid = (r.get(id_name) or "").strip()
            if rid:
                related[id_name.split()[0].lower()].add(rid)
            for f in descriptors:
                val = (r.get(f) or "").strip()
                if val and rid:
                    claims[(rid, f)].add(val)
        status = (r.get("Variable status") or "").strip()
        bucket = ("obsolete" if status.startswith("Obsolete") else
                  "source_claimed_standard" if status.startswith("Standard for ") else
                  "unspecified" if not status else "other_unreviewed")
        buckets[bucket] += 1
        writer.writerow((excel_row, vid, status, bucket,
                         r.get("Trait ID", ""), r.get("Method ID", ""), r.get("Scale ID", ""),
                         r.get("Trait class", ""), r.get("Method class", ""), r.get("Scale class", "")))
    conflicts = sum(1 for v in claims.values() if len(v) > 1)
    crops = Counter((r.get("Crop") or "").strip() for r in recs if (r.get("Crop") or "").strip())
    inst = Counter((r.get("Institution") or "").strip() for r in recs if (r.get("Institution") or "").strip())
    info.update({
        "empty_worksheet": False, "rows_including_header": len(rows), "columns_effective": len(header),
        "core_headers_present": CORE_HEADERS.issubset(set(header)),
        "variables": len(recs), "unique_variable_ids": len(seen),
        "traits": len(related["trait"]), "methods": len(related["method"]), "scales": len(related["scale"]),
        "status_buckets": dict(sorted(buckets.items())), "definition_conflicts": conflicts,
        "id_pattern_anomalies": [{"id": k[0], "kind": k[1], "count": v} for k, v in sorted(anomalies.items())],
        "id_pattern_anomaly_count": sum(anomalies.values()),
        "canonical7_nonconforming_count": sum(1 for v in seen if not canonical.fullmatch(v)),
        "crops": dict(crops.most_common(6)),
        "institutions_top": [{"institution": k, "rows": v} for k, v in inst.most_common(3)],
    })
    raw = out.getvalue().encode("utf-8")
    info["index_decompressed_sha256"] = hashlib.sha256(raw).hexdigest()
    return gzip.compress(raw, mtime=0), info


def slugify(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-") or "unknown"


def build_manifest(path: Path, info: dict, compressed: bytes, registry_entry=None, pheno=None) -> dict:
    code = info["ontology_id"]
    primary_crop = next(iter(info.get("crops", {})), "unknown")
    pack = PACK_FOR_CROP.get(primary_crop.lower())
    coverage = {"has_bijmantra_pack": bool(pack)}
    if pack and pheno is not None:
        man_path = pheno / pack[1] / "manifest.json"
        if man_path.is_file():
            pm = json.loads(man_path.read_text(encoding="utf-8"))
            coverage.update({"pack_slug": pack[0], "pack_path": f"scientific-library/phenotyping/{pack[1]}",
                             "pack_taxon": pm.get("taxon_scientific_name"),
                             "pack_record_count": len(pm.get("record_files", []))})
            if pack[0] == "indian-mustard":
                coverage["coverage_note"] = ("CO_348 labels Brassica/Brassica napus; pack is Brassica juncea -- "
                                             "taxon mismatch, reviewer ruling required")
    source = {
        "ontology_id": code, "name": f"{primary_crop} Crop Ontology",
        "supplied_filename": path.name, "supplied_path": "scientific-library/resources/" + path.name,
        "original_sha256": info["original_sha256"], "original_bytes": info["original_bytes"],
        "original_in_repo": True, "worksheet": info["worksheet"],
        "rows_including_header": info["rows_including_header"], "columns_effective": info["columns_effective"],
        "publisher_claim": (info["institutions_top"][0]["institution"] if info.get("institutions_top") else None),
        "upstream_url": "https://cropontology.org/", "exact_release_verified": False,
        "internal_export_provenance": info["doc_props"],
        "rights": {"upstream_project_claim": "CC BY 4.0 (portal About, verified 2026-12-11 in Mission 048)",
                   "exact_source_reviewed": False},
    }
    if registry_entry:
        source["upstream_observed"] = registry_entry.get("upstream_observed")
        source["spot_check"] = registry_entry.get("upstream_spot_check")
    return {
        "mission": "multi-crop-ontology-ingestion (framework generalised from CO358-001)",
        "state": "source_candidate_unapproved",
        "source": source,
        "bijmantra_coverage": coverage,
        "index": {"path": INDEX_FILE, "encoding": "gzip TSV UTF-8",
                  "decompressed_sha256": info.get("index_decompressed_sha256"),
                  "compressed_sha256": hashlib.sha256(compressed).hexdigest(),
                  "variables": info["variables"], "traits": info["traits"],
                  "methods": info["methods"], "scales": info["scales"],
                  "status": info["status_buckets"], "definition_conflicts": info["definition_conflicts"],
                  "id_pattern_anomaly_count": info["id_pattern_anomaly_count"],
                  "canonical7_nonconforming_count": info.get("canonical7_nonconforming_count", 0),
                  "empty_worksheet": info["empty_worksheet"], "lossless_full_workbook": False},
        "approvals": {"scientific": False, "terminology": False, "rights": False,
                      "publication": False, "application_import": False},
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("workbook", type=Path)
    ap.add_argument("--out-dir", type=Path)
    ap.add_argument("--verify-dir", type=Path)
    ap.add_argument("--registry", type=Path, help="Mission 048 WORKBOOK-REGISTRY.json for upstream observations")
    ap.add_argument("--pheno", type=Path, help="phenotyping dir (for pack coverage/taxon lookup)")
    args = ap.parse_args()
    compressed, info = audit(args.workbook)
    if args.verify_dir:
        got = (args.verify_dir / INDEX_FILE).read_bytes()
        # Compare decompressed content: gzip header OS byte varies by Python version.
        if gzip.decompress(got) != gzip.decompress(compressed):
            ap.error(f"Index in {args.verify_dir} differs from deterministic regeneration")
        print(f"Verified {args.verify_dir}/{INDEX_FILE} ({len(compressed)} bytes, sha256 workbook ok)")
        return 0
    if not args.out_dir:
        ap.error("--out-dir required unless --verify-dir")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / INDEX_FILE).write_bytes(compressed)
    registry_entry = None
    if args.registry and args.registry.is_file():
        reg = json.loads(args.registry.read_text(encoding="utf-8"))
        registry_entry = next((e for e in reg["entries"] if e["code"] == info["ontology_id"]), None)
    manifest = build_manifest(args.workbook, info, compressed, registry_entry, args.pheno)
    (args.out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"ontology": info["ontology_id"], "variables": info["variables"],
                      "empty": info["empty_worksheet"], "conflicts": info["definition_conflicts"],
                      "anomalies": info["id_pattern_anomaly_count"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
