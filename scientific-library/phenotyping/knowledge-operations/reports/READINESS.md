# Missions 035–044 — Scientific Knowledge Readiness Report

**Candidate tooling only — not scientific approval, not a published catalogue.**

## Separate measures (never collapsed into one score)
| Measure | Value (actual run) |
|---|---|
| Technical integrity | 18 packs / 619 records / 122 sources discovered from manifests; fingerprint `see inventory-035.json`; existing validator PASS (18 packs); index build fails on duplicates/broken refs |
| Evidentiary completeness | 132 variables profiled (M037): field states present=919, missing=369, requires_expert_review=51, not_applicable=509; only 1 variable fully present on all applicable fields — incompleteness is widespread and visible by crop (see inventory) |
| Reviewer status | **0** reviewed equivalences, **0** scientific approvals (no signed decisions exist) |
| Rights status | **122/122 sources `unverified`** (projection); +10 vs M019's 112 snapshot = exactly the M022–031 new-pack sources; 0 permission-evidenced |

## Four-question demonstration (M044, `demonstrations/run_questions.py`)
Q1 wheat/maize flowering: GS55≠GS61 and anthesis≠silking → `different_endpoint` ×2. Q2 FM blast: 2012 ordinal (v1+v2 preserved) vs 2013 floret % → `incompatible_scale`; pathologist decision open. Q3 yield/mass: per-area vs five-plant → `incompatible_scale`; soybean 13–15% vs millet 12% moisture → `incompatible_scale`; lint vs seed → `different_endpoint`. Q4 soybean (IBPGR 1984, R1-locked) / mustard (B. juncea only, PPV&FRA bands): taxon scopes stated, all rights unverified. Full traceable outputs: `answers-044.json`.

## Tests
Knowledge-operations suite: **28 tests OK** (index/search/fingerprint, evidence/rights, quality profiles, semantics resolution, all 22 M020 relations recoverable, false-match rejections, catalogue determinism/traversal, M044 questions/dashboard). Existing phenotyping validator + 30 unit tests still PASS. Corpus defects found are documentation-level completeness gaps (e.g. cotton `india-boll-opening-code` 0.44 completeness) — proposed corrections belong to a future authorized mission; no record was altered here.

## Smallest proposed next phenotyping-only step
Curator-reviewed promotion workflow for ONE crop family's variables (e.g. wheat phenology) using M037 defect queue → versioned corrections in a separate authorized mission. Not a new crop, not BTO/GSS/REEVU/AuMatiKaya.
