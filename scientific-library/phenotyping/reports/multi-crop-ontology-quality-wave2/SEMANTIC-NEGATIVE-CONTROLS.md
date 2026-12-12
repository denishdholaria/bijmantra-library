# Wave 2 semantic negative controls — correction

**Status:** source-evidence-based rejection of unsafe lexical matches. Not an independent scientific review or a release approval.

An inspection of Wave 2's 48 proposed source-to-local comparisons exposed **17 demonstrably different measurands** that had been given positive or ambiguous automated labels, including one originally marked `candidate_equivalent_pending_review`.

Examples:
- Groundnut 100-seed mass (grams per 100 kernels) versus sound-mature seed proportion (percentage).
- Groundnut plant spread (distance) versus bruchid insect damage.
- Soybean seed mass versus seed moisture; flowering, height, and stem habit versus anthracnose.
- Sorghum soluble-solids concentration versus rust incidence; seed mass versus grain moisture.
- Pearl millet harvest index (ratio) versus harvest date; morphological spike density versus maturity date.
- Rice brown-kernel length versus protein content; chalkiness versus milling recovery.

Source pairs remain in the 48-item research set, but their proposed verdict is now `explicitly_incompatible`, each with an exact original identifier and falsification rationale. The exclusions are implemented in `scientific_exclusions.py`; the generic deep-reconciliation generator applies them before lexical heuristics.

The ranking algorithm now assigns a **hard P3 priority ceiling** to explicitly incompatible and cross-taxon matches regardless of lexical score. The local `Brassica napus` versus `Brassica juncea` safeguard is retained.

## Updated automated proposals

- **5** candidate-equivalent-pending-review
- **15** related concepts
- **6** scale mismatches
- **3** insufficient-evidence cases
- **17** explicitly incompatible lexical pairs
- **2** cross-taxon mismatches

All 48 pairs are retained. Independent scientific approvals: **0**.

Original source workbooks, source identifiers, published definitions, field data, and other research workstreams are untouched. These corrections narrow a dangerous reviewer queue; they do **not** prove that remaining candidate matches are equivalent.

## Further work

1. An independent crop scientist should inspect the five remaining candidate-equivalent proposals, including exact methods and units.
2. Scientific reviewers should independently validate all 17 negative-control rationales before any formal publication-policy decision. The obvious source/local measurand differences justify engineering quarantine now.
3. Avoid using `candidate_equivalent_pending_review` as a synonym for scientist-vetted equivalence.
