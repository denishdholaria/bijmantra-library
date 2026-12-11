# BijMantra Phenotyping Scientific Knowledge Library
## Autonomous Implementation Plan — Missions 035–044

**Repository:** `denishdholaria/bijmantra-library`  
**Programme:** Phenotyping Scientific Knowledge Library ONLY  
**Prepared:** 11 December 2026  
**Verified planning `main`:** `d5dde3138e855748ea08b905dd44b10ec9793327`  
**Proposed mission series:** 035–044 — **not reserved**; confirm live state before writing  
**Suggested execution branch:** `research/phenotyping-knowledge-quality-035-044`  
**Preferred delivery:** One bounded branch, mission-labelled commits, and one draft Pull Request (PR) against the current `main`; owner merges promptly after verification. Do not create ten lingering, interdependent branches.

> **MISSION GOAL:** Turn the existing 18-crop research collection into an *inspectable, searchable, scientifically qualified candidate knowledge catalogue*. Implement real validation and discovery tools, resolve machine-detectable knowledge-quality defects, preserve all uncertainties that require specialists, and produce a demonstrable phenotyping-only catalogue workflow. Do not simply generate more general review reports or acquire more crops. All original scientific records remain candidate research; repository integration is not scientific approval.

## 0. Strategic boundary

**In scope:** Phenotypic trait, method, scale, variable and protocol definitions; crop/taxon scope; measurement validity; original-source provenance; reuse-rights status; scientific comparability; research catalogue discovery; reproducible machine-readability.

**Out of scope:** Bayesian Tissue-Culture Optimisation (BTO), Global Seed Standards (GSS), AuMatiKaya implementation, REEVU application, actual trial observations, databases, operational application programming interfaces (APIs), regulatory certification, automated scientific approval and public release. Do not modify these external domains as an incidental part of this mission set.

**Current facts to independently refresh:** 18 candidate crop packs, 619 versioned candidate records, 122 source records; unified structural validation reported passing in Mission 034; Mission 019 has the rights and scientific issue queue; Mission 020 has 22 explicit cross-crop relationships; Mission 027 millet review and Mission 032 oilseed review contain unresolved specialist issues. The 112-source count in Mission 019 refers to the *earlier ten-crop snapshot*, not the present full collection.

**Primary success measure:** A scientist or developer can ask *which candidate variables describe a crop characteristic, how each was measured, which original source supports it, whether the method can be compared with another one, and what unresolved restrictions apply* — and obtain a reproducible, machine-traceable answer.

## 1. Mandatory preflight and branch procedure

1. Read the live repository `AGENTS.md` and `scientific-library/README.md`; inspect the scientific model, JSON (JavaScript Object Notation) schemas, crop-pack validator, existing reports and metadata.
2. Fetch `origin/main`, open and recently merged PRs, branch names, mission reservations and changed-file scopes. Confirm Missions 035–044 and the proposed target directory are available; if not, choose nonconflicting numbers and disclose the remapping.
3. Verify the current commit; do not assume the planning commit remains the tip. Run the existing validator and unit tests before writing; record baseline failures honestly.
4. Work on one dedicated branch from the verified `main`. Use a commit for each completed mission (or small coherent grouping) with an unambiguous mission identifier, and keep a progress ledger.
5. Use only additive files in `scientific-library/phenotyping/knowledge-operations/` plus minimal, reviewed test or workflow wiring if necessary. Existing crop records, source files, manifests, record locks, version histories and foundation schemas are **read-only** for this mission set.
6. If a genuine scientific correction is identified, document its exact `(id, version)`, source locator and proposed corrected version; do not overwrite immutable history or silently alter a lock file. A separately authorized future mission may implement the correction.
7. Recheck `main` and branch scopes before committing and before submitting the PR. Never force-push, rebase or modify another agent's branch.
8. Submit one **draft** PR when coherent tests and a meaningful tranche of the work pass. Update that PR with subsequent mission commits if needed; do **not** open ten cascading PRs or merge into `main` without express owner authorization.
9. When a human decision is unavailable, mark it `BLOCKED_HUMAN_REVIEW`, preserve the candidate restriction, and continue only with unrelated work that can actually be verified.

### Validation baseline (from repository root)

```bash
python -m pip install -r scientific-library/phenotyping/validation/requirements.txt
python scientific-library/phenotyping/validation/validate.py
python -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py' -v
```

