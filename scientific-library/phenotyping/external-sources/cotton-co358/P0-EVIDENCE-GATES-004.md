# CO358-004 — Seven P0 evidence gates (research candidate)

**Baseline:** `main@db7b5ff90605c10a0468d9ab214dd153c4968a15`, 14 December 2026. **Status:** evidence triage, not scientific equivalence or rights approval.

## Reproducible source basis

- Uploaded `CO_358.xlsx` SHA-256: `58e9c89e6c48561e3ebc23c8351b3779d26ea0e1e18176ccd6164db13560d7ee` (original not redistributed).
- Pinned [Planteome cotton TD metadata](https://github.com/Planteome/CO_358-cotton-traits/blob/9305be3c5e1240237290ac7af1cf15835389355a/cotton_TD.csv), commit `9305be3c5e1240237290ac7af1cf15835389355a`, Git blob `f270ae3a04b3f2a6b720437ea05c6a7944762ddd`.
- Local reproducible evidence: `standard-claims-review.tsv`, `candidate-reconciliation.json`, `RELEASE-DRIFT-003.md`, `SCIENTIFIC-RECONCILIATION-002.md`. These establish **source metadata and existing candidate conflicts**, not primary protocol verification.

## P0 gate-by-gate research questions

| Source variable | Local comparison | Existing evidence / reason to block exact identity | Next primary-evidence requirement |
| --- | --- | --- | --- |
| `CO_358:0001078` | `upov-lint-content-variable` | Source 25-boll sampling versus local 500 g raw-cotton replicate; non-equivalent methods. | Original issuer and UPOV sampling instructions, calculation basis and replicate definition. |
| `CO_358:0001156` | `usda-fibre-strength-variable` | T1 bundle strength, g/tex; matching label/unit does not prove protocol. | Instrument mode, jaw spacing, conditioning and specimen preparation from both primary methods. |
| `CO_358:0001162` | `usda-uhml-variable` | Source inch versus local hundredth-inch; mathematical conversion alone insufficient. | Upper-half-mean-length definition, device calibration, conditioning and sample preparation. |
| `CO_358:0001230` | `india-2p5-span-variable` | Shared 2.5% span-length concept, unverified instrument/method equivalence. | Original HVI and Indian protocol procedures, units and instrument settings. |
| `CO_358:0001242` | `india-micronaire-variable` | Source HVI-derived micronaire versus local airflow procedure; method equivalence unproven. | Original instrument method, conditioning and inter-method comparability evidence. |
| `CO_358:0001333` | `india-hundred-seed-mass-variable` | Source **fuzzy** 100-seed mass versus local **delinted** 100-seed mass; explicitly not equivalent. | Primary sample preparation and moisture-basis definitions; no generic conversion. |
| `CO_358:0001345` | No local variable | Workbook scale `CO_358:0001066` (0–1) conflicts with pinned upstream `CO_358:0000054` (0–100), both percent-labelled. | Issuer correction/erratum or primary fibre-mature-ratio protocol specifying numeric domain; **no inferred factor-of-100 conversion**. |

## Decision discipline

The first six cases are linked to local variable comparisons; the seventh is a source-to-source discrepancy with no local variable. Preserve their distinct semantics. `Standard for ...` is issuer-supplied context, not a BijMantra approval. All seven remain **unreviewed** and **ineligible for automatic exact mapping** pending claim-specific evidence and independent cotton-scientist/terminology-curator review. This dossier is a reproducible *research question set*, not proof that the cited primary protocols have been inspected.

Run `python3 -m unittest -v test_p0_evidence_gates` from this directory. The test enforces source ID membership, original queue state, known conflict, and non-promotion. Rights and publication gates remain with humans.
