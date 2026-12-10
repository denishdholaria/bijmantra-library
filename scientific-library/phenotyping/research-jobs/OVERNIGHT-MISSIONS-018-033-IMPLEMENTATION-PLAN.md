# BijMantra Phenotyping Scientific Library — Overnight Autonomous Implementation Plan

**Goal file for an Integrated Development Environment (IDE) agent**  
**Programme:** Phenotyping Scientific Knowledge Library  
**Primary repository:** `denishdholaria/bijmantra-library`  
**Planning horizon:** Missions 018–033 (proposed; dynamically reserve only after live checks)  
**Prepared:** 10 December 2026  
**Starting `main` commit verified during planning:** `9a0274c29ddcb27bc015db9ee4629a32b4b0966c`  
**Execution posture:** Autonomous research and engineering; conservative repository mutations; human-gated scientific decisions.

> **MISSION GOAL:** Work through this plan in dependency order, autonomously, using real code, tests, original-source evidence and small reviewable commits. Begin with post-merge integrity and scientific-risk controls. Then build high-quality candidate crop packs, independent-review preparation and reproducible integration rehearsals. Maximize completed, verified work during the unattended session, but **never claim a mission complete without its acceptance criteria**, invent scientific references, fabricate human approvals, or merge/release without explicit authorization. If a gate blocks one mission, record the blocker and advance only to another genuinely independent, safe task. Leave a precise morning handoff.

## 0. Essential context: what is already true

All 34 previously open Pull Requests (PRs) were merged into `main`. At the planning inspection, there were zero open PRs, and the merged tree contained:

- Ten existing phenotyping candidate crop packs: cotton, rice, wheat, maize, chickpea, pigeonpea, groundnut, sorghum, pearl millet and finger millet.
- The original and corrected finger millet scientific records, including preserved historical versions.
- Global Seed Standards (GSS) research missions 001–010.
- Bayesian Tissue-Culture Optimisation (BTO) research missions through BTO-006.
- Existing phenotyping validation, research reports and successful *pre-merge* executable integration rehearsal from Mission 015.

**Important:** The Git merges are facts; they must not be undone or represented as missing. The earlier independent scientific architecture, terminology-curation, crop-specialist and source-rights review decisions were not thereby supplied. `main` is a repository storage baseline of *research candidates*, **not** scientific-standard or commercial-publication approval. The Mission 015 simulated merge does not replace validation against the actual merged `main` tree.

Baseline references to inspect:

- `AGENTS.md` — mandatory repository-coordination rules.
- `scientific-library/README.md` — library responsibility boundaries.
- `scientific-library/phenotyping/foundation/` — scientific model, source and governance contracts.
- `scientific-library/phenotyping/validation/README.md` — existing validated commands.
- `scientific-library/phenotyping/crops/` — the existing candidate-pack conventions.
- `scientific-library/phenotyping/reports/integration-readiness-014/` — admission matrix, risk register, proposed merge logic.
- `scientific-library/phenotyping/reports/combined-validation-015/` — executable rehearsal and verification evidence.
- `scientific-library/phenotyping/reports/review-closure-016/` — rights/reviewer decisions still outstanding.
- `scientific-library/seed-standards/` — independent regulatory research; do not edit as incidental phenotyping work.
- `scientific-library/bayesian-optimisation/` — independent biological modelling research; do not edit as incidental phenotyping work.

## 1. Unattended execution contract — non-negotiable

### 1.1 Live preflight and mission reservation

Before **each** mission, not only at session start:

1. Fetch latest `origin/main`, remote branches, open and recently merged PRs, mission registrations and relevant file histories.
2. Read current `AGENTS.md`; this plan is subordinate to live repository governance.
3. Verify the mission number is not already claimed, started or reserved. Check existing suffixes (such as `003B`) and changed-file overlap.
4. Pin the exact base commit and record it in the mission report. Never silently rely on the planning commit above if it changed.
5. Check whether another agent is editing the target files. On a collision, avoid those files; report the conflict and continue with unrelated work.
6. Keep every mission in its own scoped branch unless project governance explicitly authorizes a different route.

Suggested branches (verify before creating):

