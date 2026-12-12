# BIJMANTRA SCIENTIFIC LIBRARY
# PACK-HARDEN-002 — Scientific Evidence Closure, Reproducible Protocols and Scientist Review Preparation

## MISSION AUTHORITY

**Role:** Principal Plant Science Research Engineer, Scientific Evidence Architect and Phenotyping Quality Lead

**Repository:** `denishdholaria/bijmantra-library`

**Working branch:** `main`

**Commit strategy:** Direct, incremental commits to `main`. No feature branches or Pull Requests (PRs).

**Reference starting commit:** `bd7294851e021adca7bfe840e9cc6b038e902d62`

**Primary scope:** `scientific-library/phenotyping/`

**Mission outputs:** `scientific-library/phenotyping/reports/pack-hardening-002/`

Use the actual current remote `main` at execution time, not an assumed or cached branch state.

## 1. Mission objective

The BijMantra Scientific Library now contains:

- 45 scientific crop packs.
- 27 newly created and audited minimum viable candidate packs.
- 432 candidate records in those 27 packs.
- 108 measurement methods.
- 98 records flagged during structural and heuristic auditing.
- 38 Crop Ontology (CO) source workbooks.
- 48 existing ontology-reconciliation candidate pairs.
- Nine scientist-review-ready decision packets.
- Five evidence-incomplete mapping comparisons.
- Zero independently approved scientific mappings.

The preceding missions established broad crop coverage, source indexing, structural validation, ontology reconciliation, scientific audit reports, and deterministic review-packet generation.

**The next objective is to improve scientific trustworthiness and practical usability without expanding the library unnecessarily.**

This mission has three coordinated workstreams:

**Workstream A — PACK-HARDEN-002**

Verify individual scientific claims against primary publications, investigate the 98 flagged records, assess all 108 measurement methods for reproducibility, and correct ontology crosswalk reporting.

**Workstream B — Scientist review preparation**

Bring the nine existing reviewer-ready mapping packets into a consistent, evidence-backed format that qualified scientists can use to make decisions.

**Workstream C — Targeted scientific evidence recovery**

Investigate unresolved primary-source evidence, beginning with cassava harvest-index components and the five previously incomplete mapping comparisons.

Execute all three workstreams, including appropriate engineering improvements, regression tests, documentation, and direct-to-main commits.

**Do not stop after preparing a plan.**

---

## 2. Scientific governance and repository restrictions

Before editing any files:

1. Read `AGENTS.md`.
2. Read scientific-library foundation governance.
3. Fetch the latest `origin/main`.
4. Inspect open and draft PRs.
5. Inspect current mission identifiers and registrations.
6. Inspect recently modified scientific-library paths.
7. Verify that `PACK-HARDEN-002` is unused.
8. Read the PACK-HARDEN-001 final report and associated machine-readable registers.
9. Read the Wave 3 decision-readiness and reviewer-board artifacts.
10. Identify any concurrent file ownership conflicts.
11. Record the exact starting commit.
12. Record the initial validation baseline.

### Mandatory protection

The last known PLANT-003 PR #63 is assigned to a separate research workstream.

Do not modify:

`scientific-library/phenotyping/research-jobs/plant-003-mapping-audit/`

Do not merge, close, rewrite, or otherwise interfere with its PR or branch.

Do not modify unrelated seed-standard, tissue-culture, or production-platform repositories.

### Scientific governance

- Never forge a scientist's approval.
- Never fill reviewer identity or approval dates on behalf of an independent reviewer.
- Never certify source redistribution rights.
- Never promote unreviewed mappings into approved equivalences.
- Never overwrite existing version-1 scientific records.
- Implement corrections as additive, versioned candidates where required.
- Preserve immutable historical source snapshots.
- Never invent missing procedures, sample sizes, instruments, scoring scales, or equations.
- Preserve the CO_348 cross-taxon safeguard between *Brassica napus* and *Brassica juncea*.
- Keep `exact_mapping_eligible=false` for the existing incompatible cross-taxon candidates.
- Preserve the historical 17 rejected lexical comparisons.
- Retain conservative source-rights restrictions.

