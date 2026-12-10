# BTO-005 — Proposed research contract extension and integration limits

## Versioning

**BTO-003 contract:** \`bto003-research-0.1.0\` remains unchanged.
**BTO-002 bundle and snapshot schema:** candidate \`0.1.0\` remains unchanged, including provisional \`bto-python-json-v0.1\` digest.
**BTO-005 adapter proposal:** \`bto005-research-0.1.0\`; a disconnected numerical projection, not an implemented application protocol.

Additive method-specific request metadata would include:
- \`independent_unit_kind\` and explicit allocation \`assignment_id\`, \`unit_id\`, \`treatment_id\` for each observation row;
- \`batch_id\`, \`donor_id\`, \`block_id\`, \`round_id\`, nested explant references, and selected observation-event revisions/timepoints;
- ordered numeric factor vectors and a complete representation of absent/conditional factors (**unsupported here**);
- primary estimand and \`response_family=continuous-synthetic\`, prespecified endpoint day, transformation version and explicit missingness/exclusion ledger;
- known per-vessel observation-noise variances; independence assumption and declared correlation model (current model: independent, batch effects unmodelled);
- candidate intent \`explore|replicate_existing|confirm_best|control\`, new independent-unit identity, and idempotent assignment receipt;
- predicted **latent** versus **new outcome** uncertainty, empirical calibration status and warnings.

A production adapter must not infer stable treatment identity from a floating vector alone, or reuse one treatment ID for multiple independent assignments. A scientific dataset can have multiple vessels per treatment but **cannot** create two work orders with the same assignment identity.

## Compatibility and migration

No existing schema or validator has been edited. Proposed fields would be a new, version-negotiated numerical envelope, with BTO-002 source-event and snapshot semantics preserved. Compatibility across the BTO-003 computational interface is currently **not verified end to end**; the numerical engine is an additive import, not an adopted deserializer/dispatcher.

Any future source snapshot must be produced by authorized Rust ownership of F1 trial allocation, H1 observation/correction and reviewed G1 terms; the scientific-run owner remains conditional on the unaccepted 2026-11-20 Architecture Decision Record (ADR) described in BTO-004. Preserve immutable event revisions and separate source and compute digests. Do not promote a Python-only provisional hash to a canonical cross-language identity.

## Explicit no-production boundary

No AuMatiKaya files, credentials, laboratory commands, databases, runtime schemas, application routes, REEVU permissions or scientist approval state have been changed in BTO-005. The current research model's handling of missing/contaminated endpoints and batch correlation is **not** an approved biological estimand; it is a test harness to reveal shortcomings.

## Next gate

A statistician must choose and verify a biologically appropriate hierarchical likelihood or marginal covariance, estimate unknown/heterogeneous observation variance from adequate replicated data, validate leave-batch and leave-round external prediction, then review acquisition policy for repeating treatments versus exploring new ones. Independently complete BTO-004 ownership, security and Rust/Python worker-isolation approvals before considering actual laboratory workflows.