- `research/phenotyping-postmerge-integrity-018`
- `research/phenotyping-evidence-rights-019`
- `research/phenotyping-measurement-crosswalk-020`
- `research/phenotyping-candidate-baseline-021`
- `research/foxtail-millet-science-022`
- `research/little-millet-science-023`
- `research/barnyard-millet-science-024`
- `research/kodo-millet-science-025`
- `research/proso-millet-science-026`
- `research/millet-independent-review-027`
- `research/millet-integration-readiness-028`
- `research/soybean-science-029`
- `research/sesame-science-030`
- `research/rapeseed-mustard-science-031`
- `research/oilseed-independent-review-032`
- `research/oilseed-integration-readiness-033`

Each branch should ordinarily start from the latest verified `origin/main`. When a mission depends on an unmerged candidate pack, preserve and clearly document the proper ancestor/dependency; prefer separate nonoverlapping crop directories so independent PRs can target `main`. Never rebase or force-push another agent's branch.

### 1.2 Allowed actions

- Read repository history, source documents and official scientific references.
- Write narrowly scoped research records, reports, validation tests and reusable verification scripts.
- Create isolated branches, make meaningful incremental commits, push those branches and open **draft PRs** once a mission meets its defined candidate/draft completion bar.
- Run existing validators and test suites, add tests for clearly identified defects, and run disposable integration rehearsals.
- Record findings precisely, including negative or blocked outcomes.

### 1.3 Prohibited without new explicit authorization

- Do **not** commit directly to or merge into `main`; the owner previously merged the existing branches, but that is **not blanket permission for future merges**.
- Do **not** merge, close, delete, force-push, retarget or rebase another contributor's PR or branch.
- Do **not** create a release/tag, publish scientific standards, promote candidate statuses, deploy to production, or ingest into AuMatiKaya.
- Do **not** modify GSS or BTO content as a side effect of phenotyping missions. Read and regression-test them as required.
- Do **not** claim scientific review, human approval, legal rights clearance, field validation or experimental replicability without actual evidence.
- Do **not** copy protected tables, full manuals, scoring figures or proprietary ontology datasets into repository files without verified permission. Bibliographic reference and independently authored scientific summaries are preferred.
- Do **not** weaken schemas, validators or tests merely to get green results. Do not alter already locked historical record content or overwrite its old hash.
- Do **not** make up numerical thresholds, disease classes, growth stages, sampling denominators, formulas, units, dates or institution-issued identifiers.

### 1.4 Quality priorities and time allocation

**Priority order:** 018 → 019 (evidence triage) → 020 → 021 (candidate baseline preparation) → new crop missions in numerical order → reviews → integration-readiness checkpoints.

This plan defines a **backlog**, not an expectation that all 16 missions can be scientifically completed in one unattended session. First establish real post-merge validation. If that fails, prioritize diagnosis and bounded remediation before initiating many new crop packs. Spend remaining execution capacity on complete, source-backed work rather than creating many empty folders or draft PRs.

A mission marked `BLOCKED_HUMAN_REVIEW` is **not complete as scientifically approved**. An autonomous agent may still finish its candidate evidence/reviewer packet and proceed with an independent source-first mission, clearly recording the hold.

### 1.5 Required mission status vocabulary

Maintain an append-only progress ledger using only:

- `NOT_STARTED`
- `IN_PROGRESS`
- `CANDIDATE_READY` — bounded candidate research and validation complete; independent approval still absent.
- `BLOCKED_SOURCE` — original-source evidence insufficient.
- `BLOCKED_HUMAN_REVIEW` — qualified reviewer/owner/rights decision required.
- `FAILED_VALIDATION` — executable check failed.
- `DRAFT_PR_OPEN`
- `MERGED` — only after GitHub actually confirms an authorized merge.

Never conflate `CANDIDATE_READY` or `DRAFT_PR_OPEN` with scientific publication or regulatory approval.

## 2. Preparation, checkpoints and durable progress tracking

### Session startup

1. Confirm the repository, branch, clean working tree, authenticated remote and available compute/network tools.
2. Set up a Python 3.11-or-newer environment from the repository's pinned dependencies; do not casually upgrade them.
3. Snapshot `origin/main` head, existing tags, current mission IDs, open PRs and all directory ownership rules.
4. Create the planning progress ledger in the first mission's scoped reporting directory (or a dedicated coordination directory **only if allowed** by `AGENTS.md`).
5. Run unmodified baseline tests before making any scientific-record edits.
6. Determine which source repositories, original publications and official descriptor manuals are accessible. Maintain explicit access-depth fields: `full_original`, `original_abstract_only`, `secondary`, `unverified`.