Keep a separate executable suite for new knowledge-operations tools. Dependency additions must be justified; prefer the Python standard library and the repository's existing dependency set.

## 2. Mission roadmap

| Mission | Title | Main executable result | Dependency |
|---|---|---|---|
| **035** | Candidate Knowledge Index and Search | Deterministic 18-crop discovery index and read-only command-line search | Current `main` |
| **036** | End-to-End Evidence and Rights Traceability | Record → source → locator → rights-state resolver with explicit unknowns | 035 |
| **037** | Measurement Specification Completeness | Machine-computed completeness and applicability profiles; ranked defect register | 035–036 |
| **038** | Phenology and Developmental-Event Semantics | Verifiable stage, denominator and time-origin evidence dossiers with negative tests | 037 |
| **039** | Yield, Seed Mass and Sampling-Denominator Semantics | Explicit unit, moisture, sampling and population constraints; no silent pooling | 037 |
| **040** | Disease, Stress and Nutritional Endpoint Integrity | Disease rubric / percentage / stress / assay separation and blocker traceability | 037 |
| **041** | Taxonomic Scope and Descriptor-Edition Integrity | Species/genus scope, crop-specific codebooks, edition-sensitive retrieval | 035–037 |
| **042** | Cross-Crop Comparability Safety Engine | Executable guards over Mission 020's candidate crosswalk and new evidence profiles | 036–041 |
| **043** | Read-Only Candidate Catalogue Export | Versioned, rights-conscious, machine-readable export and search interface | 035–036, 042 |
| **044** | Scientific Knowledge Readiness Demonstration | End-to-end reproducible researcher queries, regression gate and quality dashboard | 035–043 |

**Do not redefine these as official scientific approval or operational release missions.** They create auditable candidate tooling and qualified evidence, not validated biological standards.

---

## Mission 035 — Candidate Knowledge Index and Search

**Objective:** Make the current phenotyping library findable without an application database or external service.

**Implementation:** Build a deterministic read-only indexer that discovers crop packs *through their manifests*, resolves each enumerated record and source, and exposes a command-line interface (CLI — Command-Line Interface). Never derive identity from a label alone.

Minimum index fields per scientific record: crop slug, pack identifier and version, immutable record identifier and integer version, kind, namespace, local code, label, status, taxon scope, source identifiers, file path, provenance locator, supersession pointers where present, and linked variable trait/method/scale references. Retain record-kind distinctions; separate one record's version from another.

Required queries: `list-crops`, `search --text`, `search --crop`, `search --kind`, `show --id --version`, and `sources --id --version`. Supply stable JSON output; optional human-readable format is useful. Search results must include candidate warnings.

**Tests and acceptance:** Index exactly all discovered crop packs; every manifest record has one retrievable entry; identity collisions and broken references fail; a stale index fingerprint is detected; two builds over unchanged source bytes are byte-identical; searches return accurate records for cotton, wheat, maize, finger millet, foxtail millet, soybean and Indian mustard. The 18/619 figures are reported from actual discovery, not hardcoded assertions that force passing output.

**Deliverables:** `knowledge-operations/index/` code and tests; short command examples; a compact inventory report. Avoid committing a huge redundant copy of every original record if a derived index can be generated on demand.

## Mission 036 — End-to-End Evidence and Rights Traceability

**Objective:** Answer *which exact source and source location supports this candidate knowledge?* while preventing unverified reuse rights from being treated as permission.

**Implementation:** Build a resolver joining record `source_ids` and provenance to the correct pack-qualified source metadata. Include source title, publisher, release, URL (Uniform Resource Locator), locator, source accessibility/retrieval notes if present, licence fields, `redistribution_allowed`, and evidence of any independent rights decision. Source IDs may require pack qualification: do not assume that a repeated literal is globally unique without checking.

Calculate the complete contemporary source inventory (expected around 122, recheck live), reconcile against Mission 019's earlier 112-source snapshot, and identify newly added source rows. Detect missing source links, empty evidence locators, contradictory licence claims, dead local references and uncertain publisher editions. Internet availability alone does not establish rights.

**Safe outputs:** `rights_state = unverified | permission_evidenced | restricted | unresolved` only as an *external review/diagnostic projection*, never a silent mutation of canonical source metadata. A permission-evidenced conclusion requires actual scoped documentary evidence and human authorization; without that, use unverified. Exclude source reproductions, licensed figures and copied scoring tables from generated exports by default. Citation and independently written summaries are distinguishable from redistributed source content.

