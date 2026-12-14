---
title: "Source notes: printing errors and Word vs PDF differences"
type: notes
---
# Source notes

These are things found while converting the book. The crop files keep the text **as printed**; nothing below was silently corrected in the body.

## 1. The Word copy was missing some content that the PDF has
The library was built from the Word file for its structure and checked page by page against the PDF. The Word file turned out to be incomplete in places, and the missing content was restored from the PDF:
- A row was missing from the seed standards tables: "Pure seed (minimum) 97.0% / 97.0%" for common millet, finger millet and Italian millet.
- A row was missing from the specific requirements tables: "Off-types 0.10 / 0.20" for moth bean, peas and pigeon pea.
- The opening lines "I. Application and Amplification of General Seed Certification Standards" (and often the first sentence under it) were missing or unnumbered for several dozen crops. The "V. Seed Standards" heading was missing for a few.
- Some table column headings sat outside the tables, and a few tables were broken (values joined in one cell, rows typed as plain text). These were rebuilt from the printed layout.
- The six tissue-culture flowcharts exist only as drawing shapes in the Word file. They were transcribed by eye from the PDF (page images are in `assets/`).

## 2. Apparent errors in the printed book (kept as printed)
- Wheat hybrids, Land Requirements (page 38): refers to "hybrid paddy".
- Barley, section I (page 24): "barely seed".
- Chapter heading for Root Crops (page 356) is printed "CHAPTER-XIV"; the contents list calls it Chapter XVI.
- Chapter II is titled "Millets" but also contains maize and sorghum.
- General standards, genetic purity table (page 19): the last item is numbered "(vi) Hybrid castor" after "(iii)".
- Rapeseed and mustard, seed standards table (page 118): the column heading is printed "Maximum permitted(%)*", although the table gives seed standards for each class.
- Acid lime, clone specification (page 413): the clone height is printed "2040 cm", probably 20-40 cm.
- Banana has two entries: tissue culture standards (page 534) and clonal certification standards (page 538).
- Scientific and crop names are sometimes misspelt in the book (for example "Foaniculum", "Anola"). `index.md` gives corrected spellings; each file's `printed_title` keeps the printed form.

## 3. Markings in the PDF
The PDF carries reader highlights, one strike-out and one typed note. See [reader-markings.md](reader-markings.md).
