# PLANT-003 — pinned groundnut Crop Ontology to Plant Trait Ontology mapping audit

Research-only sample of three source `is_a` edges from the Planteome `trait-mappings` tag `v1-14-26`, resolved to immutable commit `7de27e22a59f855d37c8e03eed4e08b5f12d346d`. `evidence.json` records its upstream Git blob identifier, exact byte size, SHA-256, ontology ID, and format version. The pinned artifact was fetched and verified on 2026-12-23; no source artifact was imported into Git.

The sample preserves the upstream **hierarchical** relation and separately records scientific comparability as unknown or non-equivalent. In particular, shelling ratio is not automatically seed yield, and qualitative pod-yield nomenclature requires scale/denominator review. No term names or ontology relations are promoted into the authoritative library. Reuse the existing Missions 035–044 knowledge-operations semantics and evidence gates for any later comparison or curator decision; this audit is not a new mapping engine.

From the library repository root, verify a local copy with:

```bash
python scientific-library/phenotyping/research-jobs/plant-003-mapping-audit/verify_mapping_evidence.py \
  --artifact /tmp/groundnut-trait-ontology_withcropname.obo
```

To opt in to downloading the missing artifact from the pinned commit before verifying it:

```bash
python scientific-library/phenotyping/research-jobs/plant-003-mapping-audit/verify_mapping_evidence.py \
  --artifact /tmp/groundnut-trait-ontology_withcropname.obo --fetch
```

The verifier checks the exact raw URL constructed from the locked repository, commit, and artifact name; byte size; Git blob SHA-1; SHA-256; OBO ontology ID; and format version. It will not overwrite an existing artifact. It verifies source bytes only, not licensing or scientific equivalence.

Reproduce the offline tests with `python -m unittest discover -s scientific-library/phenotyping/research-jobs/plant-003-mapping-audit -p 'test_*.py' -v`. Tests validate provenance shape, exact pinned identities, byte-integrity failure cases, deterministic source-edge sampling, preservation of unknown/non-equivalent status, and zero approved exact equivalences. They do **not** establish source redistribution rights or verify scientific equivalence.

Source: https://github.com/Planteome/trait-mappings/tree/7de27e22a59f855d37c8e03eed4e08b5f12d346d ; local context: `scientific-library/phenotyping/knowledge-operations/reports/READINESS.md` and PLANT-002 release locks. Human scientific, provenance and rights review remain pending.
