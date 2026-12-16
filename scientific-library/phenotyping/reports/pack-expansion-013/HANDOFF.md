# PACK-EXPAND-013 handoff — cassava Fukuda completion

**Mission:** PACK-EXPAND-013 (queued completion from Wave 2: cassava bounded
at 10 distinct slugs because Fukuda et al. 2010 could not be re-fetched;
retry retrieval and complete the pack from the descriptor book).
**Starting commit:** `38153b6b1757af4f9bb68ab20fd8336aa8e65f85`.
**Final:** consolidation commit on top of `dce2614` (see git log).
**Branch/worktree:** direct-to-`main`; validated push at the cassava commit.

## Retrieval outcome

CGSpace 10568/88053 remains **Limited Access** (verified 2026-12-16: API
exposes no ORIGINAL bundle; landing page embargoed). The identical PDF is
openly hosted by CassavaBase and its SHA-256 matches the pack's existing
Fukuda locators byte-for-byte, confirming same file instance. This wave
read that open copy directly (text layer; printed pp. 2, 6, 8, 9, 16 cited).
Route disclosed in every new locator. No new pack source added — source 2
already registers this publication. Rights remain unverified/false
(CassavaBase hosting does not change licence status).

## Commits

- `dce2614` cassava: +6 traits from Fukuda completion (+ Wave-2 test era
  scoping in same commit) — generator committed here
- Final consolidation: baseline/crop report + validation report + this
  handoff + `validation/test_pack_expand_013.py` (4 tests).

## What changed

Cassava 51 → 75 records, 10 → 16 distinct trait slugs (18 trait records
incl. v2 dry-matter/HI chains). New traits (all Fukuda descriptors):
petiole colour #5, central leaflet shape #4, stem growth habit #22,
storage roots per plant grouped #34, root shape #38, postharvest
deterioration (descriptor 50 annex protocol — new postharvest domain).
Key-booklet source re-verified SHA MATCH; all pre-existing records untouched.
Deferred with reasons in crop report (incl. root taste — raw-root tasting
deferred on safety/consent grounds; cyanogenic picric-acid assay deferred
as lab/chemical protocol; ~25 further descriptors by the 16-slug cap).

## Validation

See VALIDATION-REPORT.md (137 tests incl. 4 new; Wave-2 suite passes scoped;
validate.py PASS; KO 28, CO-ingestion 26, registry suites 53 OK; both SHAs
MATCH). Approvals granted: 0.

## Program state / next recommendation

All PACK-EXPAND waves 1–10 and queued completions 11–13 (barley, banana,
cassava) complete: every pack now stands at 16+ distinct trait slugs except
packs whose source descriptor lists genuinely bound lower (none known after
these completions). Remaining item: little-millet 2021 paper retrieval retry
(source re-verification only — pack already at 16 traits from the 1985 list;
a successful re-fetch would close its documented download gap and could
support an optional 2021-basis trait swap review, not new count). Recommend
that as a small closing mission, then a programme-level coverage audit
(domain gaps across all 45 packs) to decide any Phase C-3.
