# CO358-003 — pinned-source revision audit (11 December 2026)

**State:** `COMPLETED_TESTED_RESEARCH_CANDIDATE` after automated comparisons; **all scientific, rights and publication decisions remain unapproved**. This is a source-reconciliation report, not a canonical ontology release.

## Source evidence and identifiers

1. **Uploaded source**: the user-supplied `CO_358.xlsx`, 143,123 bytes, SHA-256 `58e9c89e6c48561e3ebc23c8351b3779d26ea0e1e18176ccd6164db13560d7ee`. Its original `Date` column has no populated data in any of 561 rows. The workbook binary is not checked into this library.
2. **Independent issuer-associated source**: [Planteome/CO_358-cotton-traits](https://github.com/Planteome/CO_358-cotton-traits), maintained for the Cotton Trait Ontology by Crop Ontology and CottonGen according to its README. The README calls **V2.0 (30 August 2021)** current, with V1.0 dated 20 May 2019.
3. **Exact pinned comparison object**: [`cotton_TD.csv` at commit `9305be3c5e1240237290ac7af1cf15835389355a`](https://github.com/Planteome/CO_358-cotton-traits/blob/9305be3c5e1240237290ac7af1cf15835389355a/cotton_TD.csv), Git blob SHA `f270ae3a04b3f2a6b720437ea05c6a7944762ddd`. The CSV file revision was committed on **22 September 2021**. The upstream repository's claimed ontology version and the Git commit date are *different* kinds of dates; neither proves the exact uploaded workbook version.
4. Secondary repository metadata: [AgroPortal CO_358](https://www.agroportal.eu/ontologies/CO_358) records an initial creation date in June 2019, an ontology submission on 4 January 2022 and references the same Planteome repository. These dates are not interchangeable with individual term dates.
5. General licensing statement: [Crop Ontology about page](https://cropontology.org/about) says its crop ontologies are made available under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. This is *evidence for a rights review*, not an independent legal sign-off on every asset or the exact workbook.

The checked-in `upstream-2021-metadata.tsv` is a **metadata projection** (original identifiers, status, categories and dates) rather than a copy of the whole publisher CSV. The original publisher file is accessible via its pinned URL. The script `audit_upstream_release.py` deterministically compares that projection against `variables.tsv.gz`. It does not fetch changing network content at test time.

## Verified comparison

| Dimension | Result |
| --- | --- |
| Source variable identifiers | All **561 of 561 match**, no missing/additional IDs |
| Source variable statuses | All **561 match per identifier** |
| Trait identifiers | All **561 match** |
| Method identifiers | All **561 match** |
| Scale identifiers | **560 match; one mismatch** |
| Trait classes | **556 match; five mismatches** |
| Method and scale classes | All **561 match** |
| Upstream row dates | All 561 retained in upstream metadata: 281 `20-May-19`, one `20/05/2019`, 279 `30/08/2021` |
| Uploaded workbook row dates | All 561 missing |
| Source-context `Standard for ...` claims | **55**, still **unreviewed** |

### Six differences requiring explicit preservation

| Source variable | Field | Uploaded workbook | Upstream pinned CSV | Disposition |
| --- | --- | --- | --- | --- |
| `CO_358:0000079` | Trait class | Agronomic | Morphological | Obsolete; historical discrepancy |
| `CO_358:0000082` | Trait class | Agronomic | Morphological | Obsolete; historical discrepancy |
| `CO_358:0000132` | Trait class | Phenological | Agronomic | Obsolete; historical discrepancy |
| `CO_358:0000416` | Trait class | Agronomic | Morphological | Obsolete; historical discrepancy |
| `CO_358:0000430` | Trait class | Agronomic | Morphological | Obsolete; historical discrepancy |
| **`CO_358:0001345`** | **Scale ID** | **`CO_358:0001066`** | **`CO_358:0000054`** | **P0 (highest priority), unresolved scientific conflict** |

**High-risk scale conflict:** `CO_358:0001345` is the CottonGen `FMR_M_pct` fibre-mature-ratio variable, source-claimed `Standard for NCVT`. In the uploaded workbook the scale ID `CO_358:0001066` is associated with the percent symbol and range **0–1**. The pinned upstream CSV instead associates scale `CO_358:0000054` with percent and range **0–100**. Equal-looking labels do not make the numerical domains interchangeable. **Block an exact mapping, range conversion, aggregation or production use until a domain expert resolves the source evidence.** This record is elevated to **P0** in `standard-claims-review.tsv`, even though it is not among the nine previously compared local observation variables.

These are **source-to-source discrepancies**, not diagnoses that either source is scientifically correct or an authorization to edit the original user file. Original issuer IDs and both values are retained without a silent winner.

## Review queue — what is next

The candidate queue `standard-claims-review.tsv` contains 55 source-claimed standard variables with original source dates, trait–method–scale IDs and review state:

- **P0: 7 cases** — six current BijMantra observation-variable comparison cases plus the upstream fibre-mature-ratio scale conflict.
- **P1: 9 cases** — linked at the current local trait review level; complete measurement equivalence not established.
- **P2: 39 cases** — source-only candidates, not currently matched to a local candidate.

P0/P1/P2 are internal **review priority**, not scientific acceptance, a term's claim of being `Standard for ...`, or a guarantee of approval. Reviewers must inspect instrument, preparation, numerator, denominator, units, growth stage, and exact original reference before any exact mapping.

## Review gates and next scope

- **Research automation gate:** all identifiers reconcile; source metadata preserved, known conflicting value blocks promotion, regression tests pass.
- **Term/source authority:** verify any later release by exact source commit, object hash, publisher publication, and item-level status.
- **Independent scientific gate:** cotton scientist and terminology curator decide each P0/P1 relationship with cited source and comparability rationale.
- **Rights gate:** human rights reviewer confirms the exact assets/licence before redistributing original definitions.
- **Publishing gate:** authorized publisher signs an immutable released catalogue; until then records remain candidates and no observations are migrated.

No automatic downstream edits to `aumatikaya`, `BrAPI-genX`, existing `phenotyping/crops/cotton/0.1.0` records, source locks, production tables, or global vocabulary are permitted by CO358-003.
