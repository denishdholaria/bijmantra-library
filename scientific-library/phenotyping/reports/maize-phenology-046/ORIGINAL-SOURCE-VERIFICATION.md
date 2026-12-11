# Mission 046 — Original-source verification (maize anthesis, silking, ASI)

- **Status:** candidate research; no scientific/rights/production approval claimed.
- **Base:** `main` @ `e10f45d48fc32f9d3f7d4f99fb5ded457aa3be81` (PR #56 wheat-045 still open draft at inspection; Mission 046 verified unused; open PRs #57/#58 are separate scopes).
- **Access date:** 2026-12-11. Short paraphrases only; no figures/extensive text reproduced. Access ≠ redistribution permission; pack sources stay `licence_status=unverified`, `redistribution_allowed=false` (test-enforced).

## Sources directly inspected

| Pack source | Edition | Locator | SHA-256 of retrieved file | Class |
|---|---|---|---|---|
| S01 drought manual | Zaman-Allah et al. 2016, CIMMYT *Phenotyping for Abiotic Stress Tolerance in Maize — Drought Stress* | Trait 1 (50% anthesis/silking) printed p.18 (PDF p.24); Trait 2 ASI printed pp.18–19 (PDF pp.24–25, formula p.19) | `8c57d6525792bd55b202beaeef0334201e76d739d5a5f4de8cb63729d0cf895d` | `verified_original` |
| S02 heat manual | Zaidi et al. 2016, CIMMYT *…Heat Stress* | Trait 1 printed p.13 (PDF p.19); Trait 2 ASI printed pp.13–14 (PDF pp.19–20, formula p.14) | `b4aae2e3fb6996e568ae46eba44e23b294d683476c85889a1a029c49c06997d8` | `verified_original` |
| S03 Frontiers review | *Phenotyping maize for adaptation to drought*, Front. Physiol. 2012, 3:305 | ASI interpretive sections (ASI–yield/kernel-set literature discussion) | HTML retrieved 2026-12-11 | `verified_original` for interpretation only — **not** a field-procedure authority |

The two manuals state the flowering procedure in materially identical words; no conflict between them was found.
Retrieval note: the pack’s `/bitstreams/…/download` URLs now return a bot-check page; the repository
`/server/api/core/bitstreams/…/content` endpoint for the same bitstream IDs returned the PDFs above.

## What the manuals explicitly state (paraphrased)

1. **When:** monitor `daily` from first tassel emergence until all trial entries have completed anthesis and
   silking (~1 week if maturity-grouped; longer for highly susceptible entries whose silking is stress-delayed).
2. **Basis:** plot basis, **not just a few plants** in the plot.
3. **Anthesis event:** date at least half the plants extruded the **first anther** (“pollen shedding begins”)
   = 50% anthesis. Rare exception: shedding may start with tassel inside the leaf whorl — whorl may be opened
   manually (so tassel-emergence ≠ anthesis is presupposed by the text).
4. **Silking event:** date the **first silk is visible** on at least half the plants = 50% silking.
   No ear is specified; no barren/missing-ear rule is given.
5. **Conversion:** dates are converted to **days after planting date** (“how many days it took”); both traits
   may alternatively be expressed in **GDD** if daily Tmax/Tmin are recorded from planting day.
   **Neither manual states whether planting day is day 0 or day 1, nor a time-of-day for visits.**
6. **ASI:** `ASI = SD − AD`; synchrony indicator; optimal ≈2–3 days, stress prolongs mainly via silking delay;
   select <5 days in the manuals’ context; mostly positive (protandrous), **may be negative** (protogyny).

## Frontiers 2012 (interpretation, not procedure)

Reviews literature associating ASI with kernel set/yield under drought and discusses silk-emergence spread and
source–sink relations. It supports treating ASI as a context-dependent synchrony indicator whose links to
kernel set, fertility or tolerance need independent evidence — it does **not** define the 50%/daily/DAP
procedure and is never cited in v2 as procedure authority.

## Answers to Mission 046 §5–§8 questions

- **First anther?** Yes — ≥1 extruded (first) anther per plant triggers that plant’s positive count.
- **Tassel emergence vs shedding distinct?** Yes, explicitly (monitoring start ≠ event; whorl exception).
- **Denominator?** All plot plants on a plot basis (“not just a few plants”); no prescribed subsample size.
  Eligibility details (border, missing, sterile/aborted) are **not** specified → per-study.
- **Daily?** Yes, both manuals. **Starts at first tassel?** Yes. **Time of day?** Unstated → unresolved.
- **Plot threshold vs individual date?** The manuals define only the plot ≥50% date; v1 correctly used it,
  v2 now labels the levels explicitly.
- **Silking ear/barren?** Unspecified in both manuals. v1’s “uppermost reproductive ears” anatomy is
  **unsupported** and is removed in v2; barren/missing-ear/never-silk handling stays per-study unresolved.
- **Heat/drought validity?** Manuals warn stress delays silking (susceptible entries) and describe whorl
  cases; visual detection validity itself (e.g. heat-sterile tassels in heat manual trait on tassel sterility)
  is a study-level flag, not a conversion rule.
- **Day origin?** Ambiguous in both manuals (see above) → §8 instruction followed: v1 domain (minimum 0)
  retained in v2 with recorded ambiguity; no wheat DAE convention imported; ASI offset cancels only under
  identical conventions (enforced in derivation gates/tests).
- **Censoring?** Manuals say monitor until all entries complete; they give no censoring model. “Missing/
  censored → not computable; interval-censored → bounds” in v2/derivation is labelled Mission 046 analytical
  policy (derived), consistent with the v1 derivation’s existing `missing_policy`/`zero_policy`.
