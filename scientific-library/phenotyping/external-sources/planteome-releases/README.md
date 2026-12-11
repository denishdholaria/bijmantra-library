# PLANT-002 — Locked Planteome reference ontology sources

**Status:** Engineering candidate; not a scientific, licensing, or publication approval.  
**Observed:** 2026-12-11. **Upstream:** [PLANT-001 source survey](../../research-jobs/planteome-source-survey/README.md).  
**Scope:** Four upstream ontology release files only. No crop data, observations, breeding application code, ontology term imports, or official catalogue updates.

## What is actually pinned

| Source | Meaning | GitHub tag | Released ontology file |
|---|---|---|---|
| PO (Plant Ontology) | Anatomy, plant structures and development | `v2026-01-09` | `po.obo` |
| TO (Plant Trait Ontology) | Cross-species trait semantics | `v2026-01-14` | `to.obo` |
| PECO (Plant Experimental Conditions Ontology) | Exposures and growth conditions | `v2025-12-02` | `peco.obo` |
| PSO (Plant Stress Ontology) | Biotic and abiotic plant stresses | `v2026-01-08` | `pso.obo` |

For each source, [`release-locks.json`](release-locks.json) records the upstream repository, published tag, **immutable Git commit hash**, exact artifact path and byte size, Git content-object SHA-1 (Secure Hash Algorithm 1), and SHA-256 (Secure Hash Algorithm 256-bit), plus the release's embedded `data-version` field. The full Open Biomedical Ontologies (OBO) text was inspected at the tagged versions; the lock's sizes and digests were derived from its exact UTF-8 (Unicode Transformation Format 8-bit) bytes, and the Git blob hashes agreed with upstream repository metadata. OBO ontology identifiers were checked in each file's header. **No upstream files were imported into this repository.**

## How to check it

All checks use the Python standard library (Python 3.11 or newer recommended); the tool does **not** change any candidate scientific pack or existing digest lock.

From repository root:

```bash
python scientific-library/phenotyping/external-sources/planteome-releases/verify_release_locks.py
python -m unittest discover -s scientific-library/phenotyping/external-sources/planteome-releases -p 'test_*.py' -v
```

The first command only validates the lock manifest and prints `manifest_valid_not_download_verified`; it **does not** claim it has re-downloaded source bytes.

For **independent byte verification** with previously downloaded files, stored under `PO/po.obo`, `TO/to.obo`, `PECO/peco.obo`, and `PSO/pso.obo`:

```bash
python scientific-library/phenotyping/external-sources/planteome-releases/verify_release_locks.py --artifact-dir /tmp/bijmantra-planteome-sources
```

To **opt in to downloading** missing release files from source *commit identifiers* rather than mutable tags, then verify every byte:

```bash
python scientific-library/phenotyping/external-sources/planteome-releases/verify_release_locks.py --artifact-dir /tmp/bijmantra-planteome-sources --fetch --report /tmp/planteome-verification.json
```

Downloaded bytes are checked against the locked size, Git blob SHA-1, SHA-256, OBO ontology identifier, release `data-version`, UTF-8 decoding, uniqueness of term identifiers, and the presence of ontology-native terms. Imported term stanzas, obsolete native terms, and original term IDs are counted, but **not rewritten**. The downloader will not overwrite existing files, including corrupted ones. Source files remain **outside Git** by design. If a source release genuinely changes, prepare a new, independently reviewed append-only lock instead of quietly modifying this one.

**Validation limits:** synthetic regression tests and manifest-only validation were executed when this candidate was authored. A complete independent network download in a separate runtime has not been executed here; do not confuse metadata validation with downloaded-byte validation. File digest evidence does not prove semantic correctness or rights approval.

## Licensing / scientific boundary

- [Planteome licence](https://planteome.org/License) states Creative Commons Attribution 4.0 International (CC BY 4.0) terms and conditions for original/modified content; attribution and adapted-identity requirements apply. Rights to imported third-party ontologies and annotations must be assessed separately.
- The tagged PO, TO and PECO source trees contain explicit `LICENSE` files. The tagged PSO text declares the CC BY 4.0 license in its ontology header, but a root `LICENSE` file was not present in the inspected tag. These observations are **not** an item-level rights approval.
- TO, PECO and PSO release files include third-party/imported term stanzas. **Their presence does not establish redistribution rights over every imported definition.** This mission contains only digests and reference metadata, not ontology term text.
- A concept name match does not establish an exact mapping between a crop-specific trait, method, scale, variable and a broader ontology term.
- Do not promote reference ontologies or mappings into BijMantra's production terminology authority, breeding application endpoints, or approved scientific releases without the separate curator, scientist, rights and publication gates in the existing [governance](../../foundation/GOVERNANCE.md).

## Handoff

The next **proposed** (not pre-allocated) work is a small mapping evidence audit using the tagged crop-to-trait mapping release, starting with representative cotton and groundnut concepts. First reconcile [cotton CO358-001/002](../cotton-co358/README.md) and the existing [Missions 035–044 knowledge operations](../../knowledge-operations/reports/READINESS.md); do not generate a separate parallel mapping system. All broader workstream sequencing is recorded in [the library's lead board](../../../RESEARCH-LEAD-BOARD.md).