**Tests and acceptance:** Every candidate record's referenced source is resolved or an exact defect is reported; unknown rights never become approved; no network source text is automatically copied; a rights-disabled item is not included in a redistributable text export. Deliver reviewer-ready item-specific action rows, not another generic request to review everything.

**Deliverables:** `knowledge-operations/evidence/` resolver, tests, current source inventory, executable rights/provenance diagnostics.

## Mission 037 — Measurement Specification Completeness

**Objective:** Quantify how much information each phenotyping method and observation variable actually gives a scientist to reproduce a measurement.

**Implementation:** Derive a machine-readable completeness assessment for each applicable variable/method/scale/protocol using type-aware criteria. Assess, where scientifically applicable: biological endpoint, organ/tissue, developmental stage, time origin, sampling unit, sampling population, numerator/denominator, unit, allowed values or scoring rubric, replication/sampling rule, measurement instrument, environmental conditions, exclusion/missingness rules, source edition and locator.

Do **not** demand every field for every measurement. The expected denominator for a ratio may be irrelevant to a direct ordinal morphology class; an instrument specification may not be needed for a visual scale. Model fields as `present_with_evidence`, `missing`, `ambiguous`, `not_applicable`, or `requires_expert_review`, with explicit reason and record pointer. Do not invent missing method details.

**Tests and acceptance:** Every existing variable receives an assessment or an explained exclusion; each detected issue points to an exact record, required evidence and applicable source; machine counts reconcile; known incompleteness in early/new crop packs remains visible. Report completeness by crop and measurement family without calling an undocumented record scientifically validated.

**Deliverables:** `knowledge-operations/quality/` code, tests, completeness matrix, and prioritized evidence-research queue.

## Mission 038 — Phenology and Developmental-Event Semantics

**Objective:** Prevent superficially similar timing measurements from being confused.

**Priority cases:** Wheat heading stages versus anthesis; maize anthesis versus silking; pearl millet stigma emergence versus pollen shedding; finger millet main-ear emergence versus maturity; cotton first-open-boll per plant versus opened-boll fraction; soybean R1 flowering versus later stages; millet-specific flowering time origins (sowing versus first rain), and foxtail flowering/heading ambiguity.

**Implementation:** Use the existing records, source metadata, Mission 020 crosswalk and original source text where independently accessible. Build a structured domain dossier for each case containing exact `(id, version)` references, threshold, event, organ, sampling unit/population, time-zero, edition, evidence locator, limitations and reviewer-needed fields. Distinguish verified source wording from agent inference.

**Tests and acceptance:** Include executable non-equivalence cases: plant-level vs organ-level percentages, heading vs flowering, male vs female flowering, threshold differences, and calendar/time-origin differences must not silently compare as identical. Any machine-computed positive compatibility must meet explicit, justified conditions; otherwise `unknown` or `incompatible` is valid.

**Deliverables:** `knowledge-operations/semantics/phenology/` evidence profiles, negative tests and exact unresolved decisions. No unreviewed changes to original crop records.

## Mission 039 — Yield, Seed Mass and Sampling-Denominator Semantics

**Objective:** Make yield and grain-mass measurements scientifically interpretable instead of simply label-matched.

**Priority cases:** Plot/area/plant/five-plant/ear/branch bases; cotton seed-cotton versus lint; groundnut fruit/peg cohort versus whole-plant counts; 100-seed versus 1000-seed mass; fresh versus dry basis; explicit seed-moisture percentages; soybean 13–15% moisture versus millet 12% examples; sesame dehiscence category versus seed-loss percentage.

**Implementation:** Add precise evidence profiles and negative tests. Identify which comparisons are invalid, which are conditionally transformable, and which lack enough source information. Never silently multiply seed-mass values or convert moisture basis: a transformation requires stated mathematical direction, domain, assumptions, exact units, validation tests and an approved review process. Do not encode a numerical conversion from an unverified or missing moisture basis.

**Tests and acceptance:** A request to pool `per_plant` and `per_area`, or categorical dehiscence versus loss percentage, must fail or return a non-equivalence explanation; edge cases for missing denominators and source units are covered. Trace every result to source and record versions.

**Deliverables:** `knowledge-operations/semantics/yield-and-mass/` profiles and tests.

## Mission 040 — Disease, Stress and Nutritional Endpoint Integrity