Licensing decisions belong to the licensing team. They are not a reason to stop unrelated engineering work.

---

# WORKSTREAM A — PRIMARY EVIDENCE AND PROTOCOL REPRODUCIBILITY

## Phase A1 — Rebuild the existing audit baseline

Inspect:

`reports/pack-hardening-wave4/RECORD-QUALITY-MATRIX.json`

`reports/pack-hardening-wave4/PROTOCOL-COMPLETENESS.json`

`reports/pack-hardening-wave4/SOURCE-VERIFICATION.json`

`reports/pack-hardening-wave4/CROSSWALK-AUDIT.json`

`external-sources/co-ingestion/audit_packs.py`

Recompute the actual repository counts.

Confirm that all 432 original candidate records remain present and that the 98 previously flagged records are identifiable individually.

### Important methodological correction

The earlier audit treated a sufficiently long evidence locator and internally resolving source identifiers as signals of primary verification.

These checks establish useful provenance structure, but they do not independently demonstrate that the source supports the specific scientific statement.

Implement a more rigorous distinction between:

1. Source registered.
2. Source accessible.
3. Source edition verified.
4. Original publication inspected.
5. Relevant section located.
6. Specific scientific claim supported.
7. Claim partially supported.
8. Source evidence contradictory.
9. Evidence unavailable.
10. Independent scientific review pending.

Do not retroactively rewrite the historical PACK-HARDEN-001 results.

Introduce a separate, versioned claim-evidence assessment that preserves the old audit trail.

## Phase A2 — Primary-source claim verification

There are 28 source records associated with the 27 new packs.

The previous audit established that all 28 Uniform Resource Locators (URLs) resolved at the time of checking.

Now verify the scientific content.

For every source:

- Verify publisher, title, edition and publication year.
- Retrieve the actual primary publication where possible.
- Verify existing source checksums.
- Inspect the cited descriptor sections.
- Check exact source page or section numbers.
- Establish the relevant biological definitions.
- Compare source measurements with BijMantra paraphrases.
- Identify source-prescribed procedures.
- Identify source-prescribed categorical states.
- Identify numerical scales and units.
- Identify any measurement timing conventions.
- Identify taxonomic limitations.
- Record unsupported or ambiguous statements.
- Preserve inaccessible evidence as explicitly unresolved.

For Portable Document Format (PDF) sources, inspect original pages and relevant figures where extraction is incomplete.

Do not infer missing scientific statements from filenames, abstracts, metadata, or generic crop knowledge.

Create a **claim-level evidence ledger** that connects a particular scientific assertion to an exact source edition and locator.

Where possible, retain a Secure Hash Algorithm 256-bit (SHA-256) fingerprint for the inspected publication.

Do not commit full copyrighted manuals, tables or figures.

## Phase A3 — Investigate all 98 flagged records

Each of the 98 original flagged records must receive an individual disposition.

Do not confuse 98 flagged records with 98 distinct defective measurement methods.

Determine whether each flag indicates:

- A genuine scientific omission.
- A missing source-prescribed step.
- A missing study-specific parameter.
- A legitimate instrument-free observation.
- A legitimate source omission.
- A source contradiction.
- A weak or inaccurate evidence locator.
- A false positive caused by the previous heuristic.
- An unresolved scientific question.

For each record, produce:

- Pack identifier.
- Record identifier and version.
- Original flag.
- Original source.
- Relevant evidence locator.
- Investigation performed.
- Scientific finding.
- Remediation decision.
- Implemented correction, if any.
- Remaining uncertainty.
- Independent-review requirement.

Do not clear flags merely to improve audit statistics.

Where evidence genuinely resolves a flag, record the supporting passage and update the new audit status.

Where evidence remains incomplete, preserve the blocker.

## Phase A4 — Evaluate all 108 measurement methods

Conduct a systematic scientific reproducibility assessment.

For each method, examine:

