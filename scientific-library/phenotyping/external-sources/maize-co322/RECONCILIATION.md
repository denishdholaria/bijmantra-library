# CO_322 ↔ maize pack — candidate reconciliation (Mission 047, unapproved)

Machine form: `candidate-reconciliation.json` (6 candidates, `reviewed_equivalent=0`).
Pack side = Mission 046 v2 on current main. Short paraphrases only.

| Pack v2 variable | CO variable | Verdict | Decisive condition/conflict |
|---|---|---|---|
| anthesis-50 | `CO_322:0000798` Ant_DT_day (day, DTMA 2009) | conditionally_comparable_unapproved | Agrees on 50% event/days from sowing; **CO subsample N=20/35 at fixed daily time** vs pack whole-plot denominator |
| anthesis-50 | `CO_322:0000797` Ant_Date_ymd (date) | conditionally_comparable_unapproved | Same DTMA subsample method; date vs elapsed-day output |
| anthesis-50 | `CO_322:0000794` Ant_Cmp_Cday (°C·day) | incompatible_scale | GDD thermal scale vs calendar days (separate family if commissioned) |
| silking-50 | `CO_322:0000908` Silk_DT_day (day) | conditionally_comparable_unapproved | Sparse CO method (no denominator rule stated); pack declares whole-plot + per-study barren policy |
| silking-50 | `CO_322:0000907` Silk_Date_ymd (date) | conditionally_comparable_unapproved | Event text matches pack (≥50% ≥1 silk); date vs elapsed days |
| asi-50 (+derivation v2) | `CO_322:0000800` ASI_Cmp_day (day) | conditionally_comparable_unapproved | **Closest candidate:** ASI = DTS−DTA from planting, same formula/sign/scale; inherits anthesis-input denominator condition |

Reviewer questions Q-M1/Q-M2 are in the JSON. Denominator harmonisation (subsample vs whole-plot) is the
blocking decision; until ruled, CO and pack day values must not be pooled or claimed equivalent.
