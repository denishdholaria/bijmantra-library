# PLANT-001 — Planteome and Crop Ontology source landscape

**Date:** 2026-12-11. **Status:** DISCOVERY_ONLY / BLOCKED_HUMAN_REVIEW. **Base:** `d5dde3138e855748ea08b905dd44b10ec9793327`. **Scope:** source reconnaissance for the BijMantra scientific library; **zero imported ontology term records, zero scientific equivalence approvals, zero production or regulatory changes**.

## Why this matters

These are complementary systems, not competing terminology lists:

| Authority | Scientific job | BijMantra library use | Not equivalent to |
|---|---|---|---|
| Plant Ontology (PO) | Plant anatomy, structures and developmental stages | source-aware anatomical and stage context for observations | measurement method or field score |
| Plant Trait Ontology (TO) | Species-neutral traits | cross-crop semantic discovery/broader categories | identical crop-specific phenotype variable |
| Plant Experimental Conditions Ontology (PECO) | Treatments and growth conditions | environment/experimental-treatment annotation in phenotyping and Bayesian tissue culture research | protocol dosing, duration or actual treatment record |
| Plant Stress Ontology (PSO) | Abiotic and biotic stress classifications | causal/stress-context metadata | field disease severity scale or proven pathogen identification |
| Crop Ontology (CO) | Crop-specific trait, method, scale, and variable dictionary | exact issuer identifier, method, scale, variable and version evidence | proof of cross-study comparability |
| CO–TO mapping assets | Candidate cross-ontology relationships | discover possible mappings with source trace | blanket exact scientific identity |

Planteome GitHub organization returned **79 repositories including 33 CO-prefixed crop repositories** in the 2026-12-11 inspection. The machine-readable index is in [SOURCE-CATALOGUE.json](SOURCE-CATALOGUE.json). This is a repository census, **not 33 imported ontologies or a term count**.

## Verified discovery and release entry points

