# Cowpea pack ↔ Crop Ontology CO_340 — candidate cross-references (unapproved)

Source-side IDs from the pinned CO_340 workbook index (`external-sources/cowpea-co340/`).
Relationships are reviewer candidates only; **no exact equivalence is claimed** (Mission 047/048 pattern).

| Pack concept (this pack) | CO_340 candidate | Assessment |
|---|---|---|
| Days to 50% flowering (4.2.1, days from sowing) | `CO_340:0000891` FlwT_50FlwCount_days (trait CO_340:0000233, Duration/days) | Plausible same measurand; confirm denominator/observation interval from CO method text before any verdict |
| Growth habit (4.1.1, 7 nominal classes, 6th week) | `CO_340:0000967` GwthHab_Est_1to5 (trait CO_340:0000467, Nominal) | **Conflict:** CO variable name implies 1–5 states vs 7 key-descriptor classes — do not map exact |
| Pod length (4.2.7, mean of 10 longest pods from 10 plants, cm) | `CO_340:0000948` PodLng_Av_cm (trait CO_340:0000401) | Candidate only; CO sampling (longest-pod selection?) must be confirmed from method description |
| 100-seed weight at 12% moisture (4.3.5, g) | `CO_340:0000904` SdWt_Wgh_g (method CO_340:0000261 '100 seed weight', desc: 100 random seeds at 12% moisture) | Strongest candidate: moisture basis and count agree verbatim in method description |

Eight-digit CO_340 variable IDs (e.g. in the upstream TD) are authoritative publisher numbering
(Wave 2 Batch C) — preserved as-is wherever cited.

## PACK-EXPAND-001 candidate additions (2026-12-14)

Candidate variable-level references for expansion traits. Relationships are reviewer candidates only; no exact equivalence is claimed. Scale/state alignment must be verified in CO method text before any verdict.

- **Days to pod maturity (cowpea, key descriptors 2010)** — no candidate found in local CO_340 index by name/entity search (2026-12-14)
- **Testa texture (cowpea, key descriptors 2010)** — `CO_340:00001015` TesText_Est_1to9 (trait CO_340:0000661 Testa texture; CO scale nominal 1-9) — candidate related; CO granularity (1-9 nominal) differs from key states (1,3,5,7,9), verify before any verdict
- **Eye colour (cowpea, key descriptors 2010)** — `CO_340:00001016` EyeCol_Est_0to9 (trait CO_340:0000662 Eye colour; nominal) — candidate; confirm CO state list matches key states incl. 0 and 99 handling
- **Seed coat colour (cowpea, key descriptors 2010)** — `CO_340:0000909` is seed coat *pattern* (trait CO_340:0000272), a different concept — no seed-coat-colour candidate asserted from that variable; search local index before any claim
- **Flower colour (cowpea, key descriptors 2010)** — no candidate found in local CO_340 index by name/entity search (2026-12-14)
- **Pods per peduncle (cowpea, key descriptors 2010)** — `CO_340:00001011` is pod *attachment* to peduncle (different concept); peduncle length CO_340:00001003 is also different — no pods-per-peduncle candidate asserted
- **Pod colour at maturity (cowpea, key descriptors 2010)** — `CO_340:00001040` PodCol_Est_1to5 (trait CO_340:0000686 Pod colour; 1-5 nominal) — candidate related; CO 5-category scale vs key 4+99 states must be compared state-by-state
- **Plant twining tendency (cowpea, DUS draft 2019)** — no candidate found in local CO_340 index by name/entity search (2026-12-14)
- **Terminal leaflet shape (cowpea, DUS draft 2019)** — `CO_340:00001008` TermLftShp_Est_1to4 (trait CO_340:0000654 Terminal leaflet shape; nominal) — candidate; confirm CO leaf-position definition matches DUS penultimate-leaf rule
- **Pods per plant, grouped (cowpea, DUS draft 2019)** — no candidate found in local CO_340 index by name/entity search (2026-12-14); key-descriptor pods-per-peduncle concept is different and not merged

## PACK-EXPAND-015 candidate additions (2026-12-16)

Candidate variable-level references read from the CO_340 workbook (name/state lookup only; workbook content not copied). Relationships are reviewer candidates only; no exact equivalence is claimed.

- **Seed shape (cowpea, IBPGR 1983 descriptors 4.3.1)** — `CO_340:00001014` SdShp_EstMat_0to5 (trait CO_340:0000660 Seed Shape; nominal) — strong candidate: method reference is IBPGR 1983 and categories 1 kidney / 2 ovoid / 3 crowder / 4 globose / 5 rhomboid match the packed states; **verify the scale name '0-5 score' vs the printed 1-5 categories**. `CO_340:0000953` SdShp_Est_1to5 is a different five-class scheme (round/elongated/globose/kidney/other) from a different source — not merged.
- **Pod width (cowpea, IBPGR 1983 descriptor 6.2.10)** — `CO_340:00001038` PodWdt_Av_cm (trait CO_340:0000684 Pod width; numerical cm) — strong candidate: CO method text is 'mean width of the 10 mature pods per plot that are measured for length', matching 6.2.10; method reference string is truncated ('Lynch,'), so confirm the edition before any verdict. `CO_340:00001027` NodeNo_Av_Node is total main-stem nodes at 3-4 weeks, a different concept — not merged.
