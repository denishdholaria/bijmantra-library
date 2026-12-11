# Mission 045 — Reviewer decision packet (wheat phenology)

Exact questions for a qualified wheat phenology / crop-terminology reviewer.
**No answer is assumed; v2 candidates must not be treated as approved until Q1–Q4 are ruled on.**
Candidate status is preserved in every record (`status=candidate`, no `review` block).

| # | Question | Why it blocks approval | Options / evidence needed |
|---|---|---|---|
| Q1 | **GS60 vs GS61 numbering:** UPOV TG/3/12 Rev. §8.3 (p.22) lists beginning of anthesis at GS60; CIMMYT Table 14.1 (p.76) and Zadoks table list GS61 “start of flowering”. Is the pack’s GS61 label acceptable if flagged as CIMMYT usage, or must records be dual-coded GS60/GS61? | Same words, different codes across authorities; silent use of either misleads data exchange. | Ruling + preferred citation form. Mission 045 flags the conflict in v2 but does not choose for UPOV contexts. |
| Q2 | **Eligible denominator:** Are sterile, spikeless, damaged or very late culms/spikes inside the 50% denominator for heading/anthesis? CIMMYT is silent. | Changes event dates; v1/v2 both leave this per-study. | Study-protocol ruling or per-trial specification template. |
| Q3 | **DAE offset in applications:** CIMMYT p.73 defines 1 DAE = emergence day. Do downstream consumers (AuMatiKaya etc.) use 0-based DAE? | Off-by-one in every stored value if mixed. | Confirmation of consumer convention; v2 records require the offset to be stated, values unchanged. |
| Q4 | **GS59/GS65 families:** Should the pack commission full GS59 “full heading” and GS65 mid-anthesis variable families (different concepts, not corrections)? | They are the most likely conflation partners for GS55/GS61 users. | Commission / defer decision. Mission 045 deliberately created no such records. |
| Q5 | **Drought/heat exceptions:** For anthesis-in-boot (drought) and non-extrusion (heat), is flag-and-retrospective-dating the required handling, and should such plots be excluded from GS61 event-date reporting? | CIMMYT troubleshooting (pp.72,77) describes the phenomenon, not an exclusion rule. | Protocol ruling. |
| Q6 | **Crop Ontology heading/anthesis terms:** Provide verified CO_321 trait/method/scale/variable IDs from a frozen release if a mapping is wanted. | Live portal not reconciled in Mission 004 or 045; invented IDs forbidden. | Frozen-release IDs with release identifier, or “no mapping” ruling. |
| Q7 | **Rights:** Item-level reuse decision for CIMMYT manual text/figures and UPOV document (currently `unverified`/`false` x8 sources in pack). | Blocks any redistribution beyond short paraphrase/link. | Rights steward decision per source, per Mission 016 workflow. |

Reviewer sign-off, when given, must record: reviewer name/role, date, records (id+version) covered,
and per-question ruling — to be added via the schema `review` block in a future reviewed version,
never retro-fitted to v1/v2 candidate files by an agent.
