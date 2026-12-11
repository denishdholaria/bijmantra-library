# Mission 034 — Proposed AuMatiKaya Integration Boundary (design contract, not built)

The application lives in the separate `denishdholaria/aumatikaya` repository; it was not modified or required here. The mapping below is **proposed**; no interface is claimed to exist.

| Research concept | Intended future responsibility | Mission 034 evidence |
|---|---|---|
| Scientific candidate definitions | Scientific library (this repo) + governed terminology catalogue (G1) | Phenotyping packs remain candidate; demo response is local-synthetic, no external ID |
| Study & experimental design | AuMatiKaya research capabilities | Fixture encodes design (vessels, treatments, batches, donors, randomisation ids) as data |
| Experimental units & assignment | AuMatiKaya study/trial execution | Vessel=unit contract demonstrated; explants nested, never counted as replicates |
| Recorded observations | AuMatiKaya phenotyping records | Explant observations with status/corrections; missing ≠ 0 enforced |
| Reproducible analytical snapshot | Authorized scientific analysis boundary | Fixture sha256 in results; read-only input to analysis |
| Computational model results | Scientific analysis capability | BTO-006 fit/coverage/proposal in `results.json` |
| Researcher explanation | REEVU interface | `interpretation.md` + REEVU contract example |

**Boundary requirements for any future implementation:**
- **Data ownership:** library owns definitions; AuMatiKaya owns study execution/observations; analysis boundary owns snapshots/results. No silent copying of candidate definitions into operational vocabularies.
- **Versioned references:** observations must reference `(definition id, version)`; snapshots freeze revisions + hash.
- **Tenant/study authorization:** analysis snapshots only from authorized studies; this repo has no tenancy concept and none is faked.
- **Read-only analytical snapshots:** analysis must not mutate study records; corrections append superseding values (demo correction audit shows the pattern).
- **Provenance preserved:** batch/donor/assignment/exclusion reasons travel with results.
- **Human approval gates:** scientist + statistician + safety + owner before any operational use.
- **Unimplemented:** endpoints, migrations, auth, UI, terminology promotion, hierarchical-GP acquisition — all future work, explicitly out of scope here.
