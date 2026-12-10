# Standard independent crop research mission contract (v0.1)

Mission 001 product — **proposed**. One independent agent receives:
- mission_id and crop (common and Latin names), subspecies/hybrid and geographic scope, target domains/purposes, languages, source access constraints and assigned reviewer;
- repository and candidate branch name; exact schema version, dependency pack pins and frozen upstream source catalogue;
- priority institutional leads, search date range, access/redistribution policy and maximum review scope (NOT a forced trait quota).

## Required stages
1. Define taxon and scope, distinguishing crop, species, variety, rootstock and environmental context.
2. Identify scientific institutions, verified primary sources, crop ontology/trait dictionaries, edition and release identifiers, source rights.
3. Capture original trait/method/scale/variable records only where the text and licence permit. Otherwise record metadata/link and mark body unavailable for redistribution.
4. Normalize each candidate to a stable local UUID/version, retaining original publisher identifier and version. Explicit original IDs only; never invent or auto-resolve official IDs.
5. Attach biological context, developmental window, unit and sampling assumptions. Build separately versioned methods, scales, protocols, schedules and formula definitions.
6. Identify synonyms, duplicate candidates, incompatible methods/denominators, missing sources, gaps and conflicting descriptions. Mapping relation and confidence are *proposals*, not approval.
7. Assemble record/source files under crop pack, manifest with pinned dependencies, machine report and coverage matrix. Files are small and versioned, not a single huge JSON blob.
8. Run schema and semantic validators; run deliberately invalid mutation checks. Review full diff for accidental changes and rights risks.
9. Submit only CANDIDATE pack via branch and draft pull request. Provide evidence provenance and explicit limitations to independent scientific, rights and architectural reviewers.

## Outputs
manifest.json (schemas/pack.schema.json), individual records in records/*.json (schemas/record.schema.json), source files (schemas/source.schema.json), report.json (schemas/research-report.schema.json), README.md with coverage, conflict matrix, source citations, candidate counts and open questions. Optional workflow templates conform to workflow.schema.json. Never commit raw subject observations or any user organization's confidential data.

## Error and incompleteness policy
Missing scientific evidence -> record as blocked gap, DO NOT create a guessed formula. Conflicting scoring method -> distinct variable candidates, explicit incompatible mapping. Source terms unlicensed -> link-only metadata, no copyrighted excerpt. Network/API failure -> log URL, timestamp and retry strategy; candidate release remains incomplete. Unverified official ID -> no official ID; mark missing. A candidate number target is not a success criterion.

## Completion gate
At least the defined crop scope, provenance inventory, source-rights decisions, valid candidate package, coverage/gaps, conflicts, independent review queue and validation evidence. Not a required count of traits. No agent may set approved/published statuses, merge or change application/BrAPI-GenX schemas.

## Scientific quality rubric
For each proposed variable: What? How? Values? Which tissue/stage? On which unit? When? What numerator/denominator? What conditions and instruments? What evidence and original identifier? Under what rights? What makes two studies comparable? If unanswered, keep candidate/incomplete, never assert a standardized measurement.