### Ledger schema (Markdown table)

Maintain columns:

`mission | status | branch | base_commit | latest_commit | original_sources_verified | candidate_records | checks | blocking_decision | PR_url | next_action`

Update it at each completed mission boundary, before any substantial context reset, and before ending the session. Use actual counts and actual links; blank is better than invented.

### Morning handoff file

Create or update `OVERNIGHT-HANDOFF.md` in the relevant scoped reporting branch. Include:

- Exact start and finish `main` commits.
- Missions completed as **candidate/research work** versus missions merely attempted.
- Draft PRs opened, branches/commits and changed-file scopes.
- Executed commands with pass/fail outputs and workflow links.
- New verified source references and what original content was actually read.
- Open scientific, terminology, rights, regulatory and reviewer gates.
- All failures/collisions and reproducible commands to continue.
- Top three next owner decisions, with affected exact commits.
- Confirmation that `main`, GSS and BTO were not changed without authorization.

Do not leave only a vague message such as "worked on all missions".

---

## 3. Phase A — Stabilize the existing merged library (Missions 018–021)

### Mission 018 — Post-Merge Scientific Library Integrity Audit

**Depends on:** verified merged `main`. **Priority:** mandatory first task.

**Objective:** Test the **actual current `main` commit**, not the old simulated integrated tree, across all three existing library programmes.

**Implementation steps:**

1. Record the live `main` commit and complete Git tree identity; inventory ten crop manifests, sources, scientific records, review documents, GSS and BTO work.
2. Execute the existing phenotyping validator and unit tests, using the current README commands:

   ```bash
   python -m pip install -r scientific-library/phenotyping/validation/requirements.txt
   python scientific-library/phenotyping/validation/validate.py
   python -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py' -v
   ```

3. Execute the existing BTO contract validator and discover/rerun BTO-003, BTO-005 and BTO-006 test suites using their current workflow definitions. At minimum, the repository identifies:

   ```bash
   python scientific-library/bayesian-optimisation/validation/validate_bto002.py
   ```

4. Inspect all GSS evidence files, version/source references and mission validation instructions. GSS does **not** currently contain a dedicated Python script under its own programme directory; implement a narrow **read-only** structural/integrity checker only if existing checks are insufficient. Do not invent regulatory compliance claims.
5. Verify actual merged counts, unique `(id, version)` identities, pack identifiers, declared record/source paths, source reference resolution, candidate-only status, historical record locks and orphan/symlink/path-safety checks.
6. Specifically confirm finger millet's historical versions are preserved (original version-one records and source-specific corrections) and old record hashes remain unchanged.
7. Check scientific-library separation: phenotype measurements must not become seed-regulatory requirements; BTO synthetic examples must not become approved experimental prescriptions.
8. If regression tests fail, isolate failure cause and add reproducing evidence/tests on the new mission branch; no silent modifications to historical data. Only fix an exact, verified defect with a bounded change and explanatory test.
9. Where feasible, add a small reusable **post-merge verification workflow** that runs with least-privilege repository permissions on proposed future changes. Prefer existing workflow integration if it can be extended safely without duplication.

**Deliverables:** `scientific-library/phenotyping/reports/postmerge-integrity-018/` with an executable command log, detected defects, component-level findings, exact commit/tree identity, source and record-count summary, candidate-status verification, and regression plan. Keep any tooling small and deterministic.

**Acceptance gate:** Actual merged tree tested; each component labeled PASS/FAIL/NOT_EXECUTED; all discovered blocking failures reproduced or explained; no false claim of scientific approval.

**Next:** If a critical structural failure blocks the real repository, prioritize isolated correction and revalidation; otherwise begin 019.

### Mission 019 — Scientific Evidence, Terminology and Source-Rights Remediation

**Depends on:** 018 inventory/known failures; Missions 012–016 risk and review registers.

**Objective:** Convert previously listed scientific and rights concerns into an exact, record-addressable disposition queue—not an ungrounded claim that all material is cleared.

**Implementation steps:**

