# CO358-001 — cotton ontology reconciliation

**Unreviewed scientific candidates.** Original issuer IDs are preserved. An identifier match is **not** evidence that methods, sampling procedures, stages, scales or observation protocols are interchangeable.

| Previously researched external ID | Verified workbook relationship | Open concern |
| --- | --- | --- |
| Trait `CO_358:0000025` (lint yield) | Trait in 12 variables | Multiple methods, units and status contexts; no name-based merging |
| Trait `CO_358:0000015` (fibre strength) | Trait in 13 variables | Instrument and fibre-strength semantics must match before comparisons |
| Trait `CO_358:0000541` (seed yield) | Trait in 2 variables | Seed yield is not seed-cotton yield |
| Variable `CO_358:0001144` (seed cotton weight per boll) | One matching variable; source status `Standard for Cotton` | Local cotton pack has trait-only mapping; exact protocol has not been recovered |
| Variable `CO_358:0000345` (fruiting type) | One matching variable, marked `Obsolete` | Historical reference only; do not activate |

The cotton candidate pack is `scientific-library/phenotyping/crops/cotton/0.1.0/`. Its existing definitions and scientific review gates remain authoritative for this repository.

## Triage

- 282 obsolete variables: retain original IDs for historical interpretation only; do not suggest as new measurement defaults.
- 224 unspecified statuses: treat as unknown, not active or approved.
- 55 `Standard for ...` claims: independently verify the precise source context (for example, NCVT, RBTN, Cotton, NCGC) and live term state.
- 178 traits, 420 methods and 186 scales share references across 561 variables: compare *complete* trait–method–scale tuples, units, anatomy, growth stage, sampling unit and protocol before asserting equivalence.
- Only 14 Growth stage cells have values, all Date values and Variable Xref values are empty: retrieve timing and provenance from primary sources; do not infer them.

## Approval sequence

1. **Source and rights:** identify the immutable upstream edition; retain the exact original workbook; record reproducible download and scope of CC BY 4.0.
2. **Terminology:** compare IDs and deprecated/withdrawn state with live upstream; review existing BijMantra revisions and map exact source versions.
3. **Methods:** independently check measurement procedures, denominators, instruments, scales, stages and conversions.
4. **Scientific review:** cotton scientist reviews item-level meaning, prioritizing source-claimed standards and unknown statuses.
5. **Publication:** rights steward and authorized scientific publisher make decisions under `phenotyping/foundation/GOVERNANCE.md`; an automated audit is not approval.

Future AuMatiKaya import may use the exact external `CO_358:...` string as the *external vocabulary reference*, with independent organization-scoped internal identifiers. No database migrations, new approved records or production import are authorized by this research pack.
