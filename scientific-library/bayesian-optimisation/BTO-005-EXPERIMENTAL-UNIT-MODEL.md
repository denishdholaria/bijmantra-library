# BTO-005 — Experimental-unit hierarchy and curation

**Status:** Synthetic research model. No biological treatment recipe, lab protocol, or source measurement is approved.

## Authority and basis

- Direct predecessor: BTO-003 draft pull request #22, head \`3a64fc8bc2268a1833b79dc331200754436a2610\`.
- Candidate scientific contract: BTO-002 draft pull request #19, head \`1d5666830cd1eecda03d473d0b574f9d86886e43\`.
- Architecture: BTO-004 AuMatiKaya draft pull request #1, commit \`490ad85bf1276afcdceca3de86b05d4de15650fb\`. Its production integration gate remains blocked.
- Current prototype: \`prototype/bto005.py\` imported from BTO-003's \`Domain\`, \`InvalidExperiment\`, \`candidates\` and \`acquisition\` interfaces. This is additive; the BTO-002 schemas and BTO-003 code remain unchanged.

## Identity and hierarchy

| Entity | Meaning in synthetic research | Count/handling |
| --- | --- | --- |
| treatment_id | Unique synthetic factor formulation; not a replicate | 8 in default design |
| assignment_id | Unique randomized allocation to one vessel | 24; duplicate IDs rejected |
| unit_id | One independent vessel assigned to one treatment in this restricted profile | 24 vessels, 3 per treatment |
| explants | Nested biological material inside vessel | 2 per vessel, 48 total; never counted as independent |
| observations | Day-14 and prespecified day-28 measurements of same vessel | 48 observations; only one day-28 endpoint per vessel is modeled |
| batch_id | Preparation batch, possible shared noise/correlation source | 4 batches crossed against treatments; missing/confounded assignments rejected |
| donor_id | Biological source and possible shared effect | 3 synthetic donor identities |
| block_id | Randomization/blocking metadata, not assumed effect adjusted | 3 synthetic blocks |
| round_id | Time/study round; one round in current generator | Round-out holdout is invalid until >1 round generated |

**Design-level hierarchy:** Treatment -> separately randomized vessel -> multiple explants -> longitudinal events. Shared preparation batches, donors and blocks may induce correlations between vessels even if vessels receive independently assigned treatments. The model currently represents **known independent measurement/vessel noise only**; a vessel randomization label is not proof of biologically independent outcomes.

## Curation rules

1. Require one unique assignment identity and vessel identity; reject duplicate or missing IDs.
2. Require explicit batch/donor/block/round and vessel-level randomization. Reject unsupported batch-level randomization rather than relabeling the batch as a vessel.
3. Validate factor count, finiteness and numerical domain; absent/null factors are invalid rather than numeric zero.
4. Preserve nested explant identities and reject cross-vessel reuse.
5. Preserve repeated observations but select one predeclared day-28 continuous synthetic endpoint per vessel; reject duplicated or missing endpoint times.
6. Preserve missing, contaminated and censored statuses in an explicit exclusion ledger. Do not turn missingness into zero or count a contaminated vessel as a successful outcome.
7. For this restricted pilot, require at least two distinct batches represented per treatment in usable data; reject treatment confounded entirely with preparation batch. This is **a deliberately conservative synthetic gate**, not a universal rule for all scientifically valid trial designs.
8. Require at least six usable vessels and four distinct numeric treatment coordinates to attempt the fitted model. This numeric safeguard does not establish statistical power or valid inference.

Default accounting: 24 vessels, 48 explants, 48 observations, 24 selected responses, 8 unique treatment settings. The effective independent sampling units are at most 24 vessels, and can be **fewer under batch/donor correlation**. The library does not equate an explant count, record count or timepoint count with independent sample size.

## BTO-002 adaptation

This code consumes a **synthetic projected research structure** rather than changing the BTO-002 bundle. Future mapping must preserve campaign protocol and observation revisions, study authorization, objective and variable versions, frozen cutoff, correction lineage, and explicitly authorized source readback. Synthetic \`toy_x*\` names are dimensionless mathematical parameters only. The existing BTO-002 validator and fixtures retain authority over the candidate schema; no new production identity, vocabulary or cross-language hash is claimed.

## Explicit unsupported cases

Multiple biologically independent preparations with batch-level assignment; one-to-many multiple vessels with a shared treatment-control that has not been randomized as stated; true longitudinal random-effects inference; real tissue-culture count/proportion endpoints; contaminated-survival competing risks; unknown variance estimation with correlations; unequal exposure times and dose conversions. All require separately reviewed models and source contracts.
