#!/usr/bin/env python3
"""Wave 4 Batch B: verify every source URL in the 27 new packs (HEAD requests).

Writes SOURCE-VERIFICATION.json. Network-dependent; results are a dated
observation (2026-12-12), not a permanent guarantee. Rights status untouched.
"""
from __future__ import annotations

import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
OUT = PHENO / "reports/pack-hardening-wave4/SOURCE-VERIFICATION.json"
NEW27 = ["cowpea", "lentil", "mungbean", "faba-bean", "bambara-groundnut", "common-bean",
         "barley", "oat", "sweetpotato", "potato", "yam", "cassava", "apple", "blueberry",
         "strawberry", "banana", "grape", "brachiaria", "sainfoin", "castor", "sunflower",
         "sugar-beet", "sugar-kelp", "quinoa", "red-clover", "coconut", "woody-plant"]


def check(url):
    r = subprocess.run(["curl", "-sIL", "-A", "Mozilla/5.0", "--max-time", "20",
                        "-o", "/dev/null", "-w", "%{http_code} %{url_effective}", url],
                       capture_output=True, text=True)
    out = r.stdout.strip()
    code = out.split()[0] if out else "ERR"
    return code, (out.split(None, 1)[1] if len(out.split(None, 1)) > 1 else "")


def main():
    rows = []
    for pack in NEW27:
        man = json.loads((PHENO / "crops" / pack / "0.1.0/manifest.json").read_text(encoding="utf-8"))
        for rel in man["source_files"]:
            s = json.loads((PHENO / "crops" / pack / "0.1.0" / rel).read_text(encoding="utf-8"))
            code, final = check(s["url"])
            rows.append({"pack": pack, "source_id": s["id"], "title": s["title"], "url": s["url"],
                         "http_status": code, "final_url": final,
                         "resolves": code.startswith("2"),
                         "licence_status": s.get("licence_status")})
            print(pack, code, s["url"][:80])
    out = {"mission": "PACK-HARDEN-001-batch-B", "checked_at": "2026-12-12",
           "sources_checked": len(rows), "resolving": sum(1 for r in rows if r["resolves"]),
           "rows": rows}
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("resolving", out["resolving"], "/", len(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
