#!/usr/bin/env python3
"""BTO-002 research contract tests. All sample laboratory data are synthetic."""
from __future__ import annotations
import copy
import hashlib
import json
import sys
from pathlib import Path
from datetime import datetime
from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parent.parent
CHECKER = FormatChecker()
def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))
def ensure(test, msg):
    if not test:
        raise ValueError(msg)
def validate_schema(obj, name):
    Draft202012Validator(read("schemas/" + name + ".schema.json"),format_checker=CHECKER).validate(obj)
def parse_time(value):
    return datetime.fromisoformat(value.replace("Z","+00:00"))
def index(items, key="id"):
    ids = [item[key] for item in items]
    ensure(len(ids) == len(set(ids)), "duplicate primary key: " + key)
    return {item[key]: item for item in items}
def unique_versions(items):
    seen = set()
    for item in items:
        k = (item["id"],item.get("revision",1))
        ensure(k not in seen, "duplicate id/revision")
        seen.add(k)
def check_ref(pointer, rows, label):
    ensure(pointer["id"] in rows, "unknown " + label)
    ensure(rows[pointer["id"]]["revision"] == pointer["revision"], "invalid revision " + label)

def validate_all(bundle, vocabulary, snapshot):
    for obj, name in ((bundle,"bundle-v0.1"),(vocabulary,"vocabulary-v0.1"),(snapshot,"snapshot-v0.1")):
        validate_schema(obj,name)
    sources = index(vocabulary["sources"])
    variable_map = index(vocabulary["variables"])
    for v in vocabulary["variables"]:
        ensure(v["status"] == "candidate", "unapproved publication")
        ensure(set(v["source_ids"]).issubset(sources), "missing vocabulary source")
        for src in v["source_ids"]:
            ensure(sources[src]["rights_status"] in ("verified","unverified","restricted"),"invalid source rights")
    for s in vocabulary["sources"]:
        ensure(not s["redistribution_allowed"] or (s["rights_status"] == "verified" and bool(s.get("licence_evidence"))), "unverified reuse rights")
    ensure(bundle["provenance"]["source_id"] in sources,"missing bundle provenance")
    campaign = bundle["campaign"]
    factors,recipes,batches,units = (index(bundle[k]) for k in ("factors","recipes","batches","units"))
    biological_sources = index(bundle["biological_sources"])
    assignments = index(bundle["assignments"])
    observations = index(bundle["observations"])
    unique_versions(bundle["factors"]);unique_versions(bundle["recipes"]);unique_versions(bundle["observations"])
    for f in factors.values():
        ensure(f["evidence_source_id"] in sources, "factor source missing")
        if f["kind"] == "categorical":
            ensure(len(f.get("allowed_values",[])) >= 2 and f["unit"] == "1","illegal categorical definition")
        else:
            ensure("minimum" in f and "maximum" in f and f["minimum"] <= f["maximum"],"factor invalid range")
        ensure(set(f.get("incompatible_with",[])).issubset(factors),"unknown factor incompatibility")
    for recipe in recipes.values():
        ensure(recipe["evidence_source_id"] in sources,"missing recipe provenance")
        present = set()
        for level in recipe["levels"]:
            fid = level["factor_id"]
            ensure(fid in factors and fid not in present,"unknown or repeated factor")
            present.add(fid)
            factor = factors[fid]
            ensure(level["unit"] == factor["unit"], "factor unit mismatch; conversion not implicit")
            value = level["value"]
            if factor["kind"] == "categorical":
                ensure(isinstance(value,str) and value in factor["allowed_values"],"illegal categorical level")
            else:
                ensure(isinstance(value,(int,float)) and not isinstance(value,bool),"numeric level needed")
                ensure(factor["minimum"] <= value <= factor["maximum"],"treatment range exceeded")
                if factor["kind"] == "integer":ensure(float(value).is_integer(),"factor must be integer")
        for fid in present:
            ensure(not (set(factors[fid].get("incompatible_with",[])) & present),"prohibited factor combination")
        # Regulator component concentrations must correspond to an explicitly declared setpoint.
        ensure(not recipe["regulators"] or bool(recipe["levels"]),"unbound regulator dose")
    for batch in batches.values():
        check_ref(batch["recipe_ref"],recipes,"batch recipe")
        ensure(len({x["lot_id"] for x in batch["reagent_lots"]}) == len(batch["reagent_lots"]),"duplicate lot in batch")
        recipe = recipes[batch["recipe_ref"]["id"]]
        ensure({x["factor_id"] for x in batch["actual_levels"]} == {x["factor_id"] for x in recipe["levels"]},"batch actual setpoints incomplete")
        for x in batch["actual_levels"]:
            f=factors.get(x["factor_id"])
            ensure(f and x["unit"]==f["unit"],"batch factor unit invalid")
            ensure(f["minimum"]<=x["value"]<=f["maximum"],"actual treatment outside allowed range")
    vessels = {k:u for k,u in units.items() if u["kind"]=="vessel"}
    children = {k:[] for k in vessels}
    for u in units.values():
        ensure(u["batch_id"] in batches and u["biological_source_id"] in biological_sources,"unknown batch or donor source")
        ensure(u["culture_stage"] == campaign["culture_stage"],"culture stage mismatch")
        if u["kind"] == "vessel":
            ensure("parent_vessel_id" not in u and "baseline_eligible_explants" in u,"vessel needs baseline count")
        else:
            parent=u.get("parent_vessel_id")
            ensure(parent in vessels,"missing biological vessel parent")
            p=vessels[parent]
            ensure(u["batch_id"]==p["batch_id"] and u["block_id"]==p["block_id"],"explant lineage inconsistent")
            ensure(u["biological_source_id"]==p["biological_source_id"],"donor lineage mismatch")
            children[parent].append(u["id"])
    for vid,v in vessels.items():
        ensure(len(children[vid]) <= v["baseline_eligible_explants"],"more baseline explants than enrolled")
    ensure(campaign["independent_unit_kind"]=="vessel","pilot vessel independence unresolved; other unit forms blocked")
    assigned=set();replicates=set();control=False
    for a in assignments.values():
        ensure(a["vessel_id"] in vessels,"assignment must target independently randomized vessel")
        key=(a["round_id"],a["vessel_id"])
        ensure(key not in assigned,"duplicate treatment assignment")
        assigned.add(key)
        rkey=(a["round_id"],a["replicate_id"])
        ensure(rkey not in replicates,"replicate ID reused for two units")
        replicates.add(rkey)
        check_ref(a["recipe_ref"],recipes,"assignment recipe")
        v=vessels[a["vessel_id"]]
        ensure(a["block_id"]==v["block_id"],"block mismatch")
        ensure(batches[v["batch_id"]]["recipe_ref"]==a["recipe_ref"],"assigned recipe differs from prepared batch")
        control |= a["role"]=="control"
    ensure(control,"control treatment absent")
    ensure({a["vessel_id"] for a in assignments.values()}==set(vessels),"unassigned vessel")
    check_ref(bundle["objective"]["variable_ref"],variable_map,"objective variable")
    obj=bundle["objective"]
    ensure(obj["experimental_unit"]==campaign["independent_unit_kind"],"objective unit mismatch")
    for o in observations.values():
        ensure(o["provenance"]["source_id"] in sources,"missing measurement provenance")
        ensure(parse_time(o["provenance"]["recorded_at"])>=parse_time(o["observed_at"]),"measurement recorded before observation")
        check_ref(o["variable_ref"],variable_map,"observation variable")
        var=variable_map[o["variable_ref"]["id"]]
        ensure(o["culture_stage"]==var["culture_stage"]==campaign["culture_stage"],"variable/campaign stage mismatch")
        ensure(o["unit"]==var["scale"]["unit"],"observation unit mismatch")
        ensure(o["unit_id"] in units,"unresolved observation unit")
        ensure(o["unit_id"] in vessels,"vessel-level variable must use vessel observation unit for this pilot")
        if o["status"]=="observed":
            ensure("value" in o,"observed value missing")
            ensure("missing_reason" not in o,"observed observation has missing reason")
            if "numerator" in o or "denominator" in o:
                ensure("numerator" in o and "denominator" in o,"incomplete count pair")
                ensure(o["denominator"]>0 and o["numerator"]<=o["denominator"],"invalid numerator/denominator")
                ensure(o["denominator"]<=vessels[o["unit_id"]]["baseline_eligible_explants"],"denominator beyond eligible cohort")
                ensure(abs(o["value"]-o["numerator"]/o["denominator"])<1e-10,"ratio does not match counts")
            if var["scale"]["type"]=="proportion":
                ensure("numerator" in o and "denominator" in o,"proportions require explicit numerator and denominator")
                ensure(0<=o["value"]<=1,"invalid proportion")
        else:
            ensure("value" not in o and "numerator" not in o and "denominator" not in o,"nonobserved row has misleading value")
            ensure("missing_reason" in o,"missing/censoring/contamination reason required")
        if "correction_of" in o:
            ensure("correction_reason" in o, "untraceable correction")
            previous=o["correction_of"];check_ref(previous,observations,"correction")
            ensure(previous["id"]!=o["id"] and observations[previous["id"]]["unit_id"]==o["unit_id"],"invalid correction lineage")
            ensure(o["revision"] > observations[previous["id"]]["revision"],"correction must increase revision")
        else:
            ensure("correction_reason" not in o,"orphan correction reason")
    ensure(snapshot["tenant_id"]==bundle["tenant_id"],"snapshot tenant mismatch")
    check_ref(snapshot["campaign_ref"],{campaign["id"]:campaign},"snapshot campaign")
    check_ref(snapshot["objective_ref"],{obj["id"]:obj},"snapshot objective")
    refs=snapshot["record_refs"]
    keys=[(x["observation_id"],x["revision"]) for x in refs]
    ensure(keys==sorted(keys) and len(keys)==len(set(keys)),"snapshot record refs must be ordered and unique")
    for row in refs:
        ensure(row["observation_id"] in observations,"unknown snapshot observation")
        ensure(observations[row["observation_id"]]["revision"]==row["revision"],"snapshot revision mismatch")
        ensure(parse_time(observations[row["observation_id"]]["observed_at"]) <= parse_time(snapshot["cutoff_at"]),"observation after snapshot cutoff")
    ensure(parse_time(snapshot["frozen_at"]) >= parse_time(snapshot["cutoff_at"]),"snapshot frozen before cutoff")
    frozen=json.dumps([observations[r["observation_id"]] for r in refs],sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode("utf-8")
    ensure(hashlib.sha256(frozen).hexdigest()==snapshot["records_sha256"],"immutable snapshot hash mismatch")
    pinned={(r["id"],r["revision"]) for r in snapshot["source_revision_refs"]}
    ensure((campaign["protocol_ref"]["id"],campaign["protocol_ref"]["revision"]) in pinned,"protocol revision not pinned")
    ensure((obj["variable_ref"]["id"],obj["variable_ref"]["revision"]) in pinned,"variable revision not pinned")
    ensure(set(x["observation_id"] for x in snapshot["exclusion_log"]).isdisjoint(set(x["observation_id"] for x in refs)),"excluded observation also included")
    return len(refs)

def replace_pointer(doc, pointer, value):
    fields = pointer.strip("/").split("/")
    dest = doc
    for name in fields[:-1]:dest = dest[int(name)] if isinstance(dest,list) else dest[name]
    key = int(fields[-1]) if isinstance(dest,list) else fields[-1]
    if value is None:
        if isinstance(dest,list):dest.pop(key)
        else:dest.pop(key,None)
    else:dest[key]=value

def main():
    b=read("fixtures/valid-bundle.json")
    v=read("fixtures/valid-vocabulary.json")
    s=read("fixtures/valid-snapshot.json")
    mutations=read("fixtures/invalid-mutations.json")["cases"]
    good=validate_all(b,v,s)
    for mutation in mutations:
        trio={"bundle":copy.deepcopy(b),"vocabulary":copy.deepcopy(v),"snapshot":copy.deepcopy(s)}
        replace_pointer(trio[mutation["artifact"]],mutation["pointer"],mutation["value"])
        try:validate_all(trio["bundle"],trio["vocabulary"],trio["snapshot"])
        except (ValidationError,ValueError,KeyError,TypeError,AssertionError):continue
        raise AssertionError("invalid mutation accepted: "+mutation["name"])
    print(f"PASS: BTO-002 valid synthetic contract; {good} snapshot rows; {len(mutations)} rejected adversarial mutations")
    print("RESEARCH ONLY: no scientific accuracy, source-rights approval, or production readiness asserted.")
if __name__=="__main__":
    try:main()
    except Exception as e:
        print("FAIL: "+str(e),file=sys.stderr)
        raise
