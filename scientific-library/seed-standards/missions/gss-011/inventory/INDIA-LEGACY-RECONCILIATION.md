# GSS-011 — India legacy-record reconciliation (summary)

Machine-readable detail: `INDIA-LEGACY-RECONCILIATION.json` (59 entries). Narrative pilots (`seed-standards/pilots/*`, `missions/gss-002/pilots/*`) and the GSS-007 portfolio ledger (240 records, India subset cross-checked) are inventoried in that file's `inventory_sources`; they are duplicates/references, not additional independent requirements.

| Legacy source | Records | Disposition in GSS-011 |
|---|---|---|
| GSS-001 `evidence/INDIA-2013-CANDIDATE-REQUIREMENTS.json` | 13 (rice 5, wheat 4, hybrid maize 4) | Wheat/maize → canonical; rice → inventoried, not extracted (scope) |
| GSS-002 `INDIA-REQUIREMENT-REGISTER.json` | 23 (rice incl. hybrid rice 8, wheat 7, hybrid maize 8) | Wheat/maize → canonical (2 merged-class records split/expanded, D-GSS011-05); rice → inventoried |
| GSS-004 `NATIONAL-REQUIREMENT-REGISTER.json` (India subset) | 3 (rice/wheat/maize germination) | Wheat → canonical split by class (taxon flag D-GSS011-04); maize → canonical; rice → inventoried |
| GSS-005 `CROP-REQUIREMENT-REGISTER.json` (India cotton subset) | 17 (conventional 7, hybrid 10) | → canonical; 6 records split by Foundation/Certified class |
| GSS-003 `REGULATORY-THRESHOLD-LINKS.json` | 3 links referencing GSS-002 | Reference-only; wheat/maize linked to canonical germination records, rice inventoried. No method equivalence asserted. |

Dispositions overall: 42 reconciled to canonical (35 direct + 7 split-by-class), 2 reference-only threshold links, 15 inventoried-not-extracted (all rice). Every legacy ID was recomputed from its source register by the validator — coverage is exact, with no missing/extra IDs.

Key reconciliation outcomes (all preserved as discrepancies, none silently corrected): wheat isolation rows de-merged (D-05); hybrid-maize legacy omissions completed from chapter tables (D-06, D-13); cotton legacy omissions completed (D-07, D-08); inherited external conflicts on hybrid cotton germination/off-types retained open (D-02, D-03); source-identity variants mapped with the GSS-008 canonical candidate left **unapproved** (D-09).
