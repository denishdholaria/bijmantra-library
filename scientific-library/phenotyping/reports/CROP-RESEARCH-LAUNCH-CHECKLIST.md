# Mission 002 — Cotton research launch checklist

**Launch scope:** phenology, flowering and boll development, boll opening, maturity, yield components and fibre-quality measurement; prioritize a narrow evidence-led slice, not total crop-ontology harvesting.

## Before research

- [ ] Review the final Mission 001B pull-request diff and green workflow; pin the foundation commit and schema version 0.1.0.
- [ ] Choose dedicated branch research/cotton-002 and a globally unique crop pack ID and semantic version, without touching the shared foundation in parallel.
- [ ] Fix taxonomy and production scope (e.g., Gossypium hirsutum) and geographical/experimental conditions; do not silently generalize to all cotton species.
- [ ] Inventory original CottonGen catalogue entries, Crop Ontology terms, ICAR Central Institute for Cotton Research methods and original cotton publications; retain edition and original identifier where verified.
- [ ] Document exact source URL/locator, publisher, publication/release, accessed date and rights evidence; do not reproduce unlicensed tables or images.
- [ ] Investigate denominator cohort, initial tagged plants, mature/open definition, dropped bolls, replicate design, stage, timing and measurement scales before defining boll-opening percentage.
- [ ] Mark uncertainty as an explicit research gap rather than manufacturing a plausible answer.

## Candidate pack acceptance

- [ ] Place one manifest, individual record/source files, report and README under scientific-library/phenotyping/crops/cotton/VERSION/.
- [ ] Enumerate all record_files, source_files, report_file and any optional workflow_files in manifest.json; no unlisted JSON.
- [ ] Keep all pack and record status candidate or in_review without approval or claimed completed review.
- [ ] Keep separate immutable trait, method, scale and variable records with version-pinned references; document sample unit, anatomical context, stage, conditions, units and missing/zero policies where relevant.
- [ ] Record any dependency using exact pack ID, version and SHA-256 of its manifest; reuse shared concepts rather than duplicating them.
- [ ] Generate initial record-locks.sha256.json ONCE with the --write-locks option in validation/crop_packs.py, never overwriting existing locks silently.
- [ ] Run python scientific-library/phenotyping/validation/validate.py and python -m unittest discover -s scientific-library/phenotyping/validation -p test_*.py -v.
- [ ] Produce an evidence matrix with primary sources, source licenses, verified original identifiers, coverage, gaps, conflicts and sampling-method uncertainty.
- [ ] Open draft pull request and STOP for scientific, legal and principal architectural review; do not merge or publish.

## Research quality rubric

Score each independent axis 0 to 3: scientific correctness, completeness, evidence traceability, reproducibility of methods, semantic integrity, and rights compliance. Score 0 means missing, 1 weak, 2 substantially evidenced with explicit gaps, and 3 independently checkable. Any unverified rights or misleading source claim blocks publication regardless of aggregate score; candidate trait count is not a quality measure.

## Independent launch decision

After engineering review and workflow success, independent **candidate research** may proceed. Scientific publication remains blocked until real authorized approvals and accepted source-ID/mapping policy.
