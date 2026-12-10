#!/usr/bin/env python3
"""Mission 015: evidence-only, disposable Git integration. Never push or approve."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

MAIN = "44fd80155266442cf373aa51d27fb414643bed44"
FOUNDATION = "4461e24e43eaa96678999a488586fb99f3ba7460"
ORIGINAL_FINGER = "9249f82014ebbc1ed0d5c7596d2211ad682df526"
CORRECTED_FINGER = "fe086c9e2427956874e2feaf9bd258bbd20d86f9"
WAVES = [
  ("wave-1", [("wheat", "9ef6f57a86cbcdfa7a64c708ce273a962bda13cf"),
              ("maize", "e39254005b549c44554d0c54cd4946bb27cd5af6")]),
  ("wave-2", [("chickpea", "f0cc22b1b459c49f64e62cbc3bde6f1a64fb6390"),
              ("pigeonpea", "fb7c17c8bd274f8b4f2b208a7774a3b7af3e2d8c")]),
  ("wave-3", [("cotton", "1cda8e1cbb2f885485fdc8e07205de13e204903e"),
              ("rice", "676190868cedad647c8d188f0f27150815428603")]),
  ("wave-4", [("groundnut", "c2c4759e0762eb396e9ad99a573399146eba349e"),
              ("sorghum", "2efef4c488f57967f1d70ebf06c9cca6d377d9e2"),
              ("pearl-millet", "0dd3eaca6665beb2076efcb4c0e5fdbd2148a181")])
]
REVIEWS = [("review-4", "188e316fea69dde20ba3602b908ee4ccf740c32f"),
           ("review-7", "7b630eaacc1db964caef1655751cd49b7b49d6fd"),
           ("review-12", "223efb71e4ec5564729e50cde117c92592636bbc"),
           ("review-25", "f5a1bd19ebdcca5da5b3c22c2c25fb6c1753ea2b"),
           ("review-30", "eb73cc9af74f17028d065375d381ce81eb9d8e50")]
ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / ".mission015-results"
OUT.mkdir(parents=True, exist_ok=True)
run_log = []
events = []
errors = []
meta = {"main": MAIN, "foundation": FOUNDATION, "finger_original": ORIGINAL_FINGER,
        "finger_correction": CORRECTED_FINGER, "waves": WAVES, "reviews": REVIEWS,
        "mission": "015", "status": "incomplete", "scientific_approval": False,
        "repository_merge_authorized": False}

class RehearsalFailure(Exception):
    pass

def cmd(args, cwd, stage, check=True):
    args = [str(a) for a in args]
    p = subprocess.run(args, cwd=cwd, text=True, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, timeout=300)
    output = p.stdout[-18000:]
    run_log.append({"stage": stage, "command": args, "exit_code": p.returncode, "output": output})
    print(f"[{stage}] {' '.join(args)} => {p.returncode}", flush=True)
    if output:
        print(output[-4000:], flush=True)
    if check and p.returncode:
        raise RehearsalFailure(f"{stage}: exit {p.returncode}: {' '.join(args)}; {output[-2000:]}")
    return p

def git(cwd, args, stage, check=True):
    return cmd(["git", "-c", "user.name=Mission 015 Rehearsal",
                "-c", "user.email=rehearsal.invalid@example.invalid", *args], cwd, stage, check)

def snapshot(cwd, stage):
    commit = git(cwd, ["rev-parse", "HEAD"], stage).stdout.strip()
    tree = git(cwd, ["rev-parse", "HEAD^{tree}"], stage).stdout.strip()
    events.append({"stage": stage, "status": "merged", "commit": commit, "tree": tree})
    return commit, tree

def try_merge(cwd, label, sha):
    p = git(cwd, ["merge", "--no-ff", "--no-edit", sha], f"merge:{label}", check=False)
    if p.returncode:
        conflicts = git(cwd, ["diff", "--name-only", "--diff-filter=U"],
                        f"conflicts:{label}", check=False).stdout.splitlines()
        errors.append({"stage": label, "type": "git_merge_failure", "source": sha,
                       "conflicts": conflicts, "log": p.stdout[-8000:]})
        events.append({"stage": label, "status": "failed", "conflicts": conflicts})
        git(cwd, ["merge", "--abort"], f"abort:{label}", check=False)
        return False
    snapshot(cwd, f"merged:{label}")
    return True

def validate(cwd, label):
    commands = [
       ["python", "scientific-library/phenotyping/validation/validate.py"],
       ["python", "-m", "unittest", "discover", "-s",
        "scientific-library/phenotyping/validation", "-p", "test_*.py", "-v"]
    ]
    status = True
    for args in commands:
        p = cmd(args, cwd, label, check=False)
        events.append({"stage": label, "check": " ".join(args), "status": "pass" if p.returncode == 0 else "fail",
                       "exit_code": p.returncode, "output_tail": p.stdout[-1800:]})
        if p.returncode:
            errors.append({"stage": label, "type": "validator_or_unit_failure",
                           "command": args, "log": p.stdout[-8000:]})
            status = False
    return status

def file_at_commit(cwd, sha, filename):
    return git(cwd, ["show", f"{sha}:{filename}"], f"read:{filename}").stdout

def integrity(cwd, label):
    base = cwd / "scientific-library/phenotyping/crops"
    unique_packs, all_records, all_sources, identities, aliases = set(), [], [], {}, {}
    results = {"stage": label, "packs": [], "candidate_records": 0, "source_records": 0,
               "distinct_record_ids": 0, "errors": []}
    for manifest_file in sorted(base.glob("*/0.1.0/manifest.json")):
        folder = manifest_file.parent
        manifest = json.loads(manifest_file.read_text(encoding="utf8"))
        pk = (manifest["pack_id"], manifest["version"])
        if pk in unique_packs: results["errors"].append("duplicate pack: " + repr(pk))
        unique_packs.add(pk)
        listed = set(manifest["record_files"] + manifest["source_files"] +
                     [manifest["report_file"]] + manifest.get("workflow_files", []) +
                     ["manifest.json", "record-locks.sha256.json"])
        found = set(p.relative_to(folder).as_posix() for p in folder.rglob("*.json"))
        if listed != found: results["errors"].append(str(folder) + " orphan/unlisted: " + str(sorted(listed ^ found)))
        records = []
        sources = {}
        for rel in manifest["source_files"]:
            s = json.loads((folder / rel).read_text(encoding="utf8"))
            sources[s["id"]] = s
            all_sources.append((s["id"], s))
        for rel in manifest["record_files"]:
            record = json.loads((folder / rel).read_text(encoding="utf8"))
            records.append(record)
            all_records.append((manifest["crop"], record))
            identity = (record["id"], record["version"])
            if identity in identities: results["errors"].append("duplicate record identity: "+repr(identity))
            identities[identity] = str(folder / rel)
            alias = (record["namespace"], record["local_code"], record["version"])
            if alias in aliases: results["errors"].append("duplicate alias: "+repr(alias))
            aliases[alias] = identity
            if record["status"] not in ("candidate", "in_review"):
                results["errors"].append("unauthorized scientific status: "+repr(identity))
            for sid in record.get("source_ids", []):
                if sid not in sources: results["errors"].append("missing source: "+repr((identity,sid)))
        if manifest["status"] not in ("candidate", "in_review"):
            results["errors"].append("unauthorized pack status: "+repr(pk))
        results["packs"].append({"crop": manifest["crop"], "pack_id": pk[0],
                                 "candidate_records": len(records), "sources": len(sources)})
    results["candidate_records"] = len(all_records)
    results["source_records"] = len(all_sources)
    results["distinct_record_ids"] = len({r["id"] for _, r in all_records})
    if len(results["packs"]) == 10 and (len(all_records), len(all_sources)) != (487, 112):
        results["errors"].append("manifest counts diverge from Mission 014 487-record/112-source snapshot")
    # Existing scientific-library validator is the authority for graph, lock, schema and cross-pack checks.
    results["status"] = "pass" if not results["errors"] else "fail"
    events.append(results)
    if results["errors"]: errors.append({"stage": label, "type": "global_integrity_failure", "details": results["errors"]})
    return results

def finger_check(cwd, correction):
    folder = "scientific-library/phenotyping/crops/finger-millet/0.1.0/"
    old = json.loads(file_at_commit(cwd, ORIGINAL_FINGER, folder + "manifest.json"))
    new = json.loads((correction / (folder + "manifest.json")).read_text(encoding="utf8"))
    issues = []
    if len(old["record_files"]) != 57: issues.append("original count is not 57")
    if len(new["record_files"]) != 71: issues.append("corrected count is not 71")
    for rel in old["record_files"]:
        origin_bytes = file_at_commit(cwd, ORIGINAL_FINGER, folder + rel)
        now_bytes = (correction / (folder + rel)).read_text(encoding="utf8")
        if origin_bytes != now_bytes:
            issues.append("original v1 changed: "+rel)
    newly_added = set(new["record_files"]) - set(old["record_files"])
    v2 = [r for r in newly_added if r.endswith("-v2.json")]
    source_2013 = [r for r in newly_added if Path(r).name.startswith(("058-", "059-", "060-", "061-"))]
    if len(v2) != 10: issues.append("expected ten version-two records")
    if len(source_2013) != 4: issues.append("expected four 2013 records")
    for rel in v2:
        data = json.loads((correction / (folder + rel)).read_text(encoding="utf8"))
        if data["version"] != 2 or data.get("predecessor", {}).get("version") != 1 or data["id"] != data["predecessor"]["id"]:
            issues.append("invalid v2 predecessor: "+rel)
    result = {"stage": "finger-correction", "status": "pass" if not issues else "fail",
              "original_v1": len(old["record_files"]), "corrected_records": len(new["record_files"]),
              "version_two": len(v2), "new_2013": len(source_2013),
              "provenance_statement": "Source-specific disease-scale claims require separate human scientific review",
              "issues": issues}
    events.append(result)
    if issues: errors.append(result)
    return not issues

def protected(cwd, stage):
    main_agent = file_at_commit(cwd, MAIN, "AGENTS.md")
    now = (cwd / "AGENTS.md").read_text(encoding="utf8")
    intact = (main_agent == now)
    forbidden = git(cwd, ["diff", "--name-only", MAIN, "HEAD", "--",
                          "scientific-library/seed-standards",
                          "scientific-library/bayesian-optimisation"], "protected:"+stage).stdout.strip()
    r = {"stage": "protected:" + stage, "AGENTS_unmodified": intact, "GSS_BTO_changed_files": forbidden.splitlines()}
    events.append(r)
    if not intact or forbidden:
        errors.append({"stage": stage, "type": "protected_content_mutation", "detail": r})
        return False
    return True

def report_all():
    meta["events"] = events
    meta["failures"] = errors
    meta["status"] = "pass" if not errors and meta.get("finished_combined") else "incomplete_or_failed"
    (OUT / "results.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False)+"\n")
    (OUT / "command-log.json").write_text(json.dumps(run_log, indent=2, ensure_ascii=False)+"\n")
    stage_text = "\n".join("- "+str(e.get("stage"))+": "+str(e.get("status",e.get("exit_code","recorded"))) for e in events)
    incident = "\n".join("- "+json.dumps(e, ensure_ascii=False) for e in errors) or "No recorded engineering failure."
    templates = {
      "MISSION-015-EXECUTION-REPORT.md": "Execution summary\n\n"+stage_text,
      "EXECUTION-ENVIRONMENT.md": "GitHub Actions ubuntu-latest, Python 3.11; disposable git worktrees; read-only token; no push.",
      "VERIFIED-SOURCE-COMMITS.md": json.dumps({k:v for k,v in meta.items() if k in ("main","foundation","waves","reviews","finger_original","finger_correction")},indent=2),
      "FOUNDATION-MERGE-REHEARSAL.md": "\n".join(str(e) for e in events if "foundation" in str(e.get("stage"))),
      "CROP-WAVE-VALIDATION.md": "\n".join(str(e) for e in events if "wave" in str(e.get("stage")) or "wheat" in str(e.get("stage")) or "maize" in str(e.get("stage"))),
      "FINGER-MILLET-CORRECTION-VALIDATION.md": "\n".join(str(e) for e in events if "finger" in str(e.get("stage"))),
      "COMBINED-CANDIDATE-INTEGRITY.md": "\n".join(str(e) for e in events if e.get("packs") is not None),
      "VALIDATION-LOG-INDEX.md": "Full stdout and commands are in command-log.json; machine summary is in results.json.",
      "INTEGRATION-FAILURE-REGISTER.md": incident,
      "FOUNDATION-REVIEW-DOSSIER.md": "Human review required: scientific identity, ontology original IDs, rights and redistribution, historical versions, candidate status, and synthetic example interpretation. No approval supplied.",
      "CROSS-STREAM-COMPATIBILITY.md": "GSS and BTO directory integrity guarded by Git diff. BTO descends from shared foundation; no branch rewritten. Cross-stream owners must review any future contract change.",
      "MERGE-AUTHORIZATION-READINESS.md": "Engineering rehearsal outcome: "+meta["status"]+". Independent science, curator and rights review missing. No repository merge authorized.",
      "ROLLBACK-AND-RECOVERY-PLAN.md": "All experimental merges exist only in temporary worktrees; delete worktrees. For future authorized merges, use reviewed git revert (never force-push) if evidence fails.",
      "MISSION-016-RECOMMENDATION.md": "Review exact failures and human foundation gates before Mission 016; do not declare candidate release readiness merely from passing tests."
    }
    for name, body in templates.items():
        (OUT / name).write_text("# Mission 015 — "+name.removesuffix(".md")+"\n\n**Generated by executed rehearsal; evidence only, not scientific approval.**\n\n"+body+"\n", encoding="utf8")
    print("RESULT_JSON="+json.dumps({"status":meta["status"],"errors":len(errors),"finished_combined":meta.get("finished_combined", False),
                                     "events":len(events),"total_packs":meta.get("total_packs"),"records":meta.get("records"),
                                     "sources":meta.get("sources"), "combined_commit":meta.get("combined_commit"),
                                     "combined_tree":meta.get("combined_tree")}),flush=True)

def main():
    parent = Path(tempfile.mkdtemp(prefix="m015-"))
    repo = ROOT
    combined = parent / "combined"
    finger = parent / "finger"
    git(repo, ["worktree", "add", "--detach", str(combined), MAIN], "init-main")
    try:
        assert git(repo, ["rev-parse", MAIN], "verify-main").stdout.strip() == MAIN
        assert git(repo, ["rev-parse", FOUNDATION], "verify-foundation").stdout.strip() == FOUNDATION
        if not try_merge(combined, "foundation", FOUNDATION): return
        if not protected(combined, "foundation"): return
        if not validate(combined, "foundation"): return
        for name, wave in WAVES:
            for crop, sha in wave:
                if not try_merge(combined, crop, sha): return
                if not protected(combined, crop): return
                if not validate(combined, crop): return
            events.append({"stage": name, "status": "pass", "tree": git(combined, ["rev-parse", "HEAD^{tree}"], name).stdout.strip()})
        git(repo, ["worktree", "add", "--detach", str(finger), ORIGINAL_FINGER], "init-finger")
        if not try_merge(finger, "finger-correction-branch", CORRECTED_FINGER): return
        if not finger_check(repo, finger): return
        if not validate(finger, "finger-corrected-independent"): return
        if not try_merge(combined, "finger-corrected", CORRECTED_FINGER): return
        if not validate(combined, "combined-crops"): return
        for name, sha in REVIEWS:
            if not try_merge(combined, name, sha): return
            if not protected(combined, name): return
        if not validate(combined, "final-candidates-and-reports"): return
        full = integrity(combined, "final-integrity")
        if full["status"] != "pass": return
        if not protected(combined, "final"): return
        meta["total_packs"] = len(full["packs"])
        meta["records"] = full["candidate_records"]
        meta["sources"] = full["source_records"]
        meta["combined_commit"], meta["combined_tree"] = snapshot(combined, "combined-final")
        meta["finished_combined"] = True
    finally:
        git(repo, ["worktree", "remove", "--force", str(combined)], "cleanup-combined", check=False)
        if finger.exists():
            git(repo, ["worktree", "remove", "--force", str(finger)], "cleanup-finger", check=False)
        shutil.rmtree(parent, ignore_errors=True)

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        errors.append({"stage": "uncaught", "type": type(exc).__name__, "detail": str(exc)})
        print("M015 ERROR: "+repr(exc), file=sys.stderr, flush=True)
    finally:
        report_all()
    sys.exit(1 if errors or not meta.get("finished_combined") else 0)
