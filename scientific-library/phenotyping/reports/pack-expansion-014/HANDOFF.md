# PACK-EXPAND-014 handoff — little-millet retrieval closure + coverage audit

**Mission:** PACK-EXPAND-014 (closing mission: retry the little-millet 2021
paper retrieval that timed out in Wave 7, close its source SHA, then run a
programme-level coverage audit across all 45 packs to decide any Phase C-3).
**Starting commit:** `3a5836e1ff96e13c2479cca42bcac29d8199e1dc`.
**Final:** consolidation commit on top of this handoff's base pack changes
(see git log). **Branch:** direct-to-`main`.

## Commits

- Pack closure commit: little-millet source 1 SHA-256 + retrieval notes
  (source metadata + pack report notes only; zero trait records changed),
  audit generator + COVERAGE-AUDIT-014.json, this handoff/validation/
  retrieval reports, `validation/test_pack_expand_014.py` (3 tests).

## Little-millet outcome

Retrieval **succeeded** on first attempt (HTTP 200, 1,944,191 bytes, ~2 s;
earlier Wave-7 timeouts did not recur; oar7 alternate host 403, unused).
SHA-256 `4677c8c379512453a92743b3e8fab5fba38deef19c8198a8b4a06011c34fb71b`
now recorded in source 1 (`sha256` field + locator). §2.2.1 re-read and
verified against packed 2021 locators; day-zero/height-endpoint/moisture
caveats confirmed still unstated in the paper — pack unresolved items
correctly retained. No new traits added (pack already at 16 slugs; paper's
extra traits are 2021-basis duplicates of 1985 concepts or lab nutrient
assays — recorded in RETRIEVAL-REPORT.md for any reviewer-scoped follow-up).

## Coverage audit headline

42/45 packs at ≥16 distinct trait slugs. Below: common-bean (12), cowpea
(14), faba-bean (15) — Wave-1 key-booklet bounds; each has an upstream full
descriptor manual (same completion pattern as barley/banana/cassava in
Waves 11–13) if the owner wants strict 16 everywhere. Heuristic domain gaps
(indicative): POST 3/45, NUT 4, BIO 4, ABI 9, BIOt 10, PHY 11 — mostly
scale-less descriptor listings (recorded gaps) or retrieval-blocked manuals
(maize) / lab assays (deferred), not oversights.

## Validation

See VALIDATION-REPORT.md (140 tests incl. 3 new; validate.py PASS; KO 28,
CO-ingestion 26, registry suites 53 OK; little records byte-unchanged;
coverage audit test-recomputed against live manifests). Approvals: 0.

## Programme state / recommendation

PACK-EXPAND Waves 1–10 + queued completions 11–13 + this closing mission
complete the expansion programme as designed: every pack ≥12 slugs, 42/45
at ≥16, all sources SHA-verified except where explicitly recorded
(CGSpace-limited Fukuda file verified via identical CassavaBase copy;
maize CIMMYT manuals bot-walled; groundnut incidence equation image-only).
Remaining human gates are unchanged: independent scientist review,
licensing rulings, and any Phase C-3 scope decision (suggested order if
pursued: cowpea/common-bean/faba-bean full-manual completions to strict 16,
then maize retrieval, then nutrient/postharvest protocol missions).
