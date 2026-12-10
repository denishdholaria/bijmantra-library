# Shared foundation: Global Seed Standards and Bayesian Tissue-Culture Optimisation compatibility
**No writes to either research programme.**

## Direct evidence
- [BTO-001 PR #18](https://github.com/denishdholaria/bijmantra-library/pull/18) is based on foundation branch `research/scientific-library-foundation-001`, pinning `4461e24e43eaa96678999a488586fb99f3ba7460`. Its seven scoped research docs are in `scientific-library/bayesian-optimisation/`; later BTO branches are nested. BTO research labels its foundation unapproved.
- Global Seed Standards (GSS) branches are rooted independently in `main` and own `scientific-library/seed-standards/`; GSS has distinct regulatory/evidence governance and a parallel review queue. Their work was not part of Mission 015's simulated crop combination.
- Mission 015 `CROSS-STREAM-COMPATIBILITY.md` and Mission 014 `CROSS-STREAM-IMPACT.md` are coordination evidence; neither authorizes modification to foreign branches.

## Contract-level review queue
| Shared concern | Effect | Required next action |
| --- | --- | --- |
| UUID + revision source identity | BTO-002 may cite experimental factor/endpoint vocabulary; original external term and release must remain stable. | Curator/architect: approve source-scoped mappings before operational transfer; don't rewrite BTO records. |
| Candidate status and review evidence | GSS legal/regulatory candidates and BTO numerical candidates must not inherit scientific approval via a phenotyping foundation merge. | Each programme maintains independent sign-off and its own readiness register. |
| Source licence metadata | Site-wide licence defaults can conflict with dataset-specific notices. | Rights reviewer should classify assets at actual export/publication point, not blanket-approve from foundation. |
| Schema compatibility | Changes to `source.schema.json`, `record.schema.json` or candidate validator could break BTO research ancestry. | No schema change in Mission 016; separate cross-stream impact review for future changes. |
| Git ancestry | Foundation merge into main will make common ancestor reachable; it does not authorize retargeting nested BTO PRs nor touching GSS work. | BTO lead rechecks ancestry and merge plan after any owner-approved foundation admission. |

**Blocking conclusion:** no demonstrated cross-stream incompatibility from the frozen foundation or Mission 015 combined rehearsal. Unrelated GSS/BTO draft status is **not itself a reason to postpone candidate-only phenotyping review**; unapproved shared-contract changes would be.
