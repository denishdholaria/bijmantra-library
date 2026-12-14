# PACK-EXPAND-002 — Roots & tubers expansion wave: roadmap and IDE-agent prompt

**Prepared by:** Scientific Research Lead · **For execution by:** IDE agent on `main`
**Wave:** 2 of the PACK-EXPAND program (Wave 1 = Pulses, PACK-EXPAND-001, complete at `cb1b6f4`).
**Live baseline verified:** `origin/main` = `178e765` (2026-12-14; includes merged GSS-011 PR #65).
Open PRs: #63 PLANT-003, #64 CO358-004 (drafts) — not part of this program; do not touch.

## 1. Baseline for the four crops

| Pack | Records | Traits today | Sources |
|---|---:|---|---|
| sweetpotato (`Ipomoea batatas`) | 16 | plant-growth-habit-2010, ground-cover-2010, vine-internode-length-2010, storage-root-shape-2010 | Key descriptors 2010 (CIP/AVRDC/IBPGR 1991 basis), sha `89df4cf4…` |
| potato (`Solanum tuberosum`) | 16 | tuber-outline-shape-2010, depth-of-tuber-eyes-2010, predominant-tuber-flesh-colour-2010, stem-pigmentation-2010 | Key descriptors 2010 (CIP 1977 basis), sha `fa60475b…` |
| yam (`Dioscorea spp.`) | 16 | days-to-emergence-1997, stem-length-20dae-1997, internode-number-1997, plant-type-1997 | Descriptors for Yam (IPGRI 1997), sha `020dda38…` |
| cassava (`Manihot esculenta`) | 25 | storage-root-dry-matter-pct, fresh-storage-root-weight-per-plant, harvest-index (v1+v2), hcn-class, aboveground-fresh-biomass-per-plant | Key descriptors (sha `f93780e1…`) **+ Fukuda et al. 2010 IITA (sha `314c5aec…`, added PACK-HARDEN-002)** |

All four packs' primary sources were retrieved and SHA-verified in PACK-HARDEN-002
(`reports/pack-hardening-002/SOURCE-FETCH-002.json`). Cassava additionally has the
PACK-HARDEN-002 v2 harvest-index chain + derivation — do not duplicate HI.

Known pack gaps to respect: potato stem-pigmentation states may be truncated in the pack
(source p.4 lists 1 green … 7 purple, 99 other — verify pack scale; complete via v2 if needed);
yam is genus-scoped `Dioscorea spp.` (keep scope; no species splits); cassava DM% method is
generic in v1 (Fukuda Annex II now supplies a specific-gravity method — see §3).

## 2. Candidate additions (verified against retrieved source text by the Lead; agent re-verifies before encoding)

**Sweetpotato +12** (key descriptors): twining ability (4.1.1), vine internode diameter (4.1.4.2),
predominant vine colour (4.1.5.1), vine tip pubescence (4.1.6), general leaf outline (4.1.7.1),
mature leaf size (4.1.8), abaxial leaf vein pigmentation (4.1.9), petiole pigmentation (4.1.12),
storage root surface defects (4.2.2), storage root cortex thickness (4.2.3),
predominant storage root skin colour (4.2.4.1), predominant storage root flesh colour (4.2.5.1).
Deferred: secondary colours/distribution (4.1.5.2, 4.2.4.2–3, 4.2.5.2–3), leaf-lobe set
(4.1.7.2–4), immature leaf colour, petiole length, quality % headings (DM/starch/carotene —
headings only), boiled-root consistency/texture (6.2.9.x). Abiotic reactions (drought/flood/
heat/salinity) give conditions but **no scoring states** in the booklet → documented gaps.

**Potato +12** (key descriptors): ploidy level (3.1.2, 2n count), predominant tuber skin colour
(3.2.1), secondary tuber skin colour (3.2.2), distribution of secondary skin colour (3.2.3),
secondary tuber flesh colour (3.2.6), odd tuber shapes (3.2.9), tuber sprout colour (3.3.1),
stem wing shape (3.3.6), lateral leaflet numbers (3.4.1a), flower colour (3.5.4),
flowering degree (3.5.14, at peak flowering), plant growth habit (3.6.1, at beginning of flowering).
Deferred: skin-colour intensity (3.2.1a), interjected leaflets (3.4.1b). Drought (5.2) states are
explicitly provisional ("method in process of being defined") → gap, not encoded. Salinity,
foliar blight, high yield — headings only → gaps. **Conditional:** if the packed stem-pigmentation
scale is truncated vs source p.4 states, complete it as v2 scale/variable (predecessor-linked).

**Yam +12** (Descriptors for Yam 1997): mature-stem colour (7.1.18), twining habit (7.1.14),
twining direction (7.1.15), vigour (7.1.13), stem diameter at 15 cm from base (7.1.21),
stem cross-section shape at base (7.1.22), wings presence on mature stem (7.1.25),
leaf shape (7.2.22), petiole colour (7.2.6, young-leaf section — record stage basis),
tuber shape (7.6.14, few days after harvest), number of tubers per hill class (7.6.4),
tuber length class (7.6.17). The manual has parallel young-stem (20 DAE) and mature-stem
descriptor sets — pick the mature set above; do not duplicate concepts at both stages.
Deferred: spine/hair/wing detail sets, leaf measurement figure-based dimensions (L1–L3/W1–W2
need figure interpretation), flowering/sex/inflorescence and fruit sets, aerial tubers,
evaluation chapter yield traits.

**Cassava +10 traits + specific-gravity derivations** (Fukuda et al. 2010, pack source 02):
apical leaf colour (desc. 1, 3 MAP), leaf retention (desc. 3 + Annex I, 5–6 MAP, 1–5 on
8 central plants), central leaflet shape (desc. 4, 6 MAP mid-height leaf), petiole colour
(desc. 5), flowering presence + date (desc. 15, repeat scoring to harvest), plant height at
harvest (desc. 28, cm, 3 plants), height to first branching (desc. 29, cm, 3 plants, 0 = none),
branching habit (desc. 31), root shape (desc. 38), root pulp colour (desc. 40).
Deferred: lobe number/length/width/ratio (descs. 7–10, measurement set), stem colours (18–20),
commercial roots >20 cm (35), peel/cortex thickness (45), CNP 1–9 score (Annex IV — distinct
from packed HCN class 3/7; lab assay, separate trait decision), postharvest deterioration
(Annex V, optional descriptor).

## 3. Cassava specific-gravity derivations (special deliverable)

Fukuda Annex II (p.12): root samples 3–5 kg weighed in air (Wa) and in water (Ww), same basket;
specific gravity computed from Wa/Ww; then **DM% = 158.3·SG − 142** and **starch% = 112.1·SG − 106.4**
(ref Kawano et al. 1987, Crop Sci. 27:69–74 as cited there). Deliver, following the
PACK-HARDEN-002 harvest-index precedent:
- new specific-gravity trait/method/scale/variable set (inputs are the two weighings; SG is the
  observation itself — encode SG as a measured variable, not a derivation, unless you implement
  Wa/Ww inputs as variables too; simplest compliant route: SG variable + two derivation records
  starch and DMv2 using SG variable as single input);
- new starch-content trait set + derivation `starch_pct = 112.1 * sg - 106.4`;
- DM% **v2** method/variable (trait/scale v2 copies with `predecessor`, per wheat-045 pattern)
  using the SG method + derivation `dm_pct = 158.3 * sg - 142`. V1 DM% records stay untouched.
- ⚠️ Verify the SG fraction orientation on the printed p.12 page image/layout before encoding
  (text-layer extraction garbles numerator order; the physically correct form is
  SG = Wa / (Wa − Ww)). Add deterministic positive/negative tests (e.g. SG 1.10 → DM 32.13%, starch 16.91%).

## 4. Definition of completion

Each pack: sweetpotato/potato/yam 4→16 traits; cassava 6 concepts → 16 traits + SG/starch sets +
2 derivations + DM% v2 chain. All new records candidate, single-source (cassava derivations cite
Fukuda), SHA-located, schema-valid; v1 untouched; CO candidate appendices updated (indexes:
CO_331, CO_330, CO_343, CO_334 + cassava snapshot-master-3678b89 from PACK-HARDEN-002);
`reports/pack-expansion-002/` registers + tests + handoff; all suites + Actions green.

## 5. IDE-agent implementation prompt (copy verbatim)

```text
GOAL: Execute PACK-EXPAND-002 (Roots & tubers expansion wave) autonomously to completion on main.

Read first:
- AGENTS.md (repo coordination + BijMantra workspace rules)
- scientific-library/phenotyping/research-jobs/PACK-EXPAND-002-roadmap-and-prompt.md (this wave's plan)
- scientific-library/phenotyping/research-jobs/PACK-EXPAND-001-roadmap-and-prompt.md (Wave 1 pattern)
- scientific-library/phenotyping/reports/pack-hardening-002/SOURCE-FETCH-002.json (source SHAs/final URLs)
- scientific-library/phenotyping/reports/pack-expansion-001/ (Wave-1 generator + test patterns to follow)
- Each target pack's manifest.json, report.json, records/, sources/, README.md, ONTOLOGY-CROSSWALK.md

PREFLIGHT (before any edit):
1. git fetch origin --prune; record HEAD and origin/main; git status clean check. NOTE: this worktree may be
   shared with a concurrent GSS agent — if the checked-out branch is not main, STOP and work in an isolated
   git worktree at origin/main, pushing HEAD:main. Never commit onto another agent's branch.
2. gh pr list (open) — #63 PLANT-003 and #64 CO358-004 are protected; never touch their branches/paths.
3. Baseline: python3 scientific-library/phenotyping/validation/validate.py (must PASS); record counts.
4. Verify PACK-EXPAND-002 unused (grep). Direct commits to main, push after each crop. No branches/PRs.

SCOPE — expand exactly 4 packs from pack-verified sources only:
- sweetpotato (16 rec/4 traits; key descriptors, sha 89df4cf4… per SOURCE-FETCH-002.json)
- potato (16 rec/4 traits; key descriptors, sha fa60475b…)
- yam (16 rec/4 traits; Descriptors for Yam 1997, sha 020dda38…; genus scope Dioscorea spp. retained)
- cassava (25 rec/6 trait-concepts incl. HI v1+v2; key descriptors sha f93780e1… + Fukuda et al. 2010
  IITA pack source 02, sha 314c5aec…; HI derivation already exists — do not duplicate HI)
Re-fetch every source, recompute SHA-256, confirm MATCH with pack locator before encoding (STOP on that crop if not).
Full final URLs/SHAs in SOURCE-FETCH-002.json (cassava Fukuda: https://hdl.handle.net/10568/88053).

TARGETS (Lead-verified candidate lists in §2 of the plan file — re-verify each in source text before encoding;
drop anything the source does not support and document why):
- sweetpotato +12, potato +12, yam +12 (→16 traits each), with the potato stem-pigmentation v2-scale
  completion check described in the plan.
- cassava +10 Fukuda traits (→16 trait-concepts), PLUS specific-gravity set, starch set + derivation,
  and DM% v2 chain + derivation per plan §3 (verify SG fraction on printed p.12 first).

RECORD RULES:
- ID sequences CONTINUE (sweetpotato/potato/yam next …0017; cassava next …0022). Never reuse from-1 sequencing.
  Follow reports/pack-expansion-001/build_expand_001.py patterns (write build_expand_002.py analogously).
- local_code <slug>-<sourceyear> (yams/potato/sweetpotato 1997/2010; cassava Fukuda traits -fukuda2010);
  filenames records/<seq>-<slug>-<kind>.json; variables ref own trait/method/scale.
- Locators: exact descriptor number + printed page + source SHA. Procedures/states paraphrased only;
  source-silent sample sizes/instruments/timing declared per-study in assumptions. No invented scales.
- Scales: full allowed_values with meanings; numeric: unit+bounds as sourced. Grouped DUS-style classes
  stay grouped (none expected here except yam tuber-length/hill classes — encode as given).
- Append manifest + locks; report.json records_candidate = new total, coverage_domains updated,
  validation.notes appended (never rewrite history text beyond additive notes).
- ONTOLOGY-CROSSWALK.md additive appendix per pack: candidate variable-level CO references from local
  indexes (CO_331 sweetpotato, CO_330 potato, CO_343 yam, CO_334 cassava + snapshot-master-3678b89),
  dispositioned exact-candidate / related / mismatch / incompatible / none-found. No equivalence claims.
  Known traps: CO_331 skin/flesh-colour names may use different trait names — search synonyms;
  CO_343 cross-section search hits are tuber-flesh false positives; CO_334 leaf retention CO variable
  uses 1to7 grading vs Fukuda 1-5 — related, not exact.

DELIVERABLES:
- Expanded records in 4 packs (additive manifest/lock/report/crosswalk updates).
- reports/pack-expansion-002/: EXPANSION-BASELINE.json (before/after per crop), CROP-EXPANSION-REPORT.md
  (added traits+locators, dropped/deferred+reasons, gaps), VALIDATION-REPORT.md, HANDOFF.md, generator script.
- validation/test_pack_expand_002.py: counts (sweetpotato/potato/yam 64 rec/16 traits; cassava rec count per your
  §3 implementation — assert your computed total), ID continuity 1..N, v1 identity vs Wave-4 matrix (cassava v1
  subset incl. Batch-M v2 ids>16 must also be intact — assert no pre-existing file changed via locks),
  no duplicate local_codes, refs resolve, locators carry SHAs, SG derivation arithmetic evaluated
  (SG 1.10 -> DM 32.13, starch 16.91; missing/zero-denominator inputs -> not-computable policies),
  no approval fields, licence flags unchanged.

VALIDATION (run all, record actual output):
python3 scientific-library/phenotyping/validation/validate.py
python3 -m unittest discover -s scientific-library/phenotyping/validation
python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests
python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test_*.py'
Plus registry/sainfoin/cotton/wheat/maize/planteome suites. Check GitHub Actions on final SHA.

COMMITS: one per crop, direct to main (HEAD:main from your isolated worktree if needed), push without force
after validate.py + new tests pass and diff inspected; fetch origin/main before each commit.
Messages: "PACK-EXPAND-002 <crop>: +N traits (+derivations) candidate expansion".

HARD RULES: never modify existing records/locks entries (additive only; new lock entries appended);
never overwrite Wave-3/4/expansion-001 outputs; no reviewer/approval fields; no licence upgrades;
no invented scales/thresholds/formulas; yam stays Dioscorea spp. genus scope; ambiguous evidence -> documented gap, continue.

FINAL HANDOFF (reports/pack-expansion-002/HANDOFF.md + last message): start/final SHAs, commits by crop,
before/after counts, SHAs re-verified, SG fraction verification outcome, traits added/dropped, derivation test
values, crosswalk outcomes, test+CI results, gaps, next-wave recommendation (Cereals MVP: barley, oat, quinoa).
```

## 6. Roadmap governance (unchanged)

Waves: 1 Pulses (done) → **2 Roots & tubers (this mission)** → 3 Cereals MVP (barley, oat, quinoa;
barley descriptors are the corrected-handle set from PACK-HARDEN-002) → 4 Fruit & perennial →
5 Forage & industrial → 6 Specialized (sugar-kelp) → 7 Phase B thin packs (new retrieval) →
8 Phase B deep packs → 9 Phase C advanced traits. Human gates (scientist review, licensing, PR
merges) unchanged throughout.
