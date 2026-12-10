# Evidence-led source registry — initial investigation (2026-12-10)

**Policy:** These links are discovery leads and primary sources, not proof that individual trait records may be republished. Access checks performed 2026-12-10; release/version and licence gaps remain explicit. Crop agents must record publication/release date, accessed date, exact page/term link, file checksum where downloaded, original identifier and author/publisher. Use licence gate before importing text.

| Source and canonical link | Content / relevance | Maintenance and retrieval | Licence / unresolved |
|---|---|---|---|
| Crop Ontology — https://cropontology.org/about ; https://cropontology.org/api_help | Trait, method, scale, variable crop dictionaries; CGIAR roots | browsable portal and API; crop-dependent version/DOI | about page states CC BY 4.0; verify dataset/term releases |
| Planteome Plant Trait Ontology — https://github.com/Planteome/plant-trait-ontology | cross-species traits | versioned releases / OBO | repository CC BY 4.0; attribution required |
| Plant Ontology — https://github.com/Planteome/plant-ontology | anatomy and stages | GitHub releases, OBO | **per-file licence and current release verify before redistributing** |
| Planteome portal — https://planteome.org/documents | integrated ontology discovery | web browser/download | portal CC BY 4.0; check linked source licences separately |
| MIAPPE — https://www.miappe.org/releases/ ; https://github.com/MIAPPE/MIAPPE | version 1.2 (Oct 2024) metadata checklist | GitHub release/checklists | repository CC BY-SA 4.0; share-alike implications need legal review |
| BrAPI — https://brapi.org/specification ; https://github.com/plantbreeding/BrAPI/tree/brapi-V2.1 | official V2.1 variable exchange | tag/versioned OpenAPI | check exact repository/file licence before copying schemas |
| CottonGen — https://www.cottongen.org/data/trait_ontology | cotton trait names and descriptors | maintained database, web pages/downloads | redistribution **not verified**; reference-only pending review |
| CottonGen publication — https://doi.org/10.1093/genetics/iyaf243 | curated resource scope, update history | 2026 paper for 2025 knowledgebase | paper rights separate from data rights |
| IRRI — https://library.irri.org/bib/80812 | Standard Evaluation System for Rice, 5th ed., catalogue dated 2014 | library catalogue; full manual must be checked | redistribution **not verified**; do not copy scoring tables |
| CGIAR — https://www.cgiar.org/our-centers-across-world | locates centers and institutional authority | organizational portal | centre-by-centre rights review |
| CIMMYT wheat manual — https://data.cimmyt.org/dataset.xhtml?persistentId=hdl:11529/11105 | wheat phenotyping procedures | downloadable 2017 repository item | item-level rights must be checked |
| ICRISAT example — https://cropontology.org/term/CO_341%3A0000241 | pigeonpea plant vigour candidate term | Crop Ontology page with original term ID | apply Crop Ontology terms + release attribution |
| IITA — https://www.iita.org/ | tropical crop discovery | institute portal; dataset location TBD | item rights pending |
| CIP — https://cipotato.org/ | potato and tuber research discovery | institute portal; dataset location TBD | item rights pending |
| Bioversity/CGIAR genebank descriptors — https://genebanks.cgiar.org/resourcesarchive/crop-descriptors/ | descriptor publications by crop | archived catalogue and linked PDF | each manual rights must be checked; free access ≠ licence |
| Bioversity descriptor guideline — https://alliancebioversityciat.org/publications-data/developing-crop-descriptor-lists-guidelines-developers | how to curate descriptors | 2007 publication page | copyright status unconfirmed |
| UPOV terms — https://www.wipo.int/pt/web/upov/terms-of-use | test guidelines and publication terms | terms page and guideline database | terms say general CC BY 4.0 with exceptions; check exact manual, images and third-party materials |
| ICAR-CICR — https://cicr.org.in/ | Indian cotton crop institute | institute website | dataset/manual rights pending |
| ICAR-NRRI — https://nrri.in/ | Indian rice research | institute website | dataset/manual rights pending |
| FAIR — https://doi.org/10.1038/sdata.2016.18 | reproducible scientific metadata principles | 2016 original paper | ideas can be applied, paper text not reproduced |

**Intentionally excluded from ingestion:** unpublished internal reports, arbitrary blog score tables, copyrighted manuals without explicit permissions, ontology ids guessed from examples.

**Audit needs before any crop pack:** timestamped retrieval, checksums, authoritative term IDs, conflicts, DOI release lock, data licence evidence and legal conditions for public deployment.

## Mission 001B — selective authoritative source recheck (2026-12-10)

This is not item-level licensing approval. The Crop Ontology About page states Creative Commons Attribution 4.0 for crop ontologies (https://cropontology.org/about); confirm the exact term/release before import. The Planteome Plant Trait Ontology repository advertises the same licence (https://github.com/Planteome/plant-trait-ontology); the underlying release remains to be pinned.

The MIAPPE releases page reports version 1.2 (October 2024, https://www.miappe.org/releases/) while the MIAPPE GitHub repository advertises Creative Commons Attribution-ShareAlike 4.0 (https://github.com/MIAPPE/MIAPPE). Those are distinct claims about release status and repository licence.

The IRRI library catalogue identifies the Standard Evaluation System for Rice fifth edition, 2014 (https://library.irri.org/bib/80812), but does not establish rights to redistribute its actual score tables or images. CottonGen publicly exposes trait ontology references (https://www.cottongen.org/data/trait_ontology) and downloads (https://www.cottongen.org/data/download/); a public download does not by itself demonstrate a blanket content licence.

Unverified rights for Plant Ontology files, UPOV guideline excerpts, Bioversity manuals, institutional publications and individual crop-specific scoring sources remain unresolved. Record only the edition and verified permission that apply to each actual candidate record.