1. Biological measurand.
2. Taxonomic applicability.
3. Biological entity or plant organ.
4. Experimental unit.
5. Sampling unit.
6. Sampling strategy.
7. Sample size where prescribed.
8. Growth stage.
9. Observation timing.
10. Timing origin.
11. Measurement endpoint.
12. Instrument or visual technique.
13. Instrument calibration, if relevant.
14. Scale type.
15. Numerical unit.
16. Numerical precision.
17. Categorical states.
18. Aggregation method.
19. Replication requirements.
20. Treatment conditions.
21. Environmental context.
22. Missing-value meaning.
23. Source-prescribed procedure.
24. Study-specific parameters.
25. Evidence completeness.

Classify methods as:

- Reproducible from verified source instructions.
- Reproducible when explicitly identified study parameters are supplied.
- Partially documented.
- Scientifically ambiguous.
- Contradicted by primary evidence.
- Not verifiable from accessible evidence.

A method must not fail automatically because its source does not prescribe a universal sample size.

Conversely, a scientifically essential missing denominator must not be ignored merely because the record passes structural validation.

## Phase A5 — Implement justified scientific improvements

Where original publications support a meaningful correction:

1. Identify the exact record.
2. Identify the original source statement.
3. Determine whether a new record or version is required.
4. Preserve all historical identifiers.
5. Add a version-2 candidate where appropriate.
6. Link predecessor and successor versions.
7. Update source provenance.
8. Update applicable manifest and lock references.
9. Add validation tests.
10. Confirm that old versions remain resolvable.

Prioritize improvements that directly enable repeatable scientific measurements.

Do not introduce additional scientific records merely to increase pack size.

---

# WORKSTREAM B — SCIENTIST REVIEW OF THE NINE READY MAPPINGS

## Phase B1 — Validate current review readiness

Inspect:

`reports/multi-crop-ontology-quality-wave3/REVIEW-READINESS.json`

`reports/multi-crop-ontology-quality-wave3/REVIEW-BOARD.md`

`reports/multi-crop-ontology-quality-wave3/review-queue.csv`

`reports/multi-crop-ontology-quality-wave3/packets/`

`reports/multi-crop-ontology-quality-wave3/dossiers/`

The last verified review board contained nine candidates marked `ready_for_reviewer`.

Use the latest repository state if this has changed.

Do not regenerate the nine packets blindly.

Inspect the existing evidence and improve only what is missing or inconsistent.

## Phase B2 — Prepare nine final scientist decision dossiers

The previously identified nine comparisons are:

| Crop | Scientific comparison | Source trait identifier |
|---|---|---|
| Rice | Grain width | `CO_320:0000005` |
| Rice | Drought recovery | `CO_320:0000058` |
| Rice | Bacterial blight damage | `CO_320:0000173` |
| Sorghum | Shoot fly incidence | `CO_324:0000067` |
| Sorghum | Grain number per panicle | `CO_324:0000009` |
| Sorghum | Main-stalk height | `CO_324:0000974` |
| Sorghum | Panicle compactness and shape | `CO_324:0000050` |
| Groundnut | Late leaf spot severity | `CO_337:0000242` |
| Pigeonpea | Flowering pattern | `CO_341:0000000` |

For every comparison, independently verify:

- Local scientific definition.
- Exact source trait identifier.
- Applicable observation-variable identifiers.
- Methods and scales.
- Source publication version.
- Biological entity.
- Growth stage.
- Sampling unit.
- Denominator.
- Measurement units.
- Categorical-state meanings.
- Scientific compatibility.
- Existing research recommendation.
- Known contradictions.
- Missing evidence.
- Questions requiring human judgment.

### Important specific safeguards

**Rice grain width**

Keep numerical width measurements separate from ordinal classification variables.

Only source-supported, variable-specific relationships may be proposed.

**Rice drought recovery**

Reuse existing International Rice Research Institute (IRRI) Standard Evaluation System (SES) evidence.

Distinguish observed recovery grades from any separate survival or stress-response measurement.

**Rice bacterial blight**

