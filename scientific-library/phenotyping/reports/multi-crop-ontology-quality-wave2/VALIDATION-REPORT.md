# Wave 2 validation report

Final runs on `main` (2026-12-11):

| Suite | Result |
|---|---|
| `validate.py` | PASS (18 packs) |
| phenotyping `validation/` | 56 OK |
| knowledge-operations | 28 OK |
| co-ingestion (framework, drift, deep-reconcile, ranking/quality) | 14 OK |
| sainfoin-co369 recovery | 3 OK |
| crop-ontology-workbooks registry | 5 OK |
| cotton-co358 | 14 OK |
| GitHub Actions | see HANDOFF (co-ingestion + foundation-validation on main) |

Key guarantees asserted by tests: candidate set preservation (48/48 across ranking changes), CO_348
cross-taxon safeguard fields, zero approvals/exact verdicts, deterministic drift/quality/ranking outputs,
CO_369 original workbook byte-preservation, framework byte-regression on CO358/321/322 indexes
(decompressed-content comparison).
