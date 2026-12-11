#!/usr/bin/env python3
"""Wave 2 Batch E: compare supplied workbooks vs upstream Planteome TD files.

Online (uses `gh` CLI): for each repo in the Mission 048 registry observations,
list repo root, fetch the TD CSV (semicolon/comma auto-detected), and diff
variable/trait/method/scale ID sets + variable statuses against the workbook.
Outputs per-ontology JSON + DRIFT-MATRIX.json. Downloaded TDs are cached in
--cache-dir (default /tmp) and never committed. Historical workbook meaning
is never rewritten; this is version-aware drift evidence only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ingest_co  # noqa: E402

REGISTRY = Path(__file__).resolve().parent.parent / "crop-ontology-workbooks/WORKBOOK-REGISTRY.json"
RESOURCES = Path(__file__).resolve().parents[3] / "resources"


def gh(args, raw=False):
    cmd = ["gh", "api"] + args
    if raw:
        cmd += ["-H", "Accept: application/vnd.github.raw"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout


def td_sets(data: bytes):
    text = data.decode("utf-8-sig", errors="ignore")
    first = text.splitlines()[0] if text.splitlines() else ""
    delim = ";" if first.count(";") >= first.count(",") else ","
    rows = list(csv.DictReader(io.StringIO(text), delimiter=delim))
    norm = {(k or "").strip().lstrip("\ufeff"): k for k in (rows[0].keys() if rows else [])}
    def col(name):
        return norm.get(name)
    sets = {"variable": set(), "trait": set(), "method": set(), "scale": set()}
    status = {}
    for r in rows:
        vid = (r.get(col("Variable ID")) or "").strip() if col("Variable ID") else ""
        if not vid:
            continue
        sets["variable"].add(vid)
        status[vid] = (r.get(col("Variable status")) or "").strip() if col("Variable status") else ""
        for key, name in (("trait", "Trait ID"), ("method", "Method ID"), ("scale", "Scale ID")):
            v = (r.get(col(name)) or "").strip() if col(name) else ""
            if v:
                sets[key].add(v)
    return sets, status


def workbook_sets(code):
    rows, _, _ = ingest_co.workbook_rows(RESOURCES / f"{code}.xlsx")
    if not rows:
        return None
    header = list(rows[0])
    while header and not header[-1].strip():
        header.pop()
    recs = [dict(zip(header, r[:len(header)])) for r in rows[1:]]
    sets = {"variable": set(), "trait": set(), "method": set(), "scale": set()}
    status = {}
    for r in recs:
        vid = (r.get("Variable ID") or "").strip()
        if vid:
            sets["variable"].add(vid)
            status[vid] = (r.get("Variable status") or "").strip()
        for key, name in (("trait", "Trait ID"), ("method", "Method ID"), ("scale", "Scale ID")):
            v = (r.get(name) or "").strip()
            if v:
                sets[key].add(v)
    return sets, status


def severity(churn_pct, status_changes):
    if churn_pct == 0 and status_changes == 0:
        return "none"
    if churn_pct < 2:
        return "minor"
    if churn_pct <= 10:
        return "moderate"
    return "major"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache-dir", type=Path, default=Path("/tmp/opencode/co-drift-cache"))
    ap.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parents[2] /
                    "reports/multi-crop-ontology-quality-wave2/drift")
    ap.add_argument("--codes", help="comma list subset")
    args = ap.parse_args()
    args.cache_dir.mkdir(parents=True, exist_ok=True)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    reg = {e["code"]: e for e in json.loads(REGISTRY.read_text(encoding="utf-8"))["entries"]}
    codes = [c.strip() for c in args.codes.split(",")] if args.codes else sorted(reg)
    matrix = []
    for code in codes:
        repo = (reg[code].get("upstream_observed") or {}).get("github_repo")
        entry = {"code": code, "repo": repo, "compared_at": "2026-12-11"}
        if not repo:
            entry.update({"status": "no_upstream_repo", "severity": "unassessed"})
            matrix.append(entry); continue
        listing = gh([f"repos/{repo}/contents"])
        names = []
        if listing:
            try:
                names = [x["name"] for x in json.loads(listing)]
            except Exception:
                names = []
        td_name = (next((n for n in names if n.lower().endswith(".csv")), None)
                   or next((n for n in names if n.lower().endswith(".xlsx") and "td" in n.lower()), None))
        if not td_name:
            entry.update({"status": "no_td_at_repo_root", "root_files": names[:12], "severity": "unassessed"})
            matrix.append(entry); continue
        suffix = ".xlsx" if td_name.lower().endswith(".xlsx") else ".csv"
        cache = args.cache_dir / (f"{code}-TD{suffix}")
        if not cache.is_file():
            data = gh([f"repos/{repo}/contents/{td_name}", ], raw=True)
            if data is None:
                entry.update({"status": "download_failed", "td_file": td_name, "severity": "unassessed"})
                matrix.append(entry); continue
            cache.write_bytes(data)
        data = cache.read_bytes()
        if suffix == ".xlsx":
            tmp = args.cache_dir / f"{code}-TD.xlsx"
            tmp.write_bytes(data)
            rows, _, _ = ingest_co.workbook_rows(tmp)
            header = list(rows[0]) if rows else []
            while header and not header[-1].strip():
                header.pop()
            recs = [dict(zip(header, r[:len(header)])) for r in rows[1:]]
            up_sets = {"variable": set(), "trait": set(), "method": set(), "scale": set()}
            up_status = {}
            for r in recs:
                vid = (r.get("Variable ID") or "").strip()
                if not vid:
                    continue
                up_sets["variable"].add(vid)
                up_status[vid] = (r.get("Variable status") or "").strip()
                for key, nm in (("trait", "Trait ID"), ("method", "Method ID"), ("scale", "Scale ID")):
                    v = (r.get(nm) or "").strip()
                    if v:
                        up_sets[key].add(v)
        else:
            up_sets, up_status = td_sets(data)
        wb = workbook_sets(code)
        if wb is None:
            entry.update({"status": "workbook_empty", "td_file": td_name, "severity": "unassessed"})
            matrix.append(entry); continue
        wb_sets, wb_status = wb
        diff = {}
        for k in ("variable", "trait", "method", "scale"):
            diff[k] = {"upstream_only": len(up_sets[k] - wb_sets[k]),
                       "workbook_only": len(wb_sets[k] - up_sets[k]),
                       "upstream_total": len(up_sets[k]), "workbook_total": len(wb_sets[k])}
        common = wb_sets["variable"] & up_sets["variable"]
        status_changes = sum(1 for v in common if wb_status.get(v, "") != up_status.get(v, ""))
        churn = (diff["variable"]["upstream_only"] + diff["variable"]["workbook_only"]) / max(1, len(common))
        entry.update({"status": "compared", "td_file": td_name,
                      "td_sha256": hashlib.sha256(data).hexdigest(),
                      "set_diffs": diff, "variable_status_changes_on_common": status_changes,
                      "variable_churn_pct_of_common": round(100 * churn, 2),
                      "severity": severity(100 * churn, status_changes)})
        (args.out_dir / f"{code}.json").write_text(json.dumps(entry, indent=2) + "\n", encoding="utf-8")
        matrix.append(entry)
        print(code, entry["severity"], entry["variable_churn_pct_of_common"], "%")
    (args.out_dir / "DRIFT-MATRIX.json").write_text(
        json.dumps({"mission": "wave2-batch-E", "compared_at": "2026-12-11",
                    "method": "upstream TD csv (repo HEAD via gh api) vs supplied workbook ID sets",
                    "rows": matrix}, indent=2) + "\n", encoding="utf-8")
    print("matrix written:", len(matrix))
    return 0


if __name__ == "__main__":
    sys.exit(main())
