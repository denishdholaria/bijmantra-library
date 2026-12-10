#!/usr/bin/env python3
"""Validate synthetic foundation fixtures and fail-closed scientific semantics."""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import ValidationError
from crop_packs import validate_repository

ROOT = Path(__file__).resolve().parents[3]
PHENO = ROOT / "scientific-library/phenotyping"
SCHEMAS = PHENO / "schemas"
EXAMPLES = PHENO / "examples"
FORMAT = FormatChecker()

def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))

def validate_schema(kind: str, obj):
    schema = load(SCHEMAS / (kind + ".schema.json"))
    Draft202012Validator(schema, format_checker=FORMAT).validate(obj)

def ensure(condition: bool, why: str):
    if not condition:
        raise AssertionError(why)

def refs(obj):
    """Find version-pinned record references recursively, not bibliographic ids."""
    if isinstance(obj, dict):
        if set(obj) == {"id", "version"}:
            yield (obj["id"], obj["version"])
        else:
            for value in obj.values():
                yield from refs(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from refs(value)

def scan(records, sources):
    indexed = {}
    codes = set()
    external = {}
    source_keys = set()
    for src in sources:
        validate_schema("source", src)
        ensure(src["id"] not in source_keys, "Duplicate source id")
        source_keys.add(src["id"])
    for rec in records:
        validate_schema("record", rec)
        key = (rec["id"], rec["version"])
        ensure(key not in indexed, "Same record id/version appears more than once: "+str(key))
        indexed[key] = rec
        alias = (rec["namespace"], rec["local_code"], rec["version"])
        ensure(alias not in codes, "Duplicate namespace/code/revision")
        codes.add(alias)
        ensure(set(rec["source_ids"]).issubset(source_keys), "Missing source attribution for "+rec["local_code"])
        if rec["evidence_class"] == "synthetic":
            ensure(rec["status"] in ("candidate", "in_review"), "Synthetic publication forbidden")
        if rec["origin"] == "external":
            ext = rec["external_origin"]
            k = (ext["publisher"], ext["original_identifier"], ext["release"])
            if k in external:
                ensure(external[k] == rec["id"], "External identifier reassigned silently")
            external[k] = rec["id"]
        if rec["status"] in ("approved", "published", "deprecated"):
            ensure("review" in rec, "Review missing for approved record")
    for rec in records:
        for key in refs(rec["details"]):
            ensure(key in indexed, "Unresolved scientific record ref "+str(key))
        for edge in ("predecessor", "superseded_by"):
            if edge in rec:
                key = (rec[edge]["id"], rec[edge]["version"])
                ensure(key in indexed, "Unresolved predecessor/supersession "+str(key))
                ensure(key[0] == rec["id"], "Version edge must preserve stable concept id")
                if edge == "predecessor":
                    ensure(key[1] < rec["version"], "Predecessor version must be older")
                else:
                    ensure(key[1] > rec["version"], "Superseding version must be newer")
        d = rec["details"]
        if rec["kind"] == "variable":
            for field,kind in (("trait_ref","trait"),("method_ref","method"),("scale_ref","scale")):
                ptr = d[field]
                ensure(indexed[(ptr["id"],ptr["version"])]["kind"] == kind, "Variable ref has wrong type: "+field)
        if rec["kind"] in ("protocol", "schedule"):
            ptr=d["variable_ref"]
            ensure(indexed[(ptr["id"],ptr["version"])]["kind"] == "variable", "Procedure must reference variable")
        if rec["kind"] == "derivation":
            ptr=d["output_variable_ref"]
            ensure(indexed[(ptr["id"],ptr["version"])]["kind"] == "variable", "Derivation output must be variable")
            syms=[i["symbol"] for i in d["input_refs"]]
            ensure(len(syms)==len(set(syms)),"Duplicate formula symbols")
            for item in d["input_refs"]:
                ptr=item["variable_ref"]
                ensure(indexed[(ptr["id"],ptr["version"])]["kind"] == "variable", "Derivation input must be variable")
            ensure(d["zero_policy"] != "", "Zero denominator policy required")
        if rec["kind"] == "mapping" and d["relation"] == "exact" and d["review_state"] == "reviewed":
            ensure("verified_by" in d, "Reviewed exact mapping lacks human reviewer")
    return indexed

def git_blob_sha1(path: Path):
    content=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(content)).encode()+b"\x00"+content).hexdigest()

