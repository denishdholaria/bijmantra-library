#!/usr/bin/env python3
"""Audit a pinned Maize Crop Ontology workbook; never promote ontology terms.

Adapted (Mission 047) from the CO358-001 stdlib importer pattern.
Run: python import_co322.py CO_322.xlsx [--verify]
Without --verify, writes the deterministic gzip ID index next to this script.
Workbook binary is never copied into the repository.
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

EXPECTED_SHA256 = "2410794000c65c047ca0aa06912566ad3e69a61e0e89df438bf65d44bf6d40af"
INDEX_SHA256 = "b33d71f069cc287b66f5cb0149e1245382be022b6cde9ac6746bc8dd2e1a2680"
EXPECTED_ROWS = 368
INDEX_FILE = "variables.tsv.gz"
FIELDS = (
    "source_row", "variable_id", "variable_status", "status_bucket",
    "trait_id", "method_id", "scale_id", "trait_class", "method_class", "scale_class",
)
REQUIRED_HEADERS = {
    "Variable ID", "Variable status", "Trait ID", "Method ID", "Scale ID",
    "Trait name", "Trait class", "Trait description", "Method name", "Method class",
    "Method description", "Scale name", "Scale class",
}
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
ID_RE = re.compile(r"^CO_322:[0-9]{7}$")
MAX_COLUMNS = 256


def workbook_rows(path: Path) -> list[list[str]]:
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.findall(".//m:t", NS)))
        book = ET.fromstring(z.read("xl/workbook.xml"))
        first = book.find("m:sheets/m:sheet", NS)
        if first is None:
            raise ValueError("Workbook has no worksheets")
        relationship = first.attrib[f"{{{NS['r']}}}id"]
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        target = next((r.attrib["Target"] for r in rels if r.attrib.get("Id") == relationship), None)
        if target is None:
            raise ValueError("Worksheet relationship not found")
        sheet_path = target.lstrip("/") if target.startswith("/") else "xl/" + target
        root = ET.fromstring(z.read(sheet_path))
        result = []
        for row in root.findall("m:sheetData/m:row", NS):
            values = [""] * MAX_COLUMNS
            for cell in row.findall("m:c", NS):
                address = cell.attrib.get("r", "")
                letters = re.match(r"[A-Z]+", address)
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
        return result


def audit(rows: list[list[str]]) -> tuple[bytes, dict]:
    if not rows:
        raise ValueError("Workbook has no rows")
    header = list(rows[0])
    while header and not header[-1].strip():
        header.pop()
    rows = [r[:len(header)] for r in rows]
    nonempty = [h for h in header if h.strip()]
    if len(nonempty) != len(set(nonempty)):
        raise ValueError("Duplicate non-empty headings")
    missing = REQUIRED_HEADERS.difference(header)
    if missing:
        raise ValueError(f"Missing required headings: {sorted(missing)}")
    if len(rows) - 1 != EXPECTED_ROWS:
        raise ValueError(f"Expected {EXPECTED_ROWS} variables, found {len(rows) - 1}")
    record_list = [dict(zip(header, values)) for values in rows[1:]]
    seen = set()
    related = {"trait": set(), "method": set(), "scale": set()}
    statuses = Counter()
    claims: dict[tuple[str, str], set[str]] = defaultdict(set)
    fields_by_id = {
        "Trait ID": ("Trait name", "Trait class", "Trait description"),
        "Method ID": ("Method name", "Method class", "Method description", "Formula"),
        "Scale ID": ("Scale name", "Scale class"),
    }
    output = io.StringIO(newline="")
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(FIELDS)
    for excel_row, r in enumerate(record_list, 2):
        for name in ("Variable ID", "Trait ID", "Method ID", "Scale ID"):
            value = (r.get(name) or "").strip()
            if not ID_RE.fullmatch(value):
                raise ValueError(f"Invalid {name} at worksheet row {excel_row}: {value!r}")
        variable = r["Variable ID"].strip()
        if variable in seen:
            raise ValueError(f"Duplicate variable identifier: {variable}")
        seen.add(variable)
        related["trait"].add(r["Trait ID"].strip())
        related["method"].add(r["Method ID"].strip())
        related["scale"].add(r["Scale ID"].strip())
        for id_name, descriptors in fields_by_id.items():
            for descriptor in descriptors:
                value = (r.get(descriptor) or "").strip()
                if value:
                    claims[(r[id_name].strip(), descriptor)].add(value)
        status = (r.get("Variable status") or "").strip()
        if status.startswith("Obsolete"):
            bucket = "obsolete"
        elif status.startswith("Standard for "):
            bucket = "source_claimed_standard"
        elif not status:
            bucket = "unspecified"
        else:
            bucket = "other_unreviewed"
        statuses[bucket] += 1
        writer.writerow((excel_row, variable, status, bucket,
                         r["Trait ID"], r["Method ID"], r["Scale ID"],
                         r.get("Trait class", ""), r.get("Method class", ""), r.get("Scale class", "")))
    collisions = [k for k, v in claims.items() if len(v) > 1]
    raw = output.getvalue().encode("utf-8")
    if INDEX_SHA256 is not None and hashlib.sha256(raw).hexdigest() != INDEX_SHA256:
        raise ValueError("Index content changed: inspect source and bump snapshot version")
    summary = {"source_rows": len(record_list), "variables": len(seen),
               "traits": len(related["trait"]), "methods": len(related["method"]),
               "scales": len(related["scale"]), "status_buckets": dict(sorted(statuses.items())),
               "definition_conflicts": len(collisions),
               "index_sha256": hashlib.sha256(raw).hexdigest(), "columns_effective": len(header)}
    return gzip.compress(raw, mtime=0), summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    digest = hashlib.sha256(args.workbook.read_bytes()).hexdigest()
    if digest != EXPECTED_SHA256:
        parser.error(f"Workbook SHA-256 does not match pinned source: {digest}")
    compressed, summary = audit(workbook_rows(args.workbook))
    output = Path(__file__).with_name(INDEX_FILE)
    if args.verify:
        if not output.is_file() or output.read_bytes() != compressed:
            parser.error("Committed variable index differs from deterministic source output")
    else:
        output.write_bytes(compressed)
    print(json.dumps(summary, indent=2, sort_keys=True))
    print(f"{'Verified' if args.verify else 'Created'} {output.name} ({len(compressed)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
