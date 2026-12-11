#!/usr/bin/env python3
"""Mission 048: verify all supplied Crop Ontology workbooks (offline, stdlib only).

Usage:
  python3 verify_workbooks.py <workbook-dir>            # regenerate WORKBOOK-REGISTRY.json
  python3 verify_workbooks.py <workbook-dir> --verify   # compare byte-for-byte with committed registry

Offline mode checks integrity only: SHA-256, row/column counts, ID uniqueness and
pattern anomalies, status buckets, reused-ID definition conflicts, and internal
xlsx provenance (docProps). Upstream repo/release observations (GitHub REST API,
2026-12-11) are embedded as OBSERVED_UPSTREAM with their access date; they are
NOT re-fetched here. No workbook binary or full source text is copied out.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

OBSERVED_DATE = "2026-12-11"
PORTAL_RIGHTS = ("Crop Ontology portal About page (accessed 2026-12-11) states the CO provides "
                 "crop ontologies under a CC BY 4.0 license; per-snapshot coverage remains steward-review")
# code -> (repo or None, latest_release_tag or None, pushed_at) via GitHub REST API 2026-12-11
OBSERVED_UPSTREAM = {
    "CO_320": ("Planteome/CO_320-rice-traits", "v2023-08-16", "2025-01-15T20:56:57Z"),
    "CO_321": ("Planteome/CO_321-wheat-traits", "v2023-08-16", "2025-01-20T21:42:16Z"),
    "CO_322": ("Planteome/CO_322-maize-traits", "v2023-08-16", "2025-01-22T22:18:45Z"),
    "CO_323": ("Planteome/CO_323-barley-traits", "barleyontology", "2024-06-04T07:47:27Z"),
    "CO_324": ("Planteome/CO_324-sorghum-traits", "v2023-08-16", "2025-01-22T23:39:47Z"),
    "CO_325": ("Planteome/CO_325-banana-traits", "v1.0", "2026-09-17T18:53:44Z"),
    "CO_326": ("Planteome/CO_326-coconut-traits", "v1.0", "2024-06-11T09:07:35Z"),
    "CO_327": ("Planteome/CO_327-pearl-millet-traits", "v1.0", "2024-06-04T13:11:22Z"),
    "CO_330": ("Planteome/CO_330-potato-traits", "v2023-07-14", "2025-01-22T21:44:18Z"),
    "CO_331": ("Planteome/CO_331-sweetpotato-traits", "v2023-08-16", "2025-03-24T20:43:59Z"),
    "CO_333": (None, None, None),
    "CO_334": ("Planteome/CO_334-cassava-traits", "v2023-07-14", "2025-05-15T12:01:29Z"),
    "CO_335": ("Planteome/CO_335-common-bean-traits", None, "2023-11-21T12:32:40Z"),
    "CO_336": ("Planteome/CO_336-soybean-traits", "v2023-08-16", "2025-01-22T23:15:40Z"),
    "CO_337": ("Planteome/CO_337-groundnut-traits", "groundnut", "2024-05-08T07:35:44Z"),
    "CO_338": ("Planteome/CO_338-chickpea-traits", "V1.0", "2024-06-04T09:41:06Z"),
    "CO_339": ("Planteome/CO_339-lentil-traits", "v2023-08-16", "2025-01-20T21:40:51Z"),
    "CO_340": ("Planteome/CO_340-cowpea-traits", "v1.0", "2024-06-04T11:54:36Z"),
    "CO_341": ("Planteome/CO_341-pigeonpea-traits", "v2023-08-16", "2025-01-22T23:15:50Z"),
    "CO_343": ("Planteome/CO_343-yam-traits", "v2023-08-16", "2025-03-27T17:28:35Z"),
    "CO_345": ("Planteome/CO_345-brachiaria-traits", "v1.0", "2024-06-04T09:17:22Z"),
    "CO_346": ("Planteome/CO_346-mungbean-traits", "v1.0", "2024-06-10T08:03:09Z"),
    "CO_347": ("Planteome/CO_347-castorbean-traits", "v1.0", "2024-06-04T09:29:48Z"),
    "CO_348": (None, None, None),
    "CO_350": ("Planteome/CO_350-oat-traits", "v.1.0", "2025-01-30T23:35:14Z"),
    "CO_356": (None, None, None),
    "CO_357": (None, None, None),
    "CO_358": ("Planteome/CO_358-cotton-traits", "V1.0", "2024-06-04T11:44:11Z"),
    "CO_359": ("Planteome/CO_359-sunflower-traits", "v1.0", "2024-06-04T14:49:58Z"),
    "CO_360": ("Planteome/CO_360-sugar-kelp-traits", "V1.0", "2024-06-05T05:27:47Z"),
    "CO_365": ("Planteome/CO_365-faba-bean-traits", "v1.0", "2024-06-04T12:18:51Z"),
    "CO_366": ("Planteome/CO_366-bambara-groundnut-traits", "bambaragroundnutontology", "2024-06-04T07:51:09Z"),
    "CO_367": ("Planteome/CO_367-quinoa-traits", "v1.0", "2024-07-04T15:02:32Z"),
    "CO_369": ("Planteome/CO_369-sainfoin-traits", "v1.2", "2025-05-29T18:46:04Z"),
    "CO_370": ("Planteome/CO_370-apple-traits", "v1.0", "2024-06-04T08:51:48Z"),
    "CO_371": ("Planteome/CO_371-blueberry-traits", "v1.0", "2024-06-04T08:53:17Z"),
    "CO_372": ("Planteome/CO_372-strawberry-traits", "v1.1", "2024-09-19T07:48:36Z"),
    "CO_374": (None, None, None),
}
SPOT_CHECKS = {
    "CO_321": "upstream HEAD wheat_TD.csv (825 variable IDs) is a strict superset of workbook IDs (519/519 overlap)",
    "CO_322": "upstream HEAD Maize_TD.csv (352 IDs) overlaps workbook 352/352 upstream IDs; workbook has 16 IDs absent upstream HEAD",
    "CO_358": "see merged CO358-003 pinned comparison (upstream-2021-metadata.tsv) -- not repeated here",
}
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "cp": "http://schemas.openxmlformats.org/package/2006/metadata/core-properties",
      "dc": "http://purl.org/dc/elements/1.1/",
      "dcterms": "http://purl.org/dc/terms/"}
MAX_COLUMNS = 256
CORE_HEADERS = {"Variable ID", "Variable status", "Trait ID", "Method ID", "Scale ID",
                "Trait name", "Method name", "Scale name", "Crop", "Institution"}


def workbook_rows(path: Path):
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
        relationship = first.attrib.get(f"{{{NS['r']}}}id", "")
        sheet_name = first.attrib.get("name", "")
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        target = next((r.attrib["Target"] for r in rels if r.attrib.get("Id") == relationship), None)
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
            core = ET.fromstring(z.read("docProps/core.xml"))
            for key, tag in (("creator", "dc:creator"), ("created", "dcterms:created"), ("modified", "dcterms:modified")):
                el = core.find(tag, NS)
                if el is not None and el.text:
                    props[key] = el.text.strip()
        return result, sheet_name, props


def audit_file(path: Path) -> dict:
    code = path.name[:-5]
    data = path.read_bytes()
    rows, sheet_name, props = workbook_rows(path)
    entry = {"code": code, "filename": path.name,
             "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
             "worksheet": sheet_name, "doc_props": props}
    repo, tag, pushed = OBSERVED_UPSTREAM.get(code, (None, None, None))
    entry["upstream_observed"] = {"observed_date": OBSERVED_DATE, "github_repo": repo,
                                  "latest_release_tag": tag, "repo_pushed_at": pushed,
                                  "source": "GitHub REST API repos/Planteome/<repo> (+/releases/latest)"}
    if code in SPOT_CHECKS:
        entry["upstream_spot_check"] = SPOT_CHECKS[code]
    if not rows:
        entry.update({"empty_worksheet": True, "variables": 0})
        entry["verdicts"] = verdicts(entry, integrity="anomaly_empty_worksheet")
        return entry
    header = list(rows[0])
    while header and not header[-1].strip():
        header.pop()
    rows = [r[:len(header)] for r in rows]
    nonempty = [h for h in header if h.strip()]
    recs = [dict(zip(header, r)) for r in rows[1:]]
    pattern = re.compile(rf"^{re.escape(code)}:[0-9]+$")
    canonical = re.compile(rf"^{re.escape(code)}:[0-9]{{7}}$")
    vids = [(r.get("Variable ID") or "").strip() for r in recs]
    anomalies = Counter(v for v in vids if v and not canonical.fullmatch(v))
    claims: dict[tuple[str, str], set[str]] = defaultdict(set)
    for r in recs:
        for id_name, fields in (("Trait ID", ("Trait name", "Trait class", "Trait description")),
                                ("Method ID", ("Method name", "Method class", "Method description", "Formula")),
                                ("Scale ID", ("Scale name", "Scale class"))):
            for f in fields:
                val = (r.get(f) or "").strip()
                if val:
                    claims[((r.get(id_name) or "").strip(), f)].add(val)
    conflicts = sum(1 for v in claims.values() if len(v) > 1)
    buckets = Counter()
    for r in recs:
        s = (r.get("Variable status") or "").strip()
        buckets["obsolete" if s.startswith("Obsolete") else
                "source_claimed_standard" if s.startswith("Standard for ") else
                "unspecified" if not s else "other_unreviewed"] += 1
    entry.update({
        "empty_worksheet": False,
        "rows_including_header": len(rows), "columns_effective": len(header),
        "core_headers_present": CORE_HEADERS.issubset(set(header)),
        "variables": len(recs), "unique_variable_ids": len(set(v for v in vids if v)),
        "blank_variable_ids": sum(1 for v in vids if not v),
        "id_pattern_anomalies": dict(sorted(anomalies.items())),
        "id_pattern_anomaly_count": sum(anomalies.values()),
        "traits": len({(r.get("Trait ID") or "").strip() for r in recs if (r.get("Trait ID") or "").strip()}),
        "methods": len({(r.get("Method ID") or "").strip() for r in recs if (r.get("Method ID") or "").strip()}),
        "scales": len({(r.get("Scale ID") or "").strip() for r in recs if (r.get("Scale ID") or "").strip()}),
        "status_buckets": dict(sorted(buckets.items())),
        "crops": dict(Counter((r.get("Crop") or "").strip() for r in recs if (r.get("Crop") or "").strip()).most_common(4)),
        "institutions_top": [{"institution": k, "rows": v} for k, v in
                             Counter((r.get("Institution") or "").strip() for r in recs
                                     if (r.get("Institution") or "").strip()).most_common(3)],
        "definition_conflicts_reused_ids": conflicts,
    })
    integrity = "verified_local"
    if anomalies:
        integrity = "verified_local_with_id_anomalies"
    if conflicts:
        integrity = "anomaly_definition_conflicts"
    entry["verdicts"] = verdicts(entry, integrity=integrity)
    return entry


def verdicts(entry, integrity):
    repo = entry["upstream_observed"]["github_repo"]
    return {
        "integrity": integrity,
        "internal_export_provenance": "openpyxl export (docProps creator/created) -- see doc_props",
        "upstream_identity": "repo_found" if repo else "no_planteome_repo_found_by_code_search",
        "byte_identical_to_upstream_release": "not_verifiable (upstream artifacts are TD/ontology files, not this xlsx; no xlsx release asset identified)",
        "rights_project_claim": PORTAL_RIGHTS,
        "snapshot_rights": "unverified -- steward review required per workbook",
        "approvals": {"scientific": False, "terminology": False, "rights": False, "publication": False},
    }


def build_registry(workbook_dir: Path) -> dict:
    files = sorted(workbook_dir.glob("CO_*.xlsx"))
    entries = [audit_file(p) for p in files]
    return {"mission": "048", "observed_date": OBSERVED_DATE,
            "workbook_dir": workbook_dir.name,
            "method": ("stdlib zip/XML audit: SHA-256, counts, ID uniqueness/pattern, status buckets, "
                       "reused-ID definition conflicts, docProps; upstream GitHub observations embedded"),
            "workbooks_found": len(entries),
            "summary": {
                "empty_worksheet": [e["code"] for e in entries if e.get("empty_worksheet")],
                "with_id_anomalies": {e["code"]: e["id_pattern_anomaly_count"] for e in entries
                                      if e.get("id_pattern_anomaly_count")},
                "with_definition_conflicts": {e["code"]: e["definition_conflicts_reused_ids"] for e in entries
                                              if e.get("definition_conflicts_reused_ids")},
                "no_upstream_repo": [e["code"] for e in entries if not e["upstream_observed"]["github_repo"]],
                "internal_created_values": sorted({e["doc_props"].get("created", "") for e in entries}),
                "internal_creators": sorted({e["doc_props"].get("creator", "") for e in entries}),
            },
            "entries": entries}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("workbook_dir", type=Path)
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    registry = build_registry(args.workbook_dir)
    text = json.dumps(registry, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    out = Path(__file__).with_name("WORKBOOK-REGISTRY.json")
    if args.verify:
        if not out.is_file() or out.read_text(encoding="utf-8") != text:
            ap.error("Committed registry differs from deterministic regeneration")
    else:
        out.write_text(text, encoding="utf-8")
    print(f"{'Verified' if args.verify else 'Wrote'} {out.name}: {registry['workbooks_found']} workbooks")
    print(json.dumps(registry["summary"], indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
