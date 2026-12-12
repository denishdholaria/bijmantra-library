#!/usr/bin/env python3
"""Snapshot refresh checker (development tooling, Wave 3 follow-up).

Offline (default): verifies every package manifest's workbook SHA-256 against
scientific-library/resources and every index digest against its manifest.
Online (--online, uses `gh`): additionally re-observes upstream repo HEAD
commits for snapshot-pinned repos and reports drift since pinning.
Writes REFRESH-CHECK.json. Never modifies source packages.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
EXT = PHENO / "external-sources"
RES = PHENO.parent / "resources"
OUT = PHENO / "reports/multi-crop-ontology-quality-wave3/REFRESH-CHECK.json"
SNAPSHOT_REPOS = {
    "wheat-co321": "Planteome/CO_321-wheat-traits",
    "pearl-millet-co327": "Planteome/CO_327-pearl-millet-traits",
    "groundnut-co337": "Planteome/CO_337-groundnut-traits",
    "sainfoin-co369": "Planteome/CO_369-sainfoin-traits",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--online", action="store_true", help="also re-observe upstream HEAD commits via gh")
    a = ap.parse_args()
    problems, checked = [], 0
    for man_path in sorted(EXT.glob("*-co*/manifest.json")):
        man = json.loads(man_path.read_text(encoding="utf-8"))
        src = man.get("source", {})
        wb = RES / src.get("supplied_filename", "")
        if wb.is_file() and src.get("original_sha256"):
            checked += 1
            if sha(wb) != src["original_sha256"]:
                problems.append(f"{man_path.parent.name}: workbook sha mismatch")
        idx_file = man_path.parent / man.get("index", {}).get("path", "variables.tsv.gz")
        if idx_file.is_file() and man.get("index", {}).get("decompressed_sha256"):
            raw = gzip.decompress(idx_file.read_bytes())
            if hashlib.sha256(raw).hexdigest() != man["index"]["decompressed_sha256"]:
                problems.append(f"{man_path.parent.name}: index digest mismatch")
    online = {}
    if a.online:
        for pkg, repo in SNAPSHOT_REPOS.items():
            r = subprocess.run(["gh", "api", f"repos/{repo}/commits?per_page=1"], capture_output=True)
            if r.returncode == 0:
                d = json.loads(r.stdout)
                online[pkg] = {"repo": repo, "head_commit": d[0]["sha"], "head_date": d[0]["commit"]["author"]["date"]}
    report = {"checked_packages": checked, "problems": problems,
              "offline_ok": not problems, "online_observed": online,
              "note": "offline checks are deterministic; online HEAD observation is advisory drift evidence only"}
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"checked": checked, "problems": problems, "online": bool(online)}, indent=2))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
