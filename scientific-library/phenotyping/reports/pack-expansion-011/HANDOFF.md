# PACK-EXPAND-011 handoff — barley full-manual completion

**Mission:** PACK-EXPAND-011 (queued completion from Wave 3: barley was
bounded at 9 traits because the key booklet carries no more state-bearing
descriptors; retrieve the full upstream IPGRI manual and encode further
characterization descriptors without duplication).
**Starting commit:** `7d5441f445e87fdc48d6d82b6989120c241ae886`.
**Final:** consolidation commit on top of `40de882` (see git log).
**Branch/worktree:** direct-to-`main`; validated push at the barley commit.

## Commits

- `40de882` barley: +7 traits from full IPGRI manual completion (+ Wave-3
  test era-scoping in same commit) — generator committed here
- Final consolidation: baseline/crop report + validation report + this
  handoff + `validation/test_pack_expand_011.py` (4 tests).

## What changed

Barley 36 → 64 records, 9 → 16 traits. New source 2 added:
*Descriptors for barley (Hordeum vulgare L.)* (IPGRI 1994, scanned,
CGSpace bitstream, SHA verified). New traits: growth habit 7.1.2,
days to flowering 7.2.2, spike density 7.2.4, spikelet groups per spike
7.2.5, glume colour 7.2.9, kernel plumpness % 7.3.2, 1000-kernel weight
7.3.6. Days-to-flowering resolves the pack's standing unresolved item
("heading-time descriptor is not in the key booklet") — removed from
report.json unresolved with the resolution noted; dryland origin rule
(first sufficient rain/irrigation) encoded as declared-origin requirement.
Key-booklet source re-verified (SHA MATCH); all 9 booklet traits untouched.

Deferred from the manual (see crop report): stem/auricle pigmentation,
photoperiod sensitivity, glume-and-glume-awn length, lemma type, awn
colour, pericarp colour, protein/lysine lab assays, test-weight sigma
groups (reference population undefined), and Chapters 9–10 generic 1–9
stress/organism lists (heading-only entries — recorded gaps, Phase C rule).

## Validation

See VALIDATION-REPORT.md (129 tests incl. 4 new; Wave-3 suite passes scoped;
validate.py PASS; KO 28, CO-ingestion 26, registry suites 53 OK; both source
SHAs recomputed MATCH). Approvals granted: 0.

## Program state / next recommendation

Queued completions remaining: banana full manual (Wave 4 bounded at 13
traits by its booklet), cassava–Fukuda 2010 (CGSpace access permitting),
little-millet 2021 paper re-retrieval. Recommend banana next, same
bounded pattern (retrieve upstream manual, +additions to 16, scope Wave-4
test in the same commit). Phase C residue (maize manuals, groundnut
incidence equation) remains retrieval-blocked.
