# Rights evidence preparation (NOT a ruling) — Wave 3 follow-up

Prepared for the rights steward. No license is granted or certified by this document; all pack source
records remain `licence_status=unverified, redistribution_allowed=false`.

## Evidence collected (2026-12-11/12)
| Source family | Evidence found | Location |
|---|---|---|
| Crop Ontology portal (project level) | “The CO provides the crop ontologies under a CC BY 4.0 license” (About page, fetched 2026-12-11) | cropontology.org/about |
| CO portal OWL files (CO_333/348/356/357/374 sampled) | `dcterms:license` → `https://creativecommons.org/licenses/by/4.0/` in each OWL header | cropontology.org/rdf/CO_*.owl (SHAs in UPSTREAM-VERIFICATION-WAVE2.json) |
| CO_369 Zenodo record | license `cc-by-4.0`, DOI 10.5281/zenodo.15548031 (v1.2) | zenodo.org/api/records/11475143 |
| CC BY 4.0 deed | canonical legal-code page retrieved | creativecommons.org/licenses/by/4.0/ |
| Wheat/maize CIMMYT manuals (pack sources S01/S02) | no license/CC statement found in PDFs; pack records remain unverified | pack source JSONs |
| IRRI SES 5th ed. (rice pack source) | no copyright/license text extracted (pdftotext) | oxfordcloud PDF URL in pack source |
| ICRISAT Bulletin 47 (groundnut) | “Copyright© 1995 ICRISAT. All rights reserved” with short-quotation-for-criticism exception (p.2) | oar.icrisat.org/3477 |

## Steward questions (per family)
1. Does portal CC BY 4.0 cover the specific 2025-04-10 openpyxl workbook snapshots (all 38), or only portal-served OWL/TD artifacts?
2. Attribution form required per ontology (institution lists are in registry — sufficient?)
3. CIMMYT manuals (wheat/maize background sources): link-only indefinitely, or seek permission?
4. SES/ICRISAT factual band data: confirm short-paraphrase + factual-data use is acceptable; tables remain non-reproduced.
5. Zenodo CO_369 v1.2 record vs GitHub tag: confirm record represents the same bytes as TD SHA pinned in snapshot manifest (TD sha bc054085…).

## Current conservative posture (unchanged by this dossier)
Index-only packages (IDs/status/classes), short paraphrases, no source full text/figures/tables committed,
workbook binaries only where owner placed them (`resources/`), approvals all false.
