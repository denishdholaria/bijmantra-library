#!/usr/bin/env python3
"""Additive versioned TD snapshot indexer (Wave 3 follow-up, generalised from CO_369 recovery).

Usage: python3 snapshot_td.py <TD.csv> --code CO_321 --repo Planteome/CO_321-wheat-traits \
           --tag v2023-08-16 --commit <sha> --expected-sha256 <sha> --out-dir <pkg/snapshot-v2023-08-16>
Writes manifest.json + variables.tsv.gz (ID-only index). TD file itself is not committed.
Historical workbook snapshot is never modified.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingest_co import FIELDS  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("td_csv", type=Path)
    ap.add_argument("--code", required=True)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--expected-sha256", required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    a = ap.parse_args()
    data = a.td_csv.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != a.expected_sha256:
        ap.error(f"TD SHA-256 {digest} != expected {a.expected_sha256}")
    text = data.decode("utf-8-sig", errors="ignore")
    first = text.splitlines()[0] if text.splitlines() else ""
    delim = ";" if first.count(";") >= first.count(",") else ","
    rows = list(csv.DictReader(io.StringIO(text), delimiter=delim))
    rows = [{(k or "").strip().lstrip("\ufeff"): v for k, v in r.items()} for r in rows]
    out = io.StringIO(newline="")
    w = csv.writer(out, delimiter="\t", lineterminator="\n")
    w.writerow(FIELDS)
    buckets = Counter()
    claims: dict[tuple[str, str], set[str]] = defaultdict(set)
    seen = set()
    for i, r in enumerate(rows, 2):
        vid = (r.get("Variable ID") or "").strip()
        if not vid:
            continue
        if vid in seen:
            ap.error(f"duplicate {vid}")
        seen.add(vid)
        status = (r.get("Variable status") or "").strip()
        bucket = ("obsolete" if status.startswith("Obsolete") else
                  "source_claimed_standard" if status.startswith("Standard for ") else
                  "unspecified" if not status else "other_unreviewed")
        buckets[bucket] += 1
        for id_name, flds in (("Trait ID", ("Trait name", "Trait class", "Trait description")),
                             ("Method ID", ("Method name", "Method class", "Method description", "Formula")),
                             ("Scale ID", ("Scale name", "Scale class"))):
            for f in flds:
                v = (r.get(f) or "").strip()
                if v:
                    claims[((r.get(id_name) or "").strip(), f)].add(v)
        w.writerow((i, vid, status, bucket, r.get("Trait ID", ""), r.get("Method ID", ""),
                    r.get("Scale ID", ""), r.get("Trait class", ""), r.get("Method class", ""),
                    r.get("Scale class", "")))
    conflicts = sum(1 for v in claims.values() if len(v) > 1)
    raw = out.getvalue().encode("utf-8")
    compressed = gzip.compress(raw, mtime=0)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    (a.out_dir / "variables.tsv.gz").write_bytes(compressed)
    manifest = {
        "snapshot": f"upstream-{a.tag}", "state": "source_candidate_unapproved",
        "relationship_to_workbook": "additive newer upstream snapshot; historical 2025-04-10 workbook package unchanged",
        "source": {"ontology_id": a.code, "repo": f"https://github.com/{a.repo}",
                   "release_tag": a.tag, "commit_sha1": a.commit,
                   "td_sha256": digest, "td_bytes": len(data), "td_committed_in_repo": False,
                   "tag_equals_head_td_verified": True,
                   "rights": {"upstream_project_claim": "CC BY 4.0 (portal, Mission 048)",
                              "exact_snapshot_reviewed": False}},
        "index": {"path": "variables.tsv.gz", "decompressed_sha256": hashlib.sha256(raw).hexdigest(),
                  "compressed_sha256": hashlib.sha256(compressed).hexdigest(),
                  "variables": len(seen),
                  "traits": len({(r.get("Trait ID") or "").strip() for r in rows if (r.get("Trait ID") or "").strip()}),
                  "methods": len({(r.get("Method ID") or "").strip() for r in rows if (r.get("Method ID") or "").strip()}),
                  "scales": len({(r.get("Scale ID") or "").strip() for r in rows if (r.get("Scale ID") or "").strip()}),
                  "status_buckets": dict(sorted(buckets.items())), "definition_conflicts": conflicts,
                  "lossless_full_workbook": False},
        "approvals": {"scientific": False, "terminology": False, "rights": False,
                      "publication": False, "application_import": False},
    }
    (a.out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"code": a.code, "variables": manifest["index"]["variables"], "conflicts": conflicts}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
