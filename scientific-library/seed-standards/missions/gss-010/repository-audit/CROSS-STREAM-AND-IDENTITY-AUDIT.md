# Cross-stream isolation and source identity integrity

## Path ownership
The GSS chain changes only scientific-library/seed-standards/ (225 of 225 files). It does not touch AGENTS.md, production applications, scientific-library/phenotyping/, scientific-library/bayesian-optimisation/ or .github/. Foundation PR #1 changes scientific-library/README.md, phenotyping and a foundation GitHub workflow; phenotyping Mission 014 PR #30 changes only scientific-library/phenotyping/reports/integration-readiness-014/; BTO-005 PR #28 changes only scientific-library/bayesian-optimisation/. These sampled cross-stream PR lists have zero path intersection with GSS-001–009.

## Ancestry caution
Foundation PR #1 is currently diverged from main (8 ahead, 1 behind); it predates the root coordination commit. Do not infer that merging GSS means adopting the foundation record schema or resolving its future integration. Cross-programme combined-tree build and full downstream branch compatibility remain untested. Domain links may be proposed later as standalone reviewed work.

## Record identities
The existing GSS-007 CROSS-MISSION-REFERENCES.json reports 240 records/24 registers, 94 indexed links, 0 broken, 0 ambiguous, **2 source-id overlaps**. The overlapping ids IN-IMSC-2013 and DE-SAATV occur in GSS-004 and GSS-005 source registers. GSS-008 SOURCE-IDENTITY-MAPPINGS.json proposes two canonical aliases, each marked unapproved; original ids and edition annotations must not be rewritten or auto-coalesced.

## Scientific semantics
Keep crop taxon, seed class, generation, production system, jurisdiction, source edition, effective date, inspection/measurement endpoint, unit/denominator and laboratory method separate. Identical percentages across two source registers do not create regulatory or methodological equivalence. The 12 GSS-007 open findings remain explicitly linked to GSS-008/009; none is closed by integration.

## Evidence confidence
The 40 JSON files parsed successfully, and key cross-reference/identity findings were inspected directly. No independently recomputed complete semantic integrity test, current regulatory law verification, licence audit of every excerpt, or combined scientific-library runtime validation was performed. Those are required before unconditional admission and separate from Gate B.