**Objective:** Preserve the distinct meanings of visual disease scores, percentage severity, physiological stress endpoints and analytical grain-quality assays.

**Priority cases:** Finger-millet 2012 versus 2013 blast assessment methods and denominators; ordinal disease class versus continuous percentage; rice disease scoring edition; drought injury versus recovery versus stay-green and canopy temperature; iron/zinc concentration versus phytate ratio versus *in-vitro* bioaccessibility versus biological absorption.

**Implementation:** Construct an evidence-bound compatibility and source-uncertainty profile, including disease agent, assessment stage, population/organ, scale boundaries, laboratory analytical method and source edition when known. Point unresolved finger millet cases to the established Mission 019 findings rather than reclassifying them as settled. Literature retrieval and close source reading are encouraged when the original is legally accessible; record exact locations and gaps.

**Tests and acceptance:** Prevent ordinal-to-percent conversion without explicit, reviewed transform; reject pooling different pathogens/assays; distinguish an analytical proxy from actual absorption; exclude unverified reproduction of diagnostic rubrics. Reports state whether a particular claim is evidence-backed, unresolved or needs qualified pathologist/analyst review.

**Deliverables:** `knowledge-operations/semantics/pathology-stress-nutrition/` profiles and tests; narrow scientific decision queue.

## Mission 041 — Taxonomic Scope and Descriptor-Edition Integrity

**Objective:** Ensure discoveries and comparisons respect the crop, species complex and actual edition from which methods originated.

**Priority cases:** Barnyard millet *Echinochloa* genus-level 1983 descriptor coverage versus species-specific usage; Indian mustard *Brassica juncea* versus other *Brassica* crops; foxtail *Setaria italica* versus adjacent species; little millet *Panicum sumatrense* versus proso millet *Panicum miliaceum* despite their shared manual.

**Implementation:** Build a versioned candidate taxon-and-descriptor-source map using the *taxon scope and edition actually asserted by existing records*. Add a query filter that rejects implied transfer from genus to species or across descriptor editions without reviewer-evidenced applicability. Botanical synonym/status decisions without qualified authority remain unresolved. Do not fabricate taxonomic identifier mappings or silently upgrade *Echinochloa* historical nomenclature to a modern species claim.

**Tests and acceptance:** Each selected crop pack exposes its declared taxon scope and descriptor edition; `juncea` searches cannot return a claim for `napus` as if identical; genus-level searches are labelled genus-level; the two *Panicum* crops are distinct despite overlapping source publications.

**Deliverables:** `knowledge-operations/semantics/taxonomy/` candidate scoped map, tests and curator decisions.

## Mission 042 — Cross-Crop Comparability Safety Engine

**Objective:** Turn the static Mission 020 crosswalk into executable conservative scientific guidance without claiming expert-confirmed equivalence.

**Implementation:** Link existing 22 candidate relationships to record identity/version, source and current pack. Add domain evidence profiles from Missions 038–041. Provide a read-only comparison command taking two record references and returning one of: `different_endpoint`, `incompatible_scale`, `label_similarity_only`, `conditionally_comparable_unapproved`, `reviewed_equivalent` (ONLY with an actual auditable signed scientific decision), or `unknown`.

Do not allow a default positive outcome for unmatched pairs. Do not infer equivalence from English names, similar units, matching thresholds, or shared trait-domain tags alone. Capture every condition needed before pooling; a condition not documented in source evidence blocks automatic positive comparison. Never rewrite the frozen Mission 020 crosswalk as if it were an approved current ontology.

**Tests and acceptance:** Verify all 22 original relations and their exact identities remain recoverable. Regression tests reject at least the known phenology, yield, disease, taxonomy and nutrition false matches. Comparison is symmetric where the relation is symmetric; a transformation with direction must remain directional. All `reviewed_equivalent` outcomes must have real reviewer identity, decision and evidence, or the count is zero.

**Deliverables:** `knowledge-operations/comparability/` tested comparison engine, crosswalk ingestion, diagnostics and provenance.

## Mission 043 — Read-Only Candidate Catalogue Export

**Objective:** Expose the phenotyping scientific knowledge as reusable **candidate catalogue data** without implementing an application or pretending to operate an approved vocabulary service.

**Implementation:** Build a deterministic local query/export interface over Missions 035, 036 and 042. An export entry must include exact record ID and version, source links, scope, kind, measurement definitions, rights/review status, provenance, immutable identity and explicit caveats. Support filtering by crop, taxon scope, trait family, kind, evidence availability and candidate status. Export must never silently promote to `approved`/`published` or claim a formal Crop Ontology identifier absent source proof.

