# GSS-013 — Research report

**Mission:** GSS-013, General Standards extraction. **Base:** `main` @ `25ad208b2d8ca6af800a64c59f9b78a282da0fe7`. **Status:** candidate research in draft PR; no regulatory approval. Owner direction (GSS-012): internal developer research base, rights parked.

## What was done

1. **Preflight:** GSS-013 verified free; zero open PRs at start; branch `research/gss-013-general-standards` from current `main`.
2. **Extraction:** all General Standards sections I–XXXIII (India transcription pp.12–21, printed-text cross-checked) represented as 66 canonical records reusing the GSS-011 schema — numeric thresholds split by class/category where the manual splits them (genetic purity ×5, insect damage ×2, lot sizes, validity, retention), operative qualitative rules as `applicable`/`conditional`/`definition` records with condition lists in qualifiers. No threshold invented; denominators/bases explicit; method fields remain explicitly not-established.
3. **Generation system modelled** as records, not prose: Breeder → Foundation Stage-I (from Breeder) → Stage-II (from Stage-I, Certified-production only, white tag, same standards) → Certified (blue tag), with the ≤3-generations-beyond-Foundation-I condition set for Certified-from-Certified and the further-increase bar.
4. **Appendices dispositioned (16/16):** V (scope-crop rows extracted: wheat 200 q, maize 400 q, cotton 200 q — consistent with §XVII kg maxima under the unprinted quintal conversion, flagged D-05) and IX sampling sizes extracted; VII and XII handled by GSS-012 overlays (cross-referenced, not duplicated); remainder inventoried with reasons.
5. **Applicability/precedence:** per-record `applies_to_gss011_crops` plus explicit crop mapping for genetic purity (wheat & conventional cotton → Certified-varieties 98%; hybrid maize → hybrids 95% (D-01: chapter silent); hybrid cotton → 90% category, consistent with its chapter grow-out minimum) and exclusions (downgrading barred for hybrids/parents; 40 t lot exception is maize-only among scope crops; insect-damage 1.0% is maize-boxed, 0.50% residual for wheat/cotton).
6. **Discrepancies:** 7 preserved (hybrid-maize genetic-purity sourcing, Appendix XII anchor wording, lot-tolerance direction, inherited 2017 conflicts cross-ref GSS-012, quintal conversion, §XXIII reader highlight, §XXIII row numbering (vi)).

## Acceptance

§§I–XXXIII fully covered (validator-enforced) ✔; every record traceable to transcription page/section ✔; appendices all dispositioned ✔; validation passes ✔. General-layer extraction does not supersede any GSS-011 record; precedence conflicts are flagged for reviewers, not resolved silently.
