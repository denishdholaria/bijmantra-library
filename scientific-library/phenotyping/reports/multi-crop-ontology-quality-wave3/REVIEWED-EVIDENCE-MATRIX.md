# Reviewed-evidence matrix — summary (Wave 3 Batch D)

Machine form: `REVIEWED-EVIDENCE-MATRIX.json` (48 rows). Safeguards: `co-ingestion/semantic_safeguards.py`
(11 synthetic fixtures incl. count-vs-percent, incidence-vs-severity, date-vs-elapsed-days, cross-taxon-adjacent
and dimension mismatches — all pass).

- **17 quarantined negative controls**: 14 now also trigger generic safeguard vetoes (disease/scale/date/mass signals);
  3 rest on specific measurand semantics stated in their rationale (groundnut plant spread vs bruchid damage;
  sorghum soluble solids vs rust incidence; soybean stem determination vs anthracnose) — exclusions remain
  authoritative and are flagged `quarantined_without_any_safeguard_signal` for transparency.
- **5 candidate-equivalent proposals**: **no safeguard vetoes** — safeguards do not contradict them; dossiers
  (Batch B/C) nevertheless downgrade 2 (panicle compactness, flowering pattern) on packet-level evidence.
- **Remaining 40**: related (15) / scale mismatch (6) / insufficient (3) / taxonomic (2) / incompatible (17 incl. above)
  dispositions carried from deep_review with safeguard assessments appended; none approved.
