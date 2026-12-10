# Cotton architectural stress test — synthetic only

Inspired by the BijMantra README example: three cotton hybrids, sampling every five days. Records are **not** official cotton trait standards or endorsed experimental methodology.

- Different count traits represent opened and eligible bolls. Derived percentage = 100 × opened / eligible, if eligible > 0. Example counts 8/20 = 40%, 10/20 = 50%, 12/20 = 60% are purely illustrative and are **not stored as observations**.
- The five-day schedule belongs to a workflow, while the trait and ratio meaning remain independent of local timing choice.
- Comparing hybrids requires equal/defensible cohort construction, common opening threshold, consistent denominator and stage, and replicates. These are unresolved; none can be assumed.
- Observation values, unit identifiers, timestamps and corrections belong to H1 operational stores, not this repository.
- Files: source.json, manifest.json, report.json, workflow.json, records/ (14 candidate definitions).
- Do not use these definitions in production until sources, rights, protocol, denominator and reviewer approval are documented.