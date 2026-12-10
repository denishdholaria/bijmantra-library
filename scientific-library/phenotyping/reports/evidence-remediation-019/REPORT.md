# Mission 019 — Scientific Evidence, Terminology and Source-Rights Remediation Queue

- **Status:** `BLOCKED_HUMAN_REVIEW` (disposition queue complete; approvals absent) — **no scientific/rights approval claimed**
- **Branch:** `research/phenotyping-evidence-rights-019` · **Base:** `8259a47ceeddcd8b79dc4f41644a4c960d8be255` (Mission 018 PASS, PR #36)
- Machine register: `ISSUE-REGISTER.json` (builder: `build_register.py`, deterministic, read-only over crops).

## Classified consolidation

- **Scientific risks (Mission 014, 11 rows):** preserved 1:1 with classification (`scientific_semantics` ×9, `source_locator` ×1, `validation_integrity` ×1), affected crop/record stems (finger-millet numbers resolved to actual files, e.g. `029-neck-blast-lesion-class-2012{,-v2}.json`, `051-finger-blast-percent{,-v2}.json`, `049-mineral-bioaccessibility{,-v2}.json`), and disposition. 10 `undetermined`, 1 `link_only` (rice IRRI). No factual correction applied without original evidence — ambiguous finger-millet 2012 items keep both v1/v2.
- **Review register (Mission 016, 17 subjects):** 15 `not_requested`, 2 `blocked_missing_evidence` (all-item rights; finger-millet pathology 2012). Mission 016 evidence: no submitted reviews on PRs #1–#33 — carried forward unchanged, not softened.
- **Rights matrix (Mission 016, 9 rows)** mapped to plan vocab: `permission_verified_for_this_use` ×2 (Crop Ontology CC BY 4.0, UPOV CC BY — both conditional/per-item), `independently_authored_summary` ×2, `link_only` ×1 (IRRI SES), `quarantine_recommended` ×1 (figures/diagrams — cite/link, never copy without grant), `undetermined` ×3 (CottonGen, Alliance default, finger-millet publications/guideline).

## Computed finding (new in 019)
All **112/112 sources** across the 10 packs carry `licence_status=unverified` and `redistribution_allowed=false`; records are `evidence_class` 459 `verified-primary` + 28 `verified-secondary`. Per-source rows (pack, source_id, title, flags, disposition=`undetermined`) are in the register. **No flag was flipped** — flipping requires a rights steward per item (Mission 016 workflow).

## High-risk casebook (exact reviewer asks)

| # | Role | Exact ask |
|---|---|---|
| R1 | Plant pathologist | Inspect 2012 finger-millet original (abstract at physiological maturity vs dough-stage v-interpretation); disposition records 029–032 + 057-stage claim; ascertain 2012 finger-blast denominator (051) vs 2013 floret method |
| R2 | Analytical/nutrition scientist | Confirm 046–049 endpoint separation (Fe/Zn concentration ≠ phytate ratio ≠ in-vitro bioaccessibility ≠ absorption); obtain full 2012 dialysis method |
| R3 | Rice pathologist + rights steward | Verify per-record disease rubric edition; confirm no IRRI SES table reproduced; link-only otherwise |
| R4 | Cotton breeder/fibre scientist | Downgrade/qualify first-boll-opening records: plant-% vs boll-% denominator explicit |
| R5 | Terminology curator | Return `(id,version)` alias table (exact/broad/narrow/related/incompatible) for CO/CottonGen/UPOV/IRRI identifiers with release; no invented IDs |
| R6 | Rights steward | Item-by-item decisions for the 112 sources (grant/link-only/quarantine) per Mission 016 workflow: source_id, edition, exact borrowed material, owner, terms URL/date, reviewer, timestamp |
| R7 | Crop specialists (7) | Per-crop semantic checks listed in register `review_requests` (wheat/maize stages, pulses maturity, groundnut cohort, sorghum stay-green, pearl-millet stigma/millet assays) |

## Proposed (not applied) isolation patch
For any future republishing: figures/diagrams and any reproduced scoring tables → replace with bibliographic link + independently authored summary (`quarantine_recommended`/`link_only` above). No historical record was deleted or rewritten in 019.

## Acceptance
Every previously known critical finding traces to a record/source with a justified open state. Human-dependent items remain explicitly open (`BLOCKED_HUMAN_REVIEW`). Re-run: `python3 .../evidence-remediation-019/build_register.py`.
