#!/usr/bin/env python3
"""GSS-012 independent validator.
Proves: JSON integrity; instrument registry completeness/format; overlay
references resolve; 2022 screen 'old' values match India Appendix VII (2013)
on main; applicability claims resolve to real GSS-011 IDs (0 superseded);
discrepancy references resolve; working tree confined to this mission.
Candidate validation only — not regulatory approval / legal interpretation.
Run: python3 scientific-library/seed-standards/missions/gss-012/scripts/validate_gss012.py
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


reg = load("scientific-library/seed-standards/missions/gss-012/evidence/INSTRUMENT-REGISTRY.json")
ovl = load("scientific-library/seed-standards/missions/gss-012/evidence/AMENDMENT-OVERLAY.json")
app = load("scientific-library/seed-standards/missions/gss-012/evidence/APPLICABILITY-TO-GSS011.json")
disc = load("scientific-library/seed-standards/missions/gss-012/evidence/DISCREPANCY-REGISTER.json")
canon = load("scientific-library/seed-standards/missions/gss-011/evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json")
canon_ids = {r["requirement_id"] for r in canon["requirements"]}
ok(len(canon_ids) == 104, "GSS-011 canonical 104 loaded as applicability baseline")

hex64 = re.compile(r"^[0-9a-f]{64}$")
inst = reg["instruments"]
ok(len(inst) == 8, f"8 retrieved instruments (got {len(inst)})")
ok(len(reg["referenced_not_retrieved"]) == 4, "4 referenced-not-retrieved instruments")
iids = [i["instrument_id"] for i in inst]
ok(len(iids) == len(set(iids)), "instrument ids unique")
ok(len({i["sha256"] for i in inst}) == 8, "8 unique SHA-256 (2018 duplicate listing correctly counted once)")
for i in inst:
    ok(bool(hex64.match(i["sha256"])), f"{i['instrument_id']} sha256 format")
    ok(i["source_url"].startswith("https://cdnbbsr.s3waas.gov.in/"), f"{i['instrument_id']} CDN url")
    ok(i["pages"] >= 1 and bool(i["file_number_as_printed"]) and bool(i["date_as_printed"]), f"{i['instrument_id']} file/date/pages present")
    ok(i["access_status"].startswith("retrieved"), f"{i['instrument_id']} retrieved status")
ref_ids = {r["instrument_id"] for r in reg["referenced_not_retrieved"]}
for i in inst:
    for ref in i.get("references", []):
        ok(any(rid.split(" (")[0] in ref or ref.split(" (")[0] in rid for rid in ref_ids), f"{i['instrument_id']} reference registered: {ref[:40]}")

disc_ids = {d["id"] for d in disc["discrepancies"]}
ok(disc_ids == {f"D-GSS012-{n:02d}" for n in range(1, 11)}, f"discrepancies contiguous 01-10 ({sorted(disc_ids)})")

overlays = ovl["overlays"]
oids = [o["overlay_id"] for o in overlays]
ok(len(oids) == len(set(oids)), "overlay ids unique")
ok(len(overlays) == 18, f"18 overlays (got {len(overlays)})")
known_inst = set(iids) | {"IMSCS-2013-General-XXXI+Appendix-XII"}
for o in overlays:
    ok(o["instrument_id"] in known_inst, f"{o['overlay_id']} instrument resolves")
    ok(o["status"] == "candidate", f"{o['overlay_id']} candidate")
    if o["type"] == "appendix_vii_bottom_screen_modification":
        ok(len(o["modified_bottom_screens_mm"]) >= 1 and "old_bottom_screens_mm" in o, f"{o['overlay_id']} screen lists present")
        for a in o["additions"]:
            ok(a.split(" (")[0] in o["modified_bottom_screens_mm"], f"{o['overlay_id']} addition {a} in modified list")
    if o["type"] == "revalidation_provision_version":
        ok(bool(o["conditions"]) and bool(o["extension_validity"]), f"{o['overlay_id']} validity+conditions present")

# 2022 screen 'old' values independently checked against India Appendix VII on main
app7 = (ROOT / "scientific-library/seed-standards-India/appendices/appendix-07-screen-aperture-sizes.md").read_text()
for needle in ["1.80 s, 2.10 s, 2.30 s", "6.40 r, 7.00 r", "1.85s", "1.80s", "1.70s"]:
    ok(needle in app7, f"Appendix VII contains old screen value '{needle}'")
wheat_ovl = next(o for o in overlays if o["overlay_id"] == "OVL-SCREEN-2022-WHEAT")
ok(wheat_ovl["deletions"] == ["1.8s"] and "2.4s" in wheat_ovl["modified_bottom_screens_mm"], "wheat 2022 screen deletion/additions as read from OM annexure")
cotton_check = next(o for o in overlays if o["overlay_id"] == "OVL-SCREEN-2022-COTTON-CHECK")
ok(cotton_check["result"] == "no_cotton_row_in_annexure", "cotton negative check recorded")

# applicability: 0 superseded, all referenced canonical IDs exist
for f in app["findings"]:
    ok(f["gss011_canonical_superseded"] == [], f"{f['overlay_id']} supersedes none (as claimed)")
    for cid in re.findall(r"GSS011-IN-[A-Z]+-\d+", json.dumps(f)):
        ok(cid in canon_ids, f"{f['overlay_id']} referenced canonical {cid} exists")
ok("0 of 104" in app["summary"], "summary states 0 of 104 superseded")

# discrepancy references anywhere in overlay/applicability resolve
blob = json.dumps(ovl) + json.dumps(app)
for d in sorted(set(re.findall(r"D-GSS012-\d+", blob))):
    ok(d in disc_ids, f"referenced discrepancy {d} exists")

# scope guard (deterministic single aggregate check)
try:
    out = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout
    outside = []
    for line in out.splitlines():
        path = line[3:]
        if path.startswith("scientific-library/phenotyping/validation/__pycache__"):
            warnings.append("pre-existing untracked __pycache__ excluded (not GSS-012)")
            continue
        if not path.startswith("scientific-library/seed-standards/missions/gss-012/"):
            outside.append(path)
    ok(not outside, f"changed files outside GSS-012 scope: {outside}")
except Exception as ex:
    warnings.append(f"git scope guard unavailable: {ex}")

print(f"GSS-012 validation: {checks} checks, {len(errors)} failures, {len(warnings)} warnings")
for w in warnings:
    print(f"  WARN {w}")
for e in errors:
    print(f"  FAIL {e}")
print("RESULT:", "PASS (candidate validation only; not regulatory/legal approval)" if not errors else "FAIL")
sys.exit(1 if errors else 0)
