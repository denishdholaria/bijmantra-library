# Mission 045 — Phenology semantics: stage, plot event, and observation date

Candidate semantics for the wheat pack. Three different things must never share one field:

## 1. Individual growth-stage state (per shoot/spike)

A Zadoks code describes **one shoot or inflorescence**:

| Code | Individual descriptor (CIMMYT Table 14.1 p.76; UPOV §8.3 p.22) |
|---|---|
| GS55 | ½ of head/inflorescence emerged |
| GS59 | emergence of head/inflorescence complete (base emerged) |
| GS61 (CIMMYT/Zadoks table) / GS60 (UPOV) | start of flowering / beginning of anthesis |
| GS65 | flowering half complete / anthesis half-way |

No percentage of a plot is contained in these descriptors. UPOV §8.3 in particular gives codes only.

## 2. Plot-assigned event date (CIMMYT operationalisation, Ch.14 pp.73–74)

A plot is assigned a stage when **50% of all culms** (after GS31; main culms up to GS31) have reached it.
Applied specifically:

- **GS55 heading date:** first visit at which ≥50% of stems show ≥half spike emerged.
  The common GS59 variant (base emerged on 50% of spikes, “full heading”) is a **different event**.
- **GS61 anthesis date:** first visit at which ≥50% of spikes show ≥1 extruded anther (mid-spike florets first).
  **GS65** (≈50% of spikes at 50% of anthers extruded) is a later, different event.

The 50% belongs to the **plot rule**, not to the stage code. Writing “GS61 = 50%” without the words
“plot-assigned date, CIMMYT operationalisation” is the exact ambiguity v2 removes.

## 3. Observation record (what is actually stored)

For every visit store: calendar date, emergence date, observer, sampling method used
(whole-plot same-observer visual **or** 50/100 culms), event-positive count, eligible count.
The reported phenology value is then a **derived, interval-censored** quantity:
“first observed date at ≥50%”, expressed as DAE. With 2–3-day visits the true crossing lies
between the last <50% and first ≥50% visits — this censoring statement is a derived
interpretation (flagged as such in v2), not a CIMMYT formula.

Time origins are not interchangeable: DAS (1 = sowing day, used for emergence) ≠ DAE
(1 = emergence day, CIMMYT p.73) ≠ calendar date ≠ thermal time. Converting DAE↔DAS requires
both anchor dates; neither v1 nor v2 may silently convert.

## Denominator discipline

- Heading denominator: **culms/stems**. Anthesis denominator: **spikes**. Maturity proxy: **peduncles**.
- CIMMYT does not define eligibility for sterile, spikeless or damaged culms/spikes. v2 keeps this
  `unresolved` and requires the applied rule to be recorded per study. “Eligible” in v1 was undefined.
- Whole-plot visual assessment (same observer, all treatments) and 50/100-culm counting are
  **alternatives**, not equivalents: they have different denominators and error structures.
  Record which was used; do not pool unlabelled.

## Non-equivalences (all test-enforced, see COMPARABILITY-DECISIONS.json)

GS55 ≠ GS59 · GS61 ≠ GS65 · heading ≠ anthesis · individual stage ≠ plot 50% date ·
DAS ≠ DAE · wheat GS61 ≠ maize 50% anthesis (contextual comparison only; Mission 042 → `unknown`).
