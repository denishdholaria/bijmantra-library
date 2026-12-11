#!/usr/bin/env python3
"""Audit a pinned Cotton Crop Ontology workbook; never promote ontology terms.

Run: python import_co358.py CO_358.xlsx [--verify]
Without --verify, prints the audit and writes a deterministic gzip index in the
current directory. With --verify, checks the committed index byte-for-byte.
Uses only the Python standard library; preserves the original workbook intact.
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

EXPECTED_SHA256 = "58e9c89e6c48561e3ebc23c8351b3779d26ea0e1e18176ccd6164db13560d7ee"
INDEX_SHA256 = "156dec5658f5e3b18ae139d8928a4e1608571d3977c68e1cd786aba2b47b42f1"
EXPECTED_ROWS = 561
INDEX_FILE = "variables.tsv.gz"
FIELDS = (
    "source_row", "variable_id", "variable_status", "status_bucket",
    "trait_id", "method_id", "scale_id", "trait_class", "method_class", "scale_class",
)
REQUIRED_HEADERS = {
    "Variable ID", "Variable status", "Trait ID", "Method ID", "Scale ID",
    "Trait name", "Trait class", "Trait description", "Method name", "Method class",
    "Method description", "Scale name", "Scale class", "Scale description",
}
# The source template has no "Scale description" column; don't require one.
REQUIRED_HEADERS.remove("Scale description")
COLUMNS = 47
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "p": "http://schemas.openxmlformats.org/package/2006/relationships"}
ID_RE = re.compile(r"^CO_358:[0-9]{7}$")


def workbook_rows(path: Path) -> list[list[str]]:
    """Read the first worksheet from an Excel workbook without recalculation."""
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
        target = next((r.attrib["Target"] for r in rels
                       if r.attrib.get("Id") == relationship), None)
        if target is None:
            raise ValueError("Worksheet relationship not found")
        sheet_path = target.lstrip("/") if target.startswith("/") else "xl/" + target
        root = ET.fromstring(z.read(sheet_path))
        result = []
        for row in root.findall("m:sheetData/m:row", NS):
            values = [""] * COLUMNS
            for cell in row.findall("m:c", NS):
                address = cell.attrib.get("r", "")
                letters = re.match(r"[A-Z]+", address)
                if not letters:
                    continue
                col = 0
                for letter in letters.group():
                    col = col * 26 + ord(letter) - ord("A") + 1
                if not (1 <= col <= COLUMNS):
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
    header = rows[0]
    if len(header) != COLUMNS or len(set(header)) != COLUMNS:
        raise ValueError("Unexpected column count or duplicate headings")
    missing = REQUIRED_HEADERS.difference(header)
    if missing:
        raise ValueError(f"Missing required headings: {sorted(missing)}")
    if len(rows) - 1 != EXPECTED_ROWS:
        raise ValueError(f"Expected {EXPECTED_ROWS} variables, found {len(rows) - 1}")
    record_list = [dict(zip(header, values)) for values in rows[1:]]
    seen = set()
    related = {"trait": set(), "method": set(), "scale": set()}
    statuses = Counter()
    classes = Counter()
    # The same source ID cannot carry conflicting nonempty definitions.
    claims: dict[tuple[str, str], set[str]] = defaultdict(set)
    fields_by_id = {
        "Trait ID": ("Trait name", "Trait class", "Trait description"),
        "Method ID": ("Method name", "Method class", "Method description", "Formula"),
        "Scale ID": ("Scale name", "Scale class", "Decimal places", "Lower limit", "Upper limit"),
    }
    output = io.StringIO(newline="")
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(FIELDS)
    for excel_row, r in enumerate(record_list, 2):
        for name in ("Variable ID", "Trait ID", "Method ID", "Scale ID"):
            value = (r[name] or "").strip()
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
                value = (r[descriptor] or "").strip()
                if value:
                    claims[(r[id_name].strip(), descriptor)].add(value)
        status = (r["Variable status"] or "").strip()
        if status == "Obsolete":
            bucket = "obsolete"
        elif status.startswith("Standard for "):
            bucket = "source_claimed_standard"
        elif not status:
            bucket = "unspecified"
        else:
            bucket = "other_unreviewed"
        statuses[bucket] += 1
        classes[(r["Trait class"] or "").strip()] += 1
        writer.writerow((excel_row, variable, status, bucket,
                         r["Trait ID"], r["Method ID"], r["Scale ID"],
                         r["Trait class"], r["Method class"], r["Scale class"]))
    collisions = [key for key, values in claims.items() if len(values) > 1]
    if collisions:
        raise ValueError(f"Conflicting definitions for source identifier fields: {collisions[:5]}")
    raw = output.getvalue().encode("utf-8")
    if hashlib.sha256(raw).hexdigest() != INDEX_SHA256:
        raise ValueError("Index content changed: inspect source and bump snapshot version")
    summary = {"source_rows": len(record_list), "variables": len(seen),
               "traits": len(related["trait"]), "methods": len(related["method"]),
               "scales": len(related["scale"]), "status_buckets": dict(sorted(statuses.items())),
               "trait_classes": dict(sorted(classes.items())),
               "definition_conflicts": len(collisions)}
    return gzip.compress(raw, mtime=0), summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--verify", action="store_true", help="Compare with checked-in index")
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