1. Consolidate, deduplicate and prioritize existing unresolved issues in Mission 014/016 reports and crop-level source files.
2. Classify each finding: `scientific_semantics`, `source_locator`, `source_rights`, `external_identifier`, `regulatory_scope`, or `validation_integrity`.
3. Identify affected `(record_id, version)`, files and source editions, with exact evidence locator and rights status.
4. Distinguish `link_only`, `independently_authored_summary`, `permission_verified_for_this_use`, `quarantine_recommended`, `excluded_by_authorized_change`, and `undetermined`.
5. Resolve factual mistakes only with directly verified original evidence. For ambiguous methods, preserve source-specific versions; do not silently replace the historical interpretation.
6. Request human review only through explicitly authorized channels; prepare concise reviewer packets for scientific architecture, terminology, plant pathology, analytical chemistry and rights as appropriate. If reviewers are unavailable, mark `BLOCKED_HUMAN_REVIEW` rather than invent sign-off.
7. For high-risk potentially redistributed content, create a precise proposed isolation/replace-with-link patch. Do **not** delete or rewrite historical research unilaterally; do not pretend a document's presence on `main` confers redistribution rights.
8. Avoid reopening already solved engineering issues without a new finding.

**Deliverables:** a machine-readable issue register plus `scientific-library/phenotyping/reports/evidence-remediation-019/` containing claim-level dispositions, source-rights matrix, high-risk casebook and exact reviewer requests.

**Acceptance gate:** Every previously known critical finding is traceable to a record/source and assigned a justified decision state. Human-dependent issues remain explicitly open. Actual independently approved corrections are separately evidenced.

### Mission 020 — Cross-Crop Trait and Measurement Harmonization

**Depends on:** 018 inventory; 019 scientific issue classification.

**Objective:** Build an evidence-based cross-crop *comparability map*, without asserting that similarly named traits are automatically equivalent.

**Implementation steps:**

1. Inventory the existing crop trait/method/scale/observation-variable tuples and original institutions, editions, growth stages, eligible units, denominators, units and category definitions.
2. Define a documentation-level candidate relationship scheme: `same_construct_candidate`, `method_comparable_with_conditions`, `same_label_only`, `different_biological_endpoint`, `incompatible_scale`, `not_assessed`.
3. For each proposed connection, record original source and detailed condition (plant/plot/panicle, sampling, phenological event, disease organism, time origin, units, thresholds).
4. Cover at least the shared high-impact families: flowering/heading/anthesis, maturity, plant height, yield, grain moisture, temperature/stress, disease severity, panicle/ear descriptors and mineral measurements.
5. Explicitly preserve known distinctions: cotton first-boll milestones versus opened-boll fractions; rice source-specific disease rubrics; wheat growth stages; maize tassel versus silk events; chickpea versus pigeonpea maturity criteria; groundnut cohort versus whole-plant denominators; sorghum stay-green versus stress outcome; millet flowering/inflorescence; finger millet ordinal blast scoring and mineral bioaccessibility proxies.
6. Emit a *proposed crosswalk*, not official Crop Ontology IDs or newly approved global vocabulary. Do not alter the foundation schema or original records unless a separate reviewed decision authorizes it.
7. Add checks for duplicate/unsupported crosswalk identities if creating machine-readable candidate links; reject ungrounded equivalence claims.

**Deliverables:** `scientific-library/phenotyping/reports/cross-crop-harmonization-020/` with source-located matrix, explicit non-equivalences, machine-readable candidate relationships (only if current contracts permit), and research gaps.

**Acceptance gate:** Every positive equivalence has defensible evidence and stated conditions; unresolved links are clearly candidates; no original identity or incompatible scale is flattened.

### Mission 021 — Candidate Research Baseline 0.1.0 Preparation

**Depends on:** 018 engineering evidence, 019 issue dispositions and 020 proposed crosswalk.

**Objective:** Prepare a reproducible **candidate-only baseline proposal** for the ten already merged crops, without manufacturing review approval or publishing a scientific standard.

**Implementation steps:**

1. Freeze the tested **input tree identity** for a proposed snapshot (commit, manifest paths, candidate counts, source files, record-lock digests).
2. Build a candidate inclusion matrix: admitted-to-repository, rights-reviewed, scientifically-reviewed, unresolved, high-risk/quarantine-recommended. These labels are **documented dispositions**, not status promotions in existing schemas.
3. Verify that proposed exclusions/quarantines are identified at exact file/version scope and do not silently delete history.
4. Re-execute applicable validators if the snapshot changes; record exact outputs.
5. Draft reproducible baseline notes with `Research candidates; not approved scientific standards; no production ingestion` prominently stated.
6. Define rollback/recovery and baseline reproduction commands. Check source provenance and rights inventories.
7. Prepare an explicit owner/reviewer decision packet for any release or tag. Do not create the tag or release while approval is missing.

