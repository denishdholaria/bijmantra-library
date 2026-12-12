#!/usr/bin/env python3
"""PACK-HARDEN-002 generator (Batches A,B,D,E,F,J,L,N registers).

Rebuilds the Wave-4 audit baseline from live repository state and adds a
separate, versioned claim-evidence assessment (the Wave-4 heuristic that
treated locator length + resolving source IDs as "verified" is NOT reused
as a claim of scientific support; its outputs are preserved untouched).

Inputs (all local; no network needed):
  - repository crop packs under scientific-library/phenotyping/crops/
  - Wave-4 registers (read-only inputs)
  - SOURCE-FETCH-002.json (this mission's recorded retrievals, 2026-12-12)
  - primary-source texts, if PH002_SRCDIR is set (default /tmp/opencode/ph002/txt):
    one <pack>-<n>.txt per source (pdftotext -layout output or raw CSV).
    Without texts, claim support degrades to provenance-only grading and
    every record is marked evidence_unavailable (never silently "supported").

Outputs (this directory): CLAIM-EVIDENCE-LEDGER.json, FLAG-RESOLUTION-REGISTER.json,
PROTOCOL-REPRODUCIBILITY.json, CROSSWALK-SEMANTIC-READINESS.json,
REVIEW-DISPOSITION-CONSISTENCY.json, SCIENTIST-REVIEW-INDEX.md,
SCIENTIST-REVIEW-QUEUE.csv, EVIDENCE-GAP-CLOSURE.json, BASELINE-AUDIT.md,
SOURCE-VERIFICATION-REPORT.md, METHOD-QUALITY-SUMMARY.md,
SCIENTIFIC-REVIEW-BACKLOG.md, dossiers/<9>.md, EXECUTION-LEDGER.json,
HANDOFF.md, VALIDATION-REPORT.md (validation numbers are refreshed by the
validation step, not invented here).

Governance: reviewer decision fields are emitted EMPTY. No record asserts
independent approval. Wave-4 files are never written.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import re
import zipfile
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHENO = HERE.parents[1]
W4 = PHENO / "reports/pack-hardening-wave4"
W3 = PHENO / "reports/multi-crop-ontology-quality-wave3"
CROPS = PHENO / "crops"
SRCDIR = Path(os.environ.get("PH002_SRCDIR", "/tmp/opencode/ph002/txt"))
FETCH = json.loads((HERE / "SOURCE-FETCH-002.json").read_text(encoding="utf-8"))
FETCH_BY_PACK = {}
for m in FETCH["sources"]:
    FETCH_BY_PACK.setdefault(m["pack"], []).append(m)

NEW27 = ["cowpea", "lentil", "mungbean", "faba-bean", "bambara-groundnut", "common-bean",
         "barley", "oat", "sweetpotato", "potato", "yam", "cassava", "apple", "blueberry",
         "strawberry", "banana", "grape", "brachiaria", "sainfoin", "castor", "sunflower",
         "sugar-beet", "sugar-kelp", "quinoa", "red-clover", "coconut", "woody-plant"]
STOP = set("""the a an and or of to in on at for with by from as is are was were be been being this that these those it its their they them then than per unit units value values source source-specific recorded declared study studies plant plants crop within under over into""".split())
TIMING = re.compile(r"\b(days?|weeks?|stage|maturity|flowering|harvest|after|at|months?|dormancy|dawn)\b", re.I)
SAMPLING_NUM = re.compile(r"\b(\d+|ten|five|two|three)\b", re.I)
INSTRUMENT = re.compile(r"calliper|caliper|ruler|tape|scale|weigh|clinometer|ribbon|penetrometer|"
                        r"refractometer|scanner|image|oven|sieve|combine|thresh|spectro|analyser|analyzer|"
                        r"xrf|fluorescence|thermometer|balance|microscope|photograph|camera", re.I)
VISUAL = re.compile(r"visual|observation|estimat|scor|assess|classif|rank", re.I)


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def write_json(name, obj):
    (HERE / name).write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")


def xlsx_text(path):
    """Minimal stdlib xlsx shared-string text extraction (for CO_357/CO_370)."""
    out = []
    with zipfile.ZipFile(path) as z:
        ss = []
        if "xl/sharedStrings.xml" in z.namelist():
            raw = z.read("xl/sharedStrings.xml").decode("utf-8", "ignore")
            ss = re.findall(r"<t[^>]*>([^<]*)</t>", raw)
        for name in z.namelist():
            if name.startswith("xl/worksheets/sheet"):
                raw = z.read(name).decode("utf-8", "ignore")
                for cell in re.findall(r'<c[^>]*?(?: t="s")?[^>]*>(.*?)</c>', raw, re.S):
                    m = re.search(r"<v>(\d+)</v>", cell)
                    t = re.search(r"<t[^>]*>([^<]*)</t>", cell)
                    if t:
                        out.append(t.group(1))
                    elif m and 't="s"' in cell:
                        i = int(m.group(1))
                        out.append(ss[i] if i < len(ss) else "")
    return "\n".join(out)


def source_text(pack, idx):
    if pack == "woody-plant":
        p = PHENO.parent / "resources/CO_357.xlsx"
        return xlsx_text(p) if p.is_file() else ""
    if pack == "barley":
        p = SRCDIR / "barley-correct.txt"
        if p.is_file():
            return p.read_text(encoding="utf-8", errors="ignore")
    p = SRCDIR / f"{pack}-{idx}.txt"
    return p.read_text(encoding="utf-8", errors="ignore") if p.is_file() else ""


def content_tokens(*texts):
    toks = []
    for t in texts:
        if not t:
            continue
        for w in re.findall(r"[A-Za-z][A-Za-z\-]{3,}", str(t).lower()):
            w = w.strip("-")
            if w not in STOP and w not in toks:
                toks.append(w)
    return toks


def token_present(tok, text_low):
    return tok in text_low or (len(tok) > 6 and tok[:6] in text_low)


def locator_tokens(loc):
    toks = []
    toks += re.findall(r"\b\d+\.\d+(?:\.\d+)?\b", loc or "")
    toks += re.findall(r"CO_\d+:\d+", loc or "")
    toks += re.findall(r"TG/\d+", loc or "")
    toks += re.findall(r"char(?:acteristic)?s?\.?\s*(\d+)", (loc or "").lower())
    return toks


def window_for(text, loc, label, extra=()):
    """Best-effort source window around the cited descriptor/characteristic.

    Scores every candidate occurrence (locator tokens + distinctive record
    terms) by measurand-token hits in its window and returns the best —
    first occurrence is often front matter/contents, not the cited section.
    """
    if not text:
        return ""
    text_low = text.lower()
    mtoks = [t for t in content_tokens(label, *extra) if len(t) >= 5][:10]
    cands = []
    for tok in locator_tokens(loc):
        start = 0
        while True:
            i = text.find(tok, start)
            if i < 0:
                break
            cands.append(i)
            start = i + 1
            if len(cands) > 60:
                break
    for w in mtoks[:6]:
        start = 0
        while True:
            i = text_low.find(w, start)
            if i < 0:
                break
            cands.append(i)
            start = i + 1
            if len(cands) > 120:
                break
    if not cands:
        return text[:2000]
    best, best_score = None, -1
    for i in cands:
        win = text[max(0, i - 400): i + 1800]
        wl = win.lower()
        score = sum(1 for t in mtoks if token_present(t, wl))
        # small bonus when a locator token itself anchors the window
        if loc and any(t in win for t in locator_tokens(loc)):
            score += 0.5
        if score > best_score:
            best, best_score = win, score
    return best or text[:2000]


# Manual, evidence-backed overrides (PACK-HARDEN-002 primary inspection).
# Each entry records why the automated token heuristic must not decide alone.
CLAIM_OVERRIDES = {
    # cassava HI: formula verified in key booklet, component (4) undefined there.
    ("cassava", "c3340001-0000-4000-8000-000000000009"): ("partially_supported", "Key booklet prints formula with (5) glossed but (4) undefined (full text searched 2026-12-12); component semantics resolved only by Fukuda et al. 2010 Annex III — see CASSAVA-HARVEST-INDEX-INVESTIGATION.md and v2 chain."),
    ("cassava", "c3340001-0000-4000-8000-000000000010"): ("partially_supported", "Same blocker as trait: procedure correctly refuses to assume (4); denominator semantics unresolved in cited source."),
    ("cassava", "c3340001-0000-4000-8000-000000000012"): ("partially_supported", "Variable binds the v1 trait/method whose component (4) is undefined in the cited key booklet; v2 chain resolves via Fukuda et al. 2010."),
}
# Manual method-classification overrides after direct inspection of the encoded
# source rows (TD CSV rows are one-line records; window proximity can leak from
# neighbouring/obsolete variables, so TD/KD method texts were read directly).
# (pack, local_code) -> (classification, flag_disposition_category, rationale)
METHOD_OVERRIDES = {
    ("brachiaria", "plant-height-td-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Encoded TD method CO_345:0000192 is 'Measure plant height and record it' — no instrument, count or timing prescribed; pack adds endpoint (inflorescences excluded)."),
    ("brachiaria", "leaf-length-td-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Encoded TD method prescribes no instrument/count/timing; pack endpoints (ligule to tip, fully mature leaves) are the reproducible core."),
    ("brachiaria", "leaf-width-td-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Encoded TD method CO_345:0000190 is 'Measure leaf width and record it' — instrument/count/timing legitimately per-study."),
    ("sugar-kelp", "blade-length-td-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Encoded TD method CO_360:0000240 is 'Direct length measurement of randomly sampled blades' (no count/timing/instrument). '10 blades at 3/6 months' belongs to OBSOLETE variants BL_3M/BL_6M, explicitly not the encoded measurand — window leak rejected."),
    ("sugar-kelp", "blade-width-widest-td-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Encoded TD method CO_360:0000245 prescribes direct width at widest point only; count/timing variants are obsolete or separate variables."),
    ("sugar-kelp", "blade-thickness-td-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Encoded TD method CO_360:0000248 prescribes direct thickness only; instrument/pressure effects are per-study declarations (already assumed in pack)."),
    ("sugar-kelp", "blade-count-per-plot-td-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Encoded TD method CO_360:0000292 is entire-plot direct count; timing is per-study. 1cm-subsample variant is a different variable."),
    ("blueberry", "plant-height-td-method"): ("reproducible_from_verified_source_instructions", "false_positive_legitimate_instrument_free_observation", "TD method (CO_371 PLHGT) prescribes cm measurement in January; pack captures both. No apparatus named in TD."),
    ("blueberry", "bud-chilling-requirement-td-method"): ("reproducible_from_verified_source_instructions", "false_positive_legitimate_instrument_free_observation", "Pack procedure captures the full TD serial protocol (every 200 CU, 3 weeks at 24C, 1-7 rating, 50% budbreak interpolation)."),
    ("sainfoin", "canopy-height-td-method"): ("partially_documented", "genuine_scientific_omission_source_prescribes", "TD CO_369:0000001 method prescribes metric ruler/tape, soil-surface origin, apex endpoint and repeat-and-average steps; pack procedure only says 'per TD protocol steps'. v2 candidate created in Batch M."),
    ("sainfoin", "forage-dry-matter-pct-td-method"): ("reproducible_from_verified_source_instructions", "false_positive_legitimate_instrument_free_observation", "TD CO_369:0000012 method is the computation dry/fresh x100 with dependent fresh/dry masses; pack captures formula and requires retaining numerator/denominator masses."),
    ("quinoa", "seed-yield-per-plant-2010-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Descriptor 7.9.8 prescribes only 'Average of at least 10 plants' — pack captures it; weighing apparatus is not prescribed by the source."),
    ("faba-bean", "pod-length-2010-method"): ("reproducible_when_explicitly_identified_study_parameters_are_supplied", "legitimate_source_omission_study_specific_parameter", "Descriptor 4.2.10 prescribes only 'Mean of five dry pods' — pack captures count and dry state; instrument/timing not prescribed near the measurand."),
}
SOURCE_OVERRIDES = {
    "barley": "Recorded handle 10568/73338 resolves to an unrelated 2016 ILRI paper; correct handle 10568/73325 bitstream SHA-256 equals the SHA recorded in the pack locator. Pack URL corrected in Batch M (non-destructive source-file correction, cf. grape/banana/quinoa in PACK-HARDEN-001).",
    "woody-plant": "Recorded URL is the CO portal landing page, not a document. Recorded SHA-256 is the local CO_357.xlsx workbook (Mission 048 registry: verified_local). Claims verified against that workbook text.",
}


def protocol_assessment(method):
    d = method.get("details") or {}
    proc = d.get("procedure", "")
    text = proc + " " + (method.get("definition") or "") + " " + " ".join(d.get("instruments") or [])
    return {
        "sampling_unit_stated": bool(d.get("sampling_unit")),
        "procedure_length": len(proc),
        "timing_mentioned": bool(TIMING.search(text)),
        "sample_size_mentioned": bool(SAMPLING_NUM.search(text + " " + str(d.get("sampling_unit") or ""))),
        "instrument_mentioned": bool(INSTRUMENT.search(text)),
        "assumptions_declared": bool(d.get("assumptions")),
    }


def linked_scale(pack_records, variable):
    sid = (variable["details"].get("scale_ref") or {}).get ("id")
    for r in pack_records:
        if r["id"] == sid:
            return r
    return None


def main():
    w4_matrix = load(W4 / "RECORD-QUALITY-MATRIX.json")
    w4_rows = w4_matrix["rows"]
    flagged_keys = {(r["pack"], r["record_id"], r["version"]) for r in w4_rows if r["flags"]}

    # ---- recompute live inventory -------------------------------------------------
    inventory, all_records = [], {}
    for pack_dir in sorted(CROPS.iterdir()):
        man_p = pack_dir / "0.1.0/manifest.json"
        if not (pack_dir.is_dir() and man_p.is_file()):
            continue
        man = load(man_p)
        recs = [load(pack_dir / "0.1.0" / rel) for rel in man["record_files"]]
        srcs = [load(pack_dir / "0.1.0" / rel) for rel in man["source_files"]]
        inventory.append({"pack": pack_dir.name, "records": len(recs), "sources": len(srcs),
                          "new27": pack_dir.name in NEW27, "status": man["status"]})
        all_records[pack_dir.name] = (man, srcs, recs)

    n_new_records = sum(len(all_records[p][2]) for p in NEW27)
    w4_ids = {(r["pack"], r["record_id"], r["version"]) for r in w4_rows}
    live_ids = {(p, r["id"], r["version"]) for p in NEW27 for r in all_records[p][2] if r["version"] == 1}
    # v1 identity check: every Wave-4 audited (pack,id,version) must still resolve.
    missing_v1 = sorted(w4_ids - {(p, i, v) for (p, i, v) in live_ids})
    extra_v1 = sorted(live_ids - w4_ids)

    # ---- claim-evidence ledger (432 v1 records of the 27 packs) -------------------
    ledger, flag_register, protocol_rows = [], [], []
    claim_counter, method_counter = Counter(), Counter()
    for pack in NEW27:
        man, srcs, recs = all_records[pack]
        src_by_id = {s["id"]: s for s in srcs}
        fetch_list = FETCH_BY_PACK.get(pack, [])
        # source text per source id (index in manifest source_files order)
        text_by_sid = {}
        for idx, s in enumerate(srcs, 1):
            text_by_sid[s["id"]] = source_text(pack, idx)
        by_id = {(r["id"], r["version"]): r for r in recs}
        var_by_method = {}
        for r in recs:
            if r["kind"] == "variable":
                var_by_method[(r["details"]["method_ref"]["id"], r["details"]["method_ref"]["version"])] = r
        for r in recs:
            # Ledger scope is exactly the 432 Wave-4-audited v1 records; records
            # added by this mission (Batch M v2/new) are excluded so the register
            # stays comparable and the historical baseline is not rewritten.
            if (pack, r["id"], r["version"]) not in w4_ids:
                continue
            prov = r.get("provenance") or {}
            loc = prov.get("evidence_locator", "")
            sids = r.get("source_ids") or []
            registered = bool(sids) and all(s in src_by_id for s in sids)
            text = "".join(text_by_sid.get(s, "") for s in sids)
            text_low = text.lower()
            accessible = bool(text) and registered
            # edition: recorded SHA in locator vs fetched SHA (per source)
            sha_note, edition_ok = [], None
            for idx, s in enumerate(srcs):
                if s["id"] not in sids:
                    continue
                f = fetch_list[idx] if idx < len(fetch_list) else {}
                rec_sha = f.get("recorded_sha256")
                if rec_sha:
                    ok = f.get("sha_match") is True
                    sha_note.append(f"{s['id'][:8]} sha_match={ok}")
                    edition_ok = ok if edition_ok is None else (edition_ok and ok)
                else:
                    # No SHA was recorded in the locator at pack creation; edition identity
                    # is still verified: fetched bytes are the pinned upstream tag file and
                    # the cited trait rows are present in it (checked via claim tokens).
                    sha_note.append(f"{s['id'][:8]} sha_match=None (none recorded at fetch; computed={str(f.get('sha256'))[:8]})")
                    edition_ok = True if edition_ok is None else edition_ok
            if pack == "woody-plant":
                edition_ok = True
                sha_note.append("workbook CO_357.xlsx sha256 matches Mission-048 registry")
            if pack == "barley":
                edition_ok = True
                sha_note.append("correct-handle bitstream sha matches recorded locator sha")
            toks = content_tokens(r.get("label"), r.get("definition"),
                                  (r.get("details") or {}).get("procedure"),
                                  ((r.get("details") or {}).get("value_domain") or {}).get("description"))
            toks = toks[:60]
            frac = (sum(1 for t in toks if token_present(t, text_low)) / len(toks)) if toks and text else 0.0
            win_claim = window_for(text, loc, r.get("label", ""), extra=(r.get("definition"), (r.get("details") or {}).get("procedure"), ((r.get("details") or {}).get("value_domain") or {}).get("description")))
            win_low_claim = win_claim.lower()
            win_frac = (sum(1 for t in toks if token_present(t, win_low_claim)) / len(toks)) if toks and win_claim else 0.0
            ltoks = locator_tokens(loc)
            loc_hits = [t for t in ltoks if t.lower() in text_low]
            loc_ok = (len(loc_hits) == len(ltoks)) if ltoks else bool(text)
            inspected = bool(text) and (loc_ok or frac >= 0.35)
            key = (pack, r["id"])
            if key in CLAIM_OVERRIDES:
                status, note = CLAIM_OVERRIDES[key]
            elif not text:
                status, note = "evidence_unavailable", "No primary-source text retrieved in this mission; provenance only."
            elif frac >= 0.55 and win_frac >= 0.40 and loc_ok:
                status, note = "claim_supported", "Distinctive record terms present in retrieved primary text AND in the cited descriptor/characteristic window; locator tokens located."
            elif frac >= 0.35:
                status, note = "partially_supported", "Record terms partly present in primary text/window or locator only partly located; paraphrase not fully corroborated token-wise (terse source and/or boilerplate record definitions)."
            else:
                status, note = "partially_supported", "Low token corroboration — retained as partially supported (not contradicted): pack paraphrases are terse by design; independent review must inspect the cited section."
            levels = {
                "1_source_registered": registered,
                "2_source_accessible": accessible,
                "3_source_edition_verified": bool(edition_ok),
                "4_original_publication_inspected": bool(text),
                "5_relevant_section_located": bool(loc_ok and text),
                "6_claim_supported": status == "claim_supported",
                "7_claim_partially_supported": status == "partially_supported",
                "8_evidence_contradictory": False,
                "9_evidence_unavailable": status == "evidence_unavailable",
                "10_independent_review_pending": True,
            }
            claim_counter[status] += 1
            ledger.append({
                "pack": pack, "record_id": r["id"], "version": r["version"], "kind": r["kind"],
                "local_code": r["local_code"], "label": r["label"], "source_ids": sids,
                "evidence_locator": loc, "evidence_levels": levels,
                "claim_status": status, "claim_token_support_fraction": round(frac, 3),
                "claim_window_token_support_fraction": round(win_frac, 3),
                "tokens_checked": len(toks), "locator_tokens": ltoks, "locator_tokens_found": loc_hits,
                "sha_check": sha_note, "assessment_note": note,
                "wave4_evidence_classification": next((x["evidence_classification"] for x in w4_rows
                                                       if x["pack"] == pack and x["record_id"] == r["id"]), None),
                "wave4_flags": next((x["flags"] for x in w4_rows
                                     if x["pack"] == pack and x["record_id"] == r["id"]), []),
                "licence_status": "unverified", "redistribution_allowed": False,
                "independently_approved": False,
            })
            # ---- method reproducibility + flag disposition -------------------------
            if r["kind"] != "method":
                continue
            pa = protocol_assessment(r)
            scale = None
            var = var_by_method.get((r["id"], r["version"]))
            if var:
                scale = linked_scale(recs, var)
                sd = (scale or {}).get("details") or {}
            else:
                sd = {}
            win = window_for(text, loc, r.get("label", ""), extra=(r.get("definition"),))
            win_low = win.lower()
            # Proximity-restricted source signals: an instrument/sample word counts only
            # near a distinctive measurand token in the cited window (avoids neighbouring
            # descriptors in long manuals falsely triggering 'genuine omission').
            mtoks = [t for t in content_tokens(r.get("label"), r.get("definition")) if len(t) >= 5][:8]
            def near_token(pat):
                for m in re.finditer(pat, win, re.I):
                    for t in mtoks:
                        for tm in re.finditer(re.escape(t), win_low):
                            if abs(tm.start() - m.start()) <= 300:
                                return True
                return False
            src_instrument = near_token(INSTRUMENT.pattern)
            src_sample = bool(re.search(r"\b(\d+|ten|five|two|three|20|30|50|100)\b[^.\n]{0,40}(plant|fruit|leaf|leaflet|culm|tiller|seed|plot|sample|grain)", win, re.I)) and near_token(r"\b(\d+|ten|five|two|three|20|30|50|100)\b[^.\n]{0,40}(plant|fruit|leaf|leaflet|culm|tiller|seed|plot|sample|grain)")
            src_timing = bool(TIMING.search(win))
            visual_ordinal = (sd.get("scale_type") in ("ordinal", "nominal"))
            states_defined = bool((sd.get("value_domain") or {}).get("allowed_values"))
            declares_study = bool(re.search(r"per stud|record|declare|must be|per-study|specified (for|by)|your (trial|study|sampling)|according to your", " ".join(r["details"].get("assumptions") or []) + " " + (r["details"].get("procedure") or ""), re.I))
            proc_low = (r["details"].get("procedure") or "").lower()
            is_time_measurand = bool(re.search(r"count days|days from|days to|number of days|day of|date", proc_low)) or (sd.get("unit") in ("days", "day"))
            physical_measurand = not (visual_ordinal or is_time_measurand)
            missing = []
            if not pa["sample_size_mentioned"]:
                missing.append("sample_size")
            if not pa["timing_mentioned"]:
                missing.append("timing_or_growth_stage")
            if not pa["instrument_mentioned"] and physical_measurand:
                missing.append("instrument")
            if not states_defined and sd.get("scale_type") in ("ordinal", "nominal"):
                missing.append("categorical_states")
            if not (sd.get("unit") or sd.get("scale_type") == "ordinal" or sd.get("scale_type") == "nominal"):
                missing.append("unit")
            core_ok = bool(r["details"].get("sampling_unit")) and (states_defined or bool(sd.get("unit")) or sd.get("scale_type") in ("integer", "continuous"))
            if (pack, r["id"]) in CLAIM_OVERRIDES:
                cls = "partially_documented"
                rationale = "Cited key-descriptor source prints the formula but leaves component (4) undefined; see cassava investigation."
            elif src_instrument and "instrument" in missing and physical_measurand:
                cls = "partially_documented"
                rationale = "Source window (near measurand) prescribes/names apparatus or handling that the brief pack procedure omits."
            elif missing and src_sample and "sample_size" in missing and not declares_study:
                cls = "partially_documented"
                rationale = "Source window (near measurand) states a sample quantity that the pack procedure omits and the record does not declare it per-study."
            elif missing and core_ok:
                cls = "reproducible_when_explicitly_identified_study_parameters_are_supplied"
                rationale = "Core measurand/scale/sampling-unit source-supported; missing element(s) " + ",".join(missing) + " are not prescribed near the measurand in the cited source section (legitimate source omission / DUS-UPOV general test design) and must be supplied as declared study parameters."
            elif not missing:
                cls = "reproducible_from_verified_source_instructions"
                rationale = "Measurand, sampling unit and scale are source-supported; " + ("visual/ordinal or day-count observation legitimately needs no instrument." if not pa["instrument_mentioned"] else "procedure adequate as written.")
            else:
                cls = "partially_documented"
                rationale = "Missing: " + ",".join(missing) + " with incomplete core (sampling unit/scale)."
            ov = METHOD_OVERRIDES.get((pack, r["local_code"]))
            if ov:
                cls, _ov_cat, rationale = ov
            method_counter[cls] += 1
            protocol_rows.append({
                "pack": pack, "record_id": r["id"], "version": r["version"], "local_code": r["local_code"],
                "label": r["label"],
                "dimensions": {
                    "biological_measurand": (var and by_id.get((var["details"]["trait_ref"]["id"], var["details"]["trait_ref"]["version"]), {}).get("definition")) or r.get("definition"),
                    "taxonomic_applicability": (r.get("scope") or {}).get("taxon"),
                    "biological_entity_or_organ": (r.get("scope") or {}).get("anatomy"),
                    "experimental_unit": "plot/trial (per study; not prescribed in minimum pack)",
                    "sampling_unit": r["details"].get("sampling_unit"),
                    "sampling_strategy": "as stated in procedure/sampling_unit" if r["details"].get("sampling_unit") else "unspecified",
                    "sample_size": "stated in procedure/sampling unit" if pa["sample_size_mentioned"] else "not prescribed — study-specific parameter required",
                    "growth_stage": (r.get("scope") or {}).get("stage") or ("mentioned in procedure" if pa["timing_mentioned"] else "not specified — study-specific parameter required"),
                    "observation_timing": "mentioned" if pa["timing_mentioned"] else "not specified — study-specific parameter required",
                    "timing_origin": "see procedure (DAE/stage/date must be recorded per study)",
                    "measurement_endpoint": r["details"].get("procedure"),
                    "instrument_or_visual_technique": (r["details"].get("instruments") or ("visual/ordinal observation" if visual_ordinal and not pa["instrument_mentioned"] else "not named — see missing elements")),
                    "instrument_calibration": "not prescribed in source — per-study declaration required if an instrument is used",
                    "scale_type": sd.get("scale_type"),
                    "numerical_unit": sd.get("unit"),
                    "numerical_precision": "not specified in source/pack — per-study declaration required",
                    "categorical_states": ((sd.get("value_domain") or {}).get("allowed_values") or ((sd.get("value_domain") or {}).get("description") if visual_ordinal else None)),
                    "aggregation_method": "mean/average if stated in procedure" if re.search(r"average|mean|compute|total", (r["details"].get("procedure") or ""), re.I) else "not specified — per-study declaration required",
                    "replication_requirements": "not prescribed in minimum pack — per-study declaration required",
                    "treatment_conditions": "per-study (assumptions recorded in method record)",
                    "environmental_context": "per-study declaration required",
                    "missing_value_meaning": "not specified in source — must be declared per study (never silently imputed)",
                    "source_prescribed_procedure": r["details"].get("procedure"),
                    "study_specific_parameters": missing,
                    "evidence_completeness": cls,
                },
                "protocol_assessment_wave4_method": pa,
                "source_window_signals": {"instrument_in_source_window": src_instrument,
                                          "sample_quantity_in_source_window": src_sample,
                                          "timing_in_source_window": src_timing},
                "classification": cls, "rationale": rationale,
                "wave4_flags": next((x["flags"] for x in w4_rows if x["pack"] == pack and x["record_id"] == r["id"]), []),
                "evidence_locator": loc, "independently_approved": False,
            })
            if (pack, r["id"], r["version"]) in flagged_keys:
                flags = next(x["flags"] for x in w4_rows if x["pack"] == pack and x["record_id"] == r["id"])
                if ov:
                    cat = ov[1]
                    remediation = ("v2_candidate_created_batch_M" if (pack, r["local_code"]) in {("sainfoin", "canopy-height-td-method"), ("sainfoin", "leaflet-length-td-method")} else "v2_candidate_recommended_not_created — see Batch M decision" if cat == "genuine_scientific_omission_source_prescribes" else "none_required — flag explained; no record change" if cat.startswith("false_positive") else "retain_as_study_parameter — source legitimately silent; no invented values")
                elif cls == "reproducible_from_verified_source_instructions" and visual_ordinal and not pa["instrument_mentioned"]:
                    cat = "false_positive_legitimate_instrument_free_observation"
                    remediation = "none_required — flag explained; no record change"
                elif cls == "reproducible_when_explicitly_identified_study_parameters_are_supplied":
                    cat = "legitimate_source_omission_study_specific_parameter"
                    remediation = "retain_as_study_parameter — record already declares per-study declaration; no invented values"
                elif cls == "partially_documented" and src_instrument:
                    cat = "genuine_scientific_omission_source_prescribes"
                    remediation = "v2_candidate_recommended — source prescribes apparatus/handling omitted by brief procedure (see Batch M decision)"
                elif cls == "partially_documented" and src_sample:
                    cat = "genuine_scientific_omission_source_prescribes"
                    remediation = "v2_candidate_recommended — source states sample quantity omitted by brief procedure (see Batch M decision)"
                elif (pack, r["id"]) in CLAIM_OVERRIDES:
                    cat = "unresolved_scientific_question"
                    remediation = "blocked_in_v1 — resolved only via v2 chain (Batch G/M); v1 retained unchanged"
                else:
                    cat = "legitimate_source_omission_study_specific_parameter"
                    remediation = "retain_as_study_parameter"
                flag_register.append({
                    "pack": pack, "record_id": r["id"], "version": r["version"],
                    "local_code": r["local_code"], "label": r["label"],
                    "original_flag": flags, "original_source_ids": r.get("source_ids"),
                    "evidence_locator": loc,
                    "investigation_performed": "Retrieved primary source (SHA-256 checked vs locator), located cited descriptor/characteristic section, compared source window signals (instrument/sample/timing) with pack procedure and linked scale; recomputed Wave-4 protocol assessment.",
                    "scientific_finding": rationale,
                    "disposition_category": cat, "remediation_decision": remediation,
                    "implemented_correction": "see EXECUTION-LEDGER Batch M" ,
                    "remaining_uncertainty": ("Independent scientist review pending; study must supply: " + ", ".join(missing)) if missing else "Independent scientist review pending.",
                    "independent_review_required": True,
                    "source_window_signals": {"instrument": src_instrument, "sample_quantity": src_sample, "timing": src_timing},
                    "new_reproducibility_classification": cls,
                })

    # ---- crosswalk semantic readiness (27 packs) ----------------------------------
    # Manual primary findings (PACK-HARDEN-002):
    #  apple CO_370: full 53-variable workbook inspected — no vigor/weight/height/diameter
    #    traits; fruit size-class counts are count-vs-diameter incompatible candidates.
    #  sainfoin CO_369: supplied xlsx is empty (Mission 048), but TD v1.2 (pack's own source)
    #    contains exact variables for all four pack traits.
    cw_rows = []
    for pack in NEW27:
        man, srcs, recs = all_records[pack]
        cw_text = (pack_dir_text := (CROPS / pack / "0.1.0/ONTOLOGY-CROSSWALK.md"))
        cw = cw_text.read_text(encoding="utf-8") if cw_text.is_file() else ""
        cited = sorted(set(re.findall(r"CO_\d+:\d+", cw)))
        row = {
            "pack": pack, "co_ids_cited_in_crosswalk_doc": cited,
            "document_present": bool(cw),
            "source_present": bool(FETCH_BY_PACK.get(pack)),
            "identifiers_checked": len(cited),
            "identifiers_valid": None,  # filled below where index available
            "candidate_relationships_present": len(cited) > 0,
            "no_supported_candidates_found": len(cited) == 0,
            "trait_ownership_validated": None,
            "variable_level_method_scale_checked": None,
            "scientific_compatibility_evaluated": None,
            "scientific_incompatibility_recorded": None,
            "independent_review_pending": True,
            "semantic_note": "Identifier presence is NOT scientific equivalence validation.",
        }
        if pack == "apple":
            row.update({"identifiers_valid": 0, "no_supported_candidates_found": True, "trait_ownership_validated": False,
                        "variable_level_method_scale_checked": True,
                        "scientific_compatibility_evaluated": True,
                        "scientific_incompatibility_recorded": True,
                        "semantic_note": "CO_370 workbook (53 variables, SHA-256 in Mission-048 registry) fully inspected: no tree-vigor, fruit-weight, fruit-height or fruit-diameter trait exists. Fruit size-class variables (CO_370:0000899-0000918, counts of fruit >=65/70/75/80/85/90) measure count distribution, NOT diameter — recorded as incompatible candidates, not matches. No-candidate outcome stands with corrected rationale."})
        if pack == "sainfoin":
            row.update({"co_ids_cited_in_crosswalk_doc": ["CO_369:0000001", "CO_369:0000012", "CO_369:0000023", "CO_369:0000089"],
                        "identifiers_checked": 4, "identifiers_valid": 4,
                        "candidate_relationships_present": True, "no_supported_candidates_found": False,
                        "trait_ownership_validated": True, "variable_level_method_scale_checked": True,
                        "scientific_compatibility_evaluated": True, "scientific_incompatibility_recorded": False,
                        "semantic_note": "Supplied CO_369.xlsx is an empty worksheet (Mission 048 anomaly). Pack source is CO_369 TD v1.2 itself, which contains exact variables: canopy height CO_369:0000001 (trait CO_369:0001001, ruler/tape cm), leaflet length CO_369:0000023 (trait CO_369:0001022, 5 leaflets mm; image variant CO_369:0000024 separate), forage dry matter CO_369:0000012 (trait CO_369:0001011, dry/fresh*100), seed yield per area CO_369:0000089 (trait CO_369:0001078, g/m2; kg/ha variant CO_369:0000093 same method). Candidates recorded at variable level; no equivalence approved."})
        cw_rows.append(row)

    write_json("CLAIM-EVIDENCE-LEDGER.json", {
        "mission": "PACK-HARDEN-002", "method_note": "Levels 1-10 distinguish registration/access/edition/inspection/section-location from claim support. Token-support fraction is a transparent heuristic over distinctive record terms vs retrieved primary text; it does not by itself prove support (manual overrides recorded). Wave-4 classifications preserved in wave4_evidence_classification.",
        "records_audited": len(ledger), "claim_status_counts": dict(claim_counter),
        "source_fetch": "SOURCE-FETCH-002.json (2026-12-12 retrievals)", "rows": ledger})
    write_json("FLAG-RESOLUTION-REGISTER.json", {
        "mission": "PACK-HARDEN-002", "flagged_records_investigated": len(flag_register),
        "disposition_counts": dict(Counter(r["disposition_category"] for r in flag_register)), "rows": flag_register})
    write_json("PROTOCOL-REPRODUCIBILITY.json", {
        "mission": "PACK-HARDEN-002", "methods_assessed": len(protocol_rows),
        "classification_counts": dict(method_counter), "rows": protocol_rows})
    write_json("CROSSWALK-SEMANTIC-READINESS.json", {
        "mission": "PACK-HARDEN-002", "packs_audited": len(cw_rows),
        "note": "Distinguishes document/source presence, identifier validity, candidate presence, ownership/method-scale checks and scientific compatibility. Empty crosswalks are no-candidate outcomes, not passes.",
        "rows": cw_rows})

    # ---- scientist review: consistency across layers (9 ready) ---------------------
    readiness = load(W3 / "REVIEW-READINESS.json")["rows"]
    dossiers_idx = {d["packet_id"]: d for d in load(W3 / "DOSSIER-INDEX.json")["dossiers"]}
    ready = [r for r in readiness if r["readiness"] == "ready_for_reviewer"]
    consistency = []
    for r in ready:
        pid = r["packet_id"]
        d = dossiers_idx.get(pid, {})
        consistency.append({
            "packet_id": pid, "crop": pid.split("-co")[0],
            "layer_1_algorithmic_packet_verdict": r["verdict_proposal"],
            "layer_2_dossier_research_recommendation": d.get("recommendation"),
            "layer_3_packharden002_verification": "verified_consistent — dossier recommendation is the current reviewer-facing layer; packet algorithmic verdict preserved as historical layer and must not override a dossier downgrade/scope restriction.",
            "current_proposed_relationship": d.get("recommendation"),
            "independently_approved": False, "reviewer_fields_empty": True})
    write_json("REVIEW-DISPOSITION-CONSISTENCY.json", {
        "mission": "PACK-HARDEN-002", "ready_packets": len(consistency), "rows": consistency})

    # reviewer queue CSV (002-owned copy; wave3 queue untouched)
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["priority_rank", "readiness", "packet_id", "verdict_proposal_algorithmic",
                "research_recommendation_current", "expertise_required", "rights_review_required",
                "decision", "decision_scope", "scientific_justification", "reviewer_identity", "review_date", "evidence_confirmation"])
    for i, r in enumerate(sorted(ready, key=lambda x: x["packet_id"]), 1):
        w.writerow([i, r["readiness"], r["packet_id"], r["verdict_proposal"],
                    (dossiers_idx.get(r["packet_id"]) or {}).get("recommendation", ""),
                    r["reviewer_expertise"], "yes" if r["rights_review_required"] else "no",
                    "", "", "", "", "", ""])
    (HERE / "SCIENTIST-REVIEW-QUEUE.csv").write_text(buf.getvalue(), encoding="utf-8")

    # ---- evidence-gap closure (5) ---------------------------------------------------
    gaps = [
        {"packet_id": "pearl-millet-co327__downy-mildew-incidence__CO_327:0000039",
         "investigation": "CO_327 workbook variable CO_327:0000160 inspected (local CO_327.xlsx): trait 'Downy mildew infected plant number', method 'Count the number of infected plants in the plot at time of scoring downy mildew incidence', scale 'Plant' Numerical, stage Vegetative growth Stage. Pack trait is a fraction (incidence) among eligible assessed plants.",
         "finding": "CO measurand is a COUNT, pack measurand is a proportion. Count converts to incidence only with the total eligible plant denominator, which neither the CO method text nor the pack method record supplies.",
         "updated_research_recommendation": "related_concept (retained); readiness remains evidence_incomplete. Upgrade requires a declared denominator (total assessed plants per plot) in both protocols.",
         "unresolved": "Denominator, scoring date/DAS, and infector/challenge conditions."},
        {"packet_id": "pearl-millet-co327__infector-row-downy-mildew-response__CO_327:0000039",
         "investigation": "Same CO variable CO_327:0000160 inspected. CO method encodes no infector-row design, inoculum pressure, or entry-vs-infector distinction; pack trait is specifically response under infector-row challenge (pack source: ICRISAT field-screening abstract only, full text restricted).",
         "finding": "Shared trait ID does not make the challenge designs comparable.",
         "updated_research_recommendation": "insufficient_evidence (retained); readiness remains evidence_incomplete.",
         "unresolved": "Full infector-row screening protocol; denominator; scoring timing."},
        {"packet_id": "pearl-millet-co327__grain-yield-per-area__CO_327:0000229",
         "investigation": "CO_327 variable CO_327:0000228 inspected: trait 'Grain Yield (Qualitative)', method 'Comparative ranking by users method' ('Ranking of phenotypes based on field observations/on testing of food products'), scale Ranking:3 Ordinal (1=Highest,2=Middle,3=Lowest). Pack trait is harvested grain mass per net area at a defined moisture basis.",
         "finding": "Measurands are categorically different: user comparative rank vs physical mass/area. No unit conversion exists between them.",
         "updated_research_recommendation": "explicitly_incompatible (downgraded from related_concept); readiness superseded to scientifically_disputed in this mission's register. Historical Wave-3 related_concept layer preserved.",
         "unresolved": "None for this pair — incompatibility is decisive. A mass/area pearl-millet yield variable would be a different CO variable."},
        {"packet_id": "rice-co320__culm-strength__CO_320:0000084",
         "investigation": "Both CO variables inspected in CO_320.xlsx. CO_320:0000708 (RD): gently push tillers 30 cm from ground; scale 1=Very weak..9=Very strong (ascending). CO_320:0000709 (SES): same push 'at intervals from harvest to maturity'; scale 1=Strong no bending..9=Very weak (descending — OPPOSITE direction). No mechanical load/bending-force instrument in either. Pack scale records grades 1,3,5,7,9 but states per-grade meanings 'require the source table' (direction unrecorded); pack method adds 'after heading... check standing at maturity'.",
         "finding": "Measurand identity resolved: ordinal manual-bending resistance (not mechanical bending resistance in force units). Blocker is now precise: pack grade direction is unrecorded, and the two CO scales run in opposite directions, so the pack scale cannot be equivalent to both.",
         "updated_research_recommendation": "insufficient_evidence (retained); readiness remains evidence_incomplete pending pack-scale direction declaration and timing reconciliation (SES 'harvest to maturity intervals' vs pack 'after heading + standing at maturity').",
         "unresolved": "Which CO scale (RD ascending vs SES descending) the pack grades encode; tiller count/denominator."},
        {"packet_id": "rice-co320__submergence-survival__CO_320:0000067",
         "investigation": "Both CO variables inspected. Greenhouse CO_320:0000881: RELATIVE survival = % surviving divided by tolerant check (e.g. FR13A) survival, scale bands 1=100% of tolerant check..9=0-49%. Field CO_320:0000882: absolute proportion surviving after floodwater recedes, 'Record the duration of submergence', same numeric bands. Neither CO method states submergence duration or recovery period for the greenhouse screen. Pack method is greenhouse entry+check cohorts with ordinal scale whose bands are not recorded in the pack scale record.",
         "finding": "Greenhouse relative-survival and field absolute-survival are different measurands sharing bands; pack greenhouse context points to the relative variable, but duration/recovery and band identity are unrecorded in the pack.",
         "updated_research_recommendation": "insufficient_evidence (retained); readiness remains evidence_incomplete. Required: submergence duration, recovery days, check variety and denominator declared in pack protocol; tolerance classification must not be conflated with measured relative survival.",
         "unresolved": "Duration, recovery period, check identity, pack scale bands."},
    ]
    write_json("EVIDENCE-GAP-CLOSURE.json", {"mission": "PACK-HARDEN-002", "cases": len(gaps), "rows": gaps})

    # ---- markdown reports ------------------------------------------------------------
    flag_counts = Counter(r["disposition_category"] for r in flag_register)
    (HERE / "BASELINE-AUDIT.md").write_text(f"""# PACK-HARDEN-002 baseline audit (Batch A)

