# PACK-EXPAND-010 crop expansion report (Phase C-2)

Per-crop additions, locators, dropped/deferred candidates and gaps. Phase C rule: every concept has an inspected primary protocol (scale + sampling + conditions). All new records are candidates pending independent review. Pre-existing claims audited in reports/pack-expansion-008/CLAIM-AUDIT-008.json (Wave-8 additions marked PACK-EXPAND-008, Wave-9 marked PACK-EXPAND-009).

## rice (+5 traits: 27 distinct slugs → 32)

- **Phosphorus deficiency, relative tillers (rice, SES)** — `phosphorus-deficiency-ses` · locator: IRRI SES fifth edition (2013), trait 73 Phosphorus Deficiency (PDef) scale + equations, printed p.34. PDF sha256 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002. · domains: abiotic-stress, physiology
- **Zinc deficiency score (rice, SES)** — `zinc-deficiency-ses` · locator: IRRI SES fifth edition, Zinc Deficiency (ZDef) scale, printed p.35. PDF sha256 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002. · domains: abiotic-stress, physiology
- **Alkali injury (rice, SES, problem soils)** — `alkali-injury-ses` · locator: IRRI SES fifth edition, traits 70-71 Alkali/Salt Injury (Alk alkali variants), printed p.34. PDF sha256 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002. · domains: abiotic-stress
- **Cold tolerance, vegetative scale (rice, SES)** — `cold-tolerance-vegetative-ses` · locator: IRRI SES fifth edition, Cold Tolerance (Ctol) vegetative scale (Temp 17-18°C±1), printed p.35, trait 75. PDF sha256 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002. · domains: abiotic-stress, physiology
- **Cold tolerance at booting, reproductive scale (rice, SES)** — `cold-tolerance-reproductive-ses` · locator: IRRI SES fifth edition, Cold Tolerance (Ctol) reproductive/booting scale (Temp 17-18°C±1), printed p.36. PDF sha256 1c5889a79e6fc085bc2948c25d0c0cc00e45b12e1d12c297fdaf98b003c82002. · domains: abiotic-stress, physiology

Dropped/deferred: Phase C-2 deferred: iron toxicity scale (SES trait 72, inspected — deferred to keep nutrient pair focused on P/Zn + alkali/cold completions), heat tolerance spikelet-fertility scale (overlaps packed spikelet-fertility basis), panicle blast severity formula, virus/MLO and sheath/grain/stem-rot sets, remaining insect set (BPH/WBPH/delphacid/leaffolder/gall midge/etc.), whiteheads stem-borer scale, rodent/bird injury. Alkali packed here completes the Alk/Sal split started with salt in Wave 8 (shared scale, symptom variants only, never pooled).

## sorghum (+4 traits: 25 distinct slugs → 29)

- **Spotted stem borer deadhearts % rating (sorghum screening manual)** — `stem-borer-deadhearts-1992` · locator: Techniques to Screen Sorghums for Resistance to Insect Pests (ICRISAT manual, 1992), Deadhearts evaluation + Table 3, printed pp.19-20. PDF sha256 b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585. · domains: disease
- **Spotted stem borer chaffy/broken panicles rating (sorghum manual)** — `stem-borer-chaffy-panicles-1992` · locator: Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Chaffy Panicles evaluation + Table 3, printed pp.19-20. PDF sha256 b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585. · domains: disease
- **Head bug grain damage rating 1-9 (sorghum manual)** — `head-bug-grain-damage-1992` · locator: Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Grain Damage Rating + Plate 23, printed pp.41-42. PDF sha256 b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585. · domains: disease
- **Head bug counts per panicle (sorghum manual)** — `head-bug-counts-1992` · locator: Techniques to Screen Sorghums for Resistance to Insect Pests (1992), Head Bug Counts, printed p.41. PDF sha256 b0a65facddd5cd86109a27a8cce0dc89a314eb9e64386f11eb9e1895e991f585. · domains: disease

Dropped/deferred: Deferred: head-bug grain hardness 1-5, floaters % (1000-grain NaNO3 density 1.31), germination % and grain-yield-loss % criteria in manual damage-evaluation section (in-depth-study measures; yield-loss paired infested/noninfested basis not encoded this wave), Eurystylus-specific variant protocols (same headcage family — species must be declared; not duplicated as separate traits), midge/stem-borer trap and rearing methods (exposure production, not traits).

## pigeonpea (+1 traits: 19 distinct slugs → 20)

- **Sterility mosaic reaction, spreader-row field screening (pigeonpea)** — `sterility-mosaic-spreader-reaction-1981` · locator: Pigeonpea Diseases: Resistance-Screening Techniques (ICRISAT IB 9, 1981), Sterility Mosaic Spreader Rows + Table 1, printed pp.13-14 (scanned PDF read via page images). PDF sha256 f24d77eb704a433f545cec4e2d4f22ea6434c63d9c2381e1cf12ec76ad34e312. · domains: disease

Dropped/deferred: Deferred: multiple-disease-resistance combined screening (printed p.13 composite procedure — no single scale, not encoded as one trait), rating scale for >50-plant lines (bulletin states scale differs but does not print it here — gap recorded, not invented). Spreader-row basis now encoded separately from leaf-stapling basis (Wave 9) with never-pool flags.

## wheat (+1 traits: 16 distinct slugs → 17)

- **Spike tipping severity within spike (wheat field guide)** — `spike-tipping-severity-2012` · locator: Physiological Breeding II: A Field Guide to Wheat Phenotyping (CIMMYT, 2012), Chapter 20 Spike tipping scoring ii + Fig. 20.2, printed p.114. PDF sha256 c7eddc010fb2f8631a45d093cfb01e24d384c0ffa219c2b5b5916205c7dcf8f9. · domains: physiology

Dropped/deferred: Deferred: vegetative-damage proportion/severity pair (Ch. 20 generic damage recording with cause — no single crop-specific scale beyond guides), lodging angle-class-only and LS-formula-only variants (companion records within packed lodging-proportion concept, Eq. 20.1 inconsistency flagged there), disease scoring Fig. 20.5 (adapted Cobb image; packed rust trait covers).