**Deliverables:** `scientific-library/phenotyping/reports/candidate-baseline-021/` containing a reproducible candidate manifest proposal, validations, inclusion/exclusion matrix, rights/terminology caveats and owner decision packet.

**Acceptance gate:** A reproducible and independently inspectable *candidate-baseline proposal* exists. If human gates remain open, label `BLOCKED_HUMAN_REVIEW`; **no release**. Proceed to crop research tasks only if foundational validation is not critically broken.

---

## 4. Phase B — Five source-first millet crop packs (Missions 022–026)

**Shared protocol for each crop mission:**

1. Verify a unique mission number, branch, pack ID, taxon and directory before writing.
2. Identify original crop-specific descriptor publications, primary peer-reviewed methods and original issuing authority. For each source store title, authors/institution, year, version/edition, stable locator, access depth, evidence passage/section, rights status and source limitations. Secondary summaries may guide discovery but cannot independently prove numerical scoring rules.
3. Use the current phenotyping schema and exact pack layout under `scientific-library/phenotyping/crops/<crop-slug>/0.1.0/` (or the approved current format): manifest, `records/*.json`, `sources/*.json`, scientific report, source evidence, README and `record-locks.sha256.json`.
4. Build a **small, verified scientific candidate tuple** (trait → measurement method → scale → observation variable) rather than dozens of guessed or copied entries. Add more only as original evidence supports them.
5. Specify botanical organ, sampling frame, developmental stage/event, eligible biological units, denominator, measurement units, timing, environment and instrument/procedure when the source supports them. Mark unresolved information explicitly; do not fill gaps with assumptions.
6. Distinguish original source-defined categorical codes from local interpretation and from categories in other crop packs. Preserve crop- and source-specific names and rights.
7. Generate initial immutable record locks using the existing guarded `crop_packs.py --write-locks <new-pack-path>` **only for a truly new pack**. Never overwrite historical locks; never alter locked records without versioned revisions and independent review.
8. Run the full phenotyping validator and unit tests. Verify pack discovery, manifest closure and reference consistency.
9. Produce a crop scientific coverage/gap report and reviewer checklist; all records remain `candidate`.
10. Commit/push a complete bounded pack and open a draft PR only after basic validation passes. If source access is insufficient, create a scoped research dossier and report `BLOCKED_SOURCE`; do not fabricate candidate records to satisfy a numeric target.

### Mission 022 — Foxtail Millet (*Setaria italica*)

**Scientific focus:** Verified species identity; panicle architecture and branching; bristles versus fertile spikelets; tillers; heading, flowering and maturity; shattering, grain mass and yield components; drought/temperature response only where original methods exist.

**Critical protection:** Do not transfer experimental methodology or codebooks from wild *Setaria viridis* to cultivated *Setaria italica* without explicit crop-specific evidence. Differentiate panicle emergence, anthesis and physiological maturity.

**Output:** `crops/foxtail-millet/0.1.0/` candidate pack and source-backed research report.

### Mission 023 — Little Millet (*Panicum sumatrense*)

**Scientific focus:** Taxonomic identity; culm/tiller traits; panicle characteristics; grain and seed descriptors; phenological stages; maturity and yield methods; disease or abiotic stress only with original species-specific evidence.

**Critical protection:** Do not copy descriptor measurements from proso millet (*Panicum miliaceum*) because the genus matches.

**Output:** `crops/little-millet/0.1.0/` candidate pack and source-backed research report.

### Mission 024 — Barnyard Millet (*Echinochloa* species)

**Scientific focus:** First resolve intended cultivated species and origin of descriptors; distinguish Indian and Japanese barnyard millet where scientifically necessary. Verify original taxon designation and synonyms, panicle morphology, growth stages, seed traits and agronomic measurements.

**Critical protection:** Do not create one falsely universal method pack for distinct *Echinochloa* species. If multiple taxa require materially different records, define separate, explicitly linked taxon-scoped packs only when permitted by the schema and original evidence.

