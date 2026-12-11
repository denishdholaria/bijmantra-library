# Mission 046 — Handoff: maize reproductive phenology corrections (candidate)

## Required scientific conclusion

**Are the existing maize anthesis, silking and ASI definitions sufficiently precise for reproducible
phenotyping, and what changes are justified by original scientific evidence?**

**Mostly yes on biology, no on precision details — and the manuals settle most questions.**

- **Source-verified (CIMMYT drought 2016 p.18–19; heat 2016 p.13–14, directly inspected):** daily
  plot-basis monitoring from first tassel emergence; 50% anthesis = ≥half plants with ≥1 extruded
  anther; 50% silking = first visible silk on ≥half plants; conversion to days after planting
  (GDD is a separate optional scale); `ASI = SD − AD`, mostly positive, negative valid (protogyny).
  v1 already had these events, the formula, signedness, and not-computable missing policies right.
- **Proposed corrections (16 additive v2, concepts unchanged):** separate individual-plant state /
  plot 50% event / elapsed-day value (anthesis, silking); record the day-origin ambiguity (manuals
  never state day 0 vs 1 — minimum 0 retained, declaration required, wheat DAE convention *not* imported);
  add leaf-whorl exception to method, GDD≠calendar-days guard, censored-event handling;
  **remove v1’s unsupported “uppermost reproductive ears” anatomy** (manuals specify no ear);
  ASI: explicit same-plot/same-origin/matched-threshold gates, missing/censored → not computable,
  interval-censored → bounds (labelled derived policy); derivation 056 v2 re-pins inputs to
  anthesis/silking variable **v2** and output ASI-variable v2 (formula unchanged). Frontiers 2012
  downgraded in citations to interpretation-only.
- **Unresolved (remain visible, not filled):** day-zero convention, visit clock, scored-ear population,
  barren/missing-ear/never-silk eligibility, censoring model — per-study declaration + reviewer Q1–Q4.
- **Qualified-human decisions needed:** packet Q1–Q7 in `REVIEWER-DECISION-PACKET.md`. No approval claimed.

## Numbers

| Item | Count |
|---|---|
| Records assessed | 16 (001–015, 056) |
| Evidence-backed corrections justified (`verified_original`) | 16 |
| Additive v2 created | 16 (pack 56 → 72 records; corpus 619 → 635) |
| retain_unchanged / quarantine | 0 / 0 (every target had at least a precision defect; none warranted quarantine) |
| ASI synthetic scenarios | 12/12 pass (incl. −3, 0, missing≠0, rejects, bounds) |
| reviewed_equivalent | 0 |

Completeness (tool-037 v1 → source-checked v2, 10 fields): anthesis 0.7692 → 7 present/2 ambiguous/1 unresolved;
silking 0.7692 → 5/3/2 (ear+barren genuinely unresolved); ASI 0.6154 → 7/2/1. See `MEASUREMENT-COMPLETENESS.json`.

## Audit trail

- Branch `research/maize-reproductive-phenology-046`, base `main` @ `e10f45d…` (PR #56 wheat still open
  draft — not used as base; Mission 046 verified unused; PRs #57/#58 separate scopes, no overlap).
- Touched: maize pack manifest/report/locks (additive only), 16 new `-v2` records, this report dir
  (9 files incl. `build_046.py`), `validation/test_maize_phenology_046.py`. **All 56 v1 records and their
  lock entries byte-unchanged** (git-verified tests).
- Validation: `validate.py` PASS (18 packs); validation suite **42 OK**; knowledge-operations **28 OK**.
- PR: draft #— (see final message). No merge/tag/approval/production integration. Rights: 7/7 sources
  unchanged, `unverified`, no redistribution.
- **Recommendation for Mission 047:** apply the same one-family method next to a family where a derived
  quantity depends on primaries (e.g. maize pollen-shedding duration in the heat manual, which derives
  from days-to-50%-anthesis) — or, if reviewers rule on Q1–Q4 first, commission the GDD parallel family (Q5)
  as new concepts rather than corrections. Do not bulk-edit other crops.
