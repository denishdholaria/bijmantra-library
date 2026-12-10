# Source systems and integration crosswalk

Status 2026-12-10. URLs and copyright/availability verification maintained in SOURCE-REGISTRY.md.

| Resource | Primary authority | Local interpretation | Not equivalent to |
|---|---|---|---|
| Crop Ontology | Crop-specific trait/method/scale and variables | preferred upstream ontology term references; use original IDs | a record of experiment observations |
| Planteome Plant Trait Ontology | cross-plant trait semantics | broader cross-crop semantic context | individual crop method definition |
| Plant Ontology | anatomy and development | biological context references | measurement scoring manual |
| MIAPPE 1.2 | experiment metadata completeness | reporting completeness checklist | universal scientific variable catalogue |
| BrAPI 2.1 | interoperable trait/method/scale/variable resource interfaces | publish/import adaptation target | internal ontology authority |
| Bioversity descriptor lists | crop descriptors and germplasm descriptions | crop-specific candidate source material | blanket redistribution licence |
| UPOV guidelines | regulatory distinctness, uniformity and stability | separate regulatory purpose overlay | breeding trial trait synonym |
| CottonGen | cotton trait and descriptor ontology | cotton research discovery and mappings | all cotton protocols being uniformly approved |
| IRRI Standard Evaluation System | rice assessment guide | methodological evidence for rice mission | this mission's synthetic score example |
| CGIAR/CIMMYT/ICRISAT/IITA/CIP | research data, manuals and crop resources | crop-agent source inventory | a single organization-wide schema |
| ICAR crop institutes | nationally relevant crop assessment evidence | candidate India-specific protocols | automatic international authority |
| FAIR principles | data stewardship | persistent ids, provenance, accessible metadata | data licence or standards certification |

## Adapter obligations
For each export/import record map local immutable id/version to original source identifiers, ontology/version, labels, original metadata, method, scale, and mapping review state. BrAPI variable references the exact trait+method+scale trio. MIAPPE observed variable points to source-aware definitions. No code generation in Mission 001.

## Existing W1 conflicts retained
W1-C: MIAPPE Investigation versus BrAPI Trial alignment; Event alignment; UPOV regulatory meaning; treatment of image-derived measurements. W1-E: AGROVOC overlap, update handling, global versus tenant scope, UPOV mapping. These remain open; do not mark accepted through this library.