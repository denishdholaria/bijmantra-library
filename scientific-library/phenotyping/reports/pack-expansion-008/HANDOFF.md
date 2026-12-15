# PACK-EXPAND-008 handoff — Phase B deep packs wave (9 crops)

**Mission:** PACK-EXPAND-008 (Wave 8 of the PACK-EXPAND program — Phase B
deep packs in the EXPAND-001 roadmap: rice, sorghum, pearl-millet,
groundnut, pigeonpea, wheat, maize, cotton, finger-millet; targeted
stress-physiology/roots/nutrient deepening).
**Starting commit:** `8a5644065957f6518f91abc78c5657e46b745fe7` (origin/main
at preflight; only `main` existed, no open PRs, tree clean).
**Final:** consolidation commit on top of `241aa37` (see git log).
**Branch/worktree:** direct-to-`main` per program instruction (no branches
or PRs for this work); session worktree on `main`, pushed after validation
per crop. No other agent's work touched.

## Claim-level audit (roadmap §6 precondition)

Run before any additions and committed with the rice commit:
`CLAIM-AUDIT-008.json` + `build_claim_audit_008.py` grade all 140
pre-existing trait records in the nine packs (95 locator-complete,
27 locator-partial, 18 ambiguity-flagged) with pack unresolved items
carried verbatim. New concepts were checked against audited local_codes
and definitions (generator refuses duplicates). Deep packs have no
Wave-4/HARDEN-002 matrix rows (verified: 0 rows), so this audit is their
first claim-level register; it grades locator specificity, not
re-inspection of every original.

## Commits

- `526eca6` rice: +6 traits (SES vigour/tillering/lodging/maturity/
  exsertion/salt-injury); audit register + both generators committed here
- `8712774` sorghum: +6 traits (midrib colour, waxy bloom, grain covering,
  shattering, seedling vigour, lodging susceptibility)
- `34f33c5` pearl-millet: +6 traits (stem diameter, tillering attitude,
  lodging, spike shape/length, seed colour)
- `95aad9d` groundnut: +8 traits (growth habit, branching pattern, petal
  colour, peg pigmentation, leaflet length, seeds-per-pod pattern,
  pod constriction) + rust modified-9-point reaction
- `fab2c5c` pigeonpea: +7 traits (height, stem/leaflet/flower/pod/seed
  colour-or-shape set)
- `b3f0b30` wheat: +8 traits (UPOV seed colour, coleoptile anthocyanin,
  growth habit, sheath glaucosity, grouped plant length, ear density,
  scurs/awns, seasonal type)
- `1ffb26c` maize: +6 traits (root/stalk lodging %, husk cover, kernel
  rows, ear length, root volume) from newly retrieved Descriptors for
  Maize 1991 added as pack source 8
- `903b6c7` cotton: +6 traits (petal colour, leaf pubescence, nectaries,
  boll shape, grouped peduncle length, seed fuzz density)
- `241aa37` finger-millet: +4 traits selective (ear size, grouped grains
  per spikelet, grain colour, lodging susceptibility)
- Final consolidation: baseline/crop report + validation report + this
  handoff + `validation/test_pack_expand_008.py` (5 tests) + transparent
  fixes to legacy Mission-045/046 tests (base-enumeration; see
  VALIDATION-REPORT). Generator + audit committed with the rice commit.

## Before → after (distinct trait slugs / trait records / total records)

rice 16/16/92 → 22/22/116 · sorghum 15/15/48 → 21/21/72 ·
pearl-millet 19/19/53 → 25/25/77 · groundnut 8/8/35 → 16/16/67 ·
pigeonpea 9/9/36 → 16/16/64 · wheat 6/8/40 → 14/16/72 ·
maize 11/14/72 → 17/20/96 · cotton 19/19/50 → 25/25/74 ·
finger-millet 26/32/71 → 30/36/87.
V1/v2 pre-existing records byte-unchanged (lock-hash proven at `8a56440`;
Mission-045/046 byte-identity tests pass outright after their fix).
Per-crop locators/deferred sets: CROP-EXPANSION-REPORT.md. Notable
in-record flags: rice salt/alkali shared scale split by symptom variant;
rice tillering state-3 "20/25" retained verbatim; groundnut seeds-per-pod
codes reproduce printed set with no code 5; finger-millet grains-per-
spikelet groups retain printed gaps; wheat/cotton grouped UPOV notes
retain raw-measurement instruction; maize 1991 book added as source 8
because CIMMYT manuals were bot-walled and PPV&FRA portal unreachable
(both gaps recorded, nothing encoded from uninspected copies).

## Source re-verification

Ten source files re-fetched 2026-12-15, SHAs recomputed (VALIDATION-REPORT
table) — all MATCH after encoding; consolidation re-check found no
transcription error this wave. Scanned books read via page images.
All sources licence unverified / redistribution false; zero approvals.
CO candidates: honest no-verdict strings (local indexes lack trait-name
resolution for new concepts; finger-millet has no local CO index).

## Validation

See VALIDATION-REPORT.md (117 validation tests incl. 5 new, no skips;
validate.py PASS after every crop; KO 28, CO-ingestion 26,
registry/sainfoin/cotton/wheat/maize/planteome/plant-003 53 all OK).
GitHub Actions final-SHA result recorded in the chat handoff.

## Program state / next recommendation

Waves 1–8 complete (Phase A 1–6, Phase B thin 7, Phase B deep 8).
Remaining roadmap: Wave 9 Phase C advanced traits (disease/insect
resistance scales, stress physiology, root phenotyping, nutrient-use
efficiency, postharvest — per-trait inspected-primary-protocol missions,
reviewer-gated). Queued completions unchanged: cassava-Fukuda (access
permitting), barley/banana full manuals, little-millet 2021 paper
re-retrieval, plus this wave's retrieval gaps (CIMMYT maize manuals,
PPV&FRA DUS PDFs, pigeonpea 1981 disease bulletin). Recommend Wave 9
begin with a single-trait-family source-protocol mission (e.g. disease
resistance scales from already-packed ICRISAT screening manuals) rather
than a breadth wave.
