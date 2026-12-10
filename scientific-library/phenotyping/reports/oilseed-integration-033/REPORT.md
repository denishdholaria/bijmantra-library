# Mission 033 — Oilseed Integration Rehearsal & Candidate Baseline 0.3.0 Proposal

- **Status:** `CANDIDATE_READY` (rehearsal evidence only — **no merge/tag/release/approval**)
- **Branch:** `research/oilseed-integration-readiness-033` · **Base:** `8259a47…`

## Disposable rehearsal (discarded)
Sequential `--no-ff` merges into `origin/main` worktree, no conflicts: soybean `a35014467d33e9b5462e618e027f5bd0c2371651` → sesame `b84f9ce797a7b5374a1dc8c96b6bc7b3ed55acf6` → Indian mustard `ad710f021992914f8119dd20ffbc75645a1d6822`.
Disposable HEAD `73908714f3b2016608d0c0a99931750da39ccc05`, tree `a3fd86c914da5079c232ed5286c03834896886d7` (**discarded, not pushed**).

Combined tree: validator **PASS (13 packs)**, 30 unit tests **OK**, 535 records / 535 unique `(id,version)` (487 baseline + 48 oilseed). Groundnut (existing, 35) included from main unchanged.

## Candidate Baseline 0.3.0 proposal (not published)
Wave admission pending M032 human review + rights: soybean (16), sesame (16), Indian mustard B. juncea (16). Cumulative programme if 0.1.0+0.2.0+0.3.0 all accepted by owner: 18 packs / 619 records — **proposal arithmetic only**, each wave gated separately.

**Gate:** BLOCKED_HUMAN_REVIEW for actual merges/tags. Reproduce: merge the 3 heads above in order onto `8259a47…`, run validator + unit tests.
