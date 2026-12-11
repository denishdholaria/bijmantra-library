#!/usr/bin/env python3
"""Mission 045 builder/verifier (deterministic, stdlib only for v2/report JSON).

Modes:
  --write-v2   Append additive v2 records (heading 001-005, anthesis 006-010)
               to the wheat 0.1.0 pack, updating manifest/report/locks
               additively. Fails closed if any v1 hash differs from its lock,
               if a v2 file exists with different content, or if a lock entry
               would change. Never rewrites a v1 record.
  (default)    Regenerate MEASUREMENT-COMPLETENESS.json,
               SCIENTIFIC-CORRECTION-REGISTER.json and
               COMPARABILITY-DECISIONS.json from current pack state.

Scientific content is authored from the two originals inspected in Mission 045
(CIMMYT Ch.14, UPOV TG/3/12 Rev. s.8.3; see ORIGINAL-SOURCE-VERIFICATION.md).
Short paraphrases only -- no source text, figures or tables are reproduced.
Access is not redistribution permission; both sources stay licence unverified.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
ROOT = HERE.parents[3]
PACK = PHENO / "crops/wheat/0.1.0"
CIMMYT = "6e500000-0000-4000-8000-000000000001"
UPOV = "6e500000-0000-4000-8000-000000000002"
ACCESS = "2026-12-11"
BASE = "e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81"

LOC_HEADING = (
    "CIMMYT 'Physiological Breeding II' (2012 original; repository dataset v2.1, 2017) "
    "Ch.14 printed pp.72-74,76: p.72 assess every 2-3 days leading to the stage and "
    "10 plants or 50/100 culms per plot, or one whole-plot observation; p.73 stage "
    "assigned at 50% of all culms after GS31, DAE presentation (1 DAE = emergence day); "
    "p.74 GS55 = half spike emerged on 50% of stems, GS59 = base emerged on 50% of spikes "
    "(full heading), whole-plot/same-observer or 50/100 culms; Table 14.1 p.76 GS55/GS59. "
    "UPOV TG/3/12 Rev. (2017-04-05 + 2022-10-25) s.8.3 printed p.22: GS55 1/2 inflorescence "
    "emerged, GS59 emergence completed (individual-stage descriptors; no population rule there)."
)
LOC_ANTHESIS = (
    "CIMMYT 'Physiological Breeding II' (2012 original; repository dataset v2.1, 2017) "
    "Ch.14 printed pp.72-74,76-77: p.72 assess every 2-3 days leading to the stage; "
    "p.73 50% plot-assignment rule and DAE presentation; p.74 GS61 = date 50% of spikes "
    "extruded >=1 anther (first from mid-spike florets), GS65 = 50% of spikes extruded "
    "50% of anthers, anthesis ~3-5 days per spike; Table 14.1 p.76 GS61 start of flowering, "
    "GS65 half complete; p.77 drought/heat troubleshooting. UPOV TG/3/12 Rev. "
    "(2017-04-05 + 2022-10-25) s.8.3 printed p.22: GS60 beginning of anthesis [sic], "
    "GS65 anthesis half-way (individual-stage descriptors; numbering differs from CIMMYT GS61)."
)

FAMILIES = {
    "heading": {
        "files": ["001-trait-heading-gs55.json", "002-method-heading-gs55.json",
                  "003-scale-heading-gs55.json", "004-variable-heading-gs55.json",
                  "005-protocol-heading-gs55.json"],
        "locator": LOC_HEADING,
        "stage_scope": ("Plot-assigned event date in CIMMYT operationalisation; individual-shoot "
                        "descriptor Zadoks GS55 (half spike emerged). Not GS59."),
        "trait_def": (
            "Plot-level heading event (days after emergence, DAE): first observed date on which "
            "at least 50% of all culms in the plot each show at least half of the spike emerged "
            "from the flag-leaf sheath. Individual-shoot Zadoks GS55 describes one shoot with "
            "half the head emerged; this record is the separate plot-assigned date (50% of culms "
            "at or beyond that state). Distinct from GS59 'full heading' (base of spike emerged "
            "on 50% of spikes). Calendar date, emergence date, numerator and denominator must be "
            "retained alongside the DAE value."
        ),
        "method_def": (
            "Repeated plot visits every 2-3 days leading up to heading: either whole-plot visual "
            "assessment by the same observer for all treatments in the trial, or counting-assessment "
            "of 50 or 100 culms per plot; count culms with at least half the spike emerged and all "
            "eligible culms at each visit (CIMMYT Ch.14). Eligibility of sterile/damaged culms is not "
            "specified by the source and remains a per-study decision to be recorded, not assumed."
        ),
        "method_proc": (
            "At each visit (every 2-3 days as heading approaches) assess the plot by the same-observer "
            "whole-plot method or count 50/100 culms; record date, event-positive culms, eligible culms, "
            "observer and sampling method used. The event date is the first visit at >=50% positive."
        ),
        "method_assump": [
            "Source gives whole-plot or 50/100-culm alternatives; which was used, and eligibility/exclusion of sterile or damaged culms, must be recorded per study (unresolved in source).",
            "Interval censoring: with 2-3 day visits the true threshold-crossing lies between visits; the recorded value is a first-observed date, not the exact crossing instant (derived interpretation, not a source formula).",
        ],
        "indiv": "Zadoks GS55: one shoot with 1/2 of head emerged (CIMMYT Table 14.1; UPOV s.8.3).",
        "plot_rule": "CIMMYT Ch.14 p.73-74: plot stage assigned when 50% of all culms are at the stage (after GS31); GS55 event = half-emerged spikes on 50% of stems.",
        "distinct": ["GS59 full heading (base of spike emerged on 50% of spikes)", "GS61 anthesis (different biological event)"],
        "denom": "all culms (stems) in plot after GS31; or assessed subset of 50/100 culms if counting method used -- method used must be recorded",
        "protocol_steps": [
            "Assess every 2-3 days leading up to heading (CIMMYT Ch.14 p.72).",
            "Use one recorded method: same-observer whole-plot visual assessment of all treatments, or 50/100 culms per plot (p.74).",
            "At each visit record calendar date, culms with >=half spike emerged, eligible culms, observer, method used.",
            "Event date = first visit with event-positive >=50% of eligible culms; store DAE (1 DAE = emergence day, p.73) plus calendar and emergence dates.",
            "Record eligibility/exclusions actually applied; do not substitute GS59 or anthesis when heading is missed -- flag interval-censored/missing.",
        ],
        "quality": [
            "Unresolved in source: sterile/damaged culm eligibility, missed-visit handling, scorer agreement -- per-study specification required and must be recorded.",
            "Candidate protocol: not physically independently replicated.",
        ],
    },
    "anthesis": {
        "files": ["006-trait-anthesis-gs61.json", "007-method-anthesis-gs61.json",
                  "008-scale-anthesis-gs61.json", "009-variable-anthesis-gs61.json",
                  "010-protocol-anthesis-gs61.json"],
        "locator": LOC_ANTHESIS,
        "stage_scope": ("Plot-assigned event date in CIMMYT operationalisation; individual-shoot "
                        "descriptor Zadoks GS61 start of flowering (UPOV lists beginning of anthesis "
                        "at GS60). Not GS65."),
        "trait_def": (
            "Plot-level beginning-of-anthesis event (days after emergence, DAE): first observed date "
            "on which at least 50% of spikes have extruded at least one anther (anthers first appear "
            "from florets in the middle of the spike). Individual-shoot GS61 describes start of flowering "
            "on one shoot; this record is the separate plot-assigned date. Distinct from GS65 mid-anthesis "
            "(50% of spikes have extruded 50% of their anthers). Note UPOV s.8.3 numbering: beginning of "
            "anthesis at GS60, so GS61 in this record follows CIMMYT/Zadoks-table usage and must not be "
            "read as UPOV GS61. Calendar date, emergence date, numerator and denominator must be retained."
        ),
        "method_def": (
            "Repeated plot visits every 2-3 days as anthesis approaches: count spikes with at least one "
            "visibly extruded anther and all eligible spikes (CIMMYT Ch.14). Under extreme drought anthesis "
            "may occur before spike emergence (flag sheath may need opening / retrospective dating) and under "
            "heat anthers may not extrude -- flag, do not substitute heading or GS65 (Ch.14 pp.72,77)."
        ),
        "method_proc": (
            "At each visit (every 2-3 days) count spikes with >=1 extruded anther and eligible spikes; "
            "record date, observer and counts. Event date is the first visit at >=50% positive. Whole-plot "
            "or 50/100-culm assessment follows the general Ch.14 sampling advice (p.72)."
        ),
        "method_assump": [
            "Source defines the denominator as spikes; eligibility of sterile/spikeless culms in that denominator is not specified and remains a per-study decision to be recorded.",
            "Drought (anthesis in boot) and heat (no anther extrusion) exceptions are source-stated troubleshooting cases; handling must be flagged per study.",
            "Interval censoring: recorded value is a first-observed date at 2-3 day visits, not the exact crossing instant (derived interpretation).",
        ],
        "indiv": "Individual GS61: start of flowering on a shoot (CIMMYT Table 14.1); UPOV s.8.3 lists beginning of anthesis at GS60, anthesis half-way GS65.",
        "plot_rule": "CIMMYT Ch.14 p.74: GS61 start of anthesis is defined as the date 50% of spikes have extruded at least one anther; p.73 general 50% plot-assignment rule.",
        "distinct": ["GS65 mid-anthesis (50% of spikes extruded 50% of anthers)", "GS55 heading (spike emergence, different biological event)", "UPOV GS60 numbering (same words, different code -- do not merge codes)"],
        "denom": "spikes (source wording, p.74); whole-plot or 50/100-culm sampling per general Ch.14 advice (p.72); eligibility rules must be recorded per study",
        "protocol_steps": [
            "Assess every 2-3 days as anthesis approaches (CIMMYT Ch.14 p.72); record sampling method actually used.",
            "Count spikes with >=1 extruded anther (first from mid-spike florets) and eligible spikes; record date, observer, counts.",
            "Event date = first visit with >=50% of eligible spikes positive; store DAE (1 DAE = emergence day, p.73) plus calendar and emergence dates.",
            "Drought/heat exceptions: flag anthesis-in-boot or non-extrusion; do not substitute heading or GS65 dates.",
            "Record eligibility (incl. sterile/spikeless culms), missed visits and interval censoring; flag missing rather than imputing.",
        ],
        "quality": [
            "Unresolved in source: spike eligibility incl. sterile/spikeless culms, missed-visit handling, scorer agreement -- per-study specification required and must be recorded.",
            "Candidate protocol: not physically independently replicated.",
        ],
    },
}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def v2_filename(v1_name):
    return v1_name[:-5] + "-v2.json"


def make_v2(v1, fam):
    """Build a v2 dict from a v1 record; same stable id/local_code, version 2."""
    out = json.loads(json.dumps(v1))  # deep copy
    out["version"] = 2
    out["predecessor"] = {"id": v1["id"], "version": 1}
    out.pop("superseded_by", None)
    out["source_ids"] = [CIMMYT, UPOV]
    out["provenance"] = {
        "created_by_type": "agent",
        "created_by": "Mission 045 wheat phenology source verification",
        "accessed_date": ACCESS,
        "evidence_locator": fam["locator"],
        "source_release": "CIMMYT 2012 original guide (dataset v2.1, 2017); UPOV TG/3/12 Rev. 2017-04-05 + 2022-10-25",
    }
    out["scope"]["stage"] = fam["stage_scope"]
    sem = {
        "observation_level": "plot_assigned_event_date (distinct from individual-shoot growth-stage state)",
        "individual_stage_descriptor": fam["indiv"],
        "plot_assignment_rule": fam["plot_rule"],
        "distinct_from": fam["distinct"],
        "time_origin": "days after emergence (DAE); CIMMYT p.73: 1 DAE is the day of emergence; calendar date and emergence date retained",
        "numerator_denominator": fam["denom"],
        "mission045_evidence_class": "verified_original (CIMMYT Ch.14 directly inspected 2026-12-11); UPOV s.8.3 corroborates individual descriptors only",
    }
    kind = v1["kind"]
    if kind == "trait":
        out["definition"] = fam["trait_def"]
        out["details"]["semantics_mission045"] = sem
    elif kind == "method":
        out["definition"] = fam["method_def"]
        out["details"]["procedure"] = fam["method_proc"]
        out["details"]["assumptions"] = fam["method_assump"]
        out["details"]["semantics_mission045"] = sem
    elif kind == "scale":
        out["definition"] = (f"Measurement scale for {v1['label'].rsplit(' / ', 1)[0]}. "
                             "Days after recorded emergence (DAE); CIMMYT Ch.14 p.73 convention "
                             "1 DAE = day of emergence, so studies must state their DAE offset "
                             "explicitly and retain calendar/emergence dates. Value is the "
                             "first-observed plot-event date expressed in DAE, not an individual-shoot stage.")
        out["details"]["value_domain"]["description"] = (
            "Days after emergence (DAE), 1 DAE = emergence day per CIMMYT Ch.14 p.73; "
            "minimum 0 retained for compatibility, offset convention must be stated per study")
        out["details"]["semantics_mission045"] = sem
    elif kind == "variable":
        label = v1["label"].rsplit(" / ", 1)[0]
        out["definition"] = f"The wheat observation variable for {label}: " + fam["trait_def"]
        for ref in ("trait_ref", "method_ref", "scale_ref"):
            out["details"][ref]["version"] = 2
        out["details"]["semantics_mission045"] = sem
    elif kind == "protocol":
        out["definition"] = fam["method_def"] + " Plot-assigned event semantics and unresolved eligibility choices are stated in details."
        out["details"]["variable_ref"]["version"] = 2
        out["details"]["sampling"]["denominator_policy"] = fam["denom"] + "; record numerator and denominator at every visit"
        out["details"]["procedure_steps"] = fam["protocol_steps"]
        out["details"]["quality_requirements"] = fam["quality"]
        out["details"]["environment_conditions"] = "Record heat/drought conditions affecting heading/anthesis expression per visit; source troubleshooting cases (Ch.14 pp.72,77) must be flagged, not silently scored."
        out["details"]["semantics_mission045"] = sem
    return out


def check_v1_locks():
    locks = load(PACK / "record-locks.sha256.json")["files"]
    bad = [rel for rel, h in locks.items() if sha256(PACK / rel) != h]
    if bad:
        raise SystemExit(f"FAIL: v1 lock mismatch, refusing: {bad}")
    return locks


def write_v2():
    locks = check_v1_locks()
    manifest = load(PACK / "manifest.json")
    new_files = []
    for fam in FAMILIES.values():
        for name in fam["files"]:
            v1 = load(PACK / "records" / name)
            v2 = make_v2(v1, fam)
            rel = "records/" + v2_filename(name)
            text = dump(v2)
            path = PACK / rel
            if path.exists() and path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"FAIL: existing v2 differs, refusing overwrite: {rel}")
            if not path.exists():
                path.write_text(text, encoding="utf-8")
                print("wrote", rel)
            new_files.append(rel)
            locks[rel] = hashlib.sha256(text.encode()).hexdigest()
    for rel in new_files:
        if rel not in manifest["record_files"]:
            manifest["record_files"].append(rel)
    (PACK / "manifest.json").write_text(dump(manifest), encoding="utf-8")
    (PACK / "record-locks.sha256.json").write_text(
        dump({"algorithm": "sha256", "files": dict(sorted(locks.items()))}), encoding="utf-8")
    report = load(PACK / "report.json")
    report["records_candidate"] = len(manifest["record_files"])
    report.setdefault("unresolved", []).append(
        "Mission 045: v2 GS55/GS61 plot-event clarifications are candidates; sterile/spikeless "
        "eligibility, DAE offset in applications, and UPOV GS60-vs-GS61 numbering need reviewer ruling")
    (PACK / "report.json").write_text(dump(report), encoding="utf-8")
    print(f"pack records now {len(manifest['record_files'])} (was 30)")


def field(state, reason):
    return {"state": state, "reason": reason}


P, M, A, R, U = ("present_with_evidence", "missing", "ambiguous",
                 "requires_expert_review", "unresolved")


def completeness():
    """Before (v1, Mission-037-tool + manual) vs after (v2) per mission s.6 fields."""
    sys.path.insert(0, str(PHENO / "knowledge-operations"))
    import index as kidx  # noqa
    import quality as kq  # noqa
    idx = kidx.build_index()
    out = {"mission": "045", "base_commit": BASE, "branch": "research/wheat-phenology-scientific-corrections-045",
           "method": ("Mission 037 field set extended with mission-045 fields; states: "
                      "present_with_evidence|missing|ambiguous|requires_expert_review|unresolved. "
                      "Unknown stays unknown -- no plausible fill-ins. Tool-037 baseline recomputed live."),
           "source_editions": {
               "CIMMYT": "Physiological Breeding II, 2012 original guide; repository dataset v2.1 (2017), Ch.14 printed pp.72-77",
               "UPOV": "TG/3/12 Rev., 2017-04-05 revised 2022-10-25, s.8.3 printed p.22"},
           "variables": []}
    specs = [
        ("heading-gs55-variable", "Zadoks GS55 plot heading event",
         {"biological_endpoint": (P, "half-spike emergence on a shoot (individual GS55)"),
          "organ": (P, "spike/culm"),
          "developmental_stage": (P, "individual GS55 vs plot-assigned date separated in v2"),
          "time_origin": (P, "DAE, 1 DAE = emergence day (CIMMYT p.73)"),
          "unit": (P, "days after emergence (integer)"),
          "sampling_population": (P, "whole plot same-observer OR 50/100 culms (p.74)"),
          "independent_sampling_unit": (P, "culm within plot; plot is event unit"),
          "numerator_denominator": (P, "culms >=half emerged / all eligible culms (p.74: 50% of stems)"),
          "observation_schedule": (P, "every 2-3 days leading up to stage (p.72)"),
          "scoring_method": (P, "visual counting/assessment"),
          "missingness_exclusions": (U, "sterile/damaged eligibility and missed visits not in source"),
          "instrument": (P, "visual assessment; field tally (no instrument in source)"),
          "source_edition": (P, "CIMMYT 2012 / dataset v2.1 2017"),
          "evidence_locator": (P, "Ch.14 printed pp.72-74,76"),
          "uncertainty": (A, "2-3 day interval censoring of first-observed date"),
          "comparability_restrictions": (P, "not GS59; not anthesis; DAE offset must be stated")}),
        ("anthesis-gs61-variable", "Zadoks GS61 plot beginning-of-anthesis event",
         {"biological_endpoint": (P, "anther extrusion from mid-spike florets (individual GS61 start of flowering)"),
          "organ": (P, "spike (anthers)"),
          "developmental_stage": (P, "individual GS61 vs plot-assigned date separated in v2; UPOV GS60 numbering flagged"),
          "time_origin": (P, "DAE, 1 DAE = emergence day (CIMMYT p.73)"),
          "unit": (P, "days after emergence (integer)"),
          "sampling_population": (P, "spikes in plot; whole-plot or 50/100 culms per general Ch.14 advice p.72"),
          "independent_sampling_unit": (P, "spike within plot; plot is event unit"),
          "numerator_denominator": (P, "spikes with >=1 extruded anther / eligible spikes (p.74)"),
          "observation_schedule": (P, "every 2-3 days as anthesis approaches (p.72)"),
          "scoring_method": (P, "visual counting of extruded anthers"),
          "missingness_exclusions": (U, "sterile/spikeless eligibility, drought-in-boot and heat non-extrusion handling per study"),
          "instrument": (P, "visual assessment; field tally (no instrument in source)"),
          "source_edition": (P, "CIMMYT 2012 / dataset v2.1 2017; UPOV Rev. corroboration for descriptors"),
          "evidence_locator": (P, "Ch.14 printed pp.72-74,76-77; UPOV s.8.3 p.22"),
          "uncertainty": (A, "2-3 day interval censoring; drought/heat expression exceptions"),
          "comparability_restrictions": (P, "not GS65; not heading; not UPOV GS60 code; not maize anthesis")}),
        ("maturity-gs87-variable", "GS87 yellow-peduncle maturity proxy (contextual, retained)",
         {"biological_endpoint": (P, "peduncle yellowing as field proxy for physiological maturity (max grain dry weight)"),
          "organ": (P, "peduncle"),
          "developmental_stage": (P, "GS87 hard dough / physiological maturity proxy (CIMMYT p.75)"),
          "time_origin": (P, "DAE scale in v1; emergence retained in protocol"),
          "unit": (P, "days after emergence (integer)"),
          "sampling_population": (P, "whole plot same-observer or 50/100 culms (p.75) -- not in v1 protocol text"),
          "independent_sampling_unit": (P, "peduncle/culm within plot"),
          "numerator_denominator": (P, "yellow peduncles / eligible peduncles (50% p.75)"),
          "observation_schedule": (A, "general 2-3 day advice p.72; v1 maturity protocol states no interval"),
          "scoring_method": (P, "visual assessment"),
          "missingness_exclusions": (U, "stress senescence vs maturity conflation risk; exclusions unstated"),
          "instrument": (P, "visual assessment (no instrument in source)"),
          "source_edition": (P, "CIMMYT 2012 / dataset v2.1 2017"),
          "evidence_locator": (P, "Ch.14 printed p.75 (v1 locator spans pp.73-75 generically)"),
          "uncertainty": (A, "yellow peduncle is proxy, not measured grain dry-weight plateau"),
          "comparability_restrictions": (P, "proxy date != direct dry-mass maturity measurement")}),
    ]
    # v1 gaps per variable (manual, source-checked): fields the v1 family left absent/ambiguous
    v1_gaps = {
        "heading-gs55-variable": ["sampling_population (50/100 or whole-plot alternative absent; 'prespecify' only)",
                                  "evidence_locator precision (generic Ch.1/14/18 span)",
                                  "individual-vs-plot semantics unstated", "DAE offset convention unstated",
                                  "source_edition absent from records (pack-level only)"],
        "anthesis-gs61-variable": ["mid-spike floret origin absent from trait", "drought/heat exceptions absent from trait/method",
                                   "UPOV GS60 numbering conflict unflagged", "individual-vs-plot semantics unstated",
                                   "evidence_locator precision", "source_edition absent from records"],
        "maturity-gs87-variable": ["observation interval absent", "sampling alternatives absent from protocol",
                                   "evidence_locator precision"],
    }
    for code, title, after_fields in specs:
        entry = idx and kidx.find_by_code(idx, "wheat", code, 1)
        tool = kq.assess_variable(idx, entry)
        has_v2 = any(e["local_code"] == code and e["version"] == 2 for e in idx["records"])
        out["variables"].append({
            "variable_local_code": code, "title": title,
            "indep_sampling_unit_note": "plot is the event/reporting unit; culms/spikes are counted sub-units -- not independent plots",
            "mission037_tool_baseline_v1": {
                "completeness_ratio": tool["completeness_ratio"],
                "missing_fields": tool["missing_fields"],
                "note": ("tool time_origin/missing calls are regex-over-method-text artefacts: "
                         "v1 scale already states DAE; manual assessment below supersedes tool gaps")},
            "v1_gaps_source_checked": v1_gaps[code],
            "after_assessment": ({"version": 2, "fields": {k: field(s, r) for k, (s, r) in after_fields.items()}}
                                 if has_v2 else
                                 {"version": 1, "disposition": "retain_unchanged (contextual)",
                                  "fields": {k: field(s, r) for k, (s, r) in after_fields.items()}}),
        })
    return out


def register():
    rows = []
    def row(code_file, kind, disp, evidence, cls, reason, effect, reviewer, proposed=None):
        v1 = load(PACK / "records" / code_file)
        r = {"record_file": code_file, "id": v1["id"], "version": 1, "kind": kind,
             "local_code": v1["local_code"], "label": v1["label"],
             "current_definition": v1["definition"], "disposition": disp,
             "evidence_classification": cls, "supporting_source": evidence,
             "scientific_reason": reason, "remaining_uncertainty": reviewer[1],
             "expected_effect_on_interpretation": effect,
             "reviewer_required": reviewer[0]}
        if proposed:
            r["proposed_version"] = 2
            r["proposed_definition"] = proposed
            r["proposed_file"] = "records/" + v2_filename(code_file)
        return r

    for name in FAMILIES["heading"]["files"]:
        v2 = load(PACK / "records" / v2_filename(name)) if (PACK / "records" / v2_filename(name)).exists() else None
        rows.append(row(name, load(PACK / "records" / name)["kind"], "propose_new_version",
                        "CIMMYT Ch.14 printed pp.72-74,76; UPOV TG/3/12 Rev. s.8.3 p.22", "verified_original",
                        "Separate individual GS55 descriptor from 50%-of-culms plot-assigned DAE date; state GS59 distinction, sampling alternatives and 2-3 day schedule from source",
                        "Prevents reading a plot event date as an individual-shoot stage; blocks GS55=GS59 pooling",
                        ("wheat phenology terminology reviewer", "sterile/damaged eligibility; DAE offset in applications"),
                        v2["definition"] if v2 else None))
    for name in FAMILIES["anthesis"]["files"]:
        v2 = load(PACK / "records" / v2_filename(name)) if (PACK / "records" / v2_filename(name)).exists() else None
        rows.append(row(name, load(PACK / "records" / name)["kind"], "propose_new_version",
                        "CIMMYT Ch.14 printed pp.72-74,76-77; UPOV TG/3/12 Rev. s.8.3 p.22 (GS60)", "verified_original",
                        "Retain CIMMYT 50%-of-spikes GS61 rule (source-supported) but separate it from individual GS61, add GS65 distinction, mid-spike origin, drought/heat exceptions and UPOV GS60 numbering flag",
                        "GS61 plot date no longer conflatable with individual start-of-flowering, GS65, or UPOV GS60 code",
                        ("wheat phenology reviewer (GS60/GS61 numbering ruling)", "spike eligibility incl. sterile/spikeless culms"),
                        v2["definition"] if v2 else None))
    for name in ["011-trait-maturity-gs87.json", "012-method-maturity-gs87.json", "013-scale-maturity-gs87.json",
                 "014-variable-maturity-gs87.json", "015-protocol-maturity-gs87.json"]:
        rows.append(row(name, load(PACK / "records" / name)["kind"], "clarify_with_original_evidence",
                        "CIMMYT Ch.14 printed p.75 (GS87 proxy) + p.73 50% rule", "verified_original",
                        "v1 semantics already source-consistent (yellow-peduncle proxy, explicitly not dry-weight proof); only locator precision/interval detail is clarifiable -- no semantic defect justifies a new version in this mission",
                        "None on values; reviewer may later commission a locator-only v2",
                        ("wheat phenology reviewer (only if a v2 is commissioned)", "proxy vs dry-mass plateau; stress senescence")))
    return {"mission": "045", "base_commit": BASE,
            "status": "candidate correction proposals -- no scientific approval claimed",
            "versioning_rule_applied": ("v2 reuses stable id/local_code with predecessor v1 because the biological "
                                        "concept (plot-assigned GS55 / GS61 event date) is unchanged; only semantics, "
                                        "locators and sampling precision are clarified. GS59/GS65 are different "
                                        "concepts: no v2 identity reused, no pack record created (see new_concept_proposals)."),
            "dispositions": rows,
            "new_concept_proposals_not_created": [
                {"concept": "Wheat GS59 full heading (plot date: base of spike emerged on 50% of spikes)",
                 "evidence_classification": "verified_original (CIMMYT p.74; UPOV s.8.3 p.22)",
                 "disposition": "requires_expert_review",
                 "reason_not_created": "Different biological endpoint from GS55; creating a full 5-record family needs reviewer commissioning, not a correction mission patch"},
                {"concept": "Wheat GS65 mid-anthesis (plot date: 50% of spikes extruded 50% of anthers)",
                 "evidence_classification": "verified_original (CIMMYT p.74; UPOV s.8.3 p.22)",
                 "disposition": "requires_expert_review",
                 "reason_not_created": "Different biological endpoint from GS61; same commissioning rationale as GS59"},
                {"concept": "Individual-shoot GS55 / GS61 stage observations (per-shoot scored state, no population threshold)",
                 "evidence_classification": "verified_original as descriptors (CIMMYT Table 14.1 p.76; UPOV s.8.3 p.22)",
                 "disposition": "requires_expert_review",
                 "reason_not_created": "Useful future stage-kind records, but not corrections to the existing plot-event variables; do not retrofit onto trait ids 001/006"}],
            "counts": {
                "records_assessed": 15,
                "propose_new_version": sum(1 for r in rows if r["disposition"] == "propose_new_version"),
                "clarify_with_original_evidence": sum(1 for r in rows if r["disposition"] == "clarify_with_original_evidence"),
                "retain_unchanged_semantics_among_clarified": 5}}


def comparability():
    sys.path.insert(0, str(PHENO / "knowledge-operations"))
    import index as kidx
    import comparability as kcomp
    idx = kidx.build_index()
    def cmp(a, b, note):
        try:
            r = kcomp.compare(idx, a, b)
        except Exception as e:  # noqa
            r = {"verdict": "unknown", "reason": f"compare failed: {e}"}
        return {"a_ref": a, "b_ref": b, "verdict": r.get("verdict"),
                "source": r.get("source", "Mission 042 engine"), "conditions": r.get("conditions"),
                "reason": r.get("reason"), "reviewed_equivalent_count": r.get("reviewed_equivalent_count", 0),
                "mission045_note": note}
    pairs = [
        ("wheat:heading-gs55-trait:1", "wheat:anthesis-gs61-trait:1",
         "GS55 heading vs GS61 anthesis: distinct biological endpoints (Mission 020 + CIMMYT p.74)."),
        ("wheat:heading-gs55-variable:1", "wheat:anthesis-gs61-variable:1",
         "Variable-level pair must also never be equivalent."),
        ("wheat:anthesis-gs61-trait:1", "maize:anthesis-50-trait:1",
         "Wheat GS61 vs maize 50% anthesis: contextual only. Different taxon/organ (spike vs tassel), "
         "time origin (DAE vs days after planting), schedule (2-3d vs daily) -- no equivalence authorised."),
        ("wheat:heading-gs55-trait:2", "wheat:anthesis-gs61-trait:2",
         "v2 pair: separation preserved (falls back to semantics/crosswalk, never equivalent)."),
        ("wheat:heading-gs55-variable:2", "wheat:anthesis-gs61-variable:2",
         "v2 variable pair: separation preserved."),
    ]
    out = [cmp(a, b, n) for a, b, n in pairs]
    manual = [
        {"comparison": "GS55 individual descriptor vs GS59 full heading",
         "verdict": "different_endpoint",
         "evidence": "CIMMYT p.74: GS55 half spike on 50% stems vs GS59 base emerged on 50% spikes; UPOV s.8.3 p.22 descriptors differ. No pack records for GS59 exist -- cannot be marked equivalent by any engine path."},
        {"comparison": "GS61 individual descriptor vs GS65 mid-anthesis",
         "verdict": "different_endpoint",
         "evidence": "CIMMYT p.74: GS61 >=1 anther on 50% spikes vs GS65 50% anthers on 50% spikes. No GS65 pack records exist."},
        {"comparison": "individual growth stage vs plot-level 50% threshold date",
         "verdict": "different_observation_level (not equivalent)",
         "evidence": "UPOV s.8.3 p.22 descriptors are per-inflorescence; CIMMYT p.73-74 adds the separate 50%-of-culms/spikes plot-assignment rule. v2 records encode both levels explicitly."},
        {"comparison": "days after sowing (DAS) vs days after emergence (DAE)",
         "verdict": "incompatible_scale",
         "evidence": "CIMMYT p.73: DAS for emergence, DAE for following stages, 1 DAE = emergence day. Different zero; conversion needs both dates, never assumed."},
        {"comparison": "wheat anthesis vs maize reproductive phenology",
         "verdict": "unknown (engine) / contextual only",
         "evidence": "Mission 042 returns unknown for wheat GS61 vs maize anthesis-50 (no crosswalk relation, no signed decision). Maize uses days after planting + daily visits + tassel/plants."},
    ]
    return {"mission": "045", "engine": "Mission 042 comparability.compare (live, read-only)",
            "reviewed_equivalent_count": sum(d["reviewed_equivalent_count"] for d in out),
            "engine_pairs": out, "manual_pairs_source_justified": manual,
            "warning": "No automatic cross-crop equivalence is authorised by this mission."}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-v2", action="store_true")
    args = ap.parse_args()
    if args.write_v2:
        write_v2()
    check_v1_locks()
    (HERE / "MEASUREMENT-COMPLETENESS.json").write_text(dump(completeness()), encoding="utf-8")
    (HERE / "SCIENTIFIC-CORRECTION-REGISTER.json").write_text(dump(register()), encoding="utf-8")
    (HERE / "COMPARABILITY-DECISIONS.json").write_text(dump(comparability()), encoding="utf-8")
    print("regenerated report JSONs; v1 locks OK")


if __name__ == "__main__":
    main()
