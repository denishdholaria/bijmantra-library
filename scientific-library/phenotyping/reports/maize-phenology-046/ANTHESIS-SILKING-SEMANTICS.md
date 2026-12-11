# Mission 046 — Anthesis, silking and ASI semantics

Three levels that must not be merged (cf. Mission 045 wheat): **individual-plant state**,
**plot 50% event date**, **elapsed-day value**. ASI is a fourth thing: a **derived difference** of
two plot-event values.

## Events (per plant, then per plot)

| Level | Anthesis | Silking |
|---|---|---|
| Individual qualifying state | ≥1 extruded (first) anther on that plant — pollen shedding begins there | First visible silk on that plant |
| Plot event (manuals, drought p.18 / heat p.13) | First daily-visit date ≥50% of eligible plants in that state | First daily-visit date ≥50% of eligible plants in that state |
| Stored value | Calendar date → days after planting (declared convention) | Same, same convention required for ASI |
| Explicitly NOT this event | Tassel emergence / visible tassel (monitoring start; whorl exception exists precisely because they differ) | Ear emergence; silk receptivity; full silk-brush extension |

Monitoring: daily from first tassel emergence until all entries complete (manuals). Denominator: whole
plot (“not just a few plants”); eligibility (border/missing/sterile/barren/missing-ear) is **not** defined
by the manuals — v2 requires declaration and keeps it `unresolved`. Which ear is scored for silking is
likewise unspecified (v1 “uppermost ear” removed).

## Day values

Manuals: convert date to days after planting (“how many days it took”); optional GDD expression is a
**different scale**. No day-0/day-1 convention, no visit clock stated. v1/v2 therefore retain
`minimum 0` and require: documented planting date, declared convention, retained calendar dates.
Do not import wheat DAE (1 DAE = emergence day) into maize.

## ASI (derived)

`ASI = SD − AD` (drought p.19; heat p.14), signed: protandrous majority positive, protogyny may be
negative, same-day = 0 (an observed value, unlike missing). Preconditions — enforced by protocol v2,
derivation v2 notes and tests, not by arithmetic alone: **same plot, same origin convention (or explicit
normalisation), matched 50% thresholds, documented dates**. A shared offset cancels only then.

What ASI is: a plot-level flowering-synchrony difference. What it is not (without independent evidence):
pollen viability, silk receptivity duration, fertilisation success, individual-plant pollen–silk overlap,
kernel-set percentage, heat/drought tolerance. Frontiers (2012) discusses ASI–kernel-set/yield
*associations* in literature; manuals’ “select <5 days” is breeding context, not a tolerance definition.

## Missing, censored, interval-censored

- Missing either date → ASI **not computable** (v1 derivation already: zero/missing policies
  `not-computable`). Missing is never 0; 0 is only an observed same-day result.
- Event never reached by end of monitoring → censored/missing status retained (v2 protocols);
  no extrapolation, no precise ASI.
- Daily visits only bound events between visits. Manuals prescribe no censoring model or error constant;
  v2 therefore reports interval-censored ASI as **bounds** `[SD_low−AD_high, SD_high−AD_low]` and labels
  this a derived analytical policy, not a manual procedure. See `ASI-DERIVATION-VALIDATION.json`
  (synthetic fixture only — not field data, not a service).

## Non-equivalences (test-enforced)

anthesis ≠ silking · anthesis ≠ tassel emergence · silking ≠ ear emergence ·
ASI ≠ anthesis day · ASI ≠ silking day · maize anthesis ≠ wheat GS61 (Mission 042: `unknown`) ·
calendar date ≠ elapsed days · missing ≠ zero.
