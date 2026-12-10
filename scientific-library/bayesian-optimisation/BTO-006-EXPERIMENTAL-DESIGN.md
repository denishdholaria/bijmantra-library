# BTO-006 — Identifiability and biological assignment requirements

**A fitted covariance matrix or a converged optimiser is not proof of experimental identifiability.**

## Supported bounded synthetic design
Each independent vessel has an immutable unit identifier, distinct randomized assignment identifier, one treatment identifier, a preparation-batch identifier and a donor identifier. Two numerical factors are normalized to [0,1]. The reference requires at least 24 independently assigned vessels, seven treatment groups, three batches, three donors, a full-rank six-column quadratic fixed-effect design, each treatment appearing in at least two preparation batches and each batch covering multiple treatments. These are conservative research constraints, not universal sample-size recommendations.

## Explicit unsupported designs
Perfect treatment-batch confounding is rejected as CONFOUNDING. Duplicate vessel IDs and assignment IDs are rejected as IDENTITY. Missing provenance is GROUP_ID. Rank deficiency and near-rank fixed effects are classified RANK or NUMERICAL_RANK. Non-observed terminal responses are classified MISSINGNESS pending an explicit policy; they are never changed to numeric zero. Out-of-domain factors are classified FACTOR_DOMAIN/PREDICTION_REGION. Training-set insufficiency after a grouped holdout is reported as failure, not silently relaxed.

Crossed treatment/batch designs are examined as mathematical candidate examples. Incomplete crossing may be weakly identified even when each minimal condition passes. Highly unbalanced treatment/donor groups, batch-level randomization, repeated within-vessel longitudinal observations, unknown donor lineage, missing whole batches, selective sampling and incubation chronology need a separate statistical design and prospective protocol review.

## Scientific-unit hierarchy
A vessel containing multiple nested explants is one independent vessel if that vessel received the randomized assignment. Repeated measurements of the same vessel and nested explants increase measurement information but not the denominator of independently randomized culture units. Donors and preparation batches induce dependence between otherwise independently randomized vessels. If treatment is assigned at batch rather than vessel level, independent assignment must be redefined and the current method rejected.

The code operates only on artificial records; it does not allocate biological experiments or authorize conditions. The tissue-culture scientist and independent statistician must validate the unit, replication, grouping and analysis target before BTO-007 implementation authorisation.
