# GSS-012 — India Regulatory Currentness and Amendment Overlay

**Status: draft research candidate; no merge, regulatory, legal or publication approval.** Base: `main` @ `697c2788d380d7d4f15904ed8661a716baf5bc5f`. Branch: `research/gss-012-regulatory-currentness`, draft PR to `main`. Preflight 14 Dec 2026: GSS-012 verified free (no branch/PR/directory); open PRs #63/#64 touch only `phenotyping/`.

**Owner direction (14 Dec 2026):** rights/licensing is parked — this corpus is an internal research and developer base-building asset, not a distribution/publication surface. GSS-012 therefore uses link + SHA-256 provenance only and commits no source PDFs. See `governance/OWNER-DIRECTION.md`.

## Scope

Regulatory-currentness assessment reserved from GSS-011, bounded to the retrieved amendment chain affecting the GSS-011 crops (cotton, wheat, hybrid maize):

- **8 instruments retrieved and read** (HSSCA-hosted Seed Division OMs/amendment, 2016–2025): 2022 Appendix-VII screen OM, 2017 Appendix-XII amendment, revalidation OMs 2016/2018/2019/2021/2022/2025. Registry with file numbers, dates, URLs, SHA-256: `evidence/INSTRUMENT-REGISTRY.json`. Source PDFs are scanned images; page-image reading recorded per instrument.
- **Amendment overlay (18 records)** over the immutable 2013 base: 9 Appendix-VII bottom-screen modifications (wheat + maize in scope; paddy/chickpea/soybean/pigeonpea/finger-millet inventoried), 1 cotton negative check, 8 revalidation provision versions (2013 base → 2025 one-time regime). Detail: `evidence/AMENDMENT-OVERLAY.json`.
- **Applicability to GSS-011:** **0 of 104 canonical records superseded** by retrieved instruments. Screens and validity lifecycle sit outside the 104 (processing screens; General §XXXI/Appendix XII) and are now layered as overlays. Detail: `evidence/APPLICABILITY-TO-GSS011.json`.
- **10 discrepancies preserved open** (D-GSS012-01…10): date/file-number anomalies, 3-month vs 6-month revalidation durations, 2nd→1st revalidation tightening, unretrieved predecessor OMs (2015, 2017-05, 2024-12) and ICAR recommendation, chain-completeness limits.
- **Developer consumption:** `DEVELOPER-GUIDE.md` — layer stack, overlay application rules, candidate validity lifecycle model for app builders.

Not done: no other crops' currentness assessed; no central gazette completeness claim; draft Seeds Bill 2025 status not assessed (noted as stub context in India amendments README); 2013 base and GSS-011 records unmodified.
