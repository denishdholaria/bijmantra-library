# PLANT-003 — pinned groundnut Crop Ontology to Plant Trait Ontology mapping audit

Research-only sample of three source `is_a` edges from the Planteome `trait-mappings` tag `v1-14-26`, resolved to immutable commit `7de27e22a59f855d37c8e03eed4e08b5f12d346d`. The artifact's upstream Git blob identifier and byte size are recorded in `evidence.json`. This is **not** a byte-level SHA-256 verification; no source artifact was imported.

The sample preserves the upstream **hierarchical** relation and separately records scientific comparability as unknown or non-equivalent. In particular, shelling ratio is not automatically seed yield, and qualitative pod-yield nomenclature requires scale/denominator review. No term names or ontology relations are promoted into the authoritative library. Reuse the existing Missions 035–044 knowledge-operations semantics and evidence gates for any later comparison or curator decision; this audit is not a new mapping engine.

Reproduce: `python -m unittest discover -s scientific-library/phenotyping/research-jobs/plant-003-mapping-audit -p 'test_*.py' -v`. Tests validate provenance shape, exact pinned identities, deterministic source-edge sampling, preservation of unknown/non-equivalent status, and zero approved exact equivalences. They do **not** independently download the source, establish source redistribution rights, or verify scientific equivalence.

Source: https://github.com/Planteome/trait-mappings/tree/7de27e22a59f855d37c8e03eed4e08b5f12d346d ; local context: `scientific-library/phenotyping/knowledge-operations/reports/READINESS.md` and PLANT-002 release locks. Human scientific, provenance and rights review remain pending.
