# BTO-002 — Reproducible synthetic scientific-contract validation

**Scope:** Contract structure and selected cross-record invariants. Not a biological experiment, statistical validation, prospective efficacy result or rights approval.

## Reproduction

From repository root using Python and the pinned foundation requirement (jsonschema==4.23.0):

    python -m pip install -r scientific-library/phenotyping/validation/requirements.txt
    python scientific-library/bayesian-optimisation/validation/validate_bto002.py

The validator independently loads three JSON Schema Draft 2020-12 schemas, a valid synthetic campaign, seven candidate variable definitions, an immutable snapshot and 18 adversarial mutation descriptors. It rejects each negative example only when either schema validation or an explicit scientific-semantic invariant fails. A test that accidentally accepts a mutation fails the command. It does not silently coerce inputs.

## Schema coverage

| Contract | Required boundaries | Deeper semantic checks |
| --- | --- | --- |
| bundle-v0.1 | Campaign and objectives, factors, recipes, batches/lots, donor/explant/vessel hierarchy, randomized assignments, time-stamped observations with typed provenance | Every foreign key/revision, physical unit agreement and numeric bounds, incompatibility, baseline eligibility, unique assignment per round/unit, control, block/replicate identity, stage consistency, missingness, numerator/denominator, correction lineage |
| vocabulary-v0.1 | Seven source-linked candidate trait/method/scale/variable records, licence metadata, stage and time basis | Source existence, no published terms, no rights grant without licence evidence, local candidate names only |
| snapshot-v0.1 | Tenant/campaign/objective pin, vocabulary and contract version, freeze/cutoff, ordered observation events, exclusion log, hash profile | Referenced observation revisions, content-hash match, cutoff ordering, pinned protocol+variable and excluded/included disjointness |

## Adversarial cases in fixtures/invalid-mutations.json

Missing tenant; illegal unit; out-of-range dose; duplicate treatment assignment for the same vessel/round; numerator above denominator; negative observation; missing biological replicate identity; stage mismatch; nonexistent correction link; missing measurement provenance; wrong recipe revision; forbidden factor combination; illegal factor category; no control; tampered snapshot content digest; missing snapshot observation; synthetic variable falsely published; and absent source rights metadata. Test mutations are **not** accepted measurements.

## Precision, clustering, censoring and correction gates

For rate endpoints require a definition of eligible cohort, recorded numerator, nonzero denominator, and denominator bounded by baseline eligible; do not confuse failure with missing. For vessel count endpoints, zero may be a real measured outcome, whereas unobserved, contaminated and censored records require explicit reason. Repeated readings of the same vessel cannot increase independent replicate count. The validator deliberately does not assume universal lab doses, sample size, minimal variance, contamination cutoffs or numerical precision. These need prespecified protocol evidence.

The two-vessel synthetic fixture is a contract test and is **not** an adequately powered study or statistical benchmark. Preparation-batch and donor identities currently allow design blocking but do not establish replication independence or biological causal attribution. Randomization is supported by manifest identity, not verified allocation quality. Observation corrections must be append-only and attributable in the future runtime; the synthetic fixture only tests bad links.

## Snapshot hashing profile (provisional)

For this Python-only candidate, materialize exactly the selected full observation event objects in sorted observation-ID/revision order. Serialize with Python json.dumps(records, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False), encode UTF-8 and SHA-256 hash the result. This **is not** a cross-language canonicalization standard; a separately approved profile with immutable source storage, authorization-safe extraction and numeric type controls is required before BTO-003 trains on real data. The snapshot must also retain versioned protocol and vocabulary bindings and an explicit exclusion log. The example hash is verified over full source observation objects, not merely their identifiers.

## Not validated and stop conditions

No botanical source authenticity, rights/licensing, chemistry compatibility, growth-room calibration, within-batch randomization, power, estimator bias, model performance, cross-tenant database security or deployment has been tested. All work is research-only. Any independent randomization level other than vessel intentionally fails the pilot validator until scientifically designed and implemented. An optimizer must never be allowed to turn these candidate records directly into lab instructions.
