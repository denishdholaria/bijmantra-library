# Wave 2 — Dependency and ownership map

The layers below must not be conflated. Arrow = "may cite/derive from", never "is identical to".

| Layer | Contents | Location | Owner / gate |
|---|---|---|---|
| 1. Original source workbooks | `CO_*.xlsx` as supplied (openpyxl export 2025-04-10) | `scientific-library/resources/` | Publisher (Crop Ontology contributors); rights steward per snapshot |
| 2. Source-specific normalized indexes | ID-only deterministic indexes + pinned manifests, status/anomaly audits | `phenotyping/external-sources/<crop>-coNNN/`, `crop-ontology-workbooks/` (registry), `co-ingestion/` (framework) | Research engineering (this mission); no scientific approval implied |
| 3. Scientific candidate definitions | BijMantra candidate pack records (trait/method/scale/variable/protocol/derivation), v1 immutable + additive v2 candidates | `phenotyping/crops/<crop>/0.1.0/` | Crop scientist review (Gate 3) |
| 4. Reviewed semantic mappings | Signed, version-pinned equivalence/related decisions with reviewer + date | *none yet* — candidate-reconciliation.json files are layer-3.5 proposals | Ontology reviewer (Gate 3/4) |
| 5. Published scientific definitions | Immutable signed releases with manifest digests | *none* (no release mechanism exercised) | Publication steward (Gate 5) |
| 6. Application consumption | AuMatiKaya/BrAPI-GenX ingestion of *published* layers only | outside this repo scope | Application owners |

Upstream publisher repositories (Planteome GitHub TD files, portal) are **external evidence** consulted by
layer-2 audits and Wave-2 drift comparisons; they do not overwrite layer 1, and newer upstream content does
not silently supersede historical layer-1/3 meaning (version-aware relationships only).

Cross-taxon safeguard (CO_348 brassica → indian-mustard pack) sits between layers 3–4: candidates exist for
review, `exact_mapping_eligible=false` is enforced by code + CI test, and Wave 2 must not remove it.
