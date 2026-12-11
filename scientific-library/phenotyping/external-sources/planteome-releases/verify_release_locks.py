#!/usr/bin/env python3
"""Verify immutable Planteome release sources without promoting candidate terminology.

Network access is opt-in. Uses only Python standard library. No repository
record or source lockfile is ever overwritten as part of validation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

MANIFEST_VERSION = "bijmantra.planteome_release_locks.v1"
ALLOWED = {"PO": ("po", "po.obo"), "TO": ("to", "to.obo"),
           "PECO": ("peco", "peco.obo"), "PSO": ("pso", "pso.obo")}
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
GH_REPO = re.compile(r"^Planteome/[a-zA-Z0-9._-]+$")
TAG = re.compile(r"^v[0-9]{4}-[0-9]{2}-[0-9]{2}$")


class LockError(ValueError):
    """Integrity, data-version, or manifest validation failure."""


def validate_manifest(data: dict) -> list[dict]:
    if not isinstance(data, dict) or data.get("schema") != MANIFEST_VERSION:
        raise LockError("unsupported manifest schema")
    items = data.get("sources")
    if not isinstance(items, list) or len(items) != len(ALLOWED):
        raise LockError("manifest must lock exactly PO, TO, PECO and PSO")
    codes: set[str] = set()
    for item in items:
        if not isinstance(item, dict):
            raise LockError("source must be an object")
        code = item.get("ontology")
        if code not in ALLOWED or code in codes:
            raise LockError(f"unexpected or duplicate ontology: {code!r}")
        codes.add(code)
        ontology_id, filename = ALLOWED[code]
        if item.get("ontology_id") != ontology_id or item.get("filename") != filename:
            raise LockError(f"ontology identifier or filename mismatch: {code}")
        if not isinstance(item.get("repository"), str) or not GH_REPO.fullmatch(item["repository"]):
            raise LockError(f"invalid repository: {code}")
        if not isinstance(item.get("tag"), str) or not TAG.fullmatch(item["tag"]):
            raise LockError(f"invalid release tag: {code}")
        if item.get("data_version") != "releases/" + item["tag"][1:]:
            raise LockError(f"release data-version mismatch: {code}")
        for key in ("commit_sha1", "git_blob_sha1"):
            if not isinstance(item.get(key), str) or not HEX40.fullmatch(item[key]):
                raise LockError(f"invalid {key}: {code}")
        if not isinstance(item.get("sha256"), str) or not HEX64.fullmatch(item["sha256"]):
            raise LockError(f"invalid SHA-256 checksum: {code}")
        if type(item.get("size_bytes")) is not int or not 1 <= item["size_bytes"] <= 32_000_000:
            raise LockError(f"invalid source size: {code}")
        if item.get("status") != "reference_source_not_approved":
            raise LockError(f"invalid approval boundary: {code}")
    if codes != set(ALLOWED):
        raise LockError("incomplete release lock")
    return sorted(items, key=lambda x: x["ontology"])


def metadata_from_obo(content: bytes, ontology_id: str, data_version: str) -> dict:
    try:
        # The OBO format is UTF-8; strict handling prevents silent text corruption.
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise LockError("not valid UTF-8") from exc
    header = text.split("\n[Term]", 1)[0]
    fields: dict[str, str] = {}
    for line in header.splitlines():
        if ": " in line:
            key, value = line.split(": ", 1)
            if key in ("ontology", "data-version", "format-version"):
                if key in fields:
                    raise LockError(f"duplicate header field: {key}")
                fields[key] = value.strip()
    if fields.get("ontology") != ontology_id:
        raise LockError("ontology header mismatch")
    if fields.get("data-version") != data_version:
        raise LockError("embedded ontology release does not match lock")
    if fields.get("format-version") != "1.2":
        raise LockError("unexpected OBO format version")
    if "\n[Term]" not in text:
        raise LockError("no term entries")
    term_ids: set[str] = set()
    own_count = 0
    obsolete_count = 0
    term_count = 0
    prefix = ontology_id.upper() + ":"
    for segment in text.split("\n[Term]")[1:]:
        section = segment.split("\n[", 1)[0]
        lines = section.splitlines()
        identifiers = [line[4:].strip().split(" ! ", 1)[0] for line in lines if line.startswith("id: ")]
        if len(identifiers) != 1 or not identifiers[0]:
            raise LockError("term missing unique identifier")
        term_id = identifiers[0]
        if term_id in term_ids:
            raise LockError(f"duplicate term ID: {term_id}")
        term_ids.add(term_id)
        term_count += 1
        if term_id.startswith(prefix):
            own_count += 1
            if any(line.strip() == "is_obsolete: true" for line in lines):
                obsolete_count += 1
    if not own_count:
        raise LockError("no ontology-native terms")
    return {"all_term_stanzas": term_count,
            "ontology_native_terms": own_count,
            "ontology_native_obsolete_terms": obsolete_count,
            "imported_term_stanzas": term_count - own_count,
            "data_version": fields["data-version"]}


def verify_bytes(item: dict, content: bytes) -> dict:
    if len(content) != item["size_bytes"]:
        raise LockError(f"size mismatch for {item['ontology']}")
    git_blob = hashlib.sha1(b"blob " + str(len(content)).encode("ascii") + b"\0" + content).hexdigest()
    if git_blob != item["git_blob_sha1"]:
        raise LockError(f"Git blob integrity mismatch for {item['ontology']}")
    digest = hashlib.sha256(content).hexdigest()
    if digest != item["sha256"]:
        raise LockError(f"SHA-256 integrity mismatch for {item['ontology']}")
    meta = metadata_from_obo(content, item["ontology_id"], item["data_version"])
    return {"ontology": item["ontology"], "status": "verified_bytes_candidate_source",
            "sha256": digest, "git_blob_sha1": git_blob, "size_bytes": len(content), **meta}


def pinned_url(item: dict) -> str:
    # Build URLs only from validated, strictly bounded manifest fields.
    return f"https://raw.githubusercontent.com/{item['repository']}/{item['commit_sha1']}/{item['filename']}"


def fetch_missing(item: dict, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Never replace an existing, possibly edited, source artifact.
    if destination.exists():
        return
    req = urllib.request.Request(pinned_url(item), headers={"User-Agent": "BijMantra-release-lock-verifier/1"})
    with urllib.request.urlopen(req, timeout=35) as response:
        content = response.read(item["size_bytes"] + 1)
    verify_bytes(item, content)
    with tempfile.NamedTemporaryFile(mode="wb", dir=destination.parent, prefix=".release-", delete=False) as temp:
        temp.write(content)
        tmp_name = temp.name
    try:
        # Exclusive creation protects any existing file from overwrites/races.
        with open(destination, "xb") as final:
            final.write(Path(tmp_name).read_bytes())
    finally:
        os.unlink(tmp_name)


def verify(manifest: Path, artifact_dir: Path | None, fetch: bool = False) -> dict:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    items = validate_manifest(data)
    report = {"mission": "PLANT-002", "schema": MANIFEST_VERSION, "status": "candidate_only",
              "sources": []}
    if artifact_dir is None:
        report["sources"] = [{"ontology": item["ontology"], "status": "manifest_valid_not_download_verified",
                              "release_tag": item["tag"], "commit_sha1": item["commit_sha1"]} for item in items]
        return report
    for item in items:
        path = artifact_dir / item["ontology"] / item["filename"]
        if fetch:
            fetch_missing(item, path)
        if not path.is_file() or path.is_symlink():
            raise LockError(f"missing or unsafe source file: {item['ontology']}")
        report["sources"].append(verify_bytes(item, path.read_bytes()))
    return report


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest", type=Path, default=Path(__file__).with_name("release-locks.json"))
    p.add_argument("--artifact-dir", type=Path, help="verify local artifacts; no source content is stored in Git")
    p.add_argument("--fetch", action="store_true", help="opt-in download of missing commit-pinned sources")
    p.add_argument("--report", type=Path, help="write deterministic local verification report")
    args = p.parse_args(argv)
    if args.fetch and args.artifact_dir is None:
        p.error("--fetch requires --artifact-dir")
    try:
        result = verify(args.manifest, args.artifact_dir, args.fetch)
    except (LockError, OSError, urllib.error.URLError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    output = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(output, end="")
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
