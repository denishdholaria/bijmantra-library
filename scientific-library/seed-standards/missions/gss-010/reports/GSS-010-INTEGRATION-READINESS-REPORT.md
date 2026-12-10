# GSS-010 — Final integration-readiness report

## Snapshot and authority
Live inspection 2026-12-10, GitHub connector. Repository is **public**, default branch main (44fd80155266442cf373aa51d27fb414643bed44); all nine GSS pull requests remain open/draft/unmerged. GSS-009 source branch head: e85f38317cf6383c467e3c726547254148686810. The scientific-library foundation #1 is still a separate, unmerged draft and must not be mistaken for an adopted schema.

## Technical finding
The proposed GSS chain is linear. Each base-to-head comparison is ahead-only (individual ahead counts 3,1,3,1,1,3,11,2,1). Full main-to-GSS-009 compare: ahead 26, behind 0, 225 added, zero changed/deleted and zero out-of-scope files. main tree had 2 tracked blobs; GSS-009 tree had 227, including all 225 GSS additions. The additional original documents are intact.

No conflict is exposed by these ancestry and file-tree checks **at the recorded heads**. These observations do not guarantee a future clean merge after branch movement, a specific GitHub merge strategy, passing continuous integration, or legally permitted publication.

## Scientific evidence
Inherited GSS-007 audit: 240 records across 24 structured registers, 94 indexed references, zero reported broken or ambiguous references, two source identifiers requiring provenance and edition review: IN-IMSC-2013 and DE-SAATV. GSS-008 mapping status is proposed/unapproved and expressly disallows rewriting original records. GSS-009: 12/12 findings remain open (eight critical, four significant), zero closed, eight unsent review packages, zero accepted independent decisions, zero publication-eligible records. No scientific/regulatory approvals are conferred by repository integration.

## Validation and remaining limits
All 40 GSS JSON files were retrieved and parsed; this confirms basic JSON syntax, not schema compliance of every object or proof of every referenced identifier. Source-identity audit was sampled and compared to the inherited ledger; a full independently recomputed 240-record semantic cross-reference validation remains outstanding. No executable Python/Git tests ran. No local non-mutating merge rehearsal ran because the working environment could not resolve GitHub, so explicit remote comparison/tree evidence is recorded instead. Combined-tree checks with phenotyping and BTO are not executed.

## Rights and candidate safety
Public GitHub repository visibility was verified, hence public display and redistribution rights must be evaluated before admission to main. Publisher access, citations, independently authored factual abstracts, copyrighted tables, translations and commercial dataset reuse require separate treatment. Existing rights documents record no blanket licences/clearances. No finding of unlawful reproduction is asserted; detailed file-level excerpt and licence verification is outstanding. Main must never be used as an approval or operational dataset boundary.

## Disposition
Nine conditional Gate A recommendations; **zero unconditional merge authorisations**, zero authorised Gate B releases. The owner must choose the integration scope, require legal/source-rights signoff suitable for public GitHub, approve the merge mechanism and schedule final pre-merge tests. Technical admission is not a scientific endorsement. Follow the stop-the-line procedure in integration/AUTHORISED-MERGE-SEQUENCE.md.

## No side effects
No predecessor branch was modified, retargeted or merged; main, AGENTS.md, phenotyping, Bayesian tissue-culture optimisation and AuMatiKaya remain unchanged. This package only records research integration evidence.
