# PACK-EXPAND-014 retrieval report — little-millet 2021 paper retry

## Outcome: SUCCESS (previous Wave-7 timeouts did not recur)

- Primary URL (pack source 1): `https://oar.icrisat.org/12945/1/Crop%20Science_61_4_2658-2679_2021.pdf`
- HEAD probe 2026-12-16: HTTP 200, Content-Length 1,944,191, ~0.9 s.
- Full GET: HTTP 200, 1,944,191 bytes in ~2.3 s.
- SHA-256 (computed on retrieved bytes): `4677c8c379512453a92743b3e8fab5fba38deef19c8198a8b4a06011c34fb71b`
- Alternate host `oar7.icrisat.org` returned 403 (not used).

## Identity verification

- Title page: Vetriventhan et al., "Variability and trait-specific
  accessions for grain yield and nutritional traits in germplasm of little
  millet (Panicum sumatrense…)", Crop Science, DOI 10.1002/csc2.20527 —
  matches pack source 1 title/DOI.
- §2.2.1 Morpho-agronomic traits re-read (printed pp. 2660–2661): data
  recorded following IBPGR (1985) descriptors; qualitative traits and
  days-to-50%-flowering/days-to-maturity/grain+straw yield on plot basis;
  plant height, basal tillers, culm thickness, flag-leaf dimensions,
  inflorescence traits on five randomly selected plants; 100-seed weight
  from bulked seeds. This matches the packed 2021 locators
  ("plot vs five-plant bases; 100-seed weight from bulked seeds").
- Caveats confirmed still unresolved in the paper text: day-zero for
  flowering interval, plant-height endpoint, and seed-moisture basis are
  not restated in §2.2.1 — pack unresolved items retained correctly.
- Additional 2021-basis traits exist in the paper (days to maturity,
  grain/straw yield kg/ha, harvest index on kg/ha basis, culm thickness,
  flag-leaf and inflorescence five-plant traits, grain protein/Ca/Fe/Zn).
  No new traits were added this wave: pack already stands at 16 distinct
  slugs (Wave-7 1985 additions), and several 2021 traits duplicate 1985
  concepts under a different application basis. Any future 2021-basis
  additions should be reviewer-scoped as separate never-pool concepts.

## Pack changes made (metadata only, no trait records)

- `sources/vetriventhan2021.json`: added `sha256` field; evidence_locator
  and notes appended with retrieval/verification note (1-space indent
  preserved; licence remains unverified/false).
- `report.json`: validation notes appended (PACK-EXPAND-014 re-fetch).
- All 64 little-millet records verified byte-unchanged (lock proofs).
