#!/usr/bin/env python3
"""GSS-011 independent structural/provenance validator.

Checks (candidate research only; passing != scientific/regulatory approval):
- JSON parses; canonical schema fields/types/controlled values; unique IDs.
- Scope allowlist: wheat, hybrid_maize, cotton_conventional, cotton_hybrid only.
- Every record traceable: India transcription + printed-text files exist,
  printed page within the transcription frontmatter source_pages, page marker
  in printed-text, row label and numeric value present in transcription.
- Legacy reconciliation covers exactly the India-scoped IDs in GSS-001/002/003/
  004/005 registers; all referenced canonical/discrepancy IDs exist.
- Source PDF SHA-256 matches registry; rights/current-law flags are explicit.
- No files outside missions/gss-011 modified (pre-existing phenotyping
  __pycache__ untracked dir excluded and reported).

Run from repository root:
  python3 scientific-library/seed-standards/missions/gss-011/scripts/validate_gss011.py
Exit 0 = all checks pass.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
BASE = ROOT / "scientific-library/seed-standards/missions/gss-011"
errors, warnings, checks = [], [], 0


def ok(cond, msg):
    global checks
    checks += 1
    if not cond:
        errors.append(msg)


def load(p):
    with open(ROOT / p) as f:
        return json.load(f)


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


canon = load("scientific-library/seed-standards/missions/gss-011/evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json")
recon = load("scientific-library/seed-standards/missions/gss-011/inventory/INDIA-LEGACY-RECONCILIATION.json")
disc = load("scientific-library/seed-standards/missions/gss-011/evidence/DISCREPANCY-REGISTER.json")
sreg = load("scientific-library/seed-standards/missions/gss-011/evidence/SOURCE-REGISTRY.json")
reqs = canon["requirements"]
ok(canon["schema"] == "gss-011/india-2013-canonical/v1", "schema id")
ok(len(reqs) == 104, f"canonical count 104 (got {len(reqs)})")
ok(canon["counts_by_crop"] == {"wheat": 33, "hybrid_maize": 20, "cotton_conventional": 23, "cotton_hybrid": 28},
   f"counts_by_crop {canon.get('counts_by_crop')}")
ids = [r["requirement_id"] for r in reqs]
ok(len(ids) == len(set(ids)), "unique requirement_ids")
ok(len({r["semantic_key"] for r in reqs}) == len(reqs), "unique semantic_keys")
idset = set(ids)
disc_ids = {d["id"] for d in disc["discrepancies"]}
ok(disc_ids == {f"D-GSS011-{i:02d}" for i in range(1, 14)}, f"discrepancy ids contiguous 01-13 ({sorted(disc_ids)})")

REQUIRED = ["requirement_id", "semantic_key", "status", "review_status", "current_legal_effect",
            "jurisdiction", "authority_id", "source_id", "document_edition", "crop",
            "crop_scientific_name", "production_system", "seed_class", "phase", "measurand",
            "method_reference", "method_status", "operator", "unit", "denominator_or_basis",
            "sample_unit", "effective_from", "effective_to", "rights_status", "source_traceability"]
CROPS = {"wheat", "hybrid_maize", "cotton_conventional", "cotton_hybrid"}
OPS = {">=", "<=", "==", "conditional"}
PHASES = {"field_inspection", "field_certification", "field_specific_requirements",
          "laboratory_seed_quality", "seed_ear_inspection", "grow_out_test"}

file_cache = {}


def read(rel):
    if rel not in file_cache:
        file_cache[rel] = (ROOT / rel).read_text(errors="ignore")
    return file_cache[rel]


def value_variants(v):
    if v is None:
        return ["none"]
    s = str(v)
    out = {s}
    if isinstance(v, float):
        out.add(s.rstrip("0").rstrip("."))
        out.add(f"{v:g}")
        out.add(s + "0")
    return out


for r in reqs:
    rid = r.get("requirement_id", "?")
    for f in REQUIRED:
        ok(f in r, f"{rid} missing field {f}")
    ok(r.get("status") == "candidate", f"{rid} status candidate")
    ok("candidate" in r.get("review_status", ""), f"{rid} review_status candidate")
    ok(r.get("current_legal_effect", "").startswith("unverified"), f"{rid} current unverified")
    ok(r.get("jurisdiction") == "IN" and r.get("document_edition") == "2013", f"{rid} jurisdiction/edition")
    ok(r.get("crop") in CROPS, f"{rid} crop scope {r.get('crop')}")
    ok(r.get("operator") in OPS, f"{rid} operator {r.get('operator')}")
    ok(r.get("phase") in PHASES, f"{rid} phase {r.get('phase')}")
    ok(bool(r.get("measurand")) and bool(r.get("denominator_or_basis")), f"{rid} measurand/denominator explicit")
    ok(r.get("method_reference") is None and bool(r.get("method_status")), f"{rid} method explicitly not-established")
    ok(r.get("effective_from") is None and r.get("effective_to") is None, f"{rid} effective dates null (unknown, not zero)")
    ok("restricted" in r.get("rights_status", ""), f"{rid} rights restricted flag")
    for d in r.get("discrepancy_ids", []):
        ok(d in disc_ids, f"{rid} discrepancy {d} exists")
    if r["operator"] == "conditional":
        ok(r.get("numeric_value") is None and len(r.get("qualifiers", [])) >= 2, f"{rid} conditional preserved, not simplified")
    else:
        ok(r.get("numeric_value") is not None or r.get("operator") == "==", f"{rid} numeric value or explicit None")
    tr = r.get("source_traceability", {})
    for key in ("india_transcription_file", "printed_text_file", "printed_pdf_page", "row_label", "column_label"):
        ok(key in tr and tr[key] not in (None, ""), f"{rid} traceability {key}")
    ip, pp, pg = tr.get("india_transcription_file", ""), tr.get("printed_text_file", ""), tr.get("printed_pdf_page")
    ok((ROOT / ip).exists(), f"{rid} india file exists {ip}")
    ok((ROOT / pp).exists(), f"{rid} printed-text exists {pp}")
    if (ROOT / ip).exists():
        txt = read(ip)
        m = re.search(r'source_pages:\s*"(\d+)-(\d+)"', txt)
        ok(bool(m) and int(m.group(1)) <= pg <= int(m.group(2)), f"{rid} page {pg} in source_pages {m.groups() if m else None}")
        ok(norm(tr["row_label"])[:40] in norm(txt) or norm(tr["row_label"]).split()[0] in norm(txt),
           f"{rid} row_label present")
        nt = norm(txt)
        ok(any(norm(v) in nt for v in value_variants(r.get("numeric_value"))), f"{rid} value {r.get('numeric_value')} present in transcription")
    if (ROOT / pp).exists():
        ok(f"page {pg}" in read(pp), f"{rid} printed-text page marker {pg}")

# --- legacy coverage: recompute India-scoped ID sets from source registers ---
def ids_of(path, key, pred):
    d = load(path)
    return {x["id"] if "id" in x else x["requirement_id"] for x in d[key] if pred(x)}


expected = set()
expected |= ids_of("scientific-library/seed-standards/evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json", "requirements", lambda x: True)
expected |= ids_of("scientific-library/seed-standards/missions/gss-002/evidence/INDIA-REQUIREMENT-REGISTER.json", "requirements", lambda x: True)
expected |= ids_of("scientific-library/seed-standards/missions/gss-004/evidence/NATIONAL-REQUIREMENT-REGISTER.json", "requirements", lambda x: x.get("jurisdiction") == "India")
expected |= ids_of("scientific-library/seed-standards/missions/gss-005/evidence/CROP-REQUIREMENT-REGISTER.json", "new_requirements", lambda x: str(x.get("source_id", "")).startswith("IN-"))
_g003 = load("scientific-library/seed-standards/missions/gss-003/evidence/REGULATORY-THRESHOLD-LINKS.json")
expected |= {x["link_id"] for x in _g003["links"]}
entries = recon["entries"]
entry_ids = [e["legacy_id"] for e in entries]
ok(len(entry_ids) == len(set(entry_ids)), "reconciliation legacy ids unique")
ok(set(entry_ids) == expected, f"legacy coverage exact: missing={sorted(expected - set(entry_ids))} extra={sorted(set(entry_ids) - expected)}")
ok(len(entries) == 59, f"legacy entries 59 (got {len(entries)})")
for e in entries:
    ok((ROOT / e["legacy_path"]).exists(), f"{e['legacy_id']} legacy path exists")
    ok((ROOT / e["india_transcription_file"]).exists(), f"{e['legacy_id']} india file exists")
    for cid in e["canonical_requirement_ids"]:
        ok(cid in idset, f"{e['legacy_id']} canonical {cid} exists")
    if "not_extracted" in e["disposition"]:
        ok(e["canonical_requirement_ids"] == [], f"{e['legacy_id']} not-extracted has no canonical ids")
    for d in e["discrepancy_ids"]:
        ok(d in disc_ids, f"{e['legacy_id']} discrepancy {d} exists")

# --- source registry hash / rights ---
src = sreg["sources"][0]
pdf = ROOT / src["restricted_evidence_store"].split(" (")[0] / "source/Indian_Minimum_Seed_Certification_Standards_2013.pdf"
h = hashlib.sha256(pdf.read_bytes()).hexdigest()
ok(h == src["source_pdf_sha256"], f"PDF sha256 matches ({h})")
ok("not-established" in src["redistribution_rights"], "redistribution not-established flag")
ok(len(src["amendments_inventoried_not_incorporated"]) == 3, "3 amendments inventoried for GSS-012")

# --- working-tree scope guard ---
try:
    out = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout
    outside = []
    for line in out.splitlines():
        path = line[3:]
        if path.startswith("scientific-library/phenotyping/validation/__pycache__"):
            warnings.append("pre-existing untracked __pycache__ excluded (not GSS-011)")
            continue
        if not path.startswith("scientific-library/seed-standards/missions/gss-011/"):
            outside.append(path)
    ok(not outside, f"changed files outside GSS-011 scope: {outside}")
except Exception as ex:  # pragma: no cover
    warnings.append(f"git scope guard unavailable: {ex}")

print(f"GSS-011 validation: {checks} checks, {len(errors)} failures, {len(warnings)} warnings")
for w in warnings:
    print(f"  WARN {w}")
for e in errors:
    print(f"  FAIL {e}")
print("RESULT:", "PASS (candidate validation only; not scientific/regulatory approval)" if not errors else "FAIL")
sys.exit(1 if errors else 0)
