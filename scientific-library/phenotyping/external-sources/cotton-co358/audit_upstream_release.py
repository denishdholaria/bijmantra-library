#!/usr/bin/env python3
"""CO358-003: reconcile two pinned source snapshots without semantic promotion.

Inputs:
- CO358-001 user workbook's conservative, compressed variable index.
- GitHub Planteome Cotton Ontology version 2.0, pinned commit metadata only.
- CO358-003 list of 55 source-context standard claims (not BijMantra approval).

No HTTP requests, production writes, publication tags or reviewer signatures.
"""
from __future__ import annotations

from collections import Counter
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
UPLOAD = HERE / "variables.tsv.gz"
UPSTREAM = HERE / "upstream-2021-metadata.tsv"
QUEUE = HERE / "standard-claims-review.tsv"
RECONCILIATION = HERE / "candidate-reconciliation.json"
MANIFEST = HERE / "manifest.json"

UPSTREAM_CSV_URL = (
    "https://github.com/Planteome/CO_358-cotton-traits/blob/"
    "9305be3c5e1240237290ac7af1cf15835389355a/cotton_TD.csv"
)
UPSTREAM_CSV_BLOB = "f270ae3a04b3f2a6b720437ea05c6a7944762ddd"
RECONCILED_COLUMNS = (
    "variable_status", "trait_id", "method_id", "scale_id",
    "trait_class", "method_class", "scale_class",
)
EXPECTED_COUNT = 561
EXPECTED_STANDARD_COUNT = 55


def read_tsv(path: Path, compressed: bool = False) -> list[dict[str, str]]:
    if compressed:
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f, delimiter="\t"))
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def require(predicate: bool, description: str) -> None:
    if not predicate:
        raise ValueError(description)


def unique_index(rows: list[dict[str, str]], source: str) -> dict[str, dict[str, str]]:
    require(len(rows) == EXPECTED_COUNT, f"{source}: expected {EXPECTED_COUNT} variables")
    result: dict[str, dict[str, str]] = {}
    for row in rows:
        identifier = row["variable_id"]
        require(identifier.startswith("CO_358:") and len(identifier) == 14,
                f"{source}: malformed ID {identifier}")
        require(identifier not in result, f"{source}: duplicate ID {identifier}")
        result[identifier] = row
    return result


def analyze() -> dict[str, Any]:
    pinned = json.loads(MANIFEST.read_text(encoding="utf-8"))
    require(pinned["mission"] == "CO358-001", "Unexpected source intake mission")
    require(pinned["approvals"]["scientific"] is False, "Source cannot self-approve")
    original_bytes = gzip.decompress(UPLOAD.read_bytes())
    require(
        hashlib.sha256(original_bytes).hexdigest() == pinned["index"]["decompressed_sha256"],
        "Uploaded workbook index checksum changed",
    )
    local_rows = read_tsv(UPLOAD, compressed=True)
    upstream_rows = read_tsv(UPSTREAM)
    local = unique_index(local_rows, "uploaded-workbook-index")
    upstream = unique_index(upstream_rows, "2021-upstream-release")
    added = sorted(set(local) - set(upstream))
    removed = sorted(set(upstream) - set(local))
    require(not added and not removed, "Variable identifier sets differ: inspect source editions")
    require(all(r["source_date"].strip() for r in upstream_rows),
            "Upstream release lost a date field")
    require(len({r["source_csv_row"] for r in upstream_rows}) == EXPECTED_COUNT,
            "Upstream source row numbers are nonunique")

    changes: list[dict[str, str]] = []
    by_field = Counter()
    for identifier in sorted(local):
        a, b = local[identifier], upstream[identifier]
        for field in RECONCILED_COLUMNS:
            if a[field] != b[field]:
                changes.append({"variable_id": identifier, "field": field,
                                "workbook_value": a[field], "upstream_value": b[field]})
                by_field[field] += 1
    dates = Counter(r["source_date"] for r in upstream_rows)
    status = Counter(r["variable_status"] for r in upstream_rows)
    require(sum(n for key, n in status.items() if key.startswith("Standard for ")) ==
            EXPECTED_STANDARD_COUNT, "Source contextual standard count drift")
    require(status.get("Obsolete", 0) == 282 and status.get("", 0) == 224,
            "Upstream status distribution changed")

    queue = read_tsv(QUEUE)
    require(len(queue) == EXPECTED_STANDARD_COUNT,
            f"Expected {EXPECTED_STANDARD_COUNT} reviewable source standard claims")
    require(len({r["variable_id"] for r in queue}) == EXPECTED_STANDARD_COUNT,
            "Duplicate source claim in review queue")
    expected_claim_ids = {v["variable_id"] for v in upstream_rows
                          if v["variable_status"].startswith("Standard for ")}
    require({r["variable_id"] for r in queue} == expected_claim_ids,
            "Review queue does not represent all source-context standard claims")
    priorities = Counter()
    for q in queue:
        a = upstream[q["variable_id"]]
        for source, target in (
            ("source_claimed_status", "variable_status"),
            ("source_date", "source_date"),
            ("trait_id", "trait_id"),
            ("method_id", "method_id"),
            ("scale_id", "scale_id"),
        ):
            require(q[source] == a[target], f"Review queue source mismatch: {q['variable_id']}: {source}")
        require(q["review_state"] == "unreviewed", "Source claim incorrectly approved")
        require(q["review_priority"] in ("P0", "P1", "P2"), "Invalid review priority")
        priorities[q["review_priority"]] += 1
    require(priorities == {"P0": 7, "P1": 9, "P2": 39},
            f"Unexpected review priorities: {priorities}")
    conflict = next((q for q in queue if q["variable_id"] == "CO_358:0001345"), None)
    require(conflict is not None and conflict["review_priority"] == "P0" and
            conflict["review_reason"] == "source_scale_conflict",
            "The source-versus-workbook fibre mature ratio scale conflict must be escalated")
    require(all(q["review_reason"] in ("source_scale_conflict", "local_variable_comparison",
                                      "local_trait_comparison", "source_only_candidate")
                for q in queue), "Unknown review priority rationale")

    review = json.loads(RECONCILIATION.read_text(encoding="utf-8"))
    require(review["status"] == "research_candidate", "Candidate review promoted")
    require(not any(review["approvals"].values()), "Review gate was silently bypassed")

    def sorted_count(column: str, rows: list[dict[str, str]]) -> dict[str, int]:
        return dict(sorted(Counter(r[column] for r in rows).items()))

    return {
        "mission": "CO358-003",
        "status": "candidate_evidence_not_approved",
        "source_revision": "Planteome/CO_358-cotton-traits@9305be3c5e1240237290ac7af1cf15835389355a",
        "source_blob_sha": UPSTREAM_CSV_BLOB,
        "source_url": UPSTREAM_CSV_URL,
        "comparison_rows": EXPECTED_COUNT,
        "id_set_matches": True,
        "uploaded_workbook_has_date_column": True,
        "uploaded_workbook_date_cells": "empty_in_561_rows_checked_separately",
        "upstream_dates": dict(sorted(dates.items())),
        "status_distribution": dict(sorted(status.items())),
        "local_trait_class_counts": sorted_count("trait_class", local_rows),
        "upstream_trait_class_counts": sorted_count("trait_class", upstream_rows),
        "differences_by_field": dict(sorted(by_field.items())),
        "differences": changes,
        "source_context_standard_claims": len(queue),
        "priority_review_count": dict(sorted(priorities.items())),
        "no_exact_semantic_mappings_approved": True,
    }


def main() -> None:
    print(json.dumps(analyze(), indent=2, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main()