Keep greenhouse scoring and field race-specific disease variables separate unless the evidence demonstrates comparability.

**Sorghum shoot fly**

Investigate deadheart scoring, affected-plant denominator, treatment conditions and observation timing.

**Sorghum grain number**

Preserve the distinction between per-panicle measurements and other denominator conventions.

**Sorghum panicle compactness**

Preserve the existing conclusion that different categorical systems cannot be declared equivalent simply because their names match.

**Pigeonpea flowering pattern**

Preserve the binary-versus-three-category distinction.

**Groundnut late leaf spot**

Preserve the distinction between disease severity and resistance classification. Reuse the previously retrieved International Crops Research Institute for the Semi-Arid Tropics (ICRISAT) evidence.

## Phase B3 — Make the review packets actionable

For each packet, provide a compact reviewer-facing decision record with:

- Scientific question.
- Source evidence.
- Local evidence.
- Specific proposed relationship.
- Original identifiers.
- Relevant experimental conditions.
- Known incompatibilities.
- Research rationale.
- Supporting source references.
- Contradictory evidence.
- Remaining uncertainty.
- Reviewer expertise required.

Provide blank fields for:

- Accept.
- Reject.
- Defer.
- Request further evidence.
- Decision scope.
- Scientific justification.
- Reviewer identity.
- Review date.
- Evidence confirmation.

**Do not populate these fields.**

An agent-prepared review packet is not an independently completed scientist review.

## Phase B4 — Correct recommendation consistency

There are several layers of interpretation:

- Original lexical candidate.
- Automated reconciliation result.
- Scientific dossier recommendation.
- Subsequent evidence updates.
- Current review-readiness status.

Ensure that current reviewer-facing reports clearly distinguish these layers.

Do not allow an old heuristic equivalence recommendation to override a more recent evidence-based downgrade.

Preserve historical classifications rather than deleting them.

A source-wide trait relationship must not be marked equivalent where the evidence supports only a particular variable.

Update the existing reviewer-board generator instead of creating a competing system.

## Phase B5 — Prepare the independent review handoff

Create a concise review-session agenda.

Group candidates by crop and scientific expertise.

Identify which decisions can be made from the prepared evidence and which require further information.

Generate a consistent review index and exportable Comma-Separated Values (CSV) file if the existing implementation supports it.

Keep all reviewer fields empty.

At the conclusion of this phase, the nine comparisons should be ready for qualified scientists to review, but remain unapproved.

---

# WORKSTREAM C — TARGETED EVIDENCE RECOVERY

## Phase C1 — Cassava harvest-index definition

**Priority: Critical**

The previous research identified this printed formula:

`Fresh storage root weight (5) / total plant weight (4 + 5)`

However, the original five-page key-descriptor booklet does not define component `(4)`.

The previous mission correctly blocked the derivation.

### Required investigation

Search authoritative original literature for the complete cassava evaluation protocol.

Investigate:

1. The original key-descriptor publication.
2. Any full companion descriptor manual.
3. The publication referenced by the abbreviated evaluation formula.
4. Original institutional evaluation protocols.
5. Any publication explicitly defining components `(4)` and `(5)`.
6. Required plant-part measurements.
7. Fresh-weight versus dry-weight definitions.
8. Root versus above-ground biomass conventions.
9. Sampling and harvesting conditions.
10. Formula denominator and observation unit.

Do not assume component `(4)` means shoot, stem, foliage or above-ground biomass.

Require explicit primary-source support.

### Decision rules

**If the exact component definitions are recovered:**

- Record the authoritative publication.
- Pin edition, page, section and source fingerprint.
- Check compatibility with the BijMantra candidate variables.
- Prepare a scientifically supported derivation proposal.
- Implement a versioned candidate only if all required inputs, units, denominators and formula semantics are unambiguous.
- Add deterministic positive and negative tests.

**If definitions remain unresolved:**

- Keep the derivation blocked.
- Record sources searched and evidence found.
- Explain precisely why implementation remains unsafe.
- Do not create a speculative formula.

