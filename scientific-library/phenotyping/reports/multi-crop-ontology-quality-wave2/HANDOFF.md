# Wave 2 final handoff

**Repository:** `denishdholaria/bijmantra-library`
**Branch:** `main` (direct commits, no PRs)
**Starting commit:** `c69529a0e27aec3d925fdc7d52bdbae2f2f3d59c`
**Commits:** `e4387cb` A baseline · `efe1c82` B CO_369 recovery · `709ae80` C ID anomalies ·
`dfce279` D five upstreams · `9f4649e`+`6a3d6af` E drift (+test fix) · `84cbf03` F deep-recon half ·
`032a53a` G deep-recon half · `ef21167` H+I dossiers/scale audit · `219a8cd` J+K ranking/quality ·
final L consolidation commit (see git log).

**Source findings:** CO_369 supplied file is a genuinely empty openpyxl export (no hidden data);
authentic upstream v1.2 recovered as separate snapshot (141 vars). CO_340's 95 eight-digit IDs and
CO_331's `CO_331:20000` are verbatim upstream — authoritative numbering, now configured patterns.
All 5 previously repo-less ontologies identity-verified via portal OWL (100% ID containment);
CO_348's brato repo is stale (2019). Drift vs upstream HEAD: 20 none / 1 minor / 4 moderate / 6 major / 7 unassessed.
Scale audit: 0 inverted limits; CO_358 sole percent-domain mixing; 119 multi-scale families (medium).

**Scientific findings:** 48/48 token candidates deep-reviewed → 6 candidate_equivalent_pending_review,
20 related_concept, 15 scale_mismatch, 5 insufficient_evidence, 2 taxonomic_mismatch (CO_348 safeguard intact).
Ranking improved (IDF+verdict+entity; P1=9) with candidate set preserved. Quality scores for all 38
(CO_369 lowest 0.30; missing evidence excluded, never zeroed-by-stealth).

**Validation:** validate.py PASS; phenotyping 56 OK; KO 28 OK; co-ingestion 14 OK; sainfoin 3 OK;
registry 5 OK; cotton 14 OK. GitHub Actions: co-ingestion + foundation-validation green on main (see run links in PR-less log / Actions tab for final SHA).

**Coverage:** 38 ontologies reassessed · 48 candidates examined · 96 ID anomalies resolved as authoritative ·
5 upstreams resolved · 1 workbook still defective-but-recovered-around (CO_369 original preserved empty).

**Scientific approval:** none granted anywhere. All mappings remain candidates; all approvals=false.

**Next priorities (≤5):**
1. Review P1 queue (9) with crop scientists — confirms/denies the 6 pending-equivalent proposals.
2. Steward rights ruling per snapshot (CC BY portal claim verified; snapshot coverage open).
3. Rule on major-drift ontologies (CO_321/327/334/335/337/372): freeze snapshot vs versioned refresh.
4. Identify CO_374 curator; pin CO_325 musabase TD if banana work proceeds.
5. Commission pack missions for high-value non-pack crops only when product need is stated (27 currently no-counterpart).