Supply a documented proposed mapping to the future BijMantra terminology catalogue; **no** production API, database migrations, network service or AuMatiKaya/REEVU changes. Keep source tables, figures, long copyrighted text and any disputed material out of generated export; expose citation/link-only and independently authored metadata.

**Tests and acceptance:** Two unchanged runs produce byte-identical output; each exported entry retains `(id,version)` and its provenance; unapproved items stay `candidate`; unsafe source material is excluded; unknown rights remain explicit; output can be imported into a separate in-memory test consumer without ambiguity. Adversarial inputs cannot traverse outside crop-pack paths or introduce unsupported field content into a downstream catalogue.

**Deliverables:** `knowledge-operations/catalogue/` read-only exporter, documented versioned candidate payload, consumer fixture and tests.

## Mission 044 — Scientific Knowledge Readiness Demonstration and Quality Gate

**Objective:** Demonstrate a meaningful end-to-end *phenotyping* knowledge experience and assess whether the candidate catalogue is technically ready for independent scientific review.

**Required reproducible questions:**

1. “What candidate variables and source-backed methods describe flowering in wheat and maize, and why must heading, anthesis and silking not be pooled?”
2. “Which finger-millet blast measurements exist, how do the 2012 and 2013 definitions differ, and what expert decisions remain open?”
3. “Which yield or seed-mass measures across crops appear similar but cannot be compared without denominator or moisture-basis evidence?”
4. “Which phenotyping methods exist for soybean or Indian mustard, what taxon/edition scope is valid, and what source rights are unresolved?”

Run these as executable command-line tests or scripted scenarios using the implemented index, source resolver, quality profiles, comparability engine and exporter. Outputs must cite exact local record/source identities and must not fabricate scientific approvals.

**End-to-end checks:** Complete current crop inventory (expected 18/619/122; recompute live), existing crop validator and 30+ existing unit tests, new tests, deterministic rebuild, no record/lock mutations, no leakage of rights-restricted source content, and explicit open review gates. Produce a small machine-readable readiness dashboard with **separate** measures for technical integrity, evidentiary completeness, reviewer status and rights status. Do not collapse them into a single inflated “scientifically approved” score.

**Acceptance:** An actual, executable demonstration answers the four questions with traceable sources and honest uncertainty; tests pass or an exact blocker is reported. Summarize known limitations and prioritize a *small* list of human scientific decisions. No release tag, no publication declaration, no operational integration and no unauthorized merges.

**Deliverables:** `knowledge-operations/demonstrations/` runnable examples and tests; `knowledge-operations/reports/` consolidated readiness report, machine-readable inventory and handoff.

---

## 3. Design constraints shared by every mission

### Identity and evidence

- Primary scientific identity is the precise `(record.id, record.version)`, scoped to the correct pack and taxon. Preserve predecessor versions, particularly finger-millet revisions.
- Distinguish traits, methods, scales, variables, protocols and source metadata. A variable is not merely a free-text label.
- A source citation includes publisher/release and specific evidentiary locator when available; metadata marked `verified-primary` does **not** mean human scientific approval or redistribution clearance.
- Do not invent external identifiers, record status transitions, peer review decisions, missing numerators, denominators, sampling times or units.

### Validation and failure handling

- Reuse existing schemas and crop-pack validators; do not weaken them to make new tooling pass.
- Prefer read-only parsing and validation. All derived artifacts must disclose input commit or input hash, tool version and deterministic ordering.
- Unknown or inadequate evidence must result in `unknown`, `unverified`, `blocked`, or other explicit non-approval status — **never** an optimistic default.
- The ability to query something locally does not establish permission to redistribute a source's full text, image or scoring table.
- Negative tests for semantic false matches matter at least as much as positive search demonstrations.

### Repository scope

- `scientific-library/phenotyping/knowledge-operations/` is the default ownership directory; minimal changes elsewhere require an explicit explanation.
- No modifications to `scientific-library/seed-standards/`, `scientific-library/bayesian-optimisation/`, external repositories, historic crop records, locks or published claims.
- A documentation-only outcome does not count as completion for missions whose acceptance explicitly requires working code and tests.
- No deployment and no public or official catalogue publication.

### Research integrity

