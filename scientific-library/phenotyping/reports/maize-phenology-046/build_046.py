#!/usr/bin/env python3
"""Mission 046 builder/verifier (deterministic).

--write-v2: append additive v2 records for maize anthesis (001-005), silking
(006-010), ASI (011-015) and derivation 056 to the maize 0.1.0 pack, updating
manifest/report/locks additively. Fails closed on any v1 lock mismatch or
divergent pre-existing v2. Never rewrites a v1 record.

Default: regenerate MEASUREMENT-COMPLETENESS.json,
SCIENTIFIC-CORRECTION-REGISTER.json, COMPARABILITY-DECISIONS.json and
ASI-DERIVATION-VALIDATION.json (synthetic fixture executed in-process).

The ASI calculator here is TEST-ONLY synthetic demonstration logic. It is not
a production calculation service and must not be read as field data.
Source paraphrases only; no copyrighted text/figures reproduced. Both CIMMYT
manuals remain licence-unverified in the pack.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
PACK = PHENO / "crops/maize/0.1.0"
S1 = "7a500000-0000-4000-8000-000000000001"  # drought manual 2016
S2 = "7a500000-0000-4000-8000-000000000002"  # heat manual 2016
S3 = "7a500000-0000-4000-8000-000000000003"  # Frontiers 2012 (interpretation)
ACCESS = "2026-12-11"
BASE = "e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81"

LOC_ANT = ("CIMMYT drought manual (Zaman-Allah et al. 2016) printed p.18 trait 1 "
           "(PDF p.24) and heat manual (Zaidi et al. 2016) printed p.13 trait 1 "
           "(PDF p.19), inspected 2026-12-11: monitored/observed daily from first "
           "tassel emergence until all entries complete anthesis+silking; plot basis "
           "not a few plants; date at least half of plants extruded first anther "
           "(pollen shedding begins) = 50% anthesis; converted to days after planting; "
           "GDD alternative if daily Tmax/Tmin from planting day; leaf-whorl opening "
           "exception if shedding starts inside whorl. Frontiers 2012: interpretation only.")
LOC_SILK = ("CIMMYT drought manual printed p.18 trait 1 (PDF p.24) and heat manual "
            "printed p.13 trait 1 (PDF p.19), inspected 2026-12-11: same daily plot-basis "
            "monitoring; date first silk visible on at least half the plants = 50% silking; "
            "converted to days after planting. Neither manual specifies which ear, barren or "
            "missing-ear eligibility. Frontiers 2012: interpretation only.")
LOC_ASI = ("CIMMYT drought manual printed pp.18-19 trait 2 (PDF pp.24-25) and heat manual "
           "printed pp.13-14 trait 2 (PDF pp.19-20), inspected 2026-12-11: ASI = SD - AD; "
           "mostly positive (protandrous), may be negative (protogyny); synchrony indicator, "
           "select <5 days in manual context. Frontiers 2012 ASI sections: interpretation "
           "(kernel-set/yield associations in literature), not field procedure.")


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def dump(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def fname(n):
    return n[:-5] + "-v2.json"


# ---------------------------------------------------------------- test-only ASI
def first_threshold_day(observations):
    """Synthetic demo: observations = [(day_offset, positive, eligible), ...].

    Returns first day with positive/eligible >= 0.5, else None. Test-only.
    """
    for day, pos, elig in observations:
        if elig and pos / elig >= 0.5:
            return day
    return None


def compute_asi(ad=None, sd=None, ad_plot=None, sd_plot=None,
                ad_origin="planting", sd_origin="planting", origins_normalized=False,
                ad_threshold=0.5, sd_threshold=0.5,
                ad_censored=False, sd_censored=False,
                ad_interval=None, sd_interval=None):
    """TEST-ONLY synthetic ASI logic (see ASI-DERIVATION-VALIDATION.json).

    Returns dict with status: ok | interval | not_computable | rejected.
    Missing is never substituted with 0; sign is preserved (sd - ad).
    """
    if ad_plot != sd_plot:
        return {"status": "rejected", "reason": "different plots", "asi": None}
    if ad_origin != sd_origin and not origins_normalized:
        return {"status": "rejected", "reason": "different date origins (not normalized)", "asi": None}
    if ad_threshold != sd_threshold:
        return {"status": "rejected", "reason": "different population thresholds", "asi": None}
    if ad is None or sd is None:
        which = "anthesis" if ad is None else "silking"
        return {"status": "not_computable", "reason": f"missing {which} date (never substituted with 0)", "asi": None}
    if ad_censored or sd_censored:
        return {"status": "not_computable", "reason": "censored event never observed; no precise interval", "asi": None}
    if ad_interval or sd_interval:
        alo, ahi = ad_interval or (ad, ad)
        slo, shi = sd_interval or (sd, sd)
        return {"status": "interval", "asi": None,
                "asi_interval": [slo - ahi, shi - alo],
                "reason": "interval-censored input(s): bounds preserved, no exact estimate invented"}
    return {"status": "ok", "asi": sd - ad, "reason": "signed sd - ad"}


def asi_validation():
    scenarios = [
        ("55/58", dict(ad=55, sd=58, ad_plot="P1", sd_plot="P1"), "ok", 3),
        ("58/55 negative", dict(ad=58, sd=55, ad_plot="P1", sd_plot="P1"), "ok", -3),
        ("both 55", dict(ad=55, sd=55, ad_plot="P1", sd_plot="P1"), "ok", 0),
        ("anthesis missing", dict(ad=None, sd=58, ad_plot="P1", sd_plot="P1"), "not_computable", None),
        ("silking missing", dict(ad=55, sd=None, ad_plot="P1", sd_plot="P1"), "not_computable", None),
        ("different plots", dict(ad=55, sd=58, ad_plot="P1", sd_plot="P2"), "rejected", None),
        ("different origins", dict(ad=55, sd=58, ad_plot="P1", sd_plot="P1", sd_origin="emergence"),
         "rejected", None),
        ("origins normalized", dict(ad=55, sd=58, ad_plot="P1", sd_plot="P1", sd_origin="emergence",
                                    origins_normalized=True), "ok", 3),
        ("different thresholds", dict(ad=55, sd=58, ad_plot="P1", sd_plot="P1", sd_threshold=0.75),
         "rejected", None),
        ("anthesis interval-censored", dict(ad=55, sd=58, ad_plot="P1", sd_plot="P1",
                                            ad_interval=(54, 56)), "interval", None),
        ("event censored (never observed)", dict(ad=55, sd=58, ad_plot="P1", sd_plot="P1",
                                                 sd_censored=True), "not_computable", None),
    ]
    rows = []
    for name, kw, exp_status, exp_asi in scenarios:
        r = compute_asi(**kw)
        rows.append({"scenario": name, "inputs_synthetic": {k: (list(v) if isinstance(v, tuple) else v) for k, v in kw.items()},
                     "expected_status": exp_status, "expected_asi": exp_asi,
                     "actual_status": r["status"], "actual_asi": r["asi"],
                     "asi_interval": r.get("asi_interval"), "reason": r["reason"],
                     "pass": r["status"] == exp_status and r["asi"] == exp_asi})
    obs = [[54, 4, 10], [55, 5, 10], [56, 9, 10]]
    rows.append({"scenario": "repeated daily observations -> first >=50% day",
                 "inputs_synthetic": {"observations_day_pos_elig": obs},
                 "expected_status": "ok", "expected_asi": 55,
                 "actual_status": "ok", "actual_asi": first_threshold_day(obs),
                 "pass": first_threshold_day(obs) == 55})
    return {"mission": "046", "fixture_type": "SYNTHETIC - not field data, not a production service",
            "formula": "ASI = SD - AD (drought manual p.19; heat manual p.14)",
            "offset_note": ("A common day-origin offset cancels in sd-ad ONLY when both inputs use "
                            "the same convention; manuals do not state day-zero vs day-one, so "
                            "mixed-origin inputs are rejected unless explicitly normalized."),
            "uncertainty_note": ("Daily visits bound each event to a visit interval; neither manual "
                                 "prescribes an interval-censoring model or error constant. Bounds "
                                 "shown are derived arithmetic, not source-prescribed estimates."),
            "interpretation_limits": ("ASI is a plot-level synchrony difference. It is not, without "
                                      "independent evidence, pollen viability, silk receptivity duration, "
                                      "fertilization success, individual-plant pollen-silk overlap, "
                                      "kernel-set percentage, or heat/drought tolerance."),
            "scenarios": rows, "all_pass": all(r["pass"] for r in rows)}


# ---------------------------------------------------------------- v2 generation
FAM = {
    "anthesis": {
        "files": ["001-trait-anthesis-50.json", "002-method-anthesis-50.json",
                  "003-scale-anthesis-50.json", "004-variable-anthesis-50.json",
                  "005-protocol-anthesis-50.json"],
        "locator": LOC_ANT, "sources": [S1, S2, S3],
        "stage": ("Individual plant: first extruded anther on one plant; plot event: first date "
                  ">=50% of eligible plants (distinct from tassel emergence)"),
        "trait_def": ("Plot-level 50% anthesis day (days after planting): first observed date on which at "
                      "least half of the eligible plants in the plot have extruded at least one anther "
                      "(pollen shedding begins on that plant). Individual-plant first-anther state and the "
                      "plot 50% event are distinct levels; tassel emergence or a visible tassel alone is "
                      "not anthesis. Daily plot-basis monitoring from first tassel emergence until all "
                      "entries complete flowering; calendar date retained alongside the day value."),
        "method_def": ("Monitor each plot daily from first tassel emergence (opening the leaf whorl where "
                       "shedding starts inside it); count plants with at least one extruded anther among all "
                       "eligible plot plants (plot basis, not a few plants); record the first date reaching "
                       ">=50% (CIMMYT drought p.18 / heat p.13)."),
        "scale_def_extra": ("The manuals say to convert the date into days after planting (how many days it took) "
                            "but do not state day-zero vs day-one; minimum 0 is retained and the offset "
                            "convention must be declared per study. A GDD expression (daily max/min from "
                            "planting day) is a different scale and must not be mixed with calendar days."),
    },
    "silking": {
        "files": ["006-trait-silking-50.json", "007-method-silking-50.json",
                  "008-scale-silking-50.json", "009-variable-silking-50.json",
                  "010-protocol-silking-50.json"],
        "locator": LOC_SILK, "sources": [S1, S2, S3],
        "stage": ("Individual plant: first visible silk on one plant; plot event: first date >=50% of "
                  "eligible plants (distinct from ear emergence)"),
        "anatomy": "Silks (ear population unspecified in manuals; scored as first visible silk per plant)",
        "trait_def": ("Plot-level 50% silking day (days after planting): first observed date on which the "
                      "first silk is visible on at least half of the eligible plants in the plot. "
                      "Individual-plant first-visible-silk state and the plot 50% event are distinct levels; "
                      "ear emergence, silk receptivity and full silk-brush extension are not this event. "
                      "Neither manual specifies which ear is scored; barren/missing-ear eligibility is a "
                      "per-study decision (unresolved in source). Calendar date retained alongside day value."),
        "method_def": ("Monitor each plot daily from first tassel emergence on the same plot basis as anthesis; "
                       "tally plants with at least one visible silk among all eligible plot plants; record the "
                       "first date reaching >=50% (CIMMYT drought p.18 / heat p.13). Ear scored, barren and "
                       "missing-ear handling must be declared per study."),
        "scale_def_extra": ("The manuals say to convert the date into days after planting (how many days it took) "
                            "but do not state day-zero vs day-one; minimum 0 is retained and the offset "
                            "convention must be declared per study (must match the anthesis convention "
                            "before any ASI subtraction)."),
    },
    "asi": {
        "files": ["011-trait-asi-50.json", "012-method-asi-50.json",
                  "013-scale-asi-50.json", "014-variable-asi-50.json",
                  "015-protocol-asi-50.json"],
        "locator": LOC_ASI, "sources": [S1, S2, S3],
        "stage": "Derived signed interval at plot level (not a growth stage, not a primary observation)",
        "trait_def": ("Anthesis-silking interval (ASI), signed days: silking day minus anthesis day for the "
                      "matched plot-level 50% events of the same plot, same planting-date origin, same 50% "
                      "threshold and declared eligible cohorts. Positive = silking after anthesis (usual, "
                      "protandrous); negative is valid (protogyny). ASI indicates flowering synchrony only; "
                      "it is not by itself pollen viability, silk receptivity duration, fertilization "
                      "success, individual-plant overlap, kernel-set percentage, or heat/drought tolerance. "
                      "Missing or censored either event -> ASI not computable (never zero)."),
        "method_def": ("Compute ASI = SD - AD only after verifying same plot, same day-origin convention, "
                       "matched 50% thresholds and documented calendar dates for both events (CIMMYT drought "
                       "p.19 / heat p.14). Reject or mark not-computable on any mismatch, missing or "
                       "censored input; interval-censored inputs yield bounds, not an invented exact value."),
        "scale_def_extra": ("Signed integer days with no minimum: negative and zero are valid observed results. "
                            "Missing/censored is not a scale value and must never be encoded as 0."),
    },
}

PROTOCOL_STEPS = {
    "anthesis": [
        "Record planting date (with declared day-zero/day-one convention), plot identity and eligible cohort before observing.",
        "Monitor daily from first tassel emergence; open leaf whorl manually where shedding starts with tassel still inside (manual exception).",
        "Count plants with >=1 extruded anther and eligible plants daily (plot basis); retain calendar dates and daily counts.",
        "Event day = first date >=50% positive, expressed in days after planting; if never reached by end of monitoring, flag censored/missing -- do not extrapolate.",
        "Declare per study: border-row eligibility, missing/sterile handling, aborted flowering, observation clock/time, tie handling.",
    ],
    "silking": [
        "Use the same plot, planting date/convention, eligible cohort and daily monitoring as anthesis.",
        "Inspect plants for first visible silk (NOT ear emergence/receptivity); declare which ear/population is scored.",
        "Record daily positive plants, denominator and calendar dates; event day = first date >=50% visible silk.",
        "Barren, missing-ear and never-silking plants: apply the declared per-study policy; never-silk = censored/missing, never zero.",
        "Retain missing/nonsilking status explicitly alongside any computed day value.",
    ],
    "asi": [
        "Reject unless anthesis and silking are same plot, same origin convention, matched 50% thresholds, documented dates.",
        "If either event missing/censored -> ASI not computable. If either is interval-censored -> report ASI bounds only.",
        "Compute ASI = SD - AD preserving sign (zero and negative valid); retain both input record identities/versions and calendar dates.",
        "Report ASI as synchrony context only; do not label it tolerance, viability, receptivity or kernel-set evidence.",
    ],
}


def sem(famkey, fam):
    base = {
        "anthesis": ("Individual: one plant with >=1 extruded anther. Plot rule (manuals): date >=half of plot plants at that state.",
                     ["tassel emergence (different event)", "50% silking (different endpoint)", "GDD scale (different scale)"]),
        "silking": ("Individual: one plant with first visible silk. Plot rule (manuals): date first silk visible on >=half of plot plants.",
                    ["ear emergence (different event)", "silk receptivity/full brush (different state)", "50% anthesis (different endpoint)"]),
        "asi": ("Derived: SD - AD of matched plot events. No individual-plant observation.",
                ["anthesis day (primary)", "silking day (primary)", "tolerance/viability claims (not this measurement)"]),
    }[famkey]
    return {"observation_level": "derived_plot_interval" if famkey == "asi" else "plot_assigned_event_date",
            "individual_state": base[0], "distinct_from": base[1],
            "time_origin": ("not applicable (difference; common offset cancels only under identical conventions)"
                            if famkey == "asi" else
                            "days after planting; manuals state no day-zero/day-one convention -- declare per study, retain calendar dates"),
            "mission046_evidence_class": "verified_original (CIMMYT manuals directly inspected 2026-12-11)"}


def make_v2(v1, famkey, fam):
    out = json.loads(json.dumps(v1))
    out["version"] = 2
    out["predecessor"] = {"id": v1["id"], "version": 1}
    out.pop("superseded_by", None)
    out["source_ids"] = list(fam["sources"])
    out["provenance"] = {"created_by_type": "agent",
                         "created_by": "Mission 046 maize phenology source verification",
                         "accessed_date": ACCESS, "evidence_locator": fam["locator"],
                         "source_release": "Zaman-Allah et al. 2016 drought manual; Zaidi et al. 2016 heat manual (CIMMYT); Frontiers 2012 interpretation only"}
    out["scope"]["stage"] = fam["stage"]
    if "anatomy" in fam:
        out["scope"]["anatomy"] = fam["anatomy"]
    kind = v1["kind"]
    if kind == "trait":
        out["definition"] = fam["trait_def"]
        out["details"]["semantics_mission046"] = sem(famkey, fam)
    elif kind == "method":
        out["definition"] = fam["method_def"]
        out["details"]["procedure"] = fam["method_def"]
        if famkey == "anthesis":
            out["details"]["assumptions"] = [
                "Manuals state no observation time-of-day, border-row, tie or aborted-flowering policy -- per-study declaration required.",
                "Leaf-whorl opening is a manual-stated exception (drought p.18 / heat p.13), to be flagged when used."]
        elif famkey == "silking":
            out["details"]["assumptions"] = [
                "Manuals do not specify scored ear, barren/missing-ear eligibility, or silk visibility under husk -- per-study policy required (unresolved).",
                "Not equivalent to ear emergence, silk receptivity or full silk-brush extension."]
        else:
            out["details"]["assumptions"] = [
                "Compatibility (same plot/origin/threshold/cohort) is a derivation precondition asserted in protocol/derivation records, not encoded in the arithmetic formula alone.",
                "Censored/missing handling and interval bounds are Mission 046 analytical policy (manuals prescribe the formula, not censoring models)."]
        out["details"]["semantics_mission046"] = sem(famkey, fam)
    elif kind == "scale":
        label = v1["label"].rsplit(" / ", 1)[0]
        out["definition"] = f"Measurement scale for {label}: days after planting. " + fam["scale_def_extra"]
        if famkey == "asi":
            out["details"]["value_domain"] = {"description": "Signed integer days; no minimum (negative/zero valid); missing is not a value"}
        else:
            out["details"]["value_domain"] = {"description": "Calendar days after documented planting date; day-zero/day-one convention undeclared in manuals, must be declared per study; retain calendar dates",
                                              "minimum": 0}
        out["details"]["unit"] = "days" if famkey == "asi" else "days after planting"
        out["details"]["semantics_mission046"] = sem(famkey, fam)
    elif kind == "variable":
        label = v1["label"].rsplit(" / ", 1)[0]
        out["definition"] = f"The maize observation variable for {label}: " + fam["trait_def"]
        for r in ("trait_ref", "method_ref", "scale_ref"):
            out["details"][r]["version"] = 2
        out["details"]["semantics_mission046"] = sem(famkey, fam)
    elif kind == "protocol":
        out["definition"] = fam["method_def"] + " Compatibility, censoring and declared-convention requirements are in details."
        out["details"]["variable_ref"]["version"] = 2
        out["details"]["procedure_steps"] = PROTOCOL_STEPS[famkey]
        if famkey == "silking":
            out["details"]["sampling"]["denominator_policy"] = ("Eligible plot plants per declared policy (barren/missing-ear rule must be stated); "
                                                                "record numerator, denominator and censored plants at every visit")
        elif famkey == "asi":
            out["details"]["sampling"]["denominator_policy"] = ("No independent denominator: both input plot definitions, counts, dates and versions retained; "
                                                                "mismatched plot/origin/threshold -> reject, missing/censored -> not computable")
        out["details"]["semantics_mission046"] = sem(famkey, fam)
    return out


def make_derivation_v2(v1):
    out = json.loads(json.dumps(v1))
    out["version"] = 2
    out["predecessor"] = {"id": v1["id"], "version": 1}
    out.pop("superseded_by", None)
    out["source_ids"] = [S1, S2]
    out["provenance"] = {"created_by_type": "agent",
                         "created_by": "Mission 046 maize phenology source verification",
                         "accessed_date": ACCESS, "evidence_locator": LOC_ASI,
                         "source_release": "Zaman-Allah et al. 2016 drought manual; Zaidi et al. 2016 heat manual (CIMMYT)"}
    out["definition"] = ("Compute signed ASI = silking day (SD) minus anthesis day (AD) for matched plot-level "
                         "50% events only: same plot, same planting-date origin convention, matched 50% "
                         "thresholds, compatible eligible cohorts, documented calendar dates. Inputs pin "
                         "anthesis variable v2 and silking variable v2. Missing/censored input -> not "
                         "computable (never zero); interval-censored input -> ASI bounds, no exact value.")
    out["details"]["output_variable_ref"]["version"] = 2
    for ref in out["details"]["input_refs"]:
        ref["variable_ref"]["version"] = 2
    out["details"]["notes"] = ("Formula unchanged (sd - ad, manuals p.19/p.14). Negative and zero preserved. "
                               "Common offset cancels only under identical origin conventions. Compatibility "
                               "gates are enforced by protocol/tests, not by arithmetic alone.")
    out["details"]["compatibility_mission046"] = {
        "same_plot": True, "same_day_origin_or_explicitly_normalized": True,
        "matched_threshold": 0.5, "input_variables": "anthesis-50-variable v2, silking-50-variable v2",
        "missing_policy_detail": "either input missing/censored -> not computable; never substitute 0",
        "interval_censored_detail": "report [sd_low-ad_high, sd_high-ad_low] bounds; no exact estimate"}
    return out


def check_locks():
    locks = load(PACK / "record-locks.sha256.json")["files"]
    bad = [r for r, h in locks.items() if sha256(PACK / r) != h]
    if bad:
        raise SystemExit(f"FAIL v1 lock mismatch: {bad}")
    return locks


def write_v2():
    locks = check_locks()
    man = load(PACK / "manifest.json")
    new = []
    for famkey, fam in FAM.items():
        for name in fam["files"]:
            v1 = load(PACK / "records" / name)
            v2 = make_v2(v1, famkey, fam)
            rel = "records/" + fname(name)
            text = dump(v2)
            p = PACK / rel
            if p.exists() and p.read_text(encoding="utf-8") != text:
                raise SystemExit(f"FAIL divergent existing v2 {rel}")
            if not p.exists():
                p.write_text(text, encoding="utf-8"); print("wrote", rel)
            new.append(rel); locks[rel] = hashlib.sha256(text.encode()).hexdigest()
    dv1 = load(PACK / "records/056-derivation-asi-50.json")
    dv2 = make_derivation_v2(dv1)
    rel = "records/056-derivation-asi-50-v2.json"
    text = dump(dv2); p = PACK / rel
    if p.exists() and p.read_text(encoding="utf-8") != text:
        raise SystemExit(f"FAIL divergent existing v2 {rel}")
    if not p.exists():
        p.write_text(text, encoding="utf-8"); print("wrote", rel)
    new.append(rel); locks[rel] = hashlib.sha256(text.encode()).hexdigest()
    for r in new:
        if r not in man["record_files"]:
            man["record_files"].append(r)
    (PACK / "manifest.json").write_text(dump(man), encoding="utf-8")
    (PACK / "record-locks.sha256.json").write_text(dump({"algorithm": "sha256", "files": dict(sorted(locks.items()))}), encoding="utf-8")
    rep = load(PACK / "report.json")
    rep["records_candidate"] = len(man["record_files"])
    rep.setdefault("unresolved", []).append(
        "Mission 046: v2 anthesis/silking/ASI clarifications are candidates; day-zero convention, "
        "barren/missing-ear eligibility and censored-plot handling need reviewer/study ruling")
    (PACK / "report.json").write_text(dump(rep), encoding="utf-8")
    print(f"pack records now {len(man['record_files'])} (was 56)")


# ---------------------------------------------------------------- reports
def F(state, reason):
    return {"state": state, "reason": reason}


P, U, A, R = "present_with_evidence", "unresolved", "ambiguous", "requires_expert_review"


def completeness():
    sys.path.insert(0, str(PHENO / "knowledge-operations"))
    import index as kidx, quality as kq
    idx = kidx.build_index()
    specs = {
        "anthesis-50-variable": ("50% anthesis",
            [("biological_endpoint", P, ">=1 extruded anther per plant (pollen shedding begins)"),
             ("organ_tissue", P, "tassel/anthers"), ("population_threshold", P, ">=50% eligible plot plants"),
             ("sampling_unit_population", P, "whole plot, all eligible plants (not few plants)"),
             ("numerator_denominator", P, "plants with >=1 anther / eligible plants, daily counts retained"),
             ("day_origin", A, "days after planting; day-zero/day-one unstated in manuals -- declare per study"),
             ("observation_schedule", P, "daily from first tassel emergence until all entries complete"),
             ("event_status_censoring", U, "never-reached-50% handling unstated in manuals; flagged censored in v2 protocol"),
             ("environment_context", A, "drought/heat manuals; stress may delay events; GDD alt. scale unmixed"),
             ("source_edition_locator", P, "drought 2016 p.18; heat 2016 p.13")],
            ["individual-vs-plot levels unstated", "day-origin ambiguity unrecorded", "generic 3-source locator", "whorl exception absent from trait/method"]),
        "silking-50-variable": ("50% silking",
            [("biological_endpoint", P, "first visible silk per plant"),
             ("organ_tissue", A, "v1 asserted 'uppermost ear' -- manuals specify no ear; v2 corrects to unspecified"),
             ("population_threshold", P, "first silk visible on >=50% eligible plants"),
             ("sampling_unit_population", P, "whole plot daily from first tassel emergence"),
             ("numerator_denominator", U, "barren/missing-ear eligibility unstated in manuals"),
             ("day_origin", A, "days after planting; convention unstated -- declare per study"),
             ("observation_schedule", P, "daily"), ("event_status_censoring", U, "never-silk handling unstated; censored flagged in v2"),
             ("environment_context", A, "stress-delayed silking in susceptible entries (manuals)"),
             ("source_edition_locator", P, "drought p.18; heat p.13")],
            ["unsupported 'uppermost ear' anatomy", "barren eligibility unrecorded as unresolved", "generic locator"]),
        "asi-50-variable": ("ASI (derived)",
            [("biological_endpoint", P, "signed SD-AD synchrony difference (derived, not primary)"),
             ("organ_tissue", P, "plot flowering population (no single organ)"),
             ("population_threshold", P, "both inputs 50% plot thresholds, matched"),
             ("sampling_unit_population", P, "matched plot/cohort required"),
             ("numerator_denominator", P, "no independent denominator; input counts retained"),
             ("day_origin", A, "common offset cancels ONLY if identical conventions; unstated in manuals"),
             ("observation_schedule", P, "daily inputs"), ("event_status_censoring", U, "censored-input policy is Mission 046 derivation policy, manuals silent"),
             ("derivation_formula", P, "sd - ad (drought p.19; heat p.14)"),
             ("environment_context", A, "stress prolongation/select<5d is manual context, not tolerance proof")],
            ["interpretation limits unstated in trait", "censoring policy implicit", "scale signedness implicit (no minimum)"]),
    }
    out = {"mission": "046", "base_commit": BASE, "method": "Mission 037 baseline (live) + source-checked field assessment; unknown stays unknown",
           "variables": []}
    for code, (title, fields, gaps) in specs.items():
        e = kidx.find_by_code(idx, "maize", code, 1)
        tool = kq.assess_variable(idx, e)
        has2 = any(x["local_code"] == code and x["version"] == 2 for x in idx["records"])
        out["variables"].append({"variable_local_code": code, "title": title,
            "mission037_tool_baseline_v1": {"completeness_ratio": tool["completeness_ratio"], "missing_fields": tool["missing_fields"]},
            "v1_gaps_source_checked": gaps,
            "after_assessment": {"version": 2 if has2 else 1,
                                 "fields": {k: F(s, r) for k, s, r in fields}}})
    out["derivation_056"] = {"before": "formula sd-ad with not-computable zero/missing policies; compatibility in notes only; inputs pinned v1",
        "after": "v2 pins anthesis/silking variable v2 + output v2; compatibility_mission046 gates stated; formula unchanged"}
    return out


DEFECTS = {
    "001": "individual-vs-plot levels unstated; stage scope vague",
    "002": "whorl exception and exact per-manual locators absent from method",
    "003": "day-zero/day-one ambiguity and GDD-alternative scale unrecorded",
    "004": "mirrors trait ambiguity; refs must move to v2 family",
    "005": "censoring/origin-declaration steps implicit only",
    "006": "unsupported 'uppermost reproductive ear' anatomy (manuals specify no ear); levels unstated",
    "007": "unsupported ear anatomy; barren eligibility not flagged in method",
    "008": "'uppermost ear' anatomy + day-origin ambiguity",
    "009": "mirrors trait anatomy defect; refs to v2",
    "010": "ear/barren policy steps incomplete",
    "011": "interpretation limits (not viability/receptivity/tolerance) unstated",
    "012": "censoring/mismatch rejection policy implicit",
    "013": "signed/no-minimum semantics implicit (no minimum present but unexplained)",
    "014": "mirrors trait limits; refs to v2",
    "015": "interval-censored bounds handling absent",
    "056": "inputs pin v1 variables; compatibility gates only in notes",
}


def register():
    rows = []
    allfiles = [f for fam in FAM.values() for f in fam["files"]] + ["056-derivation-asi-50.json"]
    for name in allfiles:
        v1 = load(PACK / "records" / name)
        v2p = PACK / "records" / fname(name)
        v2 = load(v2p) if v2p.exists() else None
        rows.append({"record_file": name, "id": v1["id"], "version": 1, "kind": v1["kind"],
                     "local_code": v1["local_code"], "label": v1["label"],
                     "current_definition": v1["definition"],
                     "disposition": "propose_new_version" if v2 else "clarify_with_original_evidence",
                     "scientific_defect_or_ambiguity": DEFECTS[name[:3]],
                     "evidence_classification": "verified_original",
                     "supporting_source": LOC_ASI if name[:3] in ("011","012","013","014","015","056") else (LOC_SILK if name[:3] in ("006","007","008","009","010") else LOC_ANT),
                     "concept_unchanged": True,
                     "proposed_version": 2 if v2 else None,
                     "predecessor": {"id": v1["id"], "version": 1} if v2 else None,
                     "proposed_definition": v2["definition"] if v2 else None,
                     "remaining_uncertainty": "day-origin convention; barren/missing-ear & censored eligibility (per-study); see reviewer packet",
                     "reviewer_required": "maize phenology reviewer",
                     "expected_effect_on_comparability": "anthesis/silking/ASI remain mutually non-equivalent; wheat cross-crop remains unknown/not equivalent"})
    return {"mission": "046", "base_commit": BASE, "status": "candidate corrections -- no approval claimed",
            "versioning_rule": ("v2 reuses stable IDs (concepts unchanged); derivation v2 re-pins inputs to "
                                "anthesis/silking variable v2 and output ASI variable v2 -- it does not derive "
                                "a revised ASI from v1 inputs."),
            "dispositions": rows,
            "counts": {"records_assessed": 16, "propose_new_version": sum(1 for r in rows if r["proposed_version"]),
                       "clarify_only": sum(1 for r in rows if not r["proposed_version"])}}


def comparability():
    sys.path.insert(0, str(PHENO / "knowledge-operations"))
    import index as kidx, comparability as kcomp
    idx = kidx.build_index()
    def cmp(a, b, note):
        try:
            r = kcomp.compare(idx, a, b)
        except Exception as e:
            r = {"verdict": "unknown", "reason": str(e)}
        return {"a_ref": a, "b_ref": b, "verdict": r.get("verdict"), "source": r.get("source"),
                "conditions": r.get("conditions"), "reason": r.get("reason"),
                "reviewed_equivalent_count": r.get("reviewed_equivalent_count", 0), "mission046_note": note}
    pairs = [
        ("maize:anthesis-50-trait:1", "maize:silking-50-trait:1", "male vs female flowering endpoints distinct (M020/M038)."),
        ("maize:anthesis-50-variable:2", "maize:silking-50-variable:2", "v2 pair must remain non-equivalent."),
        ("maize:anthesis-50-trait:1", "maize:asi-50-trait:1", "primary vs derived: engine unknown; manual verdict derived-not-equivalent."),
        ("maize:silking-50-trait:1", "maize:asi-50-trait:1", "primary vs derived: engine unknown; manual verdict derived-not-equivalent."),
        ("maize:anthesis-50-trait:1", "wheat:anthesis-gs61-trait:1", "cross-crop (wheat v1 on current main): no automatic equivalence."),
        ("maize:silking-50-trait:1", "wheat:anthesis-gs61-trait:1", "silking vs wheat anthesis: different events/crops, unknown."),
        ("maize:asi-50-variable:2", "maize:anthesis-50-variable:2", "derived ASI vs primary anthesis day: not equivalent."),
    ]
    out = [cmp(a, b, n) for a, b, n in pairs]
    manual = [
        {"comparison": "50% anthesis vs tassel emergence", "verdict": "different_endpoint",
         "evidence": "manuals: monitoring starts AT first tassel emergence; event is first anther extruded (whorl exception presupposes distinction) drought p.18/heat p.13"},
        {"comparison": "50% silking vs ear emergence", "verdict": "different_endpoint",
         "evidence": "manual event is first visible silk on >=half plants; ear emergence is not the scored event (v1 protocol already states this)"},
        {"comparison": "ASI vs anthesis date / silking date", "verdict": "derived_not_equivalent",
         "evidence": "ASI=SD-AD is arithmetic on two primary plot events (drought p.19); sharing a symbol/input is not identity"},
        {"comparison": "calendar date vs elapsed days-after-planting", "verdict": "incompatible_scale",
         "evidence": "manuals require conversion date->days after planting; values need documented planting date+convention"},
        {"comparison": "missing/censored vs zero", "verdict": "incompatible_meaning",
         "evidence": "derivation zero/missing policies are not-computable; 0 days is an observed same-day event, missing is unobserved"},
        {"comparison": "maize anthesis vs wheat anthesis", "verdict": "unknown_contextual_only",
         "evidence": "different taxon/organ/day-origin (DAP vs DAE scale in wheat pack on main); M042 returns unknown"},
    ]
    return {"mission": "046", "engine": "Mission 042 comparability.compare (live)",
            "reviewed_equivalent_count": sum(d["reviewed_equivalent_count"] for d in out),
            "engine_pairs": out, "manual_pairs_source_justified": manual,
            "warning": "No automatic equivalence authorised."}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--write-v2", action="store_true")
    a = ap.parse_args()
    if a.write_v2:
        write_v2()
    check_locks()
    (HERE / "MEASUREMENT-COMPLETENESS.json").write_text(dump(completeness()), encoding="utf-8")
    (HERE / "SCIENTIFIC-CORRECTION-REGISTER.json").write_text(dump(register()), encoding="utf-8")
    (HERE / "COMPARABILITY-DECISIONS.json").write_text(dump(comparability()), encoding="utf-8")
    (HERE / "ASI-DERIVATION-VALIDATION.json").write_text(dump(asi_validation()), encoding="utf-8")
    print("regenerated; locks OK; ASI all_pass=", asi_validation()["all_pass"])


if __name__ == "__main__":
    main()
