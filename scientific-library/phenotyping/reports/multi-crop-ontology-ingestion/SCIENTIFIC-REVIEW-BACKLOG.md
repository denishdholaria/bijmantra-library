# Scientific review backlog — multi-crop CO ingestion

All items are **candidate-stage**: nothing below is approved, exact-mapped, or imported into packs.

## Blocking / high priority
1. **CO_369 (sainfoin) empty worksheet** — upstream repo exists (v1.2, 2025-05-29); obtain a non-empty export before any use.
2. **Rights, per snapshot** — portal CC BY 4.0 claim verified at project level (Mission 048); steward must confirm coverage of these 2025-04-10 bytes per ontology before redistribution beyond IDs.
3. **CO_348 taxon mismatch** — workbook is Brassica/Brassica napus; BijMantra pack is Brassica juncea. Its 2 token candidates are cross-taxon review items only.
4. **Mission 047 conflicts carry over** — wheat CO anthesis DS65 vs pack GS61; wheat sowing-origin vs DAE; maize DTMA subsample vs whole-plot denominator (Q-W1/Q-W2, Q-M1/Q-M2 in the 047 JSONs).
5. **No upstream repo found** — CO_333, CO_348, CO_356, CO_357, CO_374: publisher source still to locate.

## Token-candidate review queue (48, all `label_similarity_only`)
rice-co320: 15 · sorghum-co324: 9 · pearl-millet-co327: 7 · groundnut-co337: 5 · pigeonpea-co341: 4 ·
soybean-co336: 4 · chickpea-co338: 2 · brassica-co348: 2. Per-crop detail in each `candidate-reconciliation.json`.
Reviewers must compare method/sampling/stage/scale/instrument before any verdict upgrade; name overlap alone
(e.g. pearl-millet “emergence” token matches) is expected to produce false candidates.

## Data-quality queue
- CO_340: 95 eight-digit variable IDs — confirm numbering scheme with publisher.
- CO_331: 1 malformed ID (`CO_331:20000`).
- Crop-label case variants (CO_324 sorghum/Sorghum, CO_331 sweetpotato variants) recorded verbatim.
- CO_335 upstream repo has no release; several repos pushed after the 2025-04-10 export (drift — re-observe before pinning).
- 27 ontologies have no BijMantra pack: reconciliation is `no_supported_counterpart` until a pack mission exists.