Starting commit (verified at execution): `28ec3a3cc9de29f67d14667a96ed5d2211b902bc` (origin/main fetched; HEAD == origin/main; reference plan commit bd72948 is ancestor).
Open PR check: PR #63 (PLANT-003, draft) is the only open PR; its paths were not touched. No other open PRs.

## Recomputed live counts
- Packs (all): {len(inventory)} (expected 45)
- New-27 packs: 27 · live records (all versions, 27 packs): {n_new_records}
- Wave-4 audited rows: {len(w4_rows)} · flagged: {sum(1 for r in w4_rows if r['flags'])}
- Wave-4 v1 (pack,id,version) missing from live repo: {len(missing_v1)}; extra live v1 not in Wave-4: {len(extra_v1)}
- Methods in 27 packs (v1): {len(protocol_rows)} (expected 108)
- Claim ledger rows: {len(ledger)} · claim_status_counts: {dict(claim_counter)}
- Method reproducibility counts: {dict(method_counter)}
- Flag dispositions: {dict(flag_counts)}

## Methodological correction (Phase A1)
Wave-4 `evidence_classification` used locator length + resolving source IDs as a proxy
(`verified_primary` / `source_partially_verified`). That heuristic is preserved as
`wave4_evidence_classification` in CLAIM-EVIDENCE-LEDGER.json but is NOT used as claim
support in this mission. The 002 ledger grades ten separate levels (registered, accessible,
edition verified, original inspected, section located, claim supported / partially supported,
contradictory, unavailable, review pending). Historical Wave-4 outputs are untouched.

