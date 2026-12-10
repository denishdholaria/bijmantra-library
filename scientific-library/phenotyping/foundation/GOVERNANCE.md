# Scientific governance and publication gates

**Authority:** Proposed adoption; no approval delegation to autonomous agents.

Roles: research agent (candidate collection), terminology curator (structure/provenance), crop scientist (measurement content), ontology reviewer (mappings), rights reviewer (licence), publication steward (releases), principal architect (contract changes). No agent can fill reviewer fields on its own.

Gate 0: scope and source selection. Gate 1: attribution, original IDs, licence and download terms captured. Gate 2: schema + foreign-key + version + collision + reference integrity checks. Gate 3: independent crop/domain scientist confirms method and comparability, verifies original source sections. Gate 4: rights reviewer permits distribution or approves link-only record. Gate 5: authorized publisher signs approved release with immutable manifest and checksums. Failure at any gate retains candidate status, never publish.

Evidence quality labels: verified-primary, verified-secondary, unverified, synthetic. Synthetic is never a publishable source. A source's public availability does not grant copy or redistribution rights. Disputed and revoked sources are quarantined with non-destructive audit metadata.

Release policy: append-only immutable (id,version) records; releases pin exact source and record versions; corrections are new versions and supersession links. Existing observations must continue resolving old versions. Reviewer signatures and decision dates required for published status; every mapping requires rationale and original identifiers, and exact mappings are reviewed manually.

Organization scopes: researcher-defined candidate terms are tenant/organization-scoped and cannot be exported as global without independent review; licence/privacy gates apply. Repository should not store field data, organization secrets, or personally identifiable observation data.

Decision recording: record option, evidence, relation to W1 decisions, status and owner. An architectural unresolved item is never silently inferred to be accepted.

## Candidate-versus-release enforcement (Mission 001B)

The machine-readable candidate-pack validator treats any self-written approval field, approved/published/deprecated record status or purported completed review as unauthorized. This protects the candidate pipeline, not an authenticated scientific release.

The minimal separately proposed publication mechanism is: a protected release branch, an independent scientific reviewer, a terminology curator and rights steward, recorded evidence and item-level redistribution decisions, then an immutable release manifest over the exact commit and SHA-256 record/source digests signed by a publication identity unavailable to research agents. Review of a changed digest lock must happen in the pull-request diff. Release/tag and reviewer authorization are NOT implemented by this mission, and must not be claimed.

A candidate agent must always be able to complete its scientific research pack and draft PR even when review staff or release credentials are not yet available. Scientific and legal approval are human-controlled gates, separate from engineering schema checks.
