# Measurement-scale audit (Wave 2 Batch I)

Totals: {'suspicious_entries': 120, 'trait_scale_conflicts': 119, 'inverted_limits': 0, 'percent_both_domains': 1}

## Findings

- **Inverted numeric limits: 0** in all 38 workbooks.
- **Percent domain mixing:** only CO_358 has both 0-1 (n=1) and 0-100 (n=1) percent scales -- the known fibre-maturity family (CO358-003). No automatic conversion is permitted; variable-level scale IDs govern.
- **Multi-scale trait+method families: 119** (medium): same trait+method legitimately spans e.g. Numerical % + Ordinal + Text variables (generic Estimation methods in CO_321/CO_322 dominate). These are *selection hazards*, not defects: consumers must select by Variable ID, never by trait name alone.
- **Numeric scales without limits** are widespread (per-code counts in JSON) -- missing limits are recorded as missing, never invented.

## Conversion rules (candidate, precondition-gated)

1. 0-1 ↔ 0-100 percent conversion ONLY when both scale records state the domain explicitly (limits present) and a reviewer confirms same measurand.
2. Ordinal/nominal/text scores are NEVER converted to quantitative values.
3. Days-after-sowing vs days-after-emergence vs thermal time are distinct scales; conversion requires both anchor dates (wheat/maize precedents).
4. Equal units do not imply equal measurements (denominator/organ/stage must also match).

Machine register: `SCALE-AUDIT.json` (per-code classes, limits, suspicious entries). Reproduce: `python3 scale_audit.py`.