def check_locks():
    locks=load(PHENO / "validation/record-locks.json")
    ensure(locks["algorithm"]=="git-blob-sha1","Unrecognized content hash")
    for rel,expected in locks["files"].items():
        path=ROOT / rel
        ensure(path.is_file(), "Locked record missing: "+rel)
        ensure(git_blob_sha1(path)==expected,"Previously locked revision was changed in-place: "+rel)
    actual={p.relative_to(ROOT).as_posix() for p in EXAMPLES.glob("*/records/*.json")}
    ensure(set(locks["files"])==actual,"Record added or deleted without accompanying reviewed lock update")
    return len(actual)

def check_pack(dir_name):
    folder=EXAMPLES / dir_name
    manifest=load(folder / "manifest.json")
    report=load(folder / manifest["report_file"])
    validate_schema("pack",manifest)
    validate_schema("research-report",report)
    sources=[load(folder / rel) for rel in manifest["source_files"]]
    records=[load(folder / rel) for rel in manifest["record_files"]]
    ensure(len(records)==report["records_candidate"],"Report candidate count mismatch")
    ensure(len({str(p) for p in manifest["record_files"]})==len(records),"Duplicate manifest record entries")
    ensure(manifest["status"]=="candidate", "Mission 001 packs must not be published")
    scan(records,sources)
    return manifest,records,sources

def check_invalid_mutations(cot, rice):
    _cm, records, sources=cot
    cases=0
    def fail(label, fn):
        nonlocal cases
        try:
            fn()
        except (AssertionError, ValidationError, KeyError):
            cases+=1
            return
        raise AssertionError("Expected mutation to fail: "+label)

    bad=copy.deepcopy(records)
    bad[0]["source_ids"]=["99999999-0000-4000-8000-000000000001"]
    fail("missing source attribution",lambda: scan(bad,sources))
    bad=copy.deepcopy(records)
    bad[0]["status"]="published"
    fail("synthetic cannot be published",lambda: scan(bad,sources))
    bad=copy.deepcopy(records)
    bad[7]["details"]["trait_ref"]["id"]="99999999-0000-4000-8000-000000000002"
    fail("unresolved ontology reference",lambda: scan(bad,sources))
    bad=copy.deepcopy(records)
    bad[7]["details"]["method_ref"]=bad[7]["details"]["scale_ref"]
    fail("wrong trait-method-scale reference",lambda: scan(bad,sources))
    bad=copy.deepcopy(records)
    bad[3]["predecessor"]={"id":bad[3]["id"],"version":2}
    fail("invalid predecessor",lambda: scan(bad,sources))
    bad=copy.deepcopy(records)
    bad.append(copy.deepcopy(bad[3]))
    bad[-1]["details"]["procedure"]="Unreviewed changed measurement method for same revision."
    fail("method changed in-place",lambda: scan(bad,sources))
    bad=copy.deepcopy(records[0])
    bad["kind"]="mapping"
    bad["details"]={"source_ref":{"id":records[0]["id"],"version":1},"target_ref":{"id":records[1]["id"],"version":1},"relation":"exact","rationale":"Names are similar but no scientific evidence","review_state":"reviewed"}
    fail("reviewed exact mapping needs verifier",lambda: validate_schema("record",bad))
    bad=copy.deepcopy(sources[0])
    bad["redistribution_allowed"]=True
    fail("licence missing for redistribution",lambda: validate_schema("source",bad))
    bad=copy.deepcopy(records)
    bad[3]["origin"]="external"
    bad[3]["external_origin"]={"publisher":"X","original_identifier":"same","release":"v1"}
    bad[4]["origin"]="external"
    bad[4]["external_origin"]={"publisher":"X","original_identifier":"same","release":"v1"}
    fail("external id assigned to multiple concepts",lambda: scan(bad,sources))
    ensure(_cm["crop"] != rice[0]["crop"],"Cross-crop tests must differ")
    return cases

def main():
    locked=check_locks()
    cotton=check_pack("cotton")
    rice=check_pack("rice")
    validate_schema("workflow",load(EXAMPLES / "cotton/workflow.json"))
    independent=validate_repository()
    invalid=check_invalid_mutations(cotton,rice)
    print(f"PASS: {locked} locked scientific fixtures, 2 synthetic examples, {independent} independent candidate packs, {invalid} legacy mutations")
    print("NOTICE: All scientific definitions are SYNTHETIC candidates. No scientific, licence or architectural publication approval.")
if __name__=="__main__":
    main()
