# Mission 046 — Reviewer decision packet (maize reproductive phenology)

For a qualified maize phenology / breeding-methodology reviewer. **No ruling is assumed; v2 candidates
are not approved until Q1–Q4 are answered.** Records stay `candidate` with no `review` block.

| # | Question | Why it blocks | Evidence/options needed |
|---|---|---|---|
| Q1 | **Day-zero convention:** planting day = day 0 or day 1 in intended consumers/studies? Manuals (drought p.18, heat p.13) only say “days after planting date… how many days it took”. | Every stored day value and ASI comparability across studies. | Ruling + declaration template. Mission 046 retains v1 minimum 0 and requires declaration; no offset silently changed. |
| Q2 | **Silking ear population & barren policy:** which ear(s) are scored, and are barren/missing-ear/never-silking plants inside the 50% denominator or excluded/censored? | Manuals silent; changes silking date and ASI. v1 “uppermost ear” was unsupported and removed. | Protocol ruling or per-trial specification. |
| Q3 | **Censoring policy:** when a plot never reaches 50% (or monitoring ends), is ASI simply not-computable (Mission 046 policy), and are interval-censored bounds acceptable reporting? | Manuals prescribe daily monitoring “until all entries complete” but no missing-data model. | Methodologist ruling; bounds are labelled derived policy, not manual procedure. |
| Q4 | **Observation clock & whorl flagging:** required visit time-of-day and flagging of manually opened whorls / heat-sterile tassels? | Anther extrusion detection varies by time/stress; manuals silent on clock. | Study-protocol ruling. |
| Q5 | **GDD vs calendar days:** should a parallel GDD-denominated anthesis/silking/ASI family be commissioned (manuals offer GDD if Tmax/Tmin recorded from planting)? | GDD and calendar-day values are different scales; mixing breaks ASI inputs. | Commission/defer. Mission 046 created none. |
| Q6 | **ASI interpretation limits:** confirm ASI reported only as synchrony, with kernel-set/tolerance claims requiring separate traits (Frontiers 2012 associations are literature context). | Prevents tolerance-by-ASI shortcut. | Terminology sign-off on v2 trait wording. |
| Q7 | **Rights:** item-level reuse decisions for the two CIMMYT manuals + Frontiers article. | Currently `unverified`/no redistribution for all pack sources. | Rights steward per Mission 016 workflow. |

Sign-off, when given, records reviewer, date, record (id+version) scope and per-question ruling —
to be added in a future reviewed version via the schema `review` block, never retro-fitted by an agent.
