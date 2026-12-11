#!/usr/bin/env python3
"""Validate CO358-002 proposed mappings without approving scientific equivalence.

Running from repository checkout:
    python3 validate_reconciliation.py
    python3 -m unittest -v test_reconciliation

For an external archive of index + review only:
    python3 validate_reconciliation.py --index-only

Source: CO358-001 pinned index. Local authority: cotton/0.1.0 candidates.
This tool never writes canonical records, a release, or a database.
"""
from __future__ import annotations

import argparse
import collections
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
COTTON_RECORDS = HERE.parents[1] / "crops" / "cotton" / "0.1.0" / "records"
REVIEW = HERE / "candidate-reconciliation.json"
INDEX = HERE / "variables.tsv.gz"
SOURCE_INDEX_SHA256 = "156dec5658f5e3b18ae139d8928a4e1608571d3977c68e1cd786aba2b47b42f1"
RELATIONS = {"existing_identifier_reference", "candidate_related",
             "not_equivalent", "no_supported_candidate"}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def review_index() -> tuple[dict, dict[str, dict[str, str]]]:
    review = json.loads(REVIEW.read_text(encoding="utf-8"))
    raw = gzip.decompress(INDEX.read_bytes())
    require(hashlib.sha256(raw).hexdigest() == SOURCE_INDEX_SHA256,
            "Index digest does not match the pinned source")
    require(review["source_index_sha256"] == SOURCE_INDEX_SHA256, "Review/index snapshot mismatch")
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8")), delimiter="\t"))
    require(len(rows) == 561, "Expected 561 source variables")
    by_variable = {r["variable_id"]: r for r in rows}
    require(len(by_variable) == len(rows), "Source variable IDs are not unique")
    statuses = collections.Counter(r["status_bucket"] for r in rows)
    require(statuses == {"obsolete": 282, "unspecified": 224, "source_claimed_standard": 55},
            f"Unexpected source status distribution: {statuses}")
    require(len({r["trait_id"] for r in rows}) == 178, "Trait ID cardinality changed")
    require(len({r["method_id"] for r in rows}) == 420, "Method ID cardinality changed")
    require(len({r["scale_id"] for r in rows}) == 186, "Scale ID cardinality changed")
    return review, by_variable


def validate(require_local_pack: bool = True) -> dict:
    review, by_variable = review_index()
    require(review["status"] == "research_candidate", "Review improperly promoted")
    require(not any(review["approvals"].values()), "Approval is not granted to this agent")
    require(len(review["local_traits"]) == 19, "Expected 19 local trait reviews")
    require(len(review["local_variables"]) == 9, "Expected 9 local variable reviews")

    traits = {r["trait_id"] for r in by_variable.values()}
    seen = set()
    counts = collections.Counter()
    for kind, entries in (("trait", review["local_traits"]), ("variable", review["local_variables"])):
        for row in entries:
            path = row["local_record_file"]
            require(path.startswith("records/") and ".." not in Path(path).parts
                    and Path(path).suffix == ".json", f"Unsafe local record path: {path}")
            require(path not in seen, f"Duplicate local record: {path}")
            seen.add(path)
            require(row["review_state"] == "unreviewed", f"Unexpected review state: {path}")
            relation = row["relation"]
            require(relation in RELATIONS, f"Unsupported relationship claim: {path}")
            require(bool(row["blocker"].strip()), f"Missing scientific review blocker: {path}")
            require(relation != "no_supported_candidate" or
                    row.get("source_trait_id", row.get("source_variable_example")) is None,
                    f"Unmapped review cannot carry a proposed source ID: {path}")
            source_trait_id = row.get("source_trait_id")
            variable_id = row.get("source_variable_example")
            if source_trait_id:
                require(source_trait_id in traits, f"Unknown source trait {source_trait_id}")
                require(row["source_url"] == "https://cropontology.org/term/" + source_trait_id,
                        f"Source trait link mismatch: {path}")
            if variable_id:
                require(variable_id in by_variable, f"Unknown source variable {variable_id}")
                if kind == "trait":
                    require(by_variable[variable_id]["trait_id"] == source_trait_id,
                            f"Source trait/variable mismatch: {path}")
                    counts["source_variable_examples"] += 1
                else:
                    require(row["source_url"] == "https://cropontology.org/term/" + variable_id,
                            f"Source variable link mismatch: {path}")
            elif kind == "variable":
                require(row["source_url"] is None, f"Source link without ID: {path}")

            if require_local_pack:
                local_file = COTTON_RECORDS / Path(path).name
                require(local_file.exists(), f"Missing local cotton record: {local_file}")
                local = json.loads(local_file.read_text(encoding="utf-8"))
                require(local["kind"] == kind, f"Incorrect local record kind: {path}")
                require(local["local_code"] == row["local_code"],
                        f"Local code mismatch: {path}")
                require(local["status"] == "candidate",
                        f"Local record status not candidate: {path}")
                if relation == "existing_identifier_reference":
                    require(kind == "trait", "Only pre-existing trait references are supported")
                    text = local.get("details", {}).get("external_identifier", "")
                    require(source_trait_id in text, f"Original external reference missing: {path}")

            counts[kind + "_" + relation] += 1

    require(counts["trait_existing_identifier_reference"] == 3,
            "Three existing source trait references expected")
    require(counts["variable_existing_identifier_reference"] == 0,
            "No source variable is an approved exact local mapping")
    return {
        "mission": "CO358-002", "source_variable_count": len(by_variable),
        "local_traits_reviewed": len(review["local_traits"]),
        "local_variables_reviewed": len(review["local_variables"]),
        "source_context_standard_claims": 55,
        "relationship_counts": dict(sorted(counts.items())),
        "semantic_equivalence_approved": False,
        "local_pack_checked": require_local_pack,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index-only", action="store_true",
                        help="Skip checks against repository cotton pack (external archive mode)")
    args = parser.parse_args()
    print(json.dumps(validate(require_local_pack=not args.index_only), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
