# Foundation decision ledger

All entries are **proposals**, not retroactive changes to accepted architecture.

| ID | Question | Options | Precedent | Recommendation | Status / owner |
|---|---|---|---|---|---|
| LIB-001 | where keep evidence-backed definitions | runtime DB / scientific library repo | G1 operates vocabulary, W1-E versioned terms | versioned repo as publishing source, G1 runtime owner | proposed / principal |
| LIB-002 | atomic identity | labels / external IDs / local UUID + revision | W1-E stable UUID plus alias | UUID + positive revision with external source ID preserved | proposed / principal |
| LIB-003 | unit of semantic variable | trait only / trait-method-scale | W1-C and Crop Ontology | immutable triple | consistent with precedent |
| LIB-004 | approval | automated / human-reviewed | W1-E forbids automatic canonicalization | explicit curator, scientist, rights and publisher gates | consistent with precedent |
| LIB-005 | tenant extension | merge local into global / scoped | W1-E global vs tenant unresolved | scoped candidate; no auto-promotion | approval needed |
| LIB-006 | versioning | mutable / append-only | W1-C revision-pinned observations | append-only + source release locks | proposed / principal |
| LIB-007 | protocols | free text / first-class | W1-C instrument and measurement context | first-class, with schedule distinct | approval needed |
| LIB-008 | semantic mappings | label equality / reviewed relationship | W1-E reviewed exact mapping | explicit exact/broad/narrow/related/incompatible and reviewer evidence | proposed / principal |
| LIB-009 | numerical values | store in library / runtime only | H1 owns observation capture | no operational values, synthetic illustrative inputs only | consistent with precedent |

Rejected implicit decisions: auto-approve a new crop term; assume freely downloadable means free to republish; convert UPOV score to Crop Ontology score using matching labels.