## Phase C2 — Close five existing evidence gaps

Investigate the five comparisons previously classified as evidence-incomplete.

| Crop | Comparison | Source identifier |
|---|---|---|
| Pearl millet | Downy mildew incidence | `CO_327:0000039` |
| Pearl millet | Grain yield per area | `CO_327:0000229` |
| Pearl millet | Infector-row downy mildew response | `CO_327:0000039` |
| Rice | Culm strength | `CO_320:0000084` |
| Rice | Submergence survival | `CO_320:0000067` |

### Pearl millet

Distinguish infected-plant counts, incidence percentages, disease severity and infector-row challenge conditions.

Verify denominator, observation timing, trial design and scoring method.

Distinguish measured yield per area from qualitative yield rankings.

### Rice culm strength

Investigate whether the source variable concerns ordinal culm-strength scoring, mechanical bending resistance, lodging response or another measurand.

Verify original methods and growth stages.

### Rice submergence survival

Investigate submergence duration, experimental conditions, survival denominators, recovery periods and control comparisons.

Do not conflate tolerance classification with measured survival percentage.

### Required outcomes

For every case:

- Inspect the complete source variable family.
- Record original methods and scales.
- Locate authoritative primary sources.
- Compare against the BijMantra definition.
- Identify incompatible measurement contexts.
- Prepare an updated research recommendation.
- Document unresolved evidence.

Advance readiness only when evidence genuinely supports the transition.

Do not optimize for turning all five into ready cases.

## Phase C3 — Resolve high-value protocol evidence gaps

Use the PACK-HARDEN-001 flags to prioritize evidence recovery.

Prefer issues that directly affect experimental reproducibility, including:

- Missing sampling denominators.
- Unclear measurement timing.
- Unspecified growth-stage origins.
- Undefined biological endpoints.
- Missing numerical-scale domains.
- Unsupported category definitions.
- Unknown moisture-adjustment bases.
- Unresolved derived-variable inputs.

Do not spend disproportionate effort on an instrument name that the original source legitimately does not require.

When primary sources do not prescribe a value, model it as a study-specific parameter if the repository's scientific conventions permit this.

## Phase C4 — Source-version drift decisions

Review the previously documented major-drift sources:

`CO_321`, `CO_327`, `CO_334`, `CO_335`, `CO_337`, `CO_372`.

Confirm which additive snapshots already exist.

Do not repeat earlier snapshot work for wheat, pearl millet and groundnut.

For cassava, common bean and strawberry:

- Compare historical and newer source versions.
- Identify added or removed identifiers.
- Identify semantic changes.
- Assess effects on existing candidate packs.
- Determine whether an additive candidate snapshot would improve scientific traceability.
- Prepare a freeze-versus-additive-refresh recommendation.

You may prepare and test new, separately versioned candidate snapshots where source authenticity, schema compatibility and repository governance permit.

Do not replace historical source layers or declare a new version canonical without the required decision.

---

# WORKSTREAM D — CROSSWALK INTEGRITY AND SCIENTIFIC VALIDATION

## Phase D1 — Fix crosswalk reporting

PACK-HARDEN-001 reported that all 27 crosswalks passed identifier checks.

However, two crosswalks cited no CO identifiers:

- Apple — `CO_370`.
- Sainfoin — `CO_369`.

These are valid no-candidate outcomes, not successful scientific equivalence validations.

Improve the crosswalk reporting model to distinguish:

- Document present.
- Source present.
- Identifiers checked.
- Identifiers valid.
- Candidate relationships present.
- No supported candidates found.
- Trait ownership validated.
- Variable-level method and scale checked.
- Scientific compatibility evaluated.
- Scientific incompatibility recorded.
- Independent review pending.

For apple, investigate whether the initial name search overlooked relevant source terms.

For sainfoin, use the independently recovered CO_369 version 1.2 source, not the defective empty workbook.

Do not fabricate matches.

## Phase D2 — Strengthen scientific negative controls

Preserve the 17 existing incompatible lexical comparisons.