- [Plant Ontology repository](https://github.com/Planteome/plant-ontology) — stable tag `v2026-01-09`; prefer its release `po.obo`/`po.owl` over mutable editor files.
- [Plant Trait Ontology repository](https://github.com/Planteome/plant-trait-ontology) — stable tag `v2026-01-14`; prefer released `to.obo`/`to.owl`.
- [Plant Experimental Conditions Ontology repository](https://github.com/Planteome/plant-experimental-conditions-ontology) — stable tag `v2025-12-02`; released `peco.obo`/`peco.owl` rather than `peco-edit.owl`.
- [Plant Stress Ontology repository](https://github.com/Planteome/plant-stress-ontology) — stable tag `v2026-01-08`; use `pso.obo`/`pso.owl` release rather than editor file.
- [CO–TO trait mappings](https://github.com/Planteome/trait-mappings) — release tag `v1-14-26`, with crop-specific input ontologies; examine mapping provenance and relationship semantics.
- [CO–TO Integration](https://github.com/Planteome/CO-TOIntegration), [mapping utilities](https://github.com/Planteome/planteome-mapping-utils) and [crossproducts](https://github.com/Planteome/CO-crossproducts) — useful **historical/tooling research**, not a verified-current canonical crosswalk.
- [Planteome AmiGO browser](https://browser.planteome.org/amigo), [Planteome documents](https://planteome.org/documents), [Planteome ontology index](https://planteome.org/node/1), [Planteome annotation data](https://github.com/Planteome/planteome-annotation-data) — browse and verify; annotation content is independently licensed by source.
- [Crop Ontology portal](https://cropontology.org), [official interface documentation](https://cropontology.org/api_help), [ontology statistics](https://cropontology.org/ontos_stats), [metadata](https://cropontology.org/metadata) and [curation guidelines](https://cropontology.org/page/Guidelines_template). Documented endpoints include `/brapi/v1/traits/{ontologyID}`, `/brapi/v1/variables/{ontologyID}` and `/ontology/{ontologyID}/rdf`. This is not an assertion of compatibility with all official Breeding Application Programming Interface (BrAPI) 2.1 endpoints.

**Important:** a discovered tag is not a local immutable artifact: no downloaded asset checksum, full license closure, or endpoint health guarantee is claimed. Direct automated loading of the legacy AmiGO path was unsuccessful in this inspection; this is not evidence the browser is globally down.

## Crop targets and existing work

The 33 crop repositories discovered include [cotton CO_358](https://github.com/Planteome/CO_358-cotton-traits), [groundnut CO_337](https://github.com/Planteome/CO_337-groundnut-traits), [wheat CO_321](https://github.com/Planteome/CO_321-wheat-traits), [rice CO_320](https://github.com/Planteome/CO_320-rice-traits), [maize CO_322](https://github.com/Planteome/CO_322-maize-traits), [sorghum CO_324](https://github.com/Planteome/CO_324-sorghum-traits), [pearl millet CO_327](https://github.com/Planteome/CO_327-pearl-millet-traits), [chickpea CO_338](https://github.com/Planteome/CO_338-chickpea-traits), [pigeonpea CO_341](https://github.com/Planteome/CO_341-pigeonpea-traits), mungbean, sunflower and several horticultural crops. See the complete observed list in the JSON index. Do not treat GitHub organization membership as exhaustive of the live Crop Ontology portal.

**Do not duplicate active work:** [draft PR #54](https://github.com/denishdholaria/bijmantra-library/pull/54) already handles pinned cotton source and scientific reconciliation. [Draft PR #53](https://github.com/denishdholaria/bijmantra-library/pull/53) owns catalogue/evidence/semantic quality operations. The current source survey changes neither path nor their candidate data.

## Reuse and licensing risk register

1. [Crop Ontology About](https://cropontology.org/about) says crop ontologies are under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Verify the particular exported asset, release, attribution, and any external contributions before importing text.
2. [Planteome license](https://planteome.org/License) specifies source attribution and modifications, and explicitly says **altered ontology/data should not be redistributed using the same name or identifiers**. Preserve upstream identifiers as **references**; BijMantra-owned modified records need their own identity. It also excludes third-party annotations/external ontologies from blanket rights coverage.
3. PO and TO GitHub repositories publish CC BY 4.0 LICENSE files; PSO reports CC BY 4.0 in ontology metadata. Do not infer that every code repository or imported third-party ontology has identical licensing.
4. [Plant Disease Ontology README](https://github.com/Planteome/plant-disease-ontology) explicitly says it is preliminary and being subsumed by PSO. **Do not onboard as a separately approved canonical vocabulary.**
5. Crop README, portal and GitHub tags need not represent the same release: cotton repository README describes V2.0 dated 2021, while its GitHub releases expose a V1.0 release published 2024; reconcile with the authoritative curated source and user-pinned workbook before asserting version equivalence.
6. Existing BijMantra cross-crop harmonization contains scientifically important **non-equivalences** (flowering vs heading; plants with opened bolls vs fraction of opened bolls; ordinal disease class vs percentage severity). Automated text matching must not overwrite these decisions.

## Intended boundaries and review

Store immutable, attributable **candidate knowledge** here. BrAPI adapters and execution runtime belong in AuMatiKaya, not this repository. The Trait/Method/Scale/Variable catalogue authority and experiment observations remain separated under the [Scientific Library architecture](../../../../README.md). Source provenance should include issuer, original IRI/identifier, retrieval timestamp, source commit/release, checksum after actual download, term status/obsolete flag, relationship type, rights evidence and curator decision.

**Research-only deliverable:** no licensing permission, ontology approval, source merge, trait promotion or application integration is claimed. Independent terminology-science review and a source-rights steward must authorize content ingestion. See [ADOPTION-ROADMAP.md](ADOPTION-ROADMAP.md) for bounded follow-on work.