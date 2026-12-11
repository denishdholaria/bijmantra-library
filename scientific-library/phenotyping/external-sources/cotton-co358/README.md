# Cotton Crop Ontology CO_358 — source intake (CO358-001)

## CO358-003 — pinned issuer comparison (research candidate)

The independent publisher-associated [Planteome cotton ontology version 2.0](https://github.com/Planteome/CO_358-cotton-traits) is compared with the uploaded workbook using [the exact upstream metadata snapshot](upstream-2021-metadata.tsv) and [deterministic source-drift audit](audit_upstream_release.py). See [the six documented source discrepancies](RELEASE-DRIFT-003.md), [55-item claim triage queue](standard-claims-review.tsv), and [workstream coordination plan](WORKSTREAM-LEAD.md).

**Important:** a fibre mature ratio variable (`CO_358:0001345`) disagrees on scale ID and numerical range across sources; it is blocked from exact mapping. No terms are automatically approved or imported into the application.


**Status: candidate source evidence only. No scientific, terminology, rights, or publication approval.**

This intake supplements, but does not overwrite, the existing cotton candidate pack at `scientific-library/phenotyping/crops/cotton/0.1.0/`. It makes no changes to AuMatiKaya, BrAPI adapters, canonical crop definitions, or existing observations.

## Pinned source

- User-supplied file: `CO_358.xlsx`; SHA-256: `58e9c89e6c48561e3ebc23c8351b3779d26ea0e1e18176ccd6164db13560d7ee` (143,123 bytes).
- Worksheet: `Template for submission`; 561 variable records plus one header; 47 columns.
- Upstream: [Crop Ontology](https://cropontology.org/), Cotton `CO_358` (CottonGen). The portal currently describes the CottonGen dictionary as June 2019, containing 561 variables. This does **not** establish the exact release of these uploaded workbook bytes.
- `variables.tsv.gz`: deterministic, compressed index retaining the original worksheet row, variable ID, verbatim variable status, review bucket, trait ID, method ID, scale ID, and three class labels. It is **not a full copy of the workbook** and is not a scientific definition pack.
- Decompressed index SHA-256: `156dec5658f5e3b18ae139d8928a4e1608571d3977c68e1cd786aba2b47b42f1`. Compressed index SHA-256: `cb934c6c93163f63a24938949ca3bc391531ba9a72197f78b9c0b3a1a583b94e`.
- The original workbook binary is **not checked into this repository**. Reproduction requires a copy matching the pinned SHA-256. The library must obtain and retain a legally reusable original before publishing a fully frozen source release.

## Workbook audit

| Measure | Count |
| --- | ---: |
| Unique observation-variable IDs | 561 |
| Distinct trait IDs | 178 |
| Distinct method IDs | 420 |
| Distinct scale IDs | 186 |
| Variable status explicitly Obsolete | 282 |
| Variable status blank/unspecified | 224 |
| Variable status begins Standard for ... | 55 |
| Contradictory nonblank descriptor values under the same reused trait/method/scale ID | 0 |

The 55 source-context standards are **not** BijMantra-approved standards. Blank status means *unknown*, not *active*. Only 14 records populate Growth stage. Date and Variable Xref columns are empty throughout. Every variable ID is unique. Eight trait classes occur.

## Evidence, attribution and licence

The upstream portal declares [Creative Commons Attribution 4.0 International](https://cropontology.org/about) for its crop ontologies. The supplied workbook attributes Institution to CottonGen in all records. **This specific workbook snapshot's identity, edition and licence coverage have not been independently certified**; an independent rights review remains required before publication of definitions. This index deliberately excludes original full text, protocols and figures.

## Validation

With the exact original workbook (matching the pinned hash):

```bash
python3 import_co358.py /path/to/CO_358.xlsx --verify
```

Without `--verify`, the script regenerates the deterministic index next to the script. To validate the committed index offline without the workbook:

```bash
python3 -m unittest -v test_index
```

These checks validate structural/source consistency, not biological meaning. See [reconciliation review](CROSSWALK-REVIEW.md) and the library's `phenotyping/foundation/GOVERNANCE.md` before considering any scientific promotion.
