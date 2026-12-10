# Cross-mission source identity and reference review

The claim ledger includes **240** entries and **94** extracted original-identifier references.

- All 94 extracted references resolve to source records in the indexed corpus; no broken references were detected **within the reference fields captured by this audit**.
- **2 source identifiers overlap:** `IN-IMSC-2013`, `DE-SAATV` each appears in GSS-004 and GSS-005. These are *source-name collisions*, not established contradictory scientific requirements and not safely deduplicable without editions, authority and locators.
- All 240 original record identities are retained as (mission, source path, record ID). Files are read-only predecessors.
- Cross-mission references in the ledger are navigation/provenance links only; they cannot establish equivalence or updated legal effect.

Check `evidence/CROSS-MISSION-REFERENCES.json` for the machine-readable resolver. This validation does not cover free-text mentions, all Markdown links, source document fingerprinting or current regulatory versions.

**Recommendation:** adopt a source-identity mapping with issuing authority, instrument edition, effective period and cited provision; never globally merge a source identifier based on matching text alone.
