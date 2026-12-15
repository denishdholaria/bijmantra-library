# GSS-013 — Developer addendum: combining the three layers

Read with GSS-012 `DEVELOPER-GUIDE.md` (layer stack L0–L4). GSS-013 inserts the **general workflow layer** between base crop rules and amendments:

```
crop-specific standards   GSS-011 (104 records: wheat / hybrid maize / cotton / hybrid cotton)
general standards         GSS-013 (66 records: classes, lots, genetic purity, tags, validity base)
amendment overlays        GSS-012 (2022 screens; revalidation chain to 2025)
```

## Precedence (encode exactly this)

1. If the crop chapter prescribes a value (e.g. wheat germination ≥85%, cotton isolation distances), **crop-specific wins**.
2. Where the chapter is silent and the general provision applies ("unless otherwise prescribed" §§XXIII/XXV), **general supplies the rule** — e.g. lot genetic purity, insect-damage limits, lot size, tag colours, validity lifecycle.
3. Where a GSS-012 overlay names the provision (Appendix VII screens from 2022-05-11; Appendix XII validity chain), **overlay wins from its effective date**; select provision version by lot/test dates.
4. Any remaining conflict → surface the discrepancy ID to a human reviewer. Do not pick a winner in code.

## Quick joins

```bash
G13=scientific-library/seed-standards/missions/gss-013/evidence/GENERAL-STANDARDS-CANONICAL.json
# genetic purity for certified hybrid maize lots (general layer)
jq -r '.requirements[] | select(.semantic_key=="GEN-GENPUR-CERT-HYB") | "\(.operator) \(.numeric_value)% | \(.discrepancy_ids)"' $G13
# which GSS-011 crops does a general record apply to / not apply to (e.g. downgrading)
jq -r '.requirements[] | select(.semantic_key=="GEN-DOWNGRADE") | .applies_to_gss011_crops' $G13
# wheat lot-size ceiling: general kg rule + Appendix V quintal row
jq -r '.requirements[] | select(.semantic_key|test("LOTSIZE-STD|APPV-WHEAT")) | "\(.semantic_key) \(.operator) \(.numeric_value) \(.unit)"' $G13
```

Genetic-purity routing is precomputed in `evidence/APPLICABILITY-TO-CROPS.json` (`crop_mapping`) — use it instead of re-deriving categories from crop names.

## Worked eligibility sketch (pseudocode for reviewers, not logic to ship blindly)

```
lot = {crop, production_system, seed_class, test_date, ...}
rules = GSS011[crop, production_system, seed_class]            # crop chapter
       + GSS013[applies_to contains crop]                      # general layer
       + GSS012 overlays effective on lot.test_date           # amendments
flag any rule with discrepancy_ids for human review
```
