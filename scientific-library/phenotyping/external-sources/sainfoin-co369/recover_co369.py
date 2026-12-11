#!/usr/bin/env python3
"""CO_369 recovery: index the authentic upstream v1.2 trait dictionary (CSV).

The supplied CO_369.xlsx is an empty openpyxl export (see RECOVERY.md). The
authoritative source is Planteome/CO_369-sainfoin-traits tag v1.2
(commit 67c476d9157a639f5d04c8033643f0b8971963e6, Zenodo 10.5281/zenodo.11475143).
Usage: python3 recover_co369.py <CO_369_trait_dictionary.csv> [--out-dir recovered-v1.2]
Writes deterministic ID-only index + manifest. The CSV itself is not committed
(index-only precedent from CO358/Mission 047); its SHA-256 is pinned in the manifest.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
import gzip
import io
import hashlib
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "co-ingestion"))
from ingest_co import FIELDS  # noqa: E402

TD_SHA256 = "bc054085b54c2225a76aa5c2c664cb73e0eb2436113f6a4e156271bad0f0114a"
COMMIT = "67c476d9157a639f5d04c8033643f0b8971963e6"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("td_csv", type=Path)
    ap.add_argument("--out-dir", type=Path, default=Path(__file__).with_name("recovered-v1.2"))
    args = ap.parse_args()
    data = args.td_csv.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != TD_SHA256:
        ap.error(f"TD CSV SHA-256 {digest} != pinned {TD_SHA256} (wrong revision?)")
    with open(args.td_csv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    out = io.StringIO(newline="")
    writer = csv.writer(out, delimiter="\t", lineterminator="\n")
    writer.writerow(FIELDS)
    buckets = Counter()
    claims: dict[tuple[str, str], set[str]] = defaultdict(set)
    seen = set()
    for i, r in enumerate(rows, 2):
        vid = (r.get("Variable ID") or "").strip()
        if not re.fullmatch(r"CO_369:[0-9]{7}", vid):
            ap.error(f"bad variable id row {i}: {vid!r}")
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
        writer.writerow((i, vid, status, bucket, r.get("Trait ID", ""), r.get("Method ID", ""),
                         r.get("Scale ID", ""), r.get("Trait class", ""), r.get("Method class", ""),
                         r.get("Scale class", "")))
    conflicts = sum(1 for v in claims.values() if len(v) > 1)
    raw = out.getvalue().encode("utf-8")
    compressed = gzip.compress(raw, mtime=0)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "variables.tsv.gz").write_bytes(compressed)
    manifest = {
        "snapshot": "recovered-v1.2",
        "state": "source_candidate_unapproved",
        "reason": "supplied CO_369.xlsx is an empty openpyxl export; this snapshot is the authentic upstream TD at pinned commit",
        "source": {
            "ontology_id": "CO_369", "crop": "Sainfoin", "taxonomy_in_upstream_readme": "Onobrychis spp.",
            "description_taxon": "Onobrychis viciifolia (upstream README description text)",
            "publisher_repo": "https://github.com/Planteome/CO_369-sainfoin-traits",
            "release_tag": "v1.2", "release_published_at": "2025-05-29T18:43:37Z",
            "commit_sha1": COMMIT, "zenodo_doi": "10.5281/zenodo.11475143",
            "td_filename": "CO_369_trait_dictionary.csv", "td_sha256": TD_SHA256,
            "td_bytes": len(data), "td_committed_in_repo": False,
            "curators": ["Bryce (Bo) Meyering, The Land Institute", "Muhammet Sakiroglu, Adana Alparslan Turkes University"],
            "first_submitted": "2022-11-02",
            "publication": "Front. Plant Sci. 2023, doi:10.3389/fpls.2023.1177406",
            "rights": {"upstream_project_claim": "CC BY 4.0 (portal, Mission 048)", "exact_snapshot_reviewed": False},
        },
        "original_defective_workbook": {
            "path": "scientific-library/resources/CO_369.xlsx",
            "sha256": "50f5233ef1ee18a060409d2fcee3ff1eda45523ef8ac1f2a82e3fe43227f015c",
            "bytes": 4778, "status": "empty_worksheet_preserved_unchanged"},
        "index": {"path": "variables.tsv.gz", "decompressed_sha256": hashlib.sha256(raw).hexdigest(),
                  "compressed_sha256": hashlib.sha256(compressed).hexdigest(),
                  "variables": len(rows),
                  "traits": len({r["Trait ID"] for r in rows}),
                  "methods": len({r["Method ID"] for r in rows}),
                  "scales": len({r["Scale ID"] for r in rows}),
                  "status_buckets": dict(sorted(buckets.items())),
                  "definition_conflicts": conflicts, "lossless_full_workbook": False},
        "approvals": {"scientific": False, "terminology": False, "rights": False,
                      "publication": False, "application_import": False},
    }
    (args.out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"variables": len(rows), "conflicts": conflicts,
                      "index_decompressed_sha256": manifest["index"]["decompressed_sha256"]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
