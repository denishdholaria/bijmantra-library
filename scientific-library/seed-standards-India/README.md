---
title: "README: Indian Minimum Seed Certification Standards, 2013, as a browsable library"
type: readme
---
# Indian Minimum Seed Certification Standards (2013): browsable library

This folder turns the 605-page book into small Markdown files that an AI agent (or a person) can open one at a time.

- **One file per crop** (200 files), grouped by the book's 20 chapters, plus `00-general-standards.md`, 16 appendix files and `glossary.md`.
- **Start at [index.md](index.md).** It lists every file with crop name, scientific name and PDF page.
- Tables are real Markdown tables. Each value column says what it is, for example "Foundation: maximum permitted (%)".
- Every file shows its **source page numbers** (they equal the printed page numbers), a link to the **exact printed text** of those pages in `printed-text/`, and the original PDF in `source/`.
- **Amendments are not fully checked.** See [amendments/README.md](amendments/README.md). Every file carries a note saying so.

## Folder layout

```
index.md                 start here
00-general-standards.md  rules for all crops
01-cereals/ ... 20-tissue-culture/   one file per crop
appendices/              16 appendices (screen sizes, lot sizes, tags, ...)
glossary.md
amendments/              known amendments and review status
printed-text/            exact printed text of each file's pages (same paths, .txt)
assets/                  page images of the six tissue-culture flowcharts
source/                  the original PDF
reader-markings.md       highlights and a strike-out found in the PDF
source-notes.md          printing errors in the book; Word vs PDF differences
```

## Suggested instruction for an AI agent

> Use the folder `seed-standards`. Read `index.md` first, then open only the crop file you need. Quote values only from that file, and give the file name and PDF page. If a table looks wrong or ambiguous, check the matching file in `printed-text/`. Always say that the values are from the 2013 edition and that later amendments have not been fully checked (see `amendments/README.md`). For a crop with separate "hybrids" or "foundation single crosses" files, make sure you opened the right one.

## How it was checked
- Every file was compared with the PDF pages it covers: all numbers printed in the PDF appear in the file (page numbers and the column-number rows "1 2 3" aside), and every section heading (I, II, III, ...) is present.
- Table rows with two values were checked against the printed layout of the same page, to catch values attached to the wrong row. This caught one real fault (rapeseed and mustard vapour-proof container moisture, now fixed).
- Tables that the automatic conversion could not read were rebuilt by hand from the printed page: about 30 tables, such as potato, sweet potato, carrot, onion hybrids, pearl millet hybrids and several appendix tables.
- **Not done:** a human read of every word on all 605 pages. Spot-check important values against `printed-text/` or the PDF.

Built on 14 December 2026.
