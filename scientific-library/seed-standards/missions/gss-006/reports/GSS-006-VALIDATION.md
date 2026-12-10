# GSS-006 validation — 10 December 2026

**Classification:** automated structural and provenance checks, **not** independent scientific validation, plant-health certification, regulation, legal advice or approval.

## Git repository audit
- Repository: `denishdholaria/bijmantra-library`.
- Predecessor: draft GSS-005 PR #17 at `research/gss-005-crop-seed-standards-consolidation`.
- Verified base: `88788bf617908311f80ed1883cc70e4b58d850ee`.
- Dedicated branch: `research/gss-006-phytosanitary-seed-movement`.
- Checked head: `881416bd2e9bae4658c9d10dfa9bd6a3c90bc371` (2 new commits).
- Direct GitHub comparison of base versus checked head lists **30 added files**, all under `scientific-library/seed-standards/missions/gss-006/`; **0 changed existing files**. This report is the 31st addition.
- GSS-001–005, phenotyping, Bayesian tissue-culture, main, application code, governance files and production databases remain unchanged.

## Structured evidence check — read back from committed branch
- JSON (JavaScript Object Notation) syntax: **7/7** registries parse.
- Pest–crop candidate identifiers: **6 unique**.
- Seed-pathway evidence relations: **6/6** resolve to pest–crop IDs.
- Historic Indian regulated-pest references: **2**; references from the one source-located historical regulatory requirement resolve.
- Diagnostic method references: **4**, explicitly catalogue/citation level, without inventing method procedures, sample sizes or destination acceptance.
- Bilateral trade case records: **4/4** set `trade_eligibility=unverified`; no origin-specific government permit claimed.
- Historic Indian cotton requirement: `trade_eligible=null`, `law_effective_2026=null`; amendments, permit and treatment details deliberately unresolved.
- Expert approvals: **0** scientific, **0** regulatory, **0** rights, **0** publication; signoffs: **0**.
- Structural reference and non-approval checks: **passed** for the inspected committed candidate files.

## Scientific and legal guards
- Biological seed association, seed-borne presence, demonstrated seed-to-plant transmission and seed-lot contamination are distinct.
- Regulatory pest classification is destination, instrument, commodity, origin, intended use and effective-date specific.
- 2017 International Standard for Phytosanitary Measures (ISPM) 38's adopted text is distinguished from the publication record and an **unadopted systems-approach annex proposal**.
- India 2023 consolidated Plant Quarantine Order Schedule V cotton row is labelled **historical source-located**, not current blanket eligibility.
- International Seed Testing Association (ISTA) public method index entries are not substituted for full licensed protocols or importing authority recognition.
- Electronic phytosanitary certificate (ePhyto) issuer authority and electronic exchange access are not asserted.
- Seed certification, marketing law and germination/physical purity are not treated as destination plant-health approval.

## Checks not achieved / mandatory independent gate
1. Complete amendment-aware **2026** operative legal text for all country–commodity pathways and professional legal interpretation.
2. Verification of every live destination's named regulated pest list, authorisation, permit, approved test, treatment and certificate wording.
3. Full original method protocols, validated method performance, sample plans, strains, biological experimental replication and expert seed-transmission review.
4. Full current terminology and every international standard's adopted edition/annex audit.
5. Independent taxonomic review, particularly historic India `African strain` cotton bacterial-blight wording.
6. Commercial source-reuse permissions and rights clearance; original-language competent-law review.
7. Government official endorsement, trade permission, authorised phytosanitary certificate or scientific publication approval.

**Result:** structurally consistent, limited source-backed **research submission suitable for independent review only**. Passing checks does not imply scientific, legal, regulatory, source-rights or publication approval. Do not merge automatically or use in production compliance determinations.