**Output:** One or more evidence-justified taxon-scoped packs and a transparent taxonomy decision report; prefer `crops/barnyard-millet/0.1.0/` only if scientifically defensible.

### Mission 025 — Kodo Millet (*Paspalum scrobiculatum*)

**Scientific focus:** Original germplasm descriptors, panicle/branch structure, growth stages, flowering, seed/shattering characteristics, yield components and grain quality.

**Critical protection:** Separate field-observed biological traits from assay outcomes, grain-processing effects and any proposed safety/toxicology inference. Do not invent safety thresholds.

**Output:** `crops/kodo-millet/0.1.0/` candidate pack and source-backed research report.

### Mission 026 — Proso Millet (*Panicum miliaceum*)

**Scientific focus:** Panicle configuration and branching, heading/flowering/maturity, tillering, plant architecture, seed morphology, grain yield and environment-specific stress measurements.

**Critical protection:** Avoid conflation with little millet or other *Panicum* species; preserve original source-edition descriptors and units.

**Output:** `crops/proso-millet/0.1.0/` candidate pack and source-backed research report.

**Shared stop rule:** Source quality takes precedence over crop count. A completed, audited two-trait original-source pack is better than an apparently complete but unsupported 50-record dataset.

### Mission 027 — Independent Millet Scientific Review

**Depends on:** candidate submissions from 022–026 and prior pearl/finger millet material.

**Objective:** Inspect actual candidate packs for botanical identity, maturity/flowering endpoints, anatomical structures, incompatible scales, source rights and historical descriptor-code differences.

**Agent work allowed:** Prepare a reproducible candidate audit with per-record evidence references, execute technical review, write exact correction requests and reviewer packets. Review existing pearl/finger millet risks; do not report those as settled merely because the code merged.

**Independence rule:** An agent cannot certify its own crop research as an *independent human scientific review*. If no qualified independent reviewer has submitted a decision, report `BLOCKED_HUMAN_REVIEW` and make the report reviewer-ready.

**Deliverables:** `scientific-library/phenotyping/reports/millet-review-027/` candidate-quality matrix, source-based non-equivalence report, risk-ranked fixes and signed-review gaps.

### Mission 028 — Millet Integration and Candidate Baseline 0.2.0 Preparation

**Depends on:** available validated millet packs and Mission 027 findings.

**Objective:** Create an **isolated, executable** integration rehearsal combining the existing `main` with each completed millet candidate branch in a recorded sequence.

**Implementation:** Verify source heads; run actual disposable Git merges; validate the whole combined candidate tree; test duplicate IDs, source registry consistency, manifests, record locks, references and historical versions. Retain logs and exact tested tree identity. If any pack is blocked, rehearse a clearly named subset and report exclusions.

**Deliverables:** `scientific-library/phenotyping/reports/millet-integration-028/`, validated wave matrix, exact merge sequence and Candidate Baseline 0.2.0 *proposal*.

**Gate:** No actual merge to `main`, tag or scientific approval absent separate authorization. Do not publish baseline 0.2.0 merely because a rehearsal passes.

---

## 5. Phase C — Oilseed and industrial crop expansion (Missions 029–033)

Apply the **same verified source-first crop protocol** from Phase B; inspect current taxonomy, original methods and source rights afresh.

### Mission 029 — Soybean (*Glycine max*)

**Focus:** Vegetative architecture, growth type, flowering stages, pod initiation/set, maturity, shattering, yield components, seed mass, protein/oil content and stress measurements only with source-backed protocol definitions.

**Critical protection:** Differentiate plant- versus plot-level flowering criteria and grain composition measurement basis (dry versus as-received; assay instrumentation). Do not assume unofficial ratings are standard stages.

**Output:** `crops/soybean/0.1.0/` candidate pack, original-source registry, validation and gap report.

### Mission 030 — Sesame (*Sesamum indicum*)

**Focus:** Growth habit, branching, flowering patterns, capsule number and morphology, dehiscence/shattering, seed dimensions, yield and oil-quality methods.

**Critical protection:** Separate capsule dehiscence phenotype from mechanically measured seed-loss percentages and processing losses; preserve genotype/environment/maturity conditions.

**Output:** `crops/sesame/0.1.0/` candidate pack, source registry, validation and gap report.

