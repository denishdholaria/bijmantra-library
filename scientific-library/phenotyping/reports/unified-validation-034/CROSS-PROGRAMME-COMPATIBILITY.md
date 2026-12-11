# Mission 034 — Cross-Programme Compatibility

| Programme | Check on combined tree | Result | Meaning |
|---|---|---|---|
| Phenotyping | validator + 30 unit tests + global audit | PASS (18 packs, 619 rec) | **Structural** integrity of candidate packs |
| BTO | `validate_bto002.py` + 64 tests (`tests/`: bto003/005/006) | PASS | Synthetic contracts/models unchanged by phenotyping merges (disjoint paths) |
| GSS | JSON-parse audit only (44 JSON / 239 files) | 0 parse failures | Structural only — **no regulatory-applicability claim possible or made** |

Distinctions preserved: structural PASS ≠ scientific validity ≠ regulatory applicability ≠ source rights ≠ publication approval. Phenotyping merges touch only `phenotyping/crops/<new>/` paths; no GSS/BTO file changed. No new GSS validator invented (parse audit reused from M018 practice, recorded as such).
