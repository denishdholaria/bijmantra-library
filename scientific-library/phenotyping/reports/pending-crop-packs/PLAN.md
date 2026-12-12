# Plan — pending crop packs (27 ontologies ingested, no BijMantra pack yet)

**Status:** plan only. No pack is created by this document. Licensing is handled by the licensing team in
parallel (packs are authored from primary literature with link-only sources, as previous packs did — CO
workbook content itself is never copied into pack records).

## What “pending” means
The 27 crops below have a complete CO source package in `external-sources/<crop>-coNNN/` (pinned workbook
index, Wave-2 quality score, drift status) but **no** `crops/<crop>/` pack — i.e. no BijMantra-authored
candidate definitions. A pack mission adds those, using the CO index as one cross-reference source among
primary literature (descriptor manuals, DUS guidelines, journal methods), exactly as Missions 002–046 did.

## Standard pack-mission template (from soybean/chickpea 16-record packs)
1. Preflight (branch/main state, mission-number collision check, taxonomy scope decision).
2. Source acquisition: ≥1 primary descriptor/manual + CO index (already pinned) + national DUS guideline where exists.
3. **Minimum viable pack = 4 concepts × (trait, method, scale, variable) = 16 records**, immutable v1 + locks;
   standard pack adds protocols + derivations + ontology crosswalk (target 35–55 records, cf. groundnut/sorghum).
4. Validation: `validate.py` + pack tests; candidate status only; draft PR or direct commit per owner direction at the time.

## Sequencing (evidence-first: quality × drift × family synergy)

### Batch 1 — Pulses/legumes (synergy with chickpea, pigeonpea, soybean, groundnut packs)
| Order | Crop (CO) | Vars | Quality | Drift | Notes |
|---|---|---|---|---|---|
| 1 | Cowpea CO_340 | 224 | 0.82 | moderate | ID anomaly resolved (authoritative 8-digit block) |
| 2 | Lentil CO_339 | 68 | 0.91 | none | small ontology — quick win |
| 3 | Mungbean CO_346 | 89 | 0.91 | none | |
| 4 | Faba bean CO_365 | 94 | 0.91 | none | |
| 5 | Bambara groundnut CO_366 | 163 | 0.97 | none | highest quality in batch |
| 6 | Common bean CO_335 | 186 | 0.92 | **major** | snapshot decision first (freeze 2025-04-10 vs refresh), then pack |

### Batch 2 — Cereals
| 7 | Barley CO_323 | 148 | 0.99 | none | best-documented ontology of the 27 |
| 8 | Oat CO_350 | 328 | 1.00 | none | |

### Batch 3 — Roots & tubers
| 9 | Sweetpotato CO_331 | 334 | 0.95 | none | legacy ID resolved |
| 10 | Potato CO_330 | 382 | 0.98 | none | |
| 11 | Yam CO_343 | 238 | 0.94 | moderate | |
| 12 | Cassava CO_334 | 379 | 0.87 | **major** | freeze/refresh ruling before pack |

### Batch 4 — Fruits (perennials; slower phenology literature)
| 13 | Apple CO_370 | 53 | 1.00 | none | smallest ontology |
| 14 | Blueberry CO_371 | 178 | 0.91 | none | |
| 15 | Strawberry CO_372 | 132 | 0.93 | **major** | upstream restructured (219% churn) — clarify first |
| 16 | Banana CO_325 | 390 | 0.94 | unassessed | TD nested upstream (musabase/) — pin before pack |
| 17 | Vitis CO_356 | 165 | 0.69 | unassessed | lowest quality of the 27; INRA source pinning needed |

### Batch 5 — Forage / industrial / miscellaneous
| 18 | Brachiaria CO_345 | 82 | 0.92 | none | |
| 19 | Sainfoin CO_369 | 141* | 0.30† | unassessed | *recovered upstream v1.2 snapshot (workbook empty); pack would cite recovered snapshot, taxonomy *Onobrychis* spp. scope decision needed |
| 20 | Castor CO_347 | 75 | 0.94 | none | |
| 21 | Sunflower CO_359 | 351 | 0.90 | minor | |
| 22 | Sugar beet CO_333 | 369 | 0.82 | unassessed | no GitHub TD; portal OWL verified |
| 23 | Sugar kelp CO_360 | 81 | 1.00 | none | marine crop — check library scope fit first |
| 24 | Quinoa CO_367 | 41 | 0.90 | none | |
| 25 | Red clover CO_374 | 28 | 0.87 | unassessed | **curator unknown** — provenance first |
| 26 | Woody plant CO_357 | 499 | 0.85 | unassessed | generic multi-species ontology — scope decision (single pack? probably defer/split) |

† quality score of the defective workbook; recovered snapshot scores separately.

## Cross-cutting prerequisites
- **Taxonomy scope per crop** (species vs genus, cf. barnyard-millet *Echinochloa* spp. caution) — decide before records.
- **Snapshot choice** for major-drift crops (335, 334, 372): freeze the 2025-04-10 workbook as the pack's CO
  reference, or first add a versioned TD snapshot (framework exists: `snapshot_td.py`) — reviewer decision, never silent.
- **Rights** (licensing team, parallel): packs cite literature link-only; CO definitions are paraphrased, never copied.
- **Order within batches** can swap by product need; batches are independence-safe (one pack per mission, no interdependencies).

## Explicitly not planned
- Packs for foxtail/little/kodo/proso/barnyard millets and sesame already exist; their gap is CO-source absence, not pack absence.
- No pack for CO_328 finger millet ontology (empty upstream) — finger-millet pack already exists from literature.

## Completion status (Wave 3 follow-up)

All 27 pending packs created as minimum-viable 16-record candidate packs (see git log: cowpea a87f2ab, lentil ab8af8b, faba-bean 3dc6182, common-bean e75ab21, barley 5dc26fa, mungbean fd58607, oat 05430e4, bambara-groundnut 7eb5a76, sweetpotato 2f84941, potato 73a06c7, yam 7aed5cc, cassava 2b764ee, banana 25a0cbe, grape 2993ee0, apple 54b75d4, strawberry 328db38, blueberry bea2919, castor 8e4eea6, brachiaria cde029c, quinoa 7579de9, sunflower f897cb0, red-clover 65e578a, coconut cd9d592, sugar-beet 99b19aa, sugar-kelp 3a2817d, sainfoin ff002ac, woody-plant final). Validator: 45 packs PASS. Remaining work is standard-pack expansion (protocols/derivations) and scientist review, not minimum-pack creation.