Add new regression tests where evidence demonstrates recurring error patterns.

Examples:

- Mass versus percentage.
- Count versus incidence.
- Ordinal versus numerical trait.
- Date versus elapsed days.
- Per-plant versus per-area measurements.
- Different pathogens.
- Different sample denominators.
- Different taxonomic scopes.
- Different categorical-state meanings.

Do not automatically reject a scientifically valid relationship because of harmless formatting or equivalent unit notation.

Keep compatibility rules explainable.

## Phase D3 — Implement deterministic evidence checks

A record must not be classified as scientifically verified merely because:

- Its source URL returns a successful response.
- Its source identifier exists.
- Its evidence locator is long.
- Its source title appears correct.
- Its scientific label matches an ontology label.

Add tests for:

1. Incorrect source edition.
2. Invalid descriptor number.
3. Wrong publication.
4. Missing original evidence.
5. Contradictory method.
6. Missing denominator.
7. Incompatible scale.
8. Invalid cross-taxon equivalence.
9. Empty crosswalk treated as approved.
10. Unauthorized scientific approval.
11. Changed historical record identifiers.
12. Modified source snapshot without versioning.
13. Missing review provenance.
14. Non-deterministic generated reports.

Use pinned, local test fixtures.

Do not make ordinary validation dependent on live network access.

---

# EXECUTION PLAN AND COMMIT SEQUENCE

Use independently executable, testable batches.

| Batch | Assignment |
|---|---|
| A | Repository preflight, baseline, mission register |
| B | Scientific evidence-verification model |
| C | Claim-level verification of 28 source records |
| D | Individual investigation of 98 flagged records |
| E | Reproducibility assessment of all 108 methods |
| F | Nine scientist-review dossiers and reviewer-board consistency |
| G | Cassava harvest-index source recovery |
| H | Five incomplete scientific mapping investigations |
| I | Remaining high-value protocol evidence retrieval |
| J | Apple, sainfoin and other crosswalk integrity corrections |
| K | Semantic safeguards and evidence-validation tests |
| L | Source-version drift decisions |
| M | Evidence-supported versioned candidate improvements |
| N | Consolidated reports, validation and final handoff |

### Direct-to-main workflow

For each batch:

1. Fetch current `origin/main`.
2. Verify intended file ownership.
3. Complete the research or engineering task.
4. Preserve original source evidence.
5. Implement non-destructive improvements.
6. Run relevant tests.
7. Check the actual diff.
8. Commit directly to `main`.
9. Push without force.
10. Record commit and validation results.
11. Continue with the next independent batch.

Do not create branches or PRs.

Do not stop after a planning document.

Do not claim that asynchronous work will continue after the current development session.

If one source investigation is blocked, record its exact status and continue other independent work.

---

# REQUIRED ARTIFACTS

Create or update appropriate files under:

`scientific-library/phenotyping/reports/pack-hardening-002/`

Suggested deliverables:

1. `BASELINE-AUDIT.md`
2. `CLAIM-EVIDENCE-LEDGER.json`
3. `SOURCE-VERIFICATION-REPORT.md`
4. `FLAG-RESOLUTION-REGISTER.json`
5. `PROTOCOL-REPRODUCIBILITY.json`
6. `METHOD-QUALITY-SUMMARY.md`
7. `SCIENTIST-REVIEW-INDEX.md`
8. `SCIENTIST-REVIEW-QUEUE.csv`
9. `REVIEW-DISPOSITION-CONSISTENCY.json`
10. `CASSAVA-HARVEST-INDEX-INVESTIGATION.md`
11. `EVIDENCE-GAP-CLOSURE.json`
12. `CROSSWALK-SEMANTIC-READINESS.json`
13. `SNAPSHOT-DECISION-REGISTER.md`
14. `SCIENTIFIC-REVIEW-BACKLOG.md`
15. `VALIDATION-REPORT.md`
16. `EXECUTION-LEDGER.json`
17. `HANDOFF.md`

Reuse existing canonical generators and report formats where appropriate.

