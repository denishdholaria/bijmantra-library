# Scientist review index (PACK-HARDEN-002, Batch F)

Nine ready_for_reviewer packets re-verified against current evidence. **Zero approvals.** Reviewer fields are empty by design (SCIENTIST-REVIEW-QUEUE.csv). The current reviewer-facing layer is the Wave-3 dossier research recommendation as re-verified here; the algorithmic packet verdict is a historical layer and must not override a dossier downgrade or variable-level scope restriction (REVIEW-DISPOSITION-CONSISTENCY.json).

## groundnut-co337__late-leaf-spot-modified-1995-trait__CO_337:0000242

- Algorithmic packet verdict (historical layer): `related_concept`
- Current research recommendation: related_concept (confirmed: CO resistance-class labels vs ICRISAT severity % bands)
- Safeguard: ICRISAT severity % bands vs CO resistance-class labels preserved; severity != resistance classification.
- Decision dossier: `dossiers/groundnut-co337__late-leaf-spot-modified-1995-trait__CO_337:0000242.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## pigeonpea-co341__flowering-pattern-1993-trait__CO_341:0000000

- Algorithmic packet verdict (historical layer): `related_concept`
- Current research recommendation: related_concept (downgrade: CO binary DT/NDT vs pack ternary)
- Safeguard: Binary (CO) vs ternary (pack) distinction preserved; any merge is lossy and reviewer-decided.
- Decision dossier: `dossiers/pigeonpea-co341__flowering-pattern-1993-trait__CO_341:0000000.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## rice-co320__bacterial-blight__CO_320:0000173

- Algorithmic packet verdict (historical layer): `candidate_equivalent_pending_review`
- Current research recommendation: candidate_equivalent_pending_review for greenhouse variable CO_320:0000654 only (SES bands identical); field vars excluded
- Safeguard: Greenhouse variable CO_320:0000654 only; field race-specific variables excluded.
- Decision dossier: `dossiers/rice-co320__bacterial-blight__CO_320:0000173.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## rice-co320__drought-recovery__CO_320:0000058

- Algorithmic packet verdict (historical layer): `candidate_equivalent_pending_review`
- Current research recommendation: candidate_equivalent_pending_review (strengthened: SES grade table retrieved, bands identical)
- Safeguard: IRRI SES recovery grades (10 days after watering, 1=90-100% .. 9=0-19%) distinct from any separate survival/stress measurement.
- Decision dossier: `dossiers/rice-co320__drought-recovery__CO_320:0000058.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## rice-co320__grain-width__CO_320:0000005

- Algorithmic packet verdict (historical layer): `candidate_equivalent_pending_review`
- Current research recommendation: candidate_equivalent_pending_review for numeric variable CO_320:0000743 only (variable-level); CO_320:0000744 ordinal explicitly not equivalent
- Safeguard: Numeric mm variable CO_320:0000743 only; ordinal CO_320:0000744 explicitly not equivalent.
- Decision dossier: `dossiers/rice-co320__grain-width__CO_320:0000005.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## sorghum-co324__grain-number-per-panicle-five__CO_324:0000009

- Algorithmic packet verdict (historical layer): `related_concept`
- Current research recommendation: related_concept conditional (per-panicle variable only)
- Safeguard: Per-panicle variable only; grain/m2 variable (different denominator) explicitly excluded.
- Decision dossier: `dossiers/sorghum-co324__grain-number-per-panicle-five__CO_324:0000009.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## sorghum-co324__main-stalk-height-at-flowering__CO_324:0000974

- Algorithmic packet verdict (historical layer): `related_concept`
- Current research recommendation: related_concept (retained)
- Safeguard: Endpoint (panicle base) and fixed-50%-flowering vs CO 'variable' stage require reviewer confirmation.
- Decision dossier: `dossiers/sorghum-co324__main-stalk-height-at-flowering__CO_324:0000974.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## sorghum-co324__panicle-compactness-and-shape-1993__CO_324:0000050

- Algorithmic packet verdict (historical layer): `related_concept`
- Current research recommendation: related_concept (downgrade from candidate_equivalent_pending_review)
- Safeguard: Downgrade preserved: nominal pack codes vs CO ordinal-labelled 1-13 score; names matching does not imply equivalence.
- Decision dossier: `dossiers/sorghum-co324__panicle-compactness-and-shape-1993__CO_324:0000050.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## sorghum-co324__shootfly-deadheart-incidence-28dae__CO_324:0000067

- Algorithmic packet verdict (historical layer): `candidate_equivalent_pending_review`
- Current research recommendation: candidate_equivalent_pending_review (retained, conditional)
- Safeguard: Deadheart denominator, treatment/pressure and DAE-vs-after-planting origin must be confirmed by reviewer.
- Decision dossier: `dossiers/sorghum-co324__shootfly-deadheart-incidence-28dae__CO_324:0000067.md` (reviewer fields empty)
- Expertise: crop scientist (trait domain) + ontology reviewer · rights review required

## Review session agenda
1. Rice group (grain width, drought recovery, bacterial blight): confirm grain state/selection, SES band identity and greenhouse-vs-field context splits.
2. Sorghum group (shoot fly, grain number, main-stalk height, panicle compactness): confirm denominators, sampling counts, endpoint/stage, and nominal-vs-ordinal typing.
3. Groundnut late leaf spot + pigeonpea flowering pattern: confirm category-semantics distinctions; both are related_concept — reviewers decide whether a reviewed grade/category mapping should be commissioned (none exists today).
Decisions recordable from prepared evidence: scope restrictions and related_concept dispositions. Not recordable without further evidence: any exact-equivalence approval (zero exist).
