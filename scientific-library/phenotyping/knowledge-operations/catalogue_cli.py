#!/usr/bin/env python3
"""Mission 035-044 unified read-only candidate catalogue CLI.

Examples:
  python catalogue_cli.py list-crops
  python catalogue_cli.py search --crop wheat --text flowering
  python catalogue_cli.py show --id <uuid> --version 1
  python catalogue_cli.py sources --id <uuid> --version 1
  python catalogue_cli.py trace --id <uuid> --version 1
  python catalogue_cli.py completeness --crop wheat
  python catalogue_cli.py compare --a '<id>:1' --b '<id>:1'          (M042)
  python catalogue_cli.py export --crop wheat --out out.json        (M043)
All output is CANDIDATE research metadata. No scientific approval is implied.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import index as idx  # noqa: E402
import evidence as ev  # noqa: E402
import quality as ql  # noqa: E402

def _emit(obj, fmt):
    if fmt == "text" and isinstance(obj, dict) and "records" in obj:
        for e in obj["records"]:
            print(f"{e['crop']:16s} {e['kind']:10s} v{e['version']} {e['local_code']} | {e['label']}")
        print(f"({len(obj['records'])} records; CANDIDATE — not approved standards)")
    else:
        print(json.dumps(obj, indent=1, sort_keys=True))

def main(argv=None):
    ap = argparse.ArgumentParser(prog="catalogue_cli")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list-crops")
    s = sub.add_parser("search"); s.add_argument("--text"); s.add_argument("--crop"); s.add_argument("--kind"); s.add_argument("--format", default="json")
    for name in ("show", "record", "sources", "trace"):
        p = sub.add_parser(name); p.add_argument("--id", required=True); p.add_argument("--version", type=int, default=1)
    c = sub.add_parser("completeness"); c.add_argument("--crop"); c.add_argument("--format", default="json")
    sub.add_parser("fingerprint")
    cmp_ = sub.add_parser("compare"); cmp_.add_argument("--a", required=True); cmp_.add_argument("--b", required=True)
    ex = sub.add_parser("export"); ex.add_argument("--crop"); ex.add_argument("--kind"); ex.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    try:
        index = idx.build_index()
        if a.cmd == "list-crops":
            _emit({"packs": index["packs"], "counts": index["counts"], "fingerprint": index["fingerprint"]}, "json")
        elif a.cmd == "search":
            hits = idx.search(index, text=a.text, crop=a.crop, kind=a.kind)
            _emit({"query": {"text": a.text, "crop": a.crop, "kind": a.kind}, "count": len(hits), "records": hits}, a.format)
        elif a.cmd in ("show", "record"):
            _emit(idx.find(index, a.id, a.version), "json")
        elif a.cmd == "sources":
            e = idx.find(index, a.id, a.version)
            _emit({"record": [e["id"], e["version"]], "sources": ev.resolve_sources(index, e)}, "json")
        elif a.cmd == "trace":
            _emit(ev.trace(index, a.id, a.version), "json")
        elif a.cmd == "completeness":
            rep = ql.assess_all(index)
            if a.crop: rep["by_crop"] = {a.crop: rep["by_crop"].get(a.crop)}
            _emit(rep if a.format == "json" else {"by_crop": rep["by_crop"], "variables_assessed": rep["variables_assessed"]}, a.format)
        elif a.cmd == "fingerprint":
            print(index["fingerprint"])
        elif a.cmd == "compare":
            import comparability as comp
            _emit(comp.compare(index, a.a, a.b), "json")
        elif a.cmd == "export":
            import catalogue as cat
            payload = cat.export_catalogue(index, crop=a.crop, kind=a.kind)
            Path(a.out).write_text(json.dumps(payload, indent=1, sort_keys=True) + "\n")
            print(f"exported {payload['counts']['entries']} entries -> {a.out} (CANDIDATE catalogue)")
        return 0
    except Exception as exc:  # fail closed with explicit code
        print(json.dumps({"error": str(exc), "candidate_warning": "no result produced"}), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
