# Mission 021 — Candidate Research Baseline 0.1.0 Preparation (Proposal Only)

> **Research candidates; not approved scientific standards; no production ingestion.**

- **Status:** `BLOCKED_HUMAN_REVIEW` — reproducible **proposal** complete; release gate open. **No tag/release created.**
- **Branch:** `research/phenotyping-candidate-baseline-021` · **Frozen input:** main `8259a47…`, tree `8ea01a34…`
- Proposal: `CANDIDATE-BASELINE-PROPOSAL.json` (`build_baseline.py`, read-only builder).

## Frozen snapshot
10 packs · 487 records · 112 sources · 487 record-locks, each pack with manifest SHA-256 in the proposal (e.g. finger-millet `502d51ef…`, rice `9d71f28c…`). Validators re-executed on this branch: `validate.py` PASS, 30 unit tests OK.

## Inclusion matrix (dispositions, NOT status promotions)
| Dimension | State for all 10 packs |
|---|---|
| admitted-to-repository | **true** (merged history fact) |
| rights-reviewed | **false** — 112/112 sources `unverified`/no redistribution (M019) |
| scientifically-reviewed | **false** — 15 not-requested + 2 blocked (M019) |
| unresolved | **true** (M019 risks R1–R7) |
| quarantine-recommended | figures/diagrams + any reproduced scoring tables only — exact-item, link-only replacement proposed; **nothing deleted** |

## Reproduction & rollback
Reproduce: checkout `8259a47…`, install pinned requirements, run `validate.py` + unit tests (commands in proposal JSON). Rollback: none needed — no baseline/tag exists; abandon by closing the draft PR. Future corrections require new `(id, version)` + independent review; locked content is never edited in place.

## Owner decision packet (top decisions, exact scope)
1. **Rights steward:** item decisions for 112 sources (grant / link-only / quarantine) — blocks any external publication.
2. **Terminology curator:** alias/release table for external IDs (M020 crosswalk is candidate-only until then).
3. **Specialists:** finger-millet pathologist (2012 methods) + nutrition analyst first (P0 items), then per-crop reviewers.
4. **Owner:** explicit authorization required before any tag/release/baseline 0.2.0–0.3.0 naming becomes official.

**Acceptance:** independently inspectable candidate-baseline proposal exists with frozen hashes and re-run validation; human gates labelled open; **no release**.