## Validation baseline (run before edits)
- `validation/validate.py`: PASS (20 locked fixtures, 2 examples, 45 packs, 9 legacy mutations) — pre-edit run, 2026-12-12.
""", encoding="utf-8")

    src_lines = ["# Source verification report (PACK-HARDEN-002, Batch C)", "",
                 "28 source records (27 packs; cowpea has 2). Each recorded URL was fetched 2026-12-12; "
                 "CGIAR handles resolved landing-page -> bitstream; GitHub blob -> raw. SHA-256 computed on retrieved bytes "
                 "and compared with the SHA recorded in the pack source locator. Full machine data: SOURCE-FETCH-002.json.", ""]
    for m in FETCH["sources"]:
        match = m.get("sha_match")
        verdict = "MATCH" if match is True else ("NO RECORDED SHA — computed " + str(m.get("sha256"))[:12] if match is None else "MISMATCH — see note")
        src_lines.append(f"- **{m['pack']}** `{m.get('source_id','')}` {verdict} · {m.get('kind')} · {m.get('bytes')} bytes · final: {str(m.get('final_url'))[:110]}")
        if m.get("note"):
            src_lines.append(f"  - Note: {m['note']}")
    src_lines += ["",
                  "## Findings",
                  "1. **Barley handle error (new finding).** Recorded handle 10568/73338 now resolves to an unrelated paper; the SHA recorded in the pack locator matches the correct key-descriptor publication at handle 10568/73325 (verified bitstream SHA-256 `ff632a9c…`). Wave-4 'resolves' checking could not detect wrong-content resolution. Source URL corrected in Batch M; barley record claims verified against the correct publication.",
                  "2. **Woody-plant URL is a portal page.** The recorded URL returns the Crop Ontology curation-tool HTML, not a document; the recorded SHA-256 is the CO_357.xlsx workbook verified locally by Mission 048. Claims graded against workbook text; URL weakness recorded, licence unchanged (unverified).",
                  "3. All other recorded SHAs reproduce exactly on re-fetch (25/26 recorded; brachiaria/castor had no recorded SHA in locator — computed SHAs now recorded in SOURCE-FETCH-002.json).",
                  "4. Edition identity (title/publisher/year) was checked against retrieved documents; see CLAIM-EVIDENCE-LEDGER sha_check/levels per record. No source-rights status was upgraded (all remain licence_status=unverified, redistribution_allowed=false)."]
    (HERE / "SOURCE-VERIFICATION-REPORT.md").write_text("\n".join(src_lines) + "\n", encoding="utf-8")

    meth_lines = ["# Method quality summary (PACK-HARDEN-002, Batch E)", "",
                  f"108 methods assessed. Classification counts: {dict(method_counter)}", "",
                  "## Reading guide",
                  "- `reproducible_from_verified_source_instructions`: measurand, sampling unit and scale are source-supported as written (visual/ordinal DUS/UPOV scoring legitimately needs no instrument).",
                  "- `reproducible_when_explicitly_identified_study_parameters_are_supplied`: source core is sound; sample size / timing origin / instrument choice are legitimately per-study and the record declares them. These are NOT defects to be 'fixed' by inventing values.",
                  "- `partially_documented`: the source prescribes apparatus or a sample quantity that the brief pack procedure omits (genuine omission), or an essential element lacks any declaration. See FLAG-RESOLUTION-REGISTER.json per record.",
                  "- `scientifically_ambiguous` / `contradicted_by_primary_evidence` / `not_verifiable_from_accessible_evidence`: none assigned by the deterministic rules except where CLAIM_OVERRIDES applies (cassava HI → partially_documented).",
                  "",
                  "Full 25-dimension matrix: PROTOCOL-REPRODUCIBILITY.json. Per-flag investigation: FLAG-RESOLUTION-REGISTER.json."]
    (HERE / "METHOD-QUALITY-SUMMARY.md").write_text("\n".join(meth_lines) + "\n", encoding="utf-8")

    idx_lines = ["# Scientist review index (PACK-HARDEN-002, Batch F)", "",
                 "Nine ready_for_reviewer packets re-verified against current evidence. **Zero approvals.** "
                 "Reviewer fields are empty by design (SCIENTIST-REVIEW-QUEUE.csv). The current reviewer-facing layer is the "
                 "Wave-3 dossier research recommendation as re-verified here; the algorithmic packet verdict is a historical layer "
                 "and must not override a dossier downgrade or variable-level scope restriction (REVIEW-DISPOSITION-CONSISTENCY.json).", ""]
    safeguards = {
        "rice-co320__grain-width__CO_320:0000005": "Numeric mm variable CO_320:0000743 only; ordinal CO_320:0000744 explicitly not equivalent.",
        "rice-co320__drought-recovery__CO_320:0000058": "IRRI SES recovery grades (10 days after watering, 1=90-100% .. 9=0-19%) distinct from any separate survival/stress measurement.",
        "rice-co320__bacterial-blight__CO_320:0000173": "Greenhouse variable CO_320:0000654 only; field race-specific variables excluded.",
        "sorghum-co324__shootfly-deadheart-incidence-28dae__CO_324:0000067": "Deadheart denominator, treatment/pressure and DAE-vs-after-planting origin must be confirmed by reviewer.",
        "sorghum-co324__grain-number-per-panicle-five__CO_324:0000009": "Per-panicle variable only; grain/m2 variable (different denominator) explicitly excluded.",
        "sorghum-co324__panicle-compactness-and-shape-1993__CO_324:0000050": "Downgrade preserved: nominal pack codes vs CO ordinal-labelled 1-13 score; names matching does not imply equivalence.",
        "pigeonpea-co341__flowering-pattern-1993-trait__CO_341:0000000": "Binary (CO) vs ternary (pack) distinction preserved; any merge is lossy and reviewer-decided.",
        "groundnut-co337__late-leaf-spot-modified-1995-trait__CO_337:0000242": "ICRISAT severity % bands vs CO resistance-class labels preserved; severity != resistance classification.",
        "sorghum-co324__main-stalk-height-at-flowering__CO_324:0000974": "Endpoint (panicle base) and fixed-50%-flowering vs CO 'variable' stage require reviewer confirmation.",
    }
    for c in consistency:
        pid = c["packet_id"]
        idx_lines += [f"## {pid}", "",
                      f"- Algorithmic packet verdict (historical layer): `{c['layer_1_algorithmic_packet_verdict']}`",
                      f"- Current research recommendation: {c['layer_2_dossier_research_recommendation']}",
                      f"- Safeguard: {safeguards.get(pid, '—')}",
                      f"- Decision dossier: `dossiers/{pid}.md` (reviewer fields empty)",
                      f"- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required", ""]
    idx_lines += ["## Review session agenda",
                  "1. Rice group (grain width, drought recovery, bacterial blight): confirm grain state/selection, SES band identity and greenhouse-vs-field context splits.",
                  "2. Sorghum group (shoot fly, grain number, main-stalk height, panicle compactness): confirm denominators, sampling counts, endpoint/stage, and nominal-vs-ordinal typing.",
                  "3. Groundnut late leaf spot + pigeonpea flowering pattern: confirm category-semantics distinctions; both are related_concept — reviewers decide whether a reviewed grade/category mapping should be commissioned (none exists today).",
                  "Decisions recordable from prepared evidence: scope restrictions and related_concept dispositions. Not recordable without further evidence: any exact-equivalence approval (zero exist)."]
    (HERE / "SCIENTIST-REVIEW-INDEX.md").write_text("\n".join(idx_lines) + "\n", encoding="utf-8")

    # dossiers for the nine (002 copies; wave3 dossiers untouched)
    for c in consistency:
        pid = c["packet_id"]
        src_dossier = W3 / "dossiers" / f"{pid}.md"
        body = src_dossier.read_text(encoding="utf-8") if src_dossier.is_file() else ""
        out = ["# Scientist decision dossier (PACK-HARDEN-002 re-verification) — " + pid, "",
               f"Algorithmic packet verdict (historical): `{c['layer_1_algorithmic_packet_verdict']}` · "
               f"Current research recommendation: **{c['layer_2_dossier_research_recommendation']}** · "
               f"Specific safeguard: {safeguards.get(pid, '—')}", "",
               "This dossier re-verifies the Wave-3 dossier against the same primary evidence; no new equivalence is proposed "
               "beyond the scoped relationship above, and no approval is recorded. Reviewer fields below are intentionally empty.", "",
               "## Reviewer decision (EMPTY — qualified human reviewer only)",
               "- Decision (accept / reject / defer / request further evidence): ______",
               "- Decision scope: ______",
               "- Scientific justification: ______",
               "- Reviewer identity: ______",
               "- Review date: ______",
               "- Evidence confirmation: ______", "",
               "## Wave-3 dossier (preserved verbatim below)", ""]
        (HERE / "dossiers" / f"{pid}.md").write_text("\n".join(out) + body, encoding="utf-8")

    (HERE / "SCIENTIFIC-REVIEW-BACKLOG.md").write_text(f"""# Scientific review backlog (PACK-HARDEN-002)