- Keep specialist decisions for finger-millet pathology/nutrition, *Echinochloa* taxonomy, millet flowering, soybean and sesame methods, Brassica scope, terminology curation and source rights open until genuine qualified decisions exist.
- When an original source is unavailable, cite the precise missing passage and report uncertainty rather than paraphrasing from an adjacent paper.
- An agent's technical audit is not independent scientific peer review.

## 4. Practical execution order and checkpoints

**Wave A — Build a functioning query core:** Missions 035 → 036 → 037. Stop for a checkpoint: index and evidence tests passing, no source/lock changes, stable browse/search output. Commit a coherent working implementation.

**Wave B — Scientific semantics:** Missions 038, 039, 040, 041 can proceed in parallel conceptually but should reuse the same index/evidence contract; do not duplicate common data structures. Each should produce evidence-backed domain profiles and at least three negative semantic tests. Record human-dependent findings without stopping unrelated missions.

**Wave C — Guardrails and usability:** Missions 042 → 043 → 044. Run exact regression checks and four reproducible queries; submit final draft PR for the integrated changes. If time is limited, prioritize 035, 036, 042, 043 and 044, then report the missing domain profiles honestly; do not mark unexecuted missions complete.

**Branch policy:** One mainline-based working branch for this programme, not ten stacked drafts. If owner approves an early merge of a validated tranche, refresh `main` and start a fresh short-lived branch for the remaining distinct work; otherwise continue on the same branch and single draft PR. Never merge automatically because the owner generally prefers short-lived branches. Do not remove historical remote branches unless explicitly authorized.

## 5. Suggested demonstration interface

The agent should implement accurate local commands and document the real invocation syntax. The following are *illustrative*, not assumed pre-existing:

```bash
python scientific-library/phenotyping/knowledge-operations/catalogue_cli.py list-crops
python scientific-library/phenotyping/knowledge-operations/catalogue_cli.py search --crop wheat --text flowering
python scientific-library/phenotyping/knowledge-operations/catalogue_cli.py record --id '<record-id>' --version 1
python scientific-library/phenotyping/knowledge-operations/catalogue_cli.py compare --a '<id>:1' --b '<id>:1'
python -m unittest discover -s scientific-library/phenotyping/knowledge-operations -p 'test_*.py' -v
```

Choose the simplest correct interface; do not implement web servers or new databases. If the comparison command requires crop-qualified identifiers, define and use an unambiguous syntax; never guess which crop an identifier belongs to.

## 6. Completion criteria and morning handoff

The final handoff MUST include:

1. Live start/end `main` commit, branch name, commit range, PR link and exact changed-file scope.
2. Mission-by-mission status: `COMPLETED_TESTED`, `PARTIAL`, `BLOCKED_HUMAN_REVIEW`, or `NOT_STARTED`; do not count a report as a completed executable feature.
3. Discovered crop count, record count, source count, lock-validation result and number of records indexed.
4. Commands executed with real exit status, test counts and precise failed cases.
5. Example search, source-trace, completeness and comparison outputs from **actual code execution**.
6. Four reproducible researcher questions and their returned evidence/uncertainty.
7. Number of reviewed equivalence claims (zero if none), source-rights approvals (zero if no human decisions), unresolved high-risk findings, and verified source editions.
8. Any exact corpus defects, quality improvements or source passages requiring qualified review.
9. Whether original crop records, record locks, schemas or other programmes changed (normally **NO**).
10. The smallest proposed next **phenotyping-only** engineering step; do not propose a BTO, GSS, REEVU or AuMatiKaya mission from this thread.

**Do not** self-approve science, create tags, publish candidate data as standards, merge without owner authorization, or schedule future unattended work outside the IDE agent's actual running session.

---

## Copy-ready IDE agent goal

> Read the repository `AGENTS.md`, then execute **BijMantra Phenotyping Scientific Knowledge Library — Missions 035–044** from this file. This is a **phenotyping-only** programme. Use the live `main` baseline, one short-lived programme branch, mission-labelled commits and one draft PR. Prioritize working candidate knowledge search, evidence/rights provenance, type-aware completeness, semantic non-equivalence safeguards, an offline candidate catalogue export and an executable four-question scientific discovery demonstration. Preserve all existing crop records and locks. Report scientific unknowns rather than fabricating approval; never alter GSS, BTO, AuMatiKaya or REEVU. Validate every completed milestone, and leave a precise morning handoff. Do not merge or tag without express owner authorization.
