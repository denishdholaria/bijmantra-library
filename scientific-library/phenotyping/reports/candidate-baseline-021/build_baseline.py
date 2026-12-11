#!/usr/bin/env python3
"""Mission 021: build CANDIDATE-BASELINE-PROPOSAL.json from the actual tree.
Read-only over crops; writes only the proposal JSON here. No tag/release."""
import hashlib, json, pathlib
HERE = pathlib.Path(__file__).parent; REPO = HERE.parents[3]
CROPS = REPO / "scientific-library/phenotyping/crops"
packs, tot_r, tot_s = [], 0, 0
for mpath in sorted(CROPS.glob("*/*/manifest.json")):
    m = json.loads(mpath.read_text()); locks = json.loads((mpath.parent/"record-locks.sha256.json").read_text())
    tot_r += len(m["record_files"]); tot_s += len(m["source_files"])
    packs.append(dict(crop=mpath.parent.parent.name, pack_id=m["pack_id"], version=m["version"],
        manifest_sha256=hashlib.sha256(mpath.read_bytes()).hexdigest(),
        records=len(m["record_files"]), sources=len(m["source_files"]), locks=len(locks["files"]),
        admitted_to_repository=True,           # fact: merged on main (PRs #1-#34 history)
        rights_reviewed=False,                 # M019: 112/112 unverified
        scientifically_reviewed=False,         # M019: 15 not_requested + 2 blocked
        unresolved=True,
        quarantine_recommended="figures/diagrams and any reproduced scoring tables only (M019 rights row)"))
out = dict(mission="021", proposal="Candidate Research Baseline 0.1.0 (PROPOSAL ONLY)",
  banner="Research candidates; not approved scientific standards; no production ingestion.",
  input_main_commit="8259a47ceeddcd8b79dc4f41644a4c960d8be255",
  input_tree="8ea01a34de7182f3026da3516f454f5d5ce928a8",
  totals=dict(packs=len(packs), records=tot_r, sources=tot_s),
  packs=packs,
  reproduction=["git checkout 8259a47ceeddcd8b79dc4f41644a4c960d8be255",
                "python -m pip install -r scientific-library/phenotyping/validation/requirements.txt",
                "python scientific-library/phenotyping/validation/validate.py",
                "python -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py' -v"],
  rollback="No baseline exists to roll back (no tag made). To abandon this proposal: close the draft PR; main unchanged. Record corrections require new (id,version) + review, never lock edits in place.",
  release_gate="BLOCKED_HUMAN_REVIEW: requires (1) terminology curator alias table, (2) per-source rights steward decisions (112), (3) crop-specialist reviews (M019 R1-R7), (4) explicit owner authorization. No tag/release created by M021.")
(HERE/"CANDIDATE-BASELINE-PROPOSAL.json").write_text(json.dumps(out, indent=1, sort_keys=True)+"\n")
print(f"WROTE proposal packs={len(packs)} records={tot_r} sources={tot_s}")
