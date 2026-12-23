#!/usr/bin/env python3
"""Verify the pinned PLANT-003 mapping artifact without importing its content."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

REPOSITORY = "Planteome/trait-mappings"
COMMIT = re.compile(r"^[0-9a-f]{40}$")
SHA1 = re.compile(r"^[0-9a-f]{40}$")
SHA256 = re.compile(r"^[0-9a-f]{64}$")
ARTIFACT = re.compile(r"^[A-Za-z0-9._-]+\.obo$")
RELEASE = re.compile(r"^v[0-9]+-[0-9]+-[0-9]+$")


class EvidenceError(ValueError):
    """Malformed source lock or source-byte integrity failure."""


def validate_source(evidence: dict) -> dict:
    if not isinstance(evidence, dict) or evidence.get("schema") != "bijmantra.plant003.mapping_evidence.v1":
        raise EvidenceError("unsupported evidence schema")
    if evidence.get("mission") != "PLANT-003":
        raise EvidenceError("unexpected mission identity")
    if evidence.get("status") != "research_only_not_approved":
        raise EvidenceError("evidence must remain research-only")
    policy = evidence.get("policy")
    if not isinstance(policy, dict):
        raise EvidenceError("missing research approval policy")
    approved_count = policy.get("exact_equivalences_approved")
    if type(approved_count) is not int or approved_count != 0 or any(
        policy.get(key) is not False
        for key in ("source_rights_reviewed", "scientific_reviewed", "imported_ontology_content", "production_authority")
    ):
        raise EvidenceError("source verification cannot promote research or approval status")
    source = evidence.get("source")
    if not isinstance(source, dict):
        raise EvidenceError("missing source lock")
    if source.get("repository") != REPOSITORY:
        raise EvidenceError("unexpected source repository")
    commit = source.get("commit_sha1")
    if not isinstance(commit, str) or not COMMIT.fullmatch(commit):
        raise EvidenceError("invalid pinned commit")
    if not isinstance(source.get("release_tag"), str) or not RELEASE.fullmatch(source["release_tag"]):
        raise EvidenceError("invalid upstream release tag")
    artifact = source.get("artifact")
    if not isinstance(artifact, str) or not ARTIFACT.fullmatch(artifact):
        raise EvidenceError("invalid artifact filename")
    expected_url = f"https://raw.githubusercontent.com/{REPOSITORY}/{commit}/{artifact}"
    if source.get("raw_url") != expected_url:
        raise EvidenceError("raw URL does not match pinned repository, commit, and artifact")
    if type(source.get("size_bytes")) is not int or source["size_bytes"] < 1:
        raise EvidenceError("invalid source size")
    if not isinstance(source.get("git_blob_sha1"), str) or not SHA1.fullmatch(source["git_blob_sha1"]):
        raise EvidenceError("invalid Git blob SHA-1")
    if not isinstance(source.get("sha256"), str) or not SHA256.fullmatch(source["sha256"]):
        raise EvidenceError("invalid SHA-256")
    if source.get("ontology_id") != "co_337" or source.get("format_version") != "1.2":
        raise EvidenceError("unexpected OBO identity or format version")
    return source


def verify_bytes(source: dict, content: bytes) -> dict:
    if len(content) != source["size_bytes"]:
        raise EvidenceError("source size mismatch")
    git_blob_sha1 = hashlib.sha1(
        b"blob " + str(len(content)).encode("ascii") + b"\0" + content
    ).hexdigest()
    if git_blob_sha1 != source["git_blob_sha1"]:
        raise EvidenceError("Git blob SHA-1 mismatch")
    sha256 = hashlib.sha256(content).hexdigest()
    if sha256 != source["sha256"]:
        raise EvidenceError("SHA-256 mismatch")
    try:
        header = content.decode("utf-8-sig").split("\n[Term]", 1)[0]
    except UnicodeDecodeError as exc:
        raise EvidenceError("source is not valid UTF-8") from exc
    fields = {}
    for line in header.splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            if key in ("ontology", "format-version"):
                if key in fields:
                    raise EvidenceError(f"duplicate OBO header field: {key}")
                fields[key] = value.strip()
    if fields.get("ontology") != source["ontology_id"]:
        raise EvidenceError("OBO ontology ID mismatch")
    if fields.get("format-version") != source["format_version"]:
        raise EvidenceError("OBO format version mismatch")
    if "\n[Term]" not in content.decode("utf-8-sig"):
        raise EvidenceError("OBO artifact contains no term stanzas")
    return {
        "mission": "PLANT-003",
        "status": "verified_bytes_candidate_source",
        "repository": source["repository"],
        "commit_sha1": source["commit_sha1"],
        "artifact": source["artifact"],
        "size_bytes": len(content),
        "git_blob_sha1": git_blob_sha1,
        "sha256": sha256,
        "ontology_id": fields["ontology"],
        "format_version": fields["format-version"],
        "scientific_equivalence_approved": False,
        "rights_approved": False,
    }


def verify_artifact(evidence_path: Path, artifact_path: Path, fetch: bool = False) -> dict:
    evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
    source = validate_source(evidence)
    if artifact_path.is_symlink():
        raise EvidenceError("artifact path must not be a symlink")
    if artifact_path.is_file():
        content = artifact_path.read_bytes()
    elif fetch:
        request = urllib.request.Request(
            source["raw_url"],
            headers={"User-Agent": "BijMantra-PLANT-003-source-verifier/1"},
        )
        with urllib.request.urlopen(request, timeout=35) as response:
            content = response.read(source["size_bytes"] + 1)
        result = verify_bytes(source, content)
        artifact_path.parent.mkdir(parents=True, exist_ok=True)
        with artifact_path.open("xb") as artifact_file:
            artifact_file.write(content)
        return result
    else:
        raise EvidenceError("artifact file is missing; use --fetch to opt in to downloading")
    return verify_bytes(source, content)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--evidence",
        type=Path,
        default=Path(__file__).with_name("evidence.json"),
    )
    parser.add_argument("--artifact", type=Path, required=True, help="local artifact path")
    parser.add_argument("--fetch", action="store_true", help="download missing bytes from the pinned commit")
    args = parser.parse_args(argv)
    try:
        result = verify_artifact(args.evidence, args.artifact, args.fetch)
    except (EvidenceError, OSError, urllib.error.URLError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
