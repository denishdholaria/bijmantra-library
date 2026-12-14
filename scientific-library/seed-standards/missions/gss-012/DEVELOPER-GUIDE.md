# GSS-012 — Developer guide: consuming the seed-standards base

Purpose (owner direction, 14 Dec 2026): internal research base for developers to review complex seed rules/regulations, then build application behaviour. This guide is the contract between the corpus and app code.

## Layer stack (consume in this order)

```
L0 Evidence      seed-standards-India/                 verbatim 2013 transcription (immutable)
L1 Source        seed-standards/missions/gss-011/evidence/SOURCE-REGISTRY.json
L2 Base rules    .../gss-011/evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json   (104 records, 2013 edition)
L3 Amendments    .../gss-012/evidence/AMENDMENT-OVERLAY.json                   (screens 2022; revalidation chain)
L4 Instruments   .../gss-012/evidence/INSTRUMENT-REGISTRY.json                 (provenance: file no., URL, SHA-256)
```
Applicability verdicts: `.../gss-012/evidence/APPLICABILITY-TO-GSS011.json`. Open issues: each mission's `DISCREPANCY-REGISTER.json` — **surface these in app UX/admin views; never silently resolve them in code.**

## Querying base rules (examples)

```bash
B=scientific-library/seed-standards/missions/gss-011/evidence/INDIA-2013-CANONICAL-REQUIREMENTS.json
# wheat Certified germination threshold
jq -r '.requirements[] | select(.semantic_key=="WH-GERM-C") | "\(.operator) \(.numeric_value)\(.unit) | \(.denominator_or_basis)"' $B
# all cotton-hybrid field requirements
jq '[.requirements[] | select(.crop=="cotton_hybrid" and .phase=="field_specific_requirements")]' $B
# always inspect traceability before displaying a value
jq -r '.requirements[0].source_traceability' $B
```

Every record carries `status: candidate`, `current_legal_effect` (GSS-011: 2013-unverified; overlays carry their own effective dates), `method_status` (often explicitly not-established — do **not** invent an ISTA method), and `discrepancy_ids`.

## Applying overlays (rules for code)

1. **Appendix VII screens (processing):** for wheat (`T. aestivum`) and maize (except popcorn) processing specs dated ≥ 2022-05-11, use `OVL-SCREEN-2022-*` modified bottom-screen lists instead of the 2013 Appendix VII lists. Other categories: see inventoried overlays. Cotton screens: unchanged (negative check `OVL-SCREEN-2022-COTTON-CHECK`).
2. **Validity lifecycle (candidate model for app state machines):**
   - Initial validity: 9 months from date of test (2013 General §XXXI).
   - Extension before expiry on conforming retest: +6 months (Appendix XII).
   - Post-expiry revalidation: **latest retrieved regime = 2025 OM** — one-time only, 6 months from retest date, 7 conditions (NABL/accredited testing, independent quality pass, storage conditions, traceability, distinct marking/labelling, penalties). Earlier versions (3-month 2017 rule; window relaxations 2016–2022) are preserved in the overlay for lots whose test/expiry dates fall in their periods — select the provision version by lot date, and flag D-GSS012-04/05/06 when the version choice matters.
   - On any revalidation: re-test must conform to minimum prescribed standards → link to the crop/seed-class germination/purity/moisture records in GSS-011.
3. **Effective-date discipline:** never collapse `null` effective dates to "always valid"; never apply an overlay before its `effective_from`; historical lots keep historical provision versions.

## Worked micro-example (developer review checklist)

Building a "conventional wheat, Certified" check screen? You need: `WH-GERM-C` (≥85%), `WH-PURE-C`, `WH-MOIST-C`, `WH-VAP-C` from GSS-011; field isolation/specifics (`WH-ISO-*`, `WH-OFF-C`, …); bottom screens from `OVL-SCREEN-2022-WHEAT` if processing date ≥ 2022-05-11; validity state from `OVL-REVAL-*` by lot dates. If any required record carries a discrepancy ID, show the discrepancy to the reviewer instead of guessing.

## Stability

Canonical IDs (`GSS011-IN-*`, `OVL-*`, `IND-OM-*`) are stable join keys. New missions add layers/overlays; they must not rewrite GSS-011 records or the 2013 transcription.
