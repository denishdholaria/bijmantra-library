# Source-version drift decisions (PACK-HARDEN-002, Batch L)

Historical workbook snapshots are never replaced. Refresh, where justified, is an
additive versioned candidate snapshot (existing `snapshot_td.py` mechanism); a new
snapshot is never declared canonical in this mission. Wave-3 drift dossiers are the
evidence base; this register records the 002 decision per source.

| Source | Drift (Wave-3 dossier) | Additive snapshot already present | Decision (002) |
|---|---|---|---|
| CO_321 wheat | major, 58.96% churn; upstream TD 825 vars vs workbook 519 | **Yes** — `wheat-co321/snapshot-v2023-08-16` (Mission 047) | **Freeze.** Workbook layer remains the historical reference for wheat pack / Mission 045-047 mappings; upstream snapshot retained separately. No repeat snapshot work. |
| CO_327 pearl millet | major, 38.46% churn; upstream TD *smaller* (52 vars vs workbook 72; 20 workbook-only) | **Yes** — `pearl-millet-co327/snapshot-v1.0` | **Freeze.** Refreshing to the smaller upstream TD would drop workbook-only identifiers; workbook retained as historical layer. Any future reuse needs denominator/sampling re-check (see Batch H). |
| CO_337 groundnut | major, 13.69% churn; 23 workbook-only variables | **Yes** — `groundnut-co337/snapshot-groundnut` | **Freeze in this mission.** Coordinate any refresh with the separate PLANT-003 workstream (PR #63, untouched here). Late-leaf-spot dossier evidence already uses workbook + ICRISAT primary. |
| CO_334 cassava | major, 54.09% churn; upstream TD 584 vars vs workbook 379, 0 workbook-only variables | **Created in this mission** — `cassava-co334/snapshot-master-3678b89` from upstream HEAD TD (commit `3678b895cf9777276a02a4da4dc63280c8a90448`, 2025-05-15; TD SHA-256 `bcebf270…` matches Wave-3 dossier). Note: release tag `v2023-07-14` contains no TD CSV (`.obo` only), so HEAD commit is the pinned source, recorded as such. | **Additive candidate snapshot created; workbook frozen.** Cassava pack (Wave-3) keeps its recorded workbook-snapshot choice; the new snapshot is an inventory layer for future reconciliation, not a replacement. |
| CO_335 common bean | major, 13.94% variable churn but 165 trait status/identity changes; trait ID sets almost disjoint (146 upstream-only vs 165 workbook-only traits) | **Created in this mission** — `common-bean-co335/snapshot-master-e489b43` from upstream HEAD TD (commit `e489b43179364a6467359aa2f72a0b2b39340533`, 2023-11-21; TD SHA-256 `17db4fc4…` matches Wave-3 dossier) | **Additive candidate snapshot created as ID inventory only; workbook frozen.** Near-disjoint trait IDs signal possible renumbering/restructuring: semantic reconciliation must precede any reuse; no mapping is drawn from this snapshot in 002. |
| CO_372 strawberry | extreme, 219% churn; upstream TD file has 0 traits/methods vs workbook 98 traits (restructured/smaller TD) | None | **Defer pending upstream clarification; freeze workbook.** The strawberry pack is UPOV-sourced and does not depend on CO_372 IDs. Creating a snapshot from a structurally anomalous TD would manufacture an inventory of a file whose semantics are unresolved. |

Notes:
- Snapshot indexes hold IDs/status/classes only (no source full text), per `snapshot_td.py` conventions.
- Exact-release verification and per-snapshot rights remain steward-review items (Mission 048 registry verdicts unchanged).
- No historical source layer was modified; no version was declared canonical.
