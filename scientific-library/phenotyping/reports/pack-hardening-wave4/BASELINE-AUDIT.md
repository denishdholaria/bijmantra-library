# PACK-HARDEN-001 (Wave 4) — Batch A baseline audit

- **Starting commit:** `91589f935d81e86ee855812ea8d7bac660c87733` (verified = origin/main at preflight)
- **Mission namespace:** `PACK-HARDEN-001` (checked unused)
- **Scope:** 27 minimum packs created in pending-packs mission + inventory of all 45 packs
- **Concurrent work:** PR #63 (PLANT-003 groundnut CO→TO audit, `research-jobs/plant-003-mapping-audit/`) — untouched

## Live counts (recomputed by `co-ingestion/audit_packs.py`)
- Packs: **45** (18 legacy + 27 new minimum packs)
- New-pack records audited: **432** (27 × 16), all accounted in `RECORD-QUALITY-MATRIX.json`
- Audit results: pass 334 · pass-with-flags 98 · **fail 0** (no unresolved refs, no missing units, no missing categorical domains)
- Evidence classes: verified_primary 368 · source_partially_verified 64 (short locators — see matrix flags)
- Protocol flags: brief procedure text 90 methods · no instrument named 49 · no sample size stated 8 — these reflect terse descriptor booklets, assessed per-variable in Batch C–G dossiers; nothing invented to fill them.

## Known issues carried into later batches
- Grapevine source URL in pack source record uses a placeholder-style CGSPACE path — verify/fix (Batch B).
- Strawberry pack rests on UPOV TG/22 (scanned IPGRI descriptors unused) — verify alternative (Batch B).
- Cassava harvest-index formula references numbered components (4)/(5) — verify definitions (Batch J).
- CO_348-style cross-taxon safeguard is in the *ontology* layer; new packs have no cross-taxon records.
