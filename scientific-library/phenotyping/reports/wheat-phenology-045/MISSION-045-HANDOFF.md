# Mission 045 — Handoff: wheat phenology scientific corrections (candidate)

## Required final scientific answer

**Are the existing wheat heading and anthesis definitions sufficiently precise to support reliable
phenotyping, and exactly what changes are justified by original scientific evidence?**

**No — not as written, but the core events are source-supported.** Direct inspection of the originals
(CIMMYT *Physiological Breeding II* Ch.14, printed pp.72–77; UPOV TG/3/12 Rev. §8.3, printed p.22)
shows:

1. The v1 plot-event concepts themselves are correct: CIMMYT defines the GS55 heading date as
   half-emerged spikes on 50% of stems (p.74) and the GS61 beginning-of-anthesis date as ≥1 extruded
   anther on 50% of spikes (p.74). The often-suspected “GS61 50% rule” is **not** invented — it is
   CIMMYT’s plot-assignment operationalisation (general rule p.73).
2. What v1 got wrong was precision, not biology: it never separated the **individual-shoot Zadoks
   descriptor** (½ head emerged; start of flowering) from the **plot-assigned 50% date**, never stated
   the GS59/GS65 distinctions in the trait, omitted CIMMYT’s sampling alternatives (same-observer
   whole-plot or 50/100 culms) and 2–3-day visit rhythm, omitted the DAE offset convention
   (1 DAE = emergence day), omitted anthesis mid-spike-floret origin and drought/heat exceptions,
   and used one generic locator for all 15 records. UPOV’s GS60 (not GS61) for beginning of
   anthesis was unflagged — a genuine cross-authority code conflict.
3. Exactly justified changes (10 additive v2 records, same stable identities, `predecessor` → v1):
   heading 001–005 and anthesis 006–010 clarified per CIMMYT pp.72–74,76–77 with UPOV §8.3
   corroboration for individual descriptors. Maturity 011–015 semantics were already
   source-consistent (yellow-peduncle proxy, p.75) → `clarify_with_original_evidence`, **no v2**.
   GS59, GS65 and individual-shoot stage concepts are different concepts → **not created**,
   recorded as `requires_expert_review` proposals. Sterile/spikeless eligibility, missed visits,
   scorer agreement and application DAE offset remain `unresolved` — visibly unknown.

## Numbers

| Item | Count |
|---|---|
| Scientific records assessed (heading+anthesis+maturity families) | 15 |
| Corrections justified by original evidence (`verified_original`, CIMMYT directly inspected) | 10 records → proposed as v2 |
| Proposed revisions prepared (additive, in-pack, locked) | 10 (001–010 v2) |
| Blocked by missing evidence (no v2 possible/allowed) | 0 of the 10; Zadoks-1974 original + CO frozen terms unresolved (secondary only) |
| Requiring human review | 5 maturity records (clarify-only) + 3 new-concept proposals + packet Q1–Q7 (GS60/GS61 ruling first) |
| retain_unchanged semantics | 5 (maturity family) |
| reviewed_equivalent comparabilities | 0 |
| Corpus after mission | 629 indexed records (619 + 10 v2), 18 packs |

Completeness (Mission-037 tool baseline → Mission-045 source-checked, 16 fields):
heading 0.6364 (tool artefact) → 14 present / 1 unresolved (eligibility) / 1 ambiguous (interval censoring);
anthesis 0.6364 → 14 / 1 / 1; maturity 0.70 → 13 / 1 / 2 (retained v1). See `MEASUREMENT-COMPLETENESS.json`.

## Integration / audit trail

- Branch: `research/wheat-phenology-scientific-corrections-045` · Base: `main` @ `e10f45d…`
  (PRs #53/#54/#55 discovered **merged** during preflight, superseding the mission brief’s snapshot;
  Mission 045 verified unused/unreserved, no open PRs, no competing branch).
- Touched: wheat pack `manifest.json`/`report.json`/`record-locks.sha256.json` (additive only),
  10 new `-v2` record files, this report directory (8 deliverables + `build_045.py`), and
  `validation/test_wheat_phenology_045.py`. **No v1 record byte changed; original 30 lock entries unchanged**
  (git-verified in tests).
- Validation: `validate.py` PASS (18 packs); validation suite **40 OK**; knowledge-operations suite **28 OK**.
- PR: draft PR against `main` (link in final handoff message). **No merge, tag, approval or production
  integration performed or claimed.** Candidate statuses and source-rights flags unchanged.
- Outstanding source-rights questions: CIMMYT + UPOV item-level reuse (packet Q7); both remain
  `unverified`/`redistribution_allowed=false`.

## Recommendation for Mission 046

Do **not** bulk-rewrite other crops. Pick the next single family with the same method
(one concept family, originals inspected, additive v2 or explicit unresolved package) — the natural
candidate is the cotton 50%-plants-first-open-boll split already queued in Missions 005B/019 (R4),
where the same individual-vs-population-threshold defect pattern was documented.
In parallel, a qualified reviewer should rule on packet Q1 (GS60/GS61) before any GS59/GS65
family is commissioned under Q4.
