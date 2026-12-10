# Mission 002 scientific research report - 2026-12-10

**Repository:** denishdholaria/bijmantra-library. **Foundation:** 4461e24e43eaa96678999a488586fb99f3ba7460; foundation PR #1 remains unmerged and must remain the target of this draft. **Status:** candidate independent review; no scientific sign-off.

### Scientific findings

1. **A 'boll-opening percentage' is not a unique scientific variable.** UPOV TG/88/7 Ad.24 measures a threshold across plants, while India uses stage 75 for a first-picking threshold based on bolls within each plant; North Carolina counts opened/closed bolls in short plot sections; Arkansas estimates visually. Their sampling units, denominators and uncertainty differ. Virginia Tech remote sensing computes visible lint pixel coverage, not boll counts.
2. **India is a critical method authority.** PPV & FR Authority cotton DUS guidelines provide leaf/flower/boll stages, seed-index scoring and a controlled lint-conditioning and calibrated ICC-mode HVI protocol. CIRCOT additionally publishes modern sample/testing mode distinctions and provides calibrated reference cottons. Official DUS methods must not be generalized to all field experiments.
3. **Fibre results require method identity.** USDA upper-half-mean length differs from Indian 2.5-percent span length; micronaire is sensitive to fibre fineness and maturity together; regional calibration standards differ by cotton type.
4. **Controlled vocabularies exist but have not been ingested.** The latest CottonGen paper indicates 365 traits/404 descriptors; only individually verified CO_358 original IDs in the crosswalk are declared here. The CottonGen 2025 count is context, not a local library record count.
5. **Unproven areas remain large.** Especially insect/pathogen severity, abiotic stress protocols, root traits, mechanical harvesting, trait stage harmonization and source rights. No biological claims are invented to satisfy a quota.

### Repository deliverables

Pack includes 19 candidate traits, 9 methods, 7 scales, 9 schema-linked observation variables, 6 protocol records, 12 source metadata files, manifest, machine report, original-ID crosswalk, comparability table, rights inventory, scientific gaps and coverage review. All statuses remain candidate. Foundation schema and workflows are untouched.

### Validation scope and review gate

Raw record-byte locks are generated for a new pack and then submitted as immutable review aids. Structural checks cannot establish that biological criteria are internationally standardized; CI outcomes must be documented separately. Independent cotton specialist, ontology curator, rights reviewer and architecture owner must approve or reject each proposed candidate before publishing. No merges or production ingestion are authorized.

### Highest-priority next missions

(a) Reconcile cotton boll-opening numerator, denominator, sampling/abscission policies across peer-reviewed protocols; (b) establish a frozen authorized Crop Ontology release and full copyright review; (c) acquire original ICAR-CICR/AICRP disease and pest scoring manuals; (d) establish Indian/U.S. interlaboratory fibre calibration; (e) complete drought, heat, salinity and waterlogging measurement methods with controls and stage windows.

**Assessment:** A meaningful but *narrow* primary-evidence base for boll-opening milestones, Indian distinctness scores and fibre testing is now available as reviewable candidates. BijMantra is not yet a comprehensive validated cotton trait library. Several methods have source-defensible conditions, but general trial comparability and broad biotic/abiotic scoring require new scientific investigation.
