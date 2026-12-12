"""High-confidence negative controls against scientifically unsafe lexical matches.

Entries are specific source/local identifier pairs with demonstrably different
measurands. They reject one lexical proposal; no source definition is modified,
and no human scientific approval or new equivalence is claimed.
"""
EXCLUDED_PAIRS = {
    ("rice-co320", "chalkiness", "CO_320:0001125"): "Chalkiness is not the head-milled-rice recovery rate; both concern grain quality but measure different characteristics.",
    ("rice-co320", "brown-kernel-length", "CO_320:0000111"): "Brown kernel length is a physical dimension; brown-rice protein content is a biochemical fraction.",
    ("sorghum-co324", "hundred-seed-mass-twelve-percent", "CO_324:0000405"): "Mass of 100 seeds adjusted to stated moisture is not the grain moisture percentage.",
    ("sorghum-co324", "sweet-stalk-soluble-solids", "CO_324:0000063"): "Stalk soluble-solids concentration is not sorghum rust incidence.",
    ("sorghum-co324", "grain-mould-visual-symptoms", "CO_324:0000106"): "Grain mould symptoms and grain anthracnose severity are distinct pathological endpoints.",
    ("pearl-millet-co327", "seedling-vigour-18-days", "CO_327:0000003"): "Seedling vigour measured at a stated age is not the calendar date of seedling emergence.",
    ("pearl-millet-co327", "spike-density-at-maturity", "CO_327:0000015"): "Spike density is a morphological characteristic; physiological maturity date is a timing event.",
    ("pearl-millet-co327", "panicle-harvest-index", "CO_327:0000018"): "Panicle harvest index is a biological ratio; harvest date is a calendar milestone.",
    ("pearl-millet-co327", "first-stigma-emergence", "CO_327:0000003"): "First stigma emergence marks a reproductive event, not seedling emergence.",
    ("groundnut-co337", "plant-spread-1992-trait", "CO_337:0000601"): "Plant lateral spread is a spatial morphology measure, not bruchid insect damage.",
    ("groundnut-co337", "hundred-seed-mass-1992-trait", "CO_337:0000010"): "Mass in grams per 100 kernels is not the percentage of sound mature seeds.",
    ("groundnut-co337", "whole-structure-peg-to-pod-2013-trait", "CO_337:0000004"): "Peg-to-pod progression/proportion is not harvest date or harvest time.",
    ("soybean-co336", "days-to-flowering-r1-1984-trait", "CO_336:0000204"): "Days to reproductive flowering is not anthracnose disease severity.",
    ("soybean-co336", "plant-height-at-r1-1984-trait", "CO_336:0000204"): "Plant height at a growth stage is not anthracnose severity.",
    ("soybean-co336", "stem-determination-1984-trait", "CO_336:0000204"): "Stem growth habit is not anthracnose disease severity.",
    ("soybean-co336", "hundred-seed-weight-1984-trait", "CO_336:0000195"): "Seed mass expressed in grams is not seed moisture content measured as a percentage.",
    ("pigeonpea-co341", "half-flowering-days-1993-trait", "CO_341:0000045"): "Elapsed days to 50% flowering are not ordinal visual selection scores taken at flowering.",
}

def incompatibility_reason(slug, local_code, source_trait_id):
    return EXCLUDED_PAIRS.get((slug, local_code, source_trait_id))