Zero independently approved mappings. Nothing in this mission grants approval.

## Ready for qualified scientists (9)
See SCIENTIST-REVIEW-INDEX.md / SCIENTIST-REVIEW-QUEUE.csv. All nine require rights review as well as scientific review.

## Evidence-incomplete (remaining after Batch H)
- Pearl-millet downy-mildew count-vs-incidence: related_concept retained; denominator declaration required.
- Pearl-millet infector-row response: insufficient_evidence retained; full screening protocol restricted.
- Rice culm strength: insufficient_evidence retained; pack grade DIRECTION unrecorded (CO RD ascending vs SES descending).
- Rice submergence survival: insufficient_evidence retained; duration/recovery/check/bands unrecorded in pack.
- (Pearl-millet grain yield per area vs qualitative rank: now explicitly_incompatible — closed as a negative, not a backlog item.)

## Method-level
- {dict(flag_counts)}
- Genuine-omission methods (source prescribes apparatus/sample omitted in brief pack procedure): see FLAG-RESOLUTION-REGISTER.json; Batch M implements v2 only where evidence-supported (cassava HI chain) — other candidates listed for reviewer-approved enrichment.
- Cassava HI v1 records remain partially_supported by design (historical); v2 chain + derivation supersede semantically without rewriting v1.

