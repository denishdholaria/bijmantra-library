# Wave 3 validation report

Final runs on `main` (2026-12-12):

| Suite | Result |
|---|---|
| `validate.py` | PASS (18 packs) |
| phenotyping `validation/` | 56 OK |
| knowledge-operations | 28 OK |
| co-ingestion (framework, drift, deep-reconcile, ranking/quality, safeguards, packets) | 22 OK |
| sainfoin-co369 recovery | 3 OK |
| crop-ontology-workbooks registry | 5 OK |
| cotton-co358 | 14 OK |
| wheat-co321 / maize-co322 | 5 + 5 OK |
| GitHub Actions | foundation-validation + co-ingestion green on main (see HANDOFF run links) |

Guarantees asserted: 48/48 pairs traceable · 17 quarantines intact · CO_348 safeguard fields intact ·
reviewer fields empty in all 48 packets (no forged signatures) · packet generation deterministic ·
readiness never emits independently_approved · candidate-equiv proposals carry no safeguard vetoes ·
original identifiers/workbooks unchanged.
