#!/usr/bin/env python3
"""Mission 018 read-only post-merge integrity checker.

Walks crops/*/*/ packs, verifies manifest closure, unique (id,version),
candidate-only status, source-reference resolution, record-lock sha256,
orphans/symlinks/unsafe paths; inventories GSS (JSON parse only) and BTO.
Writes only the JSON given by --out. Never modifies library content.
Exit 0 = no defects; 1 = defects found.
"""
import argparse, hashlib, json, pathlib, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[3]  # scientific-library/
REPO = ROOT.parent

def load(p):
    return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))

def sha256(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out"); a = ap.parse_args()
    defects, packs = [], []
    seen_ids, seen_pack_ids = {}, {}
    tot_rec = tot_src = 0
    crops = ROOT / "phenotyping" / "crops"
    for mpath in sorted(crops.glob("*/*/manifest.json")):
        packdir = mpath.parent; m = load(mpath)
        recs, srcs = m.get("record_files", []), m.get("source_files", [])
        tot_rec += len(recs); tot_src += len(srcs)
        entry = {"pack_dir": str(packdir.relative_to(REPO)), "pack_id": m.get("pack_id"),
                 "status": m.get("status"), "version": m.get("version"),
                 "crop": m.get("crop"), "records": len(recs), "sources": len(srcs),
                 "record_versions": {}, "lock_verified": 0, "lock_total": 0}
        if m.get("pack_id") in seen_pack_ids: defects.append(f"duplicate pack_id {m.get('pack_id')}")
        seen_pack_ids[m.get("pack_id")] = str(mpath)
        if m.get("status") != "candidate": defects.append(f"{packdir}: pack status != candidate ({m.get('status')})")
        # closure / orphans / symlinks / unsafe
        listed = set(recs) | set(srcs)
        for sub in ("records", "sources"):
            d = packdir / sub
            if d.is_dir():
                for f in sorted(d.glob("*.json")):
                    rel = f"{sub}/{f.name}"
                    if f.is_symlink(): defects.append(f"{packdir}: symlink {rel}")
                    if rel not in listed: defects.append(f"{packdir}: orphan JSON not in manifest: {rel}")
        src_ids = set()
        for f in srcs:
            if f.startswith("/") or ".." in pathlib.PurePosixPath(f).parts: defects.append(f"{packdir}: unsafe source path {f}"); continue
            p = packdir / f
            if not p.exists(): defects.append(f"{packdir}: missing source file {f}"); continue
            s = load(p); sid = s.get("id")
            if sid in src_ids: defects.append(f"{packdir}: duplicate source id {sid}")
            src_ids.add(sid)
        vers = Counter()
        for f in recs:
            if f.startswith("/") or ".." in pathlib.PurePosixPath(f).parts: defects.append(f"{packdir}: unsafe record path {f}"); continue
            p = packdir / f
            if not p.exists(): defects.append(f"{packdir}: missing record file {f}"); continue
            r = load(p); key = (r.get("id"), r.get("version")); vers[str(r.get("version"))] += 1
            if key in seen_ids: defects.append(f"duplicate (id,version) {key} in {packdir} and {seen_ids[key]}")
            seen_ids[key] = str(packdir / f)
            if r.get("status") != "candidate": defects.append(f"{p}: record status != candidate ({r.get('status')})")
            for sid in r.get("source_ids", []) or []:
                if sid not in src_ids: defects.append(f"{p}: unresolved source_id {sid}")
        entry["record_versions"] = dict(sorted(vers.items()))
        # locks
        lockp = packdir / "record-locks.sha256.json"
        if not lockp.exists(): defects.append(f"{packdir}: missing record-locks.sha256.json")
        else:
            files = load(lockp).get("files", {}); entry["lock_total"] = len(files)
            for rel, h in files.items():
                p = packdir / rel
                if not p.exists(): defects.append(f"{packdir}: lock entry missing file {rel}")
                elif sha256(p) != h: defects.append(f"{packdir}: LOCK MISMATCH {rel}")
                else: entry["lock_verified"] += 1
            unlisted = [f for f in recs if f not in files]
            if unlisted: defects.append(f"{packdir}: records without lock: {unlisted[:3]} (n={len(unlisted)})")
        packs.append(entry)
    # GSS structural (no dedicated validator exists)
    gss = ROOT / "seed-standards"; gss_json = sorted(gss.rglob("*.json")); gss_bad = []
    for p in gss_json:
        try: load(p)
        except Exception as e: gss_bad.append(f"{p.relative_to(REPO)}: {e}")
    gss_py = sorted(gss.rglob("*.py"))
    # BTO inventory
    bto = ROOT / "bayesian-optimisation"
    result = {"packs": packs, "total_records_manifest": tot_rec, "total_sources_manifest": tot_src,
              "unique_id_version": len(seen_ids), "unique_pack_ids": len(seen_pack_ids),
              "gss": {"json_files": len(gss_json), "json_parse_failures": gss_bad,
                      "python_validators_under_seed_standards": [str(p.relative_to(REPO)) for p in gss_py],
                      "total_files": sum(1 for p in gss.rglob("*") if p.is_file())},
              "bto_test_files": sorted(str(p.relative_to(REPO)) for p in (bto / "tests").glob("test_*.py")) if (bto / "tests").exists() else [],
              "defects": defects, "defect_count": len(defects)}
    txt = json.dumps(result, indent=2, sort_keys=True)
    if a.out: pathlib.Path(a.out).write_text(txt + "\n", encoding="utf-8")
    print(txt)
    return 1 if defects else 0

if __name__ == "__main__":
    sys.exit(main())
