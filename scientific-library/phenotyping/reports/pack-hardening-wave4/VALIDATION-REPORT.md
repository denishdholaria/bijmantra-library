# PACK-HARDEN-001 validation report

| Suite | Result |
|---|---|
| validate.py (45 packs) | PASS |
| phenotyping validation/ (incl. new hardening tests) | 62 OK (56 prior + 6 hardening) |
| knowledge-operations | 28 OK |
| co-ingestion (framework/drift/deep/ranking/safeguards/packets/snapshots/review tools) | 26 OK |
| registry / sainfoin recovery / cotton-co358 | 5 / 3 / 14 OK |
| GitHub Actions | foundation-validation + co-ingestion green on main (final SHA in HANDOFF) |

Guarantees asserted by new tests: 432 records accounted, 0 audit fails undisclosed, crosswalk IDs resolve,
no approval/review fields forged anywhere in the 27 packs, cassava HI derivation absent (blocked),
source URL fixes present.
