# CO_321 ↔ wheat pack — candidate reconciliation (Mission 047, unapproved)

Machine form: `candidate-reconciliation.json` (7 candidates, `reviewed_equivalent=0`).
Pack side = Mission 045 v2 variables on current main. Short paraphrases only.

| Pack v2 variable | CO variable | Verdict | Decisive condition/conflict |
|---|---|---|---|
| heading-gs55 | `CO_321:0001235` Hd_dto_day (DS55, day) | conditionally_comparable_unapproved | Days **from sowing** (dryland rain/emergence clause) vs pack **DAE**; conversion needs both anchor dates |
| heading-gs55 | `CO_321:0001234` Hd_date_ymd (DS55, date) | conditionally_comparable_unapproved | Calendar-date output vs DAE integer; method text matches CIMMYT 50%-of-stems rule. Sibling `0001233` Julian-date is Obsolete/legacy — excluded |
| heading-gs55 | `CO_321:0001236` Hd_relat_1to5 | incompatible_scale | Ordinal 1–5 vs local check; no reviewed transform |
| heading-gs55 | `CO_321:0001605` TTH_Calc_Cday | incompatible_scale | Thermal time vs calendar days |
| anthesis-gs61 | `CO_321:0001048` Ant_dto_day (**DS65**, day) | label_similarity_only | **Stage conflict GS61 vs DS65** + sowing vs DAE origin. Not mappable exact |
| anthesis-gs61 | `CO_321:0001047` Ant_date_ymd (**DS65**, date) | label_similarity_only | CO labels DS65 yet describes ≥1-anther-on-50% criterion (CIMMYT GS61); date vs DAE |
| anthesis-gs61 | `CO_321:0001606` TTA_Calc_Cday | incompatible_scale | Thermal vs calendar; CO ties to GS65 |

Reviewer questions Q-W1/Q-W2 are in the JSON. Until Q-W1 is ruled, **no wheat anthesis CO mapping may be
claimed exact**, and heading day-count mappings must carry the origin-conversion condition.
