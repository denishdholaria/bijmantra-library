# CO358-002 — Cotton scientific reconciliation and review queue

**Date:** 2026-12-11. **Status:** research findings only. **No approval, term promotion, crop-pack rewrite, production import or source-licence decision.**

## Method and scope

- Compared all **19 candidate traits** and **9 complete candidate observation variables** in `phenotyping/crops/cotton/0.1.0/` with the pinned user-uploaded `CO_358.xlsx` index from CO358-001.
- Retained issuer identifiers, original variable status and the source's trait–method–scale relationships. A semantic candidate is **not** an accepted identity mapping.
- Used original uploaded workbook fields for the crucial method comparisons and consulted a small set of live [Crop Ontology](https://cropontology.org/) term pages. The web pages are mutable, not an immutable release.
- Machine-readable per-record findings, evidence links, and explicit unresolved blockers are in [candidate-reconciliation.json](candidate-reconciliation.json). A reproducible [validator](validate_reconciliation.py) checks the proposals against the source index and local candidate pack.

## Outcome (not approvals)

| Local review scope | Existing source reference only | Related, requires method review | Explicitly not equivalent | No supported counterpart |
| --- | ---: | ---: | ---: | ---: |
| 19 cotton trait candidates | 3 | 10 | 5 | 1 |
| 9 complete observation-variable candidates | 0 | 4 | 4 | 1 |
| **Total** | **3** | **14** | **9** | **2** |

**There are zero accepted exact equivalence mappings.** Existing source references on local `fibre-bundle-strength`, `lint-yield` and `seed-yield` remain trait-level external identifiers only; no exact source variable mapping has been accepted.

## Highest-priority scientific blockers

1. **Fuzzy versus delinted seed index.** Source trait `CO_358:0000042` defines mass of **100 fuzzy seeds** (variable `CO_358:0001333`). BijMantra local `hundred-delinted-seed-mass` and `india-hundred-seed-mass-variable` explicitly specify **delinted** seeds. These are **not equivalent**; no automatic correction or conversion is authorized.
2. **UPOV lint-content sampling versus ontology.** Source `CO_358:0001078` measures lint percent from a **25-boll** sample. Local `upov-lint-content-variable` relies on the UPOV examination's **500 g raw-cotton** sample per replicate. Similar output units (percent) do not make sampling procedures equal. The broad lint-proportion trait may be related.
3. **Counting, visual rating, categorical habit, and elapsed days.** `CO_358:0000130` visually rates boll opening near defoliation. Local sampled boll-count fractions and Indian semi-open/open visual ordinal scoring do not have equivalent numerator/denominator or coding. `CO_358:0000008` captures **days** to 50% boll opening, not merely the plot milestone at a particular observation.
4. **Fibre tests.** Source `CO_358:0001162` uses upper-half-mean length in inches; local classing variable uses hundredths of inches. `CO_358:0001230` (2.5% span length), `CO_358:0001156` (T1 bundle strength), and `CO_358:0001242` (micronaire) require named instrument, jaw/conditioning, mode, sample preparation and measurement protocol review; simple unit matches are insufficient.
5. **Phenology.** Source `CO_358:0000518` means **days to** 50% flowering, whereas local `half-plants-flowering` records an **event** when half of plants flower. An elapsed-time origin is required for the former.
6. **Seed cotton per boll.** Source `CO_358:0001144` uses a 25-boll computational sampling basis. Local `seed-cotton-boll-weight` has no validated matching sampling protocol. Treat as a related trait only.
7. **Plant height, leaf shape, trash, fibre maturity and uniformity.** The ontology provides plausible references, but maturity stage, anatomical landmarks, visual scoring, instrument calibration, scale definitions and sample prep are not yet demonstrated equivalent.

## Source-status triage

`variables.tsv.gz` retains each of the 561 original IDs and status strings; the validator checks the full distribution:

| Source variable status | Count | Permitted disposition |
| --- | ---: | --- |
| Obsolete | 282 | Historical reference; never new default |
| Unspecified | 224 | Unknown, queue for source review |
| `Standard for ...` context-specific wording | 55 | Priority review; **not** globally approved |
 
The 55 source-context claims break down as: NCVT 20; RBTN 8; NCVT+RBTN 7; Cotton 6; CN 5; NCGC 4; NCVT+RBTN+NCGC 2; RBTN+UZ 1; UZ 1; UZ germplasm 1. Source abbreviations are preserved verbatim, **not interpreted as official general-purpose standard designations**.

The user workbook's `Date` and `Variable Xref` columns are unpopulated. Live Crop Ontology term pages for `CO_358:0001144` and `CO_358:0000345` expose specific source dates (2021-08-30 and 2019-05-20, respectively) but render `variable_status` as the literal placeholder `['Variable status']`. **Do not use the web page to independently verify status**. Exact workbook release and legally distributable frozen snapshot remain unverified.

## Primary term evidence links

- [Seed cotton weight per boll, variable CO_358:0001144](https://cropontology.org/term/CO_358:0001144)
- [Obsolete fruiting-type variable CO_358:0000345](https://cropontology.org/term/CO_358:0000345)
- [Fibre strength trait CO_358:0000015](https://cropontology.org/term/CO_358:0000015)
- [Lint yield trait CO_358:0000025](https://cropontology.org/term/CO_358:0000025)
- [Seed yield trait CO_358:0000541](https://cropontology.org/term/CO_358:0000541)
- Individual additional term links are in the machine-readable review and can be checked by domain reviewers. The uploaded workbook is the pinned basis for counts and method details; term pages provide contextual corroboration, not release equivalence.

## Human review sequence

1. **Terminology curator:** confirm source IDs and terms against a frozen issuer release, version the crosswalk and confirm the relationship type for each candidate.
2. **Cotton scientist:** evaluate the 9 variable-level proposals first, including sampling units, tissue preparation, growth stage, protocol, instrument, and scale; refuse semantic equivalence when blockers remain.
3. **Rights reviewer:** establish provenance and permissions for the original 143,123-byte workbook and any subsequent terms/definitions copied.
4. **Publication steward:** following independent signoffs, publish only approved, version-pinned mappings using established library release governance.

**No reviewer sign-off is inferred by this mission.** Merge of this *research* material, if authorized later, must not change the status of any scientific record.
