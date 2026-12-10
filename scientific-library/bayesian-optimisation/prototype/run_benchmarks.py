"""Run synthetic BTO-003 benchmarks and emit machine-readable reproducibility record."""
import json
from pathlib import Path
from bto003 import benchmark,Domain,manifest,load_validated_bto002

def main():
    adaptation=load_validated_bto002()
    results=[r for kind in ("branin","constrained-bowl")
             for seed in (11,23,37) for r in benchmark(seed=seed,kind=kind,steps=5,initial=6)]
    report=manifest(11,Domain(("x0","x1"),(0.,0.),(1.,1.)),results)
    report["bto002_snapshot"]={k:adaptation[k] for k in ("snapshot_id","snapshot_revision","source_digest_profile","source_records_sha256","ready_for_gp")}
    Path("bto003-results.json").write_text(json.dumps(report,sort_keys=True,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print("BENCHMARK PASS:",len(results),"synthetic policy-runs; BTO-002 fixture is not model-ready")

if __name__=="__main__":main()
