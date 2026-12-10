# BijMantra Phenotyping Overnight Handoff — Missions 018–033

**Repository:** denishdholaria/bijmantra-library · **Start main = End main:** `8259a47ceeddcd8b79dc4f41644a4c960d8be255` (tree `8ea01a34…`; planning baseline `9a0274c` + plan PR #35 only). **No merges into main, no tags (0 tags), no approvals. GSS and BTO untouched** (all PR scopes are phenotyping-only; BTO/GSS only executed read-only as regression evidence in M018).

## Mission status (16/16 attempted, each with draft PR targeting main)
| Mission | Status | PR | Head |
|---|---|---|---|
| 018 Post-merge integrity | CANDIDATE_READY→DRAFT_PR_OPEN | #36 | cc4aed1 |
| 019 Evidence/rights queue | BLOCKED_HUMAN_REVIEW | #37 | 5b726df |
| 020 Crosswalk | CANDIDATE_READY | #38 | a26df2f |
| 021 Baseline 0.1.0 proposal | BLOCKED_HUMAN_REVIEW (no release) | #39 | 00997db |
| 022 Foxtail millet pack (20 rec, 5 tuples) | CANDIDATE_READY | #40 | e266f48 |
| 023 Little millet pack (16 rec) | CANDIDATE_READY | #41 | 700b7f0 |
| 024 Barnyard millet genus pack (16 rec) | CANDIDATE_READY | #42 | 6a1c72c |
| 025 Kodo millet pack (16 rec) | CANDIDATE_READY | #43 | 1539c7d |
| 026 Proso millet pack (16 rec) | CANDIDATE_READY | #44 | 59d3193 |
| 027 Millet audit | BLOCKED_HUMAN_REVIEW | #45 | 5ba9675 |
| 028 Millet rehearsal / 0.2.0 proposal | CANDIDATE_READY (rehearsal discarded) | #46 | fa7a22b |
| 029 Soybean pack (16 rec) | CANDIDATE_READY | #47 | a350144 |
| 030 Sesame pack (16 rec) | CANDIDATE_READY | #48 | b84f9ce |
| 031 Indian mustard B. juncea pack (16 rec) | CANDIDATE_READY | #49 | ad710f0 |
| 032 Oilseed audit | BLOCKED_HUMAN_REVIEW | #50 | 614cf83 |
| 033 Oilseed rehearsal / 0.3.0 proposal | CANDIDATE_READY (rehearsal discarded) | #51 | bcb6354 |

URLs: https://github.com/denishdholaria/bijmantra-library/pull/<36…51>

## Validation actually executed (local, this session)
- M018 baseline on unmodified main: phenotyping `validate.py` PASS (10 packs), 30 unit tests OK, BTO-002 PASS, 64 BTO tests OK, new checker 0 defects (487 rec/112 src, locks 487/487, FM locks = M011 57/57 & M013 71/71). BTO benchmark reruns NOT_EXECUTED (recorded).
- Each new pack branch: `validate.py` PASS (11 packs) + guarded `--write-locks` once.
- M028 rehearsal (15 packs, 571 unique) PASS; M033 rehearsal (13 packs, 535 unique) PASS; both disposable trees discarded (hashes in reports).
- CI on PRs will re-run foundation-validation (now least-privilege + M018 checker step when #36 merges).

## Verified original sources actually read (access depth full_original unless noted)
1. Key descriptors for foxtail millet 2023 (ICAR-IIMR/NBPGR/ICRISAT/FAO-ITPGRFA, DOI 10.4060/cc7531en) — full PDF. + IBPGR 1985 Genesys transcription (contrast).
2. Vetriventhan et al. 2021, Crop Science (little millet, DOI 10.1002/csc2.20527) — full text §2.2.1.
3. IBPGR Echinochloa millet descriptors 1983 — full PDF text (4-taxon scope drove M024 decision).
4. IBPGR Kodo millet descriptors 1983 — scanned PDF pp.11–14 visually read.
5. IBPGR Descriptors for Panicum miliaceum & P. sumatrense 1985 — scanned pp.1,7–10 visually read.
6. IBPGR Descriptors for soyabean 1984 — scanned pp.28–33 visually read.
7. IPGRI Descriptors for sesame 2004 — full PDF (§§7.3.1, 7.5.2, 7.6.13, 8.1.2).
8. PPV&FRA DUS guideline Indian mustard/Karan rai — juncea+carinata char. table read (juncea-only pack built).

## Outstanding gates (real human decisions, exact scope)
1. **Rights steward:** 112 baseline sources unverified + new packs' figures/licences (foxtail CC BY-NC-SA verification, PPV&FRA reuse, IBPGR figures link-only).
2. **Specialists:** finger-millet pathologist (2012 methods, M019 P0) + nutrition analyst; millet reviewer (M027: foxtail heading/anthesis, barnyard taxonomy ruling); oilseed reviewers (M032: soybean R1/moisture, sesame dehiscence, Brassica juncea-only scope).
3. **Terminology curator:** alias/release table (M020 crosswalk is candidate-only; 0 same-construct asserted).
4. **Owner:** explicit merge/tag authorization per wave — none given or taken. Baselines 0.1.0/0.2.0/0.3.0 are proposals only.

## Collisions/failures
None. Preflight: 0 open PRs, no 018–033 branches existed. Two generator bugs caught by validator (tuple arity, missing research_purposes) and fixed before any commit. No FAILED_VALIDATION remains.

## Top 3 next owner actions
1. Rights-steward decisions on the 112+9 source files (link-only/quarantine defaults per M019).
2. Commission finger-millet pathology + millet taxonomy reviewers (blocks 0.2.0 wave).
3. Decide review/merge order for PRs #36–#51 (suggested: #36 → #37/#38 → #39 → crop packs → #45/#46 → oilseeds → #50/#51), keeping each wave's human gate.