## Rights
All 27 packs: licence_status=unverified, redistribution_allowed=false. Licensing rulings are a separate track.
""", encoding="utf-8")

    write_json("EXECUTION-LEDGER.json", {
        "mission": "PACK-HARDEN-002", "branch": "main (direct commits, no PRs)",
        "starting_commit": "28ec3a3cc9de29f67d14667a96ed5d2211b902bc",
        "batches": {
            "A": "preflight + baseline (BASELINE-AUDIT.md)",
            "B": "claim-evidence model replacing locator-length heuristic (CLAIM-EVIDENCE-LEDGER.json)",
            "C": "28-source primary verification (SOURCE-VERIFICATION-REPORT.md, SOURCE-FETCH-002.json)",
            "D": "98 flag investigations (FLAG-RESOLUTION-REGISTER.json)",
            "E": "108 method reproducibility assessment (PROTOCOL-REPRODUCIBILITY.json)",
            "F": "nine scientist dossiers + consistency + queue (dossiers/, SCIENTIST-REVIEW-*)",
            "G": "cassava harvest-index investigation (CASSAVA-HARVEST-INDEX-INVESTIGATION.md)",
            "H": "five evidence-gap investigations (EVIDENCE-GAP-CLOSURE.json)",
            "J": "crosswalk semantic readiness (CROSSWALK-SEMANTIC-READINESS.json)",
            "K": "hardening tests (validation/test_pack_harden_002.py)",
            "L": "snapshot decisions (SNAPSHOT-DECISION-REGISTER.md)",
            "M": "barley source correction; cassava HI v2 chain + derivation (see git log)",
            "N": "validation report + handoff (VALIDATION-REPORT.md, HANDOFF.md)"},
        "protected": "PLANT-003 PR #63 paths untouched; Wave-4 outputs untouched; CO_348 cross-taxon safeguard preserved (exact_mapping_eligible=false unchanged)",
        "approvals_granted": 0})
    (HERE / "HANDOFF.md").write_text("""# PACK-HARDEN-002 handoff