### Mission 031 — Rapeseed and Mustard (*Brassica* species)

**Focus:** Resolve the specific crops/species and original descriptor authority first; only then cover flowering time, branching, siliqua development, maturity, seed yield, oil composition and disease traits.

**Critical protection:** Do not collapse *Brassica juncea*, *Brassica napus*, *Brassica rapa* or other cultivated taxa into one assumed universal codebook. Distinguish plant traits, processing composition and official seed-quality/regulatory acceptance criteria.

**Output:** Species-resolved evidence dossier and one or more scientifically warranted candidate packs; do not force a misleading single-species identity merely to meet a directory naming convention.

### Mission 032 — Independent Oilseed Phenotyping Review

**Depends on:** available 029–031 packs and existing groundnut material.

**Objective:** Check source-based species identity, phenology, pod/capsule/siliqua anatomy, seed and oil assays, yield denominators, shattering concepts, rights and cross-crop comparability. Provide exact correction queues and independent review packets.

**Gate:** Agent-authored audit is **not** qualified independent human sign-off. Record actual human-review status honestly.

**Deliverables:** `scientific-library/phenotyping/reports/oilseed-review-032/` with audit matrix, semantic distinctions, rights risks and reviewer requests.

### Mission 033 — Oilseed Integration and Candidate Baseline 0.3.0 Preparation

**Depends on:** reviewed candidate packs and Mission 032 findings.

**Objective:** Rehearse integration of eligible oilseed packs against the actual current `main`, run full combined phenotyping and relevant cross-programme checks, capture reproducible commit/tree identities and prepare a candidate baseline 0.3.0 *proposal*.

**Deliverables:** `scientific-library/phenotyping/reports/oilseed-integration-033/`, executable evidence, admission/hold matrix, merge order, residual risks and owner decision packet.

**Gate:** Do not merge or tag without separate explicit authorization. Do not claim external scientific publication rights merely because a research candidate is on `main`.

---

## 6. Testing and scientific quality rules for every mission

### Structural tests

- Use the existing `scientific-library/phenotyping/validation` commands after every new or revised pack.
- Verify exact source-file and record-file listing in `manifest.json`, including absence of orphan paths and unsafe references.
- Verify source and record IDs, namespace uniqueness, legal schema values, candidate status, historical version references, secure record locks and dependency digests.
- On candidate-pack changes, run the complete merged-branch validator, not just tests of the new file.
- Preserve existing synthetic fixtures, which are architecture tests and not original scientific measurements.
- Re-run relevant GSS/BTO regression suites whenever a shared file or workflow changes; otherwise document that those separate programmes were left untouched.

### Scientific evidence

- At least one defensible original source for each substantive claim. Record exact source locator, edition/year, retrieval/access depth and provenance.
- No source-specific numeric scale, categorical code or threshold without direct evidence; all original scales require their eligible unit and meaning.
- No inference of method equivalence from a common trait name alone.
- No promotion from source-backed literature description to experimentally repeated local assay.
- Quantities must state units, denominator, basis (fresh/dry/area/plant), timing and calibration if original evidence defines them.
- Distinguish direct observations, calculations, proxies, predictions and human outcome claims.
- Keep unsupported methods as identified gaps, not synthetic official standards.

### Rights and publication

- A repository merge is not rights clearance; a publicly accessible scientific PDF is not necessarily licensed for full reproduction.
- Preserve source references; use brief independent summaries when copying is not clearly permitted.
- A qualified independent reviewer is needed for scientific approval; an authorized rights steward is needed for uncertain redistribution. Agent reports can be decision-ready but cannot impersonate either.
- All new machine-readable scientific records stay `candidate` unless separately approved procedures explicitly authorize a different status.

### Validation failures and continuation

If a test fails, capture exact command, log, expected/actual outcome and minimal reproducer. A real failure blocks that mission's completion. Continue only on separate tasks that do not depend on the failed state. Do not adjust counts or declarations to hide the defect.

## 7. Branch, PR and commit policy for unattended work

