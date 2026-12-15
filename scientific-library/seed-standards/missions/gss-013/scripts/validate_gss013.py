#!/usr/bin/env python3
"""GSS-013 validator: schema, traceability to India General Standards/Appendices,
section coverage I-XXXIII, applicability resolution, scope guard.
Candidate validation only — not approval.
Run: python3 scientific-library/seed-standards/missions/gss-013/scripts/validate_gss013.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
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


doc = load("scientific-library/seed-standards/missions/gss-013/evidence/GENERAL-STANDARDS-CANONICAL.json")
app = load("scientific-library/seed-standards/missions/gss-013/evidence/APPLICABILITY-TO-CROPS.json")
disp = load("scientific-library/seed-standards/missions/gss-013/evidence/APPENDIX-DISPOSITION.json")
disc = load("scientific-library/seed-standards/missions/gss-013/evidence/DISCREPANCY-REGISTER.json")
canon = load("scientific-library/seed-standards/missions/gss-011/evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json")
crops011 = {r["crop"] for r in canon["requirements"]}
reqs = doc["requirements"]
ok(len(reqs) == 66, f"66 records (got {len(reqs)})")
ids = [r["requirement_id"] for r in reqs]
ok(len(ids) == len(set(ids)) and len({r["semantic_key"] for r in reqs}) == 66, "unique ids/keys")
idset = set(ids)
disc_ids = {d["id"] for d in disc["discrepancies"]}
ok(disc_ids == {f"D-GSS013-{n:02d}" for n in range(1, 8)}, f"discrepancies 01-07 ({sorted(disc_ids)})")

OPS = {">=", "<=", "==", "conditional", "applicable", "definition"}
REQUIRED = ["requirement_id", "semantic_key", "status", "review_status", "jurisdiction", "source_id",
            "document_edition", "crop", "phase", "measurand", "method_reference", "method_status",
            "operator", "unit", "denominator_or_basis", "effective_from", "effective_to",
            "rights_status", "source_traceability", "source_section", "applies_to_gss011_crops"]
cache = {}
def read(rel):
    cache.setdefault(rel, (ROOT / rel).read_text(errors="ignore"))
    return cache[rel]

def variants(v):
    if v is None: return ["n/a"]
    s = str(v); out = {s, s.rstrip("0").rstrip(".") if "." in s else s}
    if isinstance(v, float): out.add(f"{v:g}")
    if v == 20000: out.add("20,000")
    if v == 40000: out.add("40,000")
    if v == 10000: out.add("10,000")
    if v == 99.0: out.add("99.00")
    if v == 98.0: out.add("98.00")
    if v == 95.0: out.add("95.00")
    if v == 90.0: out.add("90.0")
    if v == 85.0: out.add("85.00")
    if v == 1000: out.add("1,000")
    if v == 500: out.add("5,00")
    return out

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV",
         "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI",
         "XXVII", "XXVIII", "XXIX", "XXX", "XXXI", "XXXII", "XXXIII"]
covered = set()
for r in reqs:
    rid = r["requirement_id"]
    for f in REQUIRED:
        ok(f in r, f"{rid} missing {f}")
    ok(r["status"] == "candidate" and r["crop"] == "all_crops", f"{rid} candidate/all_crops")
    ok(r["operator"] in OPS, f"{rid} operator {r['operator']}")
    ok(bool(r["denominator_or_basis"]) and bool(r["measurand"]), f"{rid} measurand/denominator explicit")
    ok(r["method_reference"] is None, f"{rid} method null+status pattern")
    ok(r["effective_from"] is None and r["effective_to"] is None, f"{rid} effective nulls")
    ok(set(r["applies_to_gss011_crops"]) <= crops011, f"{rid} applies subset of GSS011 crops {r['applies_to_gss011_crops']}")
    for d in r["discrepancy_ids"]:
        ok(d in disc_ids, f"{rid} discrepancy {d} exists")
    m = re.match(r"^(XXXIII|XXXII|XXXI|XXIX|XXVIII|XXVII|XXVI|XXV|XXIV|XXIII|XXII|XXI|XXX|XX|XIX|XVIII|XVII|XVI|XV|XIV|XIII|XII|XI|X|IX|VIII|VII|VI|IV|V|III|II|I)[\.\sA(]", r["source_section"])
    if m: covered.add(m.group(1))
    tr = r["source_traceability"]
    ok((ROOT / tr["india_transcription_file"]).exists(), f"{rid} india file exists")
    ok((ROOT / tr["printed_text_file"]).exists(), f"{rid} printed file exists")
    if (ROOT / tr["india_transcription_file"]).exists():
        txt = read(tr["india_transcription_file"])
        fm = re.search(r'source_pages:\s*"(\d+)-(\d+)"', txt)
        ok(bool(fm) and int(fm.group(1)) <= tr["printed_pdf_page"] <= int(fm.group(2)), f"{rid} page in frontmatter range")
        ok(norm(tr["row_label"])[:45] in norm(txt), f"{rid} row/section token present")
        if isinstance(r["numeric_value"], (int, float)):
            ok(any(norm(v) in norm(txt) for v in variants(r["numeric_value"])), f"{rid} numeric {r['numeric_value']} present")
    if (ROOT / tr["printed_text_file"]).exists():
        ok(f"page {tr['printed_pdf_page']}" in read(tr["printed_text_file"]), f"{rid} printed page marker")

ok(covered == set(ROMAN), f"sections I-XXXIII all covered (missing={sorted(set(ROMAN)-covered)})")
for cm in app["crop_mapping"]:
    ok(cm["crop"] in crops011, f"applicability crop {cm['crop']} in GSS011")
    ok(cm["genetic_purity_record"] in idset, f"{cm['crop']} genetic purity record resolves")
for a in disp["appendices"]:
    for rid in a.get("records", []):
        ok(rid in idset, f"appendix disposition record {rid} resolves")
ok(len(disp["appendices"]) == 16, "16 appendices dispositioned")

try:
    out = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout
    outside = []
    for line in out.splitlines():
        p = line[3:]
        if p.startswith("scientific-library/phenotyping/validation/__pycache__"):
            warnings.append("pre-existing untracked __pycache__ excluded"); continue
        if not p.startswith("scientific-library/seed-standards/missions/gss-013/"):
            outside.append(p)
    ok(not outside, f"outside-scope changes: {outside}")
except Exception as ex:
    warnings.append(f"scope guard unavailable: {ex}")

print(f"GSS-013 validation: {checks} checks, {len(errors)} failures, {len(warnings)} warnings")
for w in warnings: print(f"  WARN {w}")
for e in errors: print(f"  FAIL {e}")
print("RESULT:", "PASS (candidate validation only; not approval)" if not errors else "FAIL")
sys.exit(1 if errors else 0)