Do not create duplicate frameworks simply because a new mission directory exists.

---

# VALIDATION REQUIREMENTS

Run all applicable existing validation suites, including:

- Scientific-library pack validation.
- Phenotyping validation.
- Knowledge-operations validation.
- CO ingestion validation.
- Source integrity checks.
- Scientific negative-control tests.
- Reviewer-board generation tests.
- Versioned-candidate integrity tests.
- New claim-level evidence tests.
- New protocol-reproducibility tests.

Ensure:

- All 45 packs remain valid.
- All 432 original new-pack records remain traceable.
- All 108 methods remain resolvable.
- Historical versions and locks remain intact.
- Existing rejected mappings remain rejected.
- All nine review packets retain empty human-decision fields.
- All five evidence-gap cases have documented investigation outcomes.
- Cassava harvest index remains blocked unless authoritative component definitions are verified.
- No source-rights status is automatically upgraded.
- No independent scientific approval is claimed.
- No unrelated research branches or PRs are modified.

Record actual GitHub Actions Continuous Integration (CI) results.

Do not weaken existing validation.

---

# DEFINITION OF COMPLETION

This mission is complete when:

**Workstream A**

- All 28 source records have undergone documented claim-level verification.
- All 98 previously flagged records have individual research dispositions.
- All 108 methods have been evaluated for reproducibility.
- Misleading evidence-classification heuristics have been corrected.
- Safe, evidence-supported versioned improvements have been implemented.

**Workstream B**

- All nine scientist-review packets are checked against current primary evidence.
- Research recommendations and prior automated classifications are consistent.
- All reviewer-facing questions are precise and actionable.
- Qualified reviewers have a usable review queue.
- Zero unauthorized decisions or approvals have occurred.

**Workstream C**

- Cassava harvest-index component definitions have been investigated against authoritative primary sources.
- The derivation is implemented only if the original scientific definitions are sufficient; otherwise it remains explicitly blocked.
- All five evidence-incomplete mapping cases have updated research conclusions.
- Remaining high-value experimental-protocol gaps have been investigated.
- Major-drift sources have clear additive-version recommendations.

**Integration**

- Crosswalk reporting distinguishes identifier validity from scientific comparability.
- Source evidence and method reproducibility are machine-readable.
- All historical scientific data is preserved.
- Applicable validation suites pass.
- Completed work is committed directly to `main`.
- A precise final scientific handoff is available.

---

# FINAL AUTONOMOUS EXECUTION DIRECTIVE

Begin immediately.

Use the live repository as the source of truth.

Execute the full sequence rather than stopping after planning or one batch.

Prioritize scientific accuracy and experimental reproducibility.

Investigate missing original publications thoroughly, but never invent their contents.

When primary evidence is sufficient, implement justified improvements and test them.

When evidence is insufficient, preserve the blocker and continue unrelated work.

Do not create additional crop packs merely to increase coverage.

Do not generate arbitrary numbers of new scientific records.

Do not grant scientific approvals.

Do not overwrite historical records.

Do not interfere with concurrent research workstreams.

Commit completed, validated improvements directly to `main`.

If the development session ends before every task is complete, leave a precise checkpoint containing completed work, outstanding tasks, source limitations and the next executable action.

## Required final handoff

Report:

- Verified starting commit.
- Final pushed commit.
- Commits by batch.
- Source claims checked and verified.
- Original 98 flags resolved, retained or escalated.
- All 108 method reproducibility outcomes.
- Nine scientist-review packet outcomes.
- Cassava harvest-index findings.
- Five evidence-gap investigation results.
- Crosswalk corrections.
- Versioned scientific records created or corrected.
- Tests and GitHub Actions results.
- Remaining scientific decisions reserved for independent reviewers.
- Five highest-value next priorities.

**The scientific library should ultimately allow a researcher to know exactly what a measurement represents, which publication supports it, how to reproduce it, and under which conditions it may be compared with another measurement.**

**Proceed autonomously with scientific research, engineering implementation, validation and direct-to-main commits.**