- Prefer **one branch and at most one draft PR per completed mission**, with narrow files and a short verification summary. Do not create a flood of empty PRs for future numbers.
- Each PR body must include mission ID, exact base/head commits, file scope, scientific source evidence, tests, unresolved rights/reviewer gates, and explicit statement `No scientific approval or merge is claimed`.
- Do not automatically merge, mark ready-for-review, create a GitHub Release, publish a package, or delete branches.
- If a subsequent mission would depend on an unmerged predecessor branch, target the proper predecessor branch and document dependency, or use a disposable integration branch for testing; never silently borrow another mission's candidate records.
- Commit messages should be bounded and meaningful (e.g., `research(phenotyping): verify postmerge candidate integrity (M018)`).
- Avoid shared validation-code changes from multiple branches unless necessary. When a shared validator change is essential, isolate it, test it thoroughly and document why it is safe across existing crop packs.
- Treat the user's past merge of 34 PRs as **already completed history**, not as a request for future automatic merging.

## 8. Nightly autonomous execution loop

Use the following decision logic after every mission attempt:

```text
LOAD current AGENTS.md + refresh remote state
CHECK mission reservation and dependencies
IF mission is claimed or conflicting:
    record conflict; select next independent eligible task
ELSE:
    create isolated branch
    execute bounded mission scope
    inspect and document original scientific evidence
    run required validators and regression tests
    IF tests fail:
        capture reproducer; correct only verified scoped defect; retest
    IF source evidence is insufficient:
        mark BLOCKED_SOURCE; preserve research dossier; do not invent records
    IF human science/rights authorization is required:
        mark BLOCKED_HUMAN_REVIEW; prepare decision-ready packet
    IF candidate work passes engineering checks:
        commit, push and open draft PR when useful and supported
    update progress ledger and evidence links
    continue only to an independent eligible task
AT SESSION END:
    write final handoff, verify branch/PR state, report counts and blockers
```

### Preferred throughput rule

Work **depth-first**: complete Mission 018 before starting Mission 019; complete verified source-backed new crop candidate packs before opening additional crop branches. If an independent review gate blocks Mission 021, continue source-first Missions 022–026 as independent *candidate research*, not as admitted/released standards. Do not bypass a structural failure that affects the validity of all crop packs.

### Avoid false completion

If the night ends after M018, M019 and part of M020, that is a valid useful result. Do not report Missions 018–033 as finished unless each actual completion criterion and evidence are present. Do not create fake commit hashes, citations, PR links, permissions or review signatures.

## 9. Completion checklist for the morning handoff

- [ ] Exact live `main` commit and comparison with planning baseline recorded.
- [ ] Existing ten crop packs and their candidate/record-source identity verified.
- [ ] Actual merged-tree phenotyping validator and unit tests executed.
- [ ] GSS and BTO relevant tests executed or clearly marked unexecuted with reason.
- [ ] Critical source-semantic and rights issues carried into an actionable register.
- [ ] Cross-crop equivalence assertions are evidence-qualified and non-equivalences explicit.
- [ ] Candidate Baseline 0.1.0 proposed, not falsely approved or tagged.
- [ ] Each attempted new crop has its original-source evidence and honest access-depth status.
- [ ] Each completed new pack has a valid manifest, source registry, immutable record locks and passing tests.
- [ ] Independent-review and rights gates remain real human decisions.
- [ ] Integration rehearsal files report exact tested commits and successful/failing commands.
- [ ] Draft PRs have correct scope, tests and candidate-only declarations.
- [ ] No unapproved `main` changes, merges, tags or production deployments.
- [ ] `OVERNIGHT-HANDOFF.md` contains actual progress, exact errors and prioritized continuation steps.

## 10. Owner-facing final result format

At the end of the autonomous session, give one concise report:

```text
BIJMANTRA PHENOTYPING OVERNIGHT RESULT
Repository: denishdholaria/bijmantra-library
Start main: <verified commit>
End main: <verified commit>
Mission status: M018=..., M019=..., ... M033=...
Completed candidate research packs: <actual list>
Verified original sources: <actual count + source list>
Validation: <commands/results/links>
Draft PRs: <exact links>
Outstanding review/rights blockers: <actionable items>
Proposed baseline/release status: <not released unless authorized>
Unintended changes: <none or exact details>
Top 3 next actions for owner: <exact decisions>
```

**End state sought:** A healthier, test-backed and traceable BijMantra scientific candidate library, with as many *genuinely evidenced* new crop packs as feasible, and a clean route to later human-reviewed integration. No invented approvals, no uncontrolled mergers and no unsupported scientific claims.