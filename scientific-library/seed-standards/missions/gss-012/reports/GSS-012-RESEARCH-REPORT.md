# GSS-012 — Research report

**Mission:** GSS-012, India regulatory currentness. **Base:** `main` @ `697c2788d380d7d4f15904ed8661a716baf5bc5f` (includes merged GSS-011). **Status:** candidate research in draft PR; not a legal opinion, not current-law certification. Owner direction 14 Dec 2026: rights/licensing parked; corpus purpose is developer research/base-building (`governance/OWNER-DIRECTION.md`).

## Method

Preflight per `AGENTS.md` (GSS-012 free; open PRs #63/#64 phenotyping-only). Instruments retrieved from the HSSCA circulars listing (pages 1–2 enumerated in full), downloaded from the NIC CDN, rendered from scanned PDFs to images and read page-by-page. Each instrument is registered with file number as printed, date as printed, signatory, operative summary, URL and SHA-256 (`evidence/INSTRUMENT-REGISTRY.json`). No PDFs committed.

## Findings

1. **2022 Appendix-VII screen OM (11 May 2022, F.No. 2-27/2019-SD.IV):** CSCB (21st meeting, 13.04.2022) approved bottom-screen modifications effective from issuance. For GSS-011 crops: wheat `T. aestivum` bottom screens `1.8s, 2.1s, 2.3s → 2.1s, 2.2s*, 2.3s, 2.4s*` (1.8s deleted); maize except popcorn `6.4r, 7.0r → 6.4r, 7.0r, 8.0r*`. Old values verified against India Appendix VII transcription (p.579). Cotton: **no row in annexure — checked, unchanged.** Paddy/chickpea/soybean/pigeonpea/finger-millet rows inventoried as overlays.
2. **2017 Appendix-XII amendment (12 Jan 2017):** the only retrieved instrument amending appendix text directly — new paras (f) 3-month post-expiry extension, (g) withdrawal-from-sale/custody duty, (h) agency record duty.
3. **Revalidation relaxation chain 2016→2025:** application windows (to 31 Dec 2016 / 2018 / 2020 / 2021), 1st+2nd revalidation (2019/2021) tightening to 1st-only (2022, open-ended till ICAR recommendation), culminating in the **2025 OM (07.04.2025): one-time revalidation only, 6 months from testing**, with 7 conditions (accredited/NABL testing, independent quality pass, storage, traceability, distinct marking/labelling, penalties) on top of unchanged Appendix-XII retest conformance.
4. **Applicability to GSS-011:** **0 of 104 canonical records superseded.** Both amended areas (Appendix VII screens; §XXXI/Appendix-XII validity) lay outside the per-crop extraction; they are now versioned overlays. Retest-on-revalidation links to GSS-011 germination records (`WH-GERM-F/C`, `MZ-GERM`, `CT-GERM-F/C`, `CTHYB` germination pair).
5. **Chain gaps (preserved, not filled):** referenced OMs of 26.02.2015, 17.05.2017, 19.12.2024 and the ICAR recommendation were not retrievable from the listing; HSSCA republication completeness vs a central master list is unproven (D-GSS012-07/08).

## Acceptance

Instruments authenticated by retrieval + hash ✔; provision-level patches over immutable 2013 base ✔; every GSS-011 record checked for supersession (0) ✔; discrepancies preserved (10) ✔; validation passes ✔ (see VALIDATION report). No other crops' currentness claimed; no legal interpretation asserted beyond instrument text.
