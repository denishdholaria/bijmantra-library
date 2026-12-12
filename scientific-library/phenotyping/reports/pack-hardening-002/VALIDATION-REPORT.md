# PACK-HARDEN-002 validation report (Batch N)

All suites below were actually run on the final tree (2026-12-12):

| Suite | Result |
|---|---|
| `validation/validate.py` | PASS — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| `validation/` unittest discover (incl. new `test_pack_harden_002.py`, 14 tests) | 76 OK (5 base-commit skips, as in prior missions) |
| `knowledge-operations/tests/` | 28 OK |
| `external-sources/co-ingestion/` | 26 OK |
| `crop-ontology-workbooks/` (registry) | 5 OK |
| `sainfoin-co369/` (recovery) | 3 OK |
| `cotton-co358/` | 14 OK |
| `wheat-co321/` + `maize-co322/` | 5 + 5 OK |
| `planteome-releases/` | 14 OK |

Guarantees asserted by new tests: 432 Wave-4 v1 records accounted and byte-identical in identity
(no v1 record modified); 98/98 flags individually dispositioned; 108/108 methods classified on
25 dimensions; claim support never asserted without edition+inspection+section levels; empty
crosswalks not treated as passes; all nine reviewer queues/dossiers have empty human-decision
fields; CO_348 cross-taxon mismatch preserved; cassava derivation arithmetic evaluated
(positive 6/(6+4)=0.6; zero denominator → not-computable policy); additive snapshots present
(CO_334: 584 variables; CO_335: 167).

Supersession note: `test_pack_hardening_wave4.test_cassava_hi_not_implemented` asserted the
Wave-4 invariant "no cassava derivation". PACK-HARDEN-002 recovered component (4) from a
primary source (Fukuda et al. 2010 Annex III), so that single assertion was updated — with an
in-code supersession comment — to require the derivation's presence alongside untouched v1
records. No other Wave-4 assertion was weakened.

GitHub Actions: intermediate per-batch pushes had expected transient failures where a later
batch's artifacts were referenced by earlier tests (snapshot test in Batch D+E preceded the
Batch J+L snapshots; Wave-4 cassava assertion preceded its Batch-N supersession fix). The
final consolidation commit's runs are recorded in the mission handoff (see git log / Actions).
No validation was weakened to achieve green.

Note: VALIDATION-REPORT.md and the commit list in HANDOFF.md are finalized manually in Batch N;
regenerating registers with `build_pack_harden_002.py` rewrites this file to a placeholder.
