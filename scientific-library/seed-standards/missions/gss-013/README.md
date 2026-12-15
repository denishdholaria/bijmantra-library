# GSS-013 — General Standards Extraction (workflow layer)

**Status: draft research candidate; no merge or regulatory approval asserted.** Base: `main` @ `25ad208b2d8ca6af800a64c59f9b78a282da0fe7`. Branch: `research/gss-013-general-standards`, draft PR to `main`. Preflight 15 Dec 2026: GSS-013 verified free (no branch/PR/directory); no open PRs at preflight.

Purpose (owner direction from GSS-012): internal developer research base. Rights parked; no source PDFs redistributed by this mission.

## Scope

- **66 canonical records** for IMSCS 2013 General Seed Certification Standards **§§I–XXXIII (printed pp.12–21)** — full section coverage enforced by validator — reusing the GSS-011 canonical schema (`crop: all_crops`, same fields, IDs `GSS013-IN-GEN-###`).
- Covers: certification agency/eligibility, **seed-class & generation system** (Breeder → Foundation Stage-I/II → Certified, ≤3 generations beyond Foundation-I rule, tag colours), six certification phases, field-inspection unit rules (≤10 ha, ≤50 m field separation), lot definition/sizes (20,000 kg standard; 40,000 kg maize-class exceptions; 10,000 kg small-seed), processing below-screen ≤5% by weight, sampling triplicate split, 30-day analysis report, **genetic-purity minima §XXIII** (Foundation 99%, Certified varieties 98%, hybrids 95%, hybrid cotton etc. 90%, hybrid castor 85%), insect-damage limits, downgrading bar for hybrids/parents, certificate validity/records base provisions (9 months + 6-month extension — GSS-012 overlay governs later versions).
- **Appendix V rows** for wheat (200 q), maize (400 q), cotton (200 q) and **Appendix IX grow-out sample sizes** for scope crops extracted; all 16 appendices dispositioned (`evidence/APPENDIX-DISPOSITION.json` — VII via GSS-012 overlay, XII via GSS-012 chain, rest inventoried).
- **Applicability mapping** to the four GSS-011 crop systems (`evidence/APPLICABILITY-TO-CROPS.json`), incl. genetic-purity routing (wheat/conventional cotton → 98% Certified; hybrid maize → 95%; hybrid cotton → 90%, consistent with its chapter grow-out rule) and the precedence rule: crop chapter first where it prescribes, general where silent/incorporated — conflicts flagged, never silently resolved.
- **7 discrepancies preserved** (D-GSS013-01…07), incl. hybrid-maize genetic-purity sourcing, Appendix XII anchor wording, quintal↔kg conversion assumption.

## Files

- `evidence/GENERAL-STANDARDS-CANONICAL.json` (66), `APPLICABILITY-TO-CROPS.json`, `APPENDIX-DISPOSITION.json`, `DISCREPANCY-REGISTER.json` (7)
- `DEVELOPER-ADDENDUM.md` — combining GSS-011 + GSS-012 + GSS-013 in app code
- `scripts/build_gss013.py`, `scripts/validate_gss013.py` (2,164 checks)
- `reports/` — research, validation, gap register

2013 transcription, GSS-011 canonical records, and GSS-012 overlays are unmodified by this mission.