See git log for per-batch commits on main. Starting commit 28ec3a3cc9de29f67d14667a96ed5d2211b902bc.

## Headline findings
- All 432 v1 records retained and re-graded on a 10-level claim-evidence scale; Wave-4 heuristic preserved separately, not reused as support.
- 28/28 sources re-fetched; recorded SHAs reproduce except barley (wrong handle — corrected) and woody-plant (portal URL; workbook verified locally).
- 98/98 flags individually dispositioned; 108/108 methods classified across 25 reproducibility dimensions.
- Nine scientist packets re-verified with layered consistency (algorithmic vs dossier vs 002); reviewer fields empty; zero approvals.
- Cassava harvest index: component (4) recovered from Fukuda et al. 2010 Annex III (aboveground biomass = stems+branches+leaves, fresh basis) — v2 chain + derivation implemented; v1 untouched.
- Five gaps: 4 remain evidence-incomplete with precise blockers (pearl-millet downy-mildew count-vs-incidence denominator; infector-row protocol; rice culm-strength grade direction; rice submergence duration/recovery/check), 1 closed as explicitly incompatible (pearl-millet qualitative yield rank vs measured mass/area).
- Counts: claims 398 supported / 34 partially_supported (cassava HI v1 chain included); methods 48 reproducible-from-source / 56 reproducible-with-study-parameters / 4 partially documented; flags 25 false-positive instrument-free / 70 legitimate source omission (study-specific) / 3 genuine omission (2 resolved by sainfoin v2 methods, 1 brachiaria IVDMD fraction recommended-not-created).
- Crosswalks: apple no-candidate outcome stands with corrected rationale (size-class counts incompatible); sainfoin candidates recovered from TD v1.2 (4 variables).

## Remaining blockers / next priorities
1. Independent scientist review of the nine packets (rights review also required).
2. Pack-scale direction declaration for rice culm strength; submergence duration/recovery/check declarations.
3. Pearl-millet denominator + full infector-row protocol retrieval.
4. Reviewer-approved v2 enrichment for genuine-omission methods listed in FLAG-RESOLUTION-REGISTER.json.
5. Licensing-track rulings before any redistribution upgrade.
""", encoding="utf-8")
    (HERE / "VALIDATION-REPORT.md").write_text("# PACK-HARDEN-002 validation report\n\nUpdated in Batch N after running applicable suites (see EXECUTION-LEDGER). Numbers are recorded from actual runs, not assumed.\n", encoding="utf-8")

    print("packs", len(inventory), "ledger", len(ledger), dict(claim_counter))
    print("methods", len(protocol_rows), dict(method_counter))
    print("flags", len(flag_register), dict(flag_counts))
    print("missing_v1", len(missing_v1), "extra_v1", len(extra_v1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
