#!/usr/bin/env python3
"""Fail-closed discovery and validation of independent candidate crop packs.

Engineering checks are NOT scientific, copyright or publication approvals.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path, PurePosixPath

from jsonschema import Draft202012Validator, FormatChecker

PHENO = Path(__file__).resolve().parents[1]
FORMAT = FormatChecker()
KINDS = {"trait", "method", "scale", "variable", "protocol", "schedule",
         "taxon", "anatomy", "stage", "derivation", "mapping", "quality_rule"}
ALLOWED_AST = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Add, ast.Sub,
               ast.Mult, ast.Div, ast.UAdd, ast.USub, ast.Name, ast.Constant,
               ast.Load)


class PackError(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise PackError(message)


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PackError(f"{path}: cannot read JSON: {exc}") from exc


def schema_check(pheno, kind, obj, path):
    schema = read_json(pheno / "schemas" / f"{kind}.schema.json")
    problems = list(Draft202012Validator(schema, format_checker=FORMAT).iter_errors(obj))
    if problems:
        issue = sorted(problems, key=lambda e: (list(map(str, e.path)), e.message))[0]
        raise PackError(f"{path}: {kind} schema at {list(issue.path)}: {issue.message}")


def safe_file(folder, relative):
    require(isinstance(relative, str) and relative != "", f"{folder}: missing file path")
    path = PurePosixPath(relative)
    require(not path.is_absolute() and path.as_posix() == relative
            and not any(part in ("..", ".", "") for part in relative.split("/"))
            and "\\" not in relative and path.suffix == ".json",
            f"{folder}: unsafe file reference: {relative!r}")
    target = folder / relative
    require(target.resolve().is_relative_to(folder.resolve()), f"{folder}: file escapes pack: {relative}")
    require(not any(p.is_symlink() for p in (target, *target.parents) if p == folder or folder in p.parents),
            f"{folder}: symlink file reference: {relative}")
    require(target.is_file(), f"{folder}: missing referenced file: {relative}")
    return target


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_pack_locks(folder):
    """Create locks only for a NEW pack. Existing locks require explicit human review."""
    manifest = read_json(folder / "manifest.json")
    path = folder / "record-locks.sha256.json"
    require(not path.exists(), f"{path}: already locked; do not silently regenerate")
    files = {rel: digest(safe_file(folder, rel)) for rel in manifest["record_files"]}
    path.write_text(json.dumps({"algorithm": "sha256", "files": dict(sorted(files.items()))},
                               indent=2) + "\n", encoding="utf-8")
    return path


def check_locks(folder, manifest):
    lock_path = folder / "record-locks.sha256.json"
    lock = read_json(lock_path)
    require(isinstance(lock, dict) and lock.get("algorithm") == "sha256"
            and isinstance(lock.get("files"), dict), f"{lock_path}: invalid SHA-256 lock")
    require(set(lock["files"]) == set(manifest["record_files"]),
            f"{lock_path}: locked file list differs from manifest")
    for rel, expected in lock["files"].items():
        require(isinstance(expected, str) and len(expected) == 64
                and all(c in "0123456789abcdef" for c in expected), f"{lock_path}: invalid digest for {rel}")
        require(digest(safe_file(folder, rel)) == expected,
                f"{folder / rel}: locked scientific definition changed in-place")


def references(obj):
    if isinstance(obj, dict):
        if set(obj) == {"id", "version"}:
            yield obj["id"], obj["version"]
        else:
            for value in obj.values():
                yield from references(value)
    elif isinstance(obj, list):
        for item in obj:
            yield from references(item)


def arithmetic_check(rec, path):
    details = rec["details"]
    try:
        tree = ast.parse(details["formula"], mode="eval")
    except (SyntaxError, ValueError) as exc:
        raise PackError(f"{path}: invalid derivation formula: {exc}") from exc
    require(all(isinstance(node, ALLOWED_AST) for node in ast.walk(tree)),
            f"{path}: formula uses unsupported arithmetic syntax")
    require(all(not isinstance(node, ast.Constant) or
                (type(node.value) in (int, float) and abs(node.value) <= 1e12)
                for node in ast.walk(tree)), f"{path}: invalid formula constant")
    declared = [ref["symbol"] for ref in details["input_refs"]]
    require(len(declared) == len(set(declared)), f"{path}: duplicate formula symbols")
    used = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
    require(used == set(declared),
            f"{path}: formula symbols {sorted(used)} differ from declared {sorted(set(declared))}")
    require(any(isinstance(node, ast.BinOp) for node in ast.walk(tree)),
            f"{path}: formula is not an arithmetic expression")


def scale_check(rec, path):
    detail = rec["details"]
    domain = detail["value_domain"]
    lower, upper = domain.get("minimum"), domain.get("maximum")
    if lower is not None and upper is not None:
        require(lower <= upper, f"{path}: scale minimum exceeds maximum")
    values = domain.get("allowed_values")
    if values is not None:
        require(not any(type(x) is bool for x in values), f"{path}: boolean disguised as numeric value")
        if detail["scale_type"] in ("integer", "continuous"):
            require(all(type(x) in (int, float) for x in values),
                    f"{path}: numeric scale contains nonnumeric allowed values")
        if detail["scale_type"] == "integer":
            require(all(type(x) is int for x in values),
                    f"{path}: integer scale contains non-integers")
        for value in values:
            if type(value) in (int, float):
                require(lower is None or value >= lower, f"{path}: value below scale minimum")
                require(upper is None or value <= upper, f"{path}: value above scale maximum")
    if detail["scale_type"] in ("nominal", "ordinal"):
        require(values is not None, f"{path}: categorical scale needs explicit allowed values")


def discover(pheno):
    crops = pheno / "crops"
    require(crops.is_dir(), f"{crops}: crop-pack directory missing")
    manifests = sorted(crops.rglob("manifest.json"))
    for path in crops.rglob("*"):
        if path.is_symlink():
            raise PackError(f"{path}: symlinks forbidden in crop-pack hierarchy")
        if path.is_file() and path.suffix == ".json":
            require(any(path == m or m.parent in path.parents for m in manifests),
                    f"{path}: orphan or incomplete crop directory without manifest.json")
    return manifests


def load_packs(pheno):
    packs = {}
    for manifest_path in discover(pheno):
        folder = manifest_path.parent
        manifest = read_json(manifest_path)
        schema_check(pheno, "pack", manifest, manifest_path)
        require(manifest["status"] in ("candidate", "in_review")
                and "approval" not in manifest,
                f"{manifest_path}: approval/publication requires separate authenticated release")
        key = (manifest["pack_id"], manifest["version"])
        require(key not in packs, f"{manifest_path}: duplicate pack identity/version {key}")
        all_paths = (manifest["record_files"] + manifest["source_files"]
                     + [manifest["report_file"]] + manifest.get("workflow_files", []))
        require(len(all_paths) == len(set(all_paths)),
                f"{manifest_path}: file referenced in multiple manifest roles")
        for rel in all_paths:
            safe_file(folder, rel)
        records = [(safe_file(folder, rel), read_json(folder / rel))
                   for rel in manifest["record_files"]]
        sources = [(safe_file(folder, rel), read_json(folder / rel))
                   for rel in manifest["source_files"]]
        workflows = [(safe_file(folder, rel), read_json(folder / rel))
                     for rel in manifest.get("workflow_files", [])]
        report_path = safe_file(folder, manifest["report_file"])
        report = read_json(report_path)
        schema_check(pheno, "research-report", report, report_path)
        require(report["crop"] == manifest["crop"] and
                report["records_candidate"] == len(records), f"{report_path}: report/manifest mismatch")
        require(bool(report["coverage_domains"]), f"{report_path}: empty research coverage domains")
        require((folder / "README.md").is_file(),
                f"{folder}: missing README.md with evidence and gap report")
        # No unlisted JSON may bypass validation, including nested directories.
        listed = set(all_paths) | {"manifest.json", "record-locks.sha256.json"}
        observed = {p.relative_to(folder).as_posix() for p in folder.rglob("*.json")}
        require(observed == listed,
                f"{folder}: unlisted or missing JSON files: {sorted(observed ^ listed)}")
        check_locks(folder, manifest)
        packs[key] = dict(folder=folder, manifest=manifest, records=records,
                          sources=sources, report=report, workflows=workflows)
    return packs


def validate_repository(pheno=PHENO):
    """Return number of independently discovered candidate packs; fail on ANY bad pack."""
    packs = load_packs(pheno)
    identities, all_ids, external = {}, {}, {}
    concepts, aliases, global_sources = {}, {}, {}
    for key, pack in packs.items():
        source_index = {}
        for path, source in pack["sources"]:
            schema_check(pheno, "source", source, path)
            require(source["id"] not in source_index, f"{path}: duplicate source identifier")
            source_index[source["id"]] = source
            fingerprint = json.dumps(source, sort_keys=True, ensure_ascii=False)
            if source["id"] in global_sources:
                require(global_sources[source["id"]] == fingerprint,
                        f"{path}: source ID reused with conflicting bibliographic metadata")
            global_sources[source["id"]] = fingerprint
        pack["source_index"] = source_index
        pack["record_index"] = {}
        for path, rec in pack["records"]:
            schema_check(pheno, "record", rec, path)
            rid = (rec["id"], rec["version"])
            require(rid not in identities, f"{path}: duplicate canonical record identity; first at {identities.get(rid)}")
            identities[rid] = path
            stable = (rec["namespace"], rec["local_code"], rec["kind"], rec["origin"])
            if rec["id"] in concepts:
                require(concepts[rec["id"]] == stable,
                        f"{path}: concept ID reused for different kind/namespace/code/origin")
            concepts[rec["id"]] = stable
            alias = (rec["namespace"], rec["local_code"])
            if alias in aliases:
                require(aliases[alias] == rec["id"],
                        f"{path}: namespace/code reassigned to a different concept")
            aliases[alias] = rec["id"]
            require(rec["kind"] in KINDS, f"{path}: unrecognized scientific kind")
            require(rec["status"] in ("candidate", "in_review") and "review" not in rec,
                    f"{path}: unverified approval/review declaration")
            require(rec["evidence_class"] != "synthetic" or rec["origin"] != "external",
                    f"{path}: synthetic evidence misrepresented as external authority")
            require(set(rec["source_ids"]).issubset(source_index), f"{path}: unknown source identifier")
            require(rec["origin"] != "external" or rec["evidence_class"] != "synthetic",
                    f"{path}: synthetic external source claim")
            if rec["origin"] == "external":
                ext = rec["external_origin"]
                match = any(source_index[sid]["publisher"].casefold().strip()
                            == ext["publisher"].casefold().strip()
                            and source_index[sid].get("release") == ext["release"]
                            and source_index[sid]["source_type"] != "synthetic"
                            for sid in rec["source_ids"])
                require(match, f"{path}: no attributed source matching external publisher and release")
                ek = (ext["publisher"].casefold().strip(), ext["original_identifier"], ext["release"])
                require(ek not in external or external[ek] == rec["id"],
                        f"{path}: external identifier/release assigned to conflicting concepts")
                external[ek] = rec["id"]
            if rec["evidence_class"].startswith("verified"):
                require(any(source_index[sid]["source_type"] != "synthetic" for sid in rec["source_ids"]),
                        f"{path}: verified claim only supported by synthetic sources")
            canonical = (rec["namespace"], rec["local_code"], rec["version"])
            require(canonical not in all_ids, f"{path}: duplicate namespace/code/revision")
            all_ids[canonical] = path
            pack["record_index"][rid] = (rec, path)
            if rec["kind"] == "scale":
                scale_check(rec, path)
            if rec["kind"] == "derivation":
                arithmetic_check(rec, path)
            if rec["kind"] == "mapping":
                require(rec["details"]["review_state"] != "reviewed",
                        f"{path}: agent-submitted mapping cannot claim independent review")

    for key, pack in packs.items():
        manifest, folder = pack["manifest"], pack["folder"]
        depkeys = set()
        accessible = dict(pack["record_index"])
        for dep in manifest["dependencies"]:
            dk = dep["pack_id"], dep["version"]
            require(dk not in depkeys and dk != key, f"{folder}: duplicate/self pack dependency {dk}")
            depkeys.add(dk)
            require(dk in packs, f"{folder}: missing pinned pack dependency {dk}")
            require("digest_sha256" in dep and
                    dep["digest_sha256"] == digest(packs[dk]["folder"] / "manifest.json"),
                    f"{folder}: missing or mismatched SHA-256 dependency manifest digest {dk}")
            accessible.update(packs[dk]["record_index"])
        for path, rec in pack["records"]:
            def resolve(pointer, expected=None):
                k = (pointer["id"], pointer["version"])
                require(k in accessible, f"{path}: unresolved or undeclared dependency reference {k}")
                value = accessible[k][0]
                if expected:
                    require(value["kind"] == expected,
                            f"{path}: expected {expected} reference, got {value['kind']} for {k}")
                return value

            for rid, version in references(rec["details"]):
                resolve({"id": rid, "version": version})
            for edge in ("predecessor", "superseded_by"):
                if edge in rec:
                    ptr = rec[edge]
                    old = resolve(ptr, rec["kind"])
                    require(ptr["id"] == rec["id"] and old["namespace"] == rec["namespace"]
                            and old["local_code"] == rec["local_code"],
                            f"{path}: version edge changes concept identity")
                    require(ptr["version"] < rec["version"] if edge == "predecessor"
                            else ptr["version"] > rec["version"],
                            f"{path}: invalid version ordering for {edge}")
            d = rec["details"]
            if rec["kind"] == "variable":
                for field, kind in (("trait_ref", "trait"), ("method_ref", "method"),
                                    ("scale_ref", "scale")):
                    resolve(d[field], kind)
            elif rec["kind"] in ("protocol", "schedule"):
                resolve(d["variable_ref"], "variable")
            elif rec["kind"] == "derivation":
                resolve(d["output_variable_ref"], "variable")
                for item in d["input_refs"]:
                    resolve(item["variable_ref"], "variable")
        for path, workflow in pack["workflows"]:
            schema_check(pheno, "workflow", workflow, path)
            require(workflow["pack_id"] == manifest["pack_id"]
                    and workflow["crop"] == manifest["crop"],
                    f"{path}: workflow targets wrong crop or pack")
            for field, kind in (("variables", "variable"), ("protocols", "protocol"),
                                ("schedules", "schedule")):
                for ptr in workflow[field]:
                    rk = (ptr["id"], ptr["version"])
                    require(rk in accessible and accessible[rk][0]["kind"] == kind,
                            f"{path}: workflow {field} has unresolved/wrong type reference {rk}")
    return len(packs)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-locks", metavar="PACK_FOLDER",
                        help="create initial SHA-256 locks for a NEW candidate pack only")
    args = parser.parse_args()
    if args.write_locks:
        print(write_pack_locks(Path(args.write_locks).resolve()))
    else:
        count = validate_repository()
        print(f"PASS: {count} independently discovered candidate crop packs validated")
        print("NOTICE: automated validation does not confer scientific, legal or publication approval")


if __name__ == "__main__":
    main()
