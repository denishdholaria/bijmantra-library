# PACK-EXPAND-002 handoff — Roots & tubers expansion wave

**Mission:** PACK-EXPAND-002 (Wave 2 of PACK-EXPAND program; roadmap
`research-jobs/PACK-EXPAND-002-roadmap-and-prompt.md` at `7cbf7e8`).
**Starting commit:** `7cbf7e8e8966f4c51d8ca711a8b6ae91b84880fb` (origin/main at preflight, after fast-forward of the shared worktree which was on `main`).
**Final:** consolidation commit on top of `a6c842b` (see git log).
**Branch:** `main` (direct commits, pushed after each crop; PLANT-003 PR #63 and CO358-004 PR #64 untouched; their branches/paths not modified).

## Commits by crop

- `2cdf37f` sweetpotato: +12 traits (48 records)
- `6cfd468` potato: +12 traits (+ stem-pigmentation v2 completion, 4 records; 52 files)
- `40c5671` yam: +12 traits (48 records)
- `a6c842b` cassava: +5 trait concepts (+ SG/starch sets, DM% v2 chain, 2 derivations; 26 files)
- Final consolidation: generator + baseline/report registers + this handoff +
  `validation/test_pack_expand_002.py` (6 tests).

## Before → after

| Pack | Records | Trait concepts (distinct slugs) | Notes |
|---|---|---|---|
| sweetpotato | 16 → 64 | 4 → 16 | Wave-1 pattern; IDs …0017-…0064 |
| potato | 16 → 68 files | 4 → 16 | 64 unique IDs + stem-pigmentation v2 chain (IDs 13-16 v2, predecessor-linked) completing truncated v1 scale (was [1,2,3], source p.4 is 1-7+99) |
| yam | 16 → 64 | 4 → 16 | Genus scope *Dioscorea spp.* retained; mature-stem set only (no young/mature duplication) |
| cassava | 25 → 51 files | 5 distinct slugs (6 trait records incl. HI v1+v2) → 10 distinct slugs | +5 concepts (leaf retention, plant height at harvest, height to first branching, specific gravity, starch) + DM% v2 SG chain (IDs 1-4 v2) + 2 derivations (…0042, …0043). New ID suffixes …0022-…0043 |

New traits total: 41 concepts (12+12+12+5) + 2 v2 completions (potato stem
pigmentation, cassava DM%) + 2 cassava derivations. All candidate, all
SHA-located, v1/Batch-M records byte-identical (lock-verified in tests).

## Sources re-verified (2026-12-14)

Re-fetched and SHA-256 recomputed — all MATCH pack locators:
sweetpotato `89df4cf4…` (136002 B), potato `fa60475b…` (95164 B), yam
`020dda38…` (313955 B), cassava key descriptors `f93780e1…` (52000 B).
Final URLs per SOURCE-FETCH-002.json bitstreams.

**Cassava Fukuda et al. 2010 (`314c5aec…`) could NOT be re-verified.**
CGSpace item 10568/88053 (https://hdl.handle.net/10568/88053) is now
Limited Access / metadata-only: the DSpace REST bundles endpoint returns
only the LICENSE bundle anonymously and the item page shows no downloadable
bitstream. Mirrors searched without matching bytes: CassavaBase FTP
(trait_descriptors/ holds only Embrapa 2020 + IITA 1990 PDFs; SOP folders
hold DOCX SOPs), OpenAlex/Unpaywall (landing pages only), AGRIS, archive.org,
Wayback (429), web search engines (blocked/bot-walled). The SHA in locators
is therefore the pack locator from PACK-HARDEN-002 retrieval 2026-12-12
(CassavaBase copy), and cassava descriptor/formula details are per the
Lead-verified plan §§2-3 — every cassava locator states this explicitly.
**Consequence (documented gaps, no invented scales):** of the Lead's +10
Fukuda traits, only the 3 whose scales/units/basis are fully supplied by the
plan were encoded (leaf retention 1-5/8 plants/5-6 MAP — grade *meanings*
still pending source verification, flagged in-record; plant height cm/3
plants; first-branching cm/3 plants/0=none), plus the Annex II SG/starch/DM
sets whose formulas/sampling the plan supplies verbatim. Dropped/deferred
as gaps: apical leaf colour (desc.1), central leaflet shape (desc.4),
petiole colour (desc.5), flowering presence+date (desc.15), branching habit
(desc.31), root shape (desc.38), root pulp colour (desc.40) — state sets
unverifiable without the PDF. A future wave can encode the overlapping
colour/shape traits from the re-verified *key* booklet (source 01, full
state lists pp.1-2) under a key-source locator, or complete the Fukuda set
once access is restored. Cassava therefore reaches 10 distinct trait slugs,
not the plan's 16-concept target; SG/starch/DMv2 deliverable is complete
subject to the orientation check below.

## SG fraction verification outcome (§3 special deliverable)

Printed p.12 could **not** be inspected (Fukuda PDF inaccessible, above), so
the fraction orientation was **not** verified on the page image. Encoded
form is the physically correct `SG = Wa/(Wa-Ww)` (Wa in air, Ww apparent
weight in water; denominator = weight of displaced water), as asserted in
the Lead plan §3, with the pending-verification flag carried in the SG
method, both derivations, locators and baseline register. If a reviewer
finds the printed fraction inverted, the SG/DM/starch records must be
superseded by a v3 chain, not edited in place. Test values (evaluated in
`test_cassava_sg_derivations`): SG 1.10 → DM **32.13%**, starch **16.91%**;
Wa=5.0/Ww=0.4545 → SG≈1.10 → same outputs; missing SG → not-computable;
Wa==Ww zero denominator → not computable.

## Crosswalk outcomes

Additive PACK-EXPAND-002 appendices in each pack's ONTOLOGY-CROSSWALK.md
(CO_331/CO_330/CO_343 workbooks; CO_334 workbook — snapshot-master-3678b89
TSV has IDs/classes only, no names, so snapshot-only variables could not be
name-searched; recorded as limitation). No equivalences claimed. Highlights:
sweetpotato exact-candidates for most Huaman-1991-xref CO variables, with
skin/flesh colour dispositioned *related* (CO 'color' word-order trap,
Gruneberg xrefs ≠ key descriptor); vine colour none-found. Potato: ploidy
*related/mismatch* (CO visual 1-5 vs 2n count), flower colour *related*
(farmer 3-pt vs key 1-7), odd shapes under CO synonym 'unusual'. Yam: stem
cross-section none-found (CO tuber-flesh cross-section is the documented
false positive), wings/petiole-colour none-found, tubers-per-hill vs
per-plant count *related only*. Cassava: leaf retention *related, not exact*
(CO 1to7 vs Fukuda 1-5, plan trap), SG *related/mismatch* (CO unit 'g'
under DM trait), DM v2 candidate CO_334:0000160 (SG-method) pending unit check.

## Validation

validate.py PASS after every crop; final suites: validation 85 tests OK
(6 new), knowledge-operations 28 OK, co-ingestion 26 OK, wheat 5 / planteome
14 / registry 5 / maize 5 / cotton 14 / sainfoin 3 OK. Detail:
VALIDATION-REPORT.md. GitHub Actions final-SHA result: see mission chat
handoff (consolidation commit pushed last).

## Approvals / rights

Zero approvals. All sources licence_status=unverified,
redistribution_allowed=false. No reviewer/approval fields added. Yam remains
*Dioscorea spp.* genus scope. Pre-existing unresolved texts in pack
report.json files were left as history (additive notes only), per rules.

## Gaps carried forward

1. Fukuda 2010 re-verification (SHA + printed p.12 SG fraction + leaf-retention
   grade meanings + 7 dropped trait state sets) — needs restored CGSpace
   access or a byte-identical mirror SHA-matching `314c5aec…`.
2. Potato stem-pigmentation v1-coded data mapping to v2 (reviewer task).
3. Sweetpotato abiotic/biotic reactions (no source scales) and potato
   provisional drought states — Phase C material only.
4. Yam twining-direction handling for non-twiners (source-silent; declared).
5. Potato tuber-sprout note: v1 pack source locator already listed desc.
   3.3.1 as read; concept now packed (no v1 record existed).

## Next-wave recommendation

Wave 3 — Cereals MVP (barley, oat, quinoa) per roadmap: barley key
descriptors are the corrected-handle set verified in PACK-HARDEN-002
(10568/73325, sha ff632a9c…), oat UPOV TG/20/11, quinoa descriptors 2013 —
all already pack-verified, CO indexes CO_323/CO_350/CO_367 present. Suggest
also scheduling the small cassava Fukuda completion (7 traits) once source
access is restored, before Wave 4.
