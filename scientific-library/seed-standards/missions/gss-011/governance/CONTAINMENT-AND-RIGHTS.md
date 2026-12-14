# GSS-011 — Containment and rights disposition

**Owner decisions (14 Dec 2026):** preserve the Indian Minimum Seed Certification Standards 2013 source/transcriptions in a restricted evidence store; assess redistribution permission at file level before further public publication; if public redistribution cannot be established, restrict exposure during remediation; retain hashes/provenance; do not rewrite Git history or destructively remove evidence without separate authorisation.

## Current state (verified)

- Restricted evidence store in this repository: `scientific-library/seed-standards-India/` — source PDF `Indian_Minimum_Seed_Certification_Standards_2013.pdf` (**SHA-256 `fdaa3db625c6bc17d2f7cf2f6bc3daf7875bd16fcc345e7865ec2d911c668c33`**), 218 `printed-text/` files, 226 Markdown transcriptions, flowchart images — committed to public `main` in `b5583f5` (14 Dec 2026).
- That placement **predates and contradicts** the GSS-001 rights posture ("original Indian 2013 manual … is not committed"; "Do not commit original files or copied tables", `foundation/RIGHTS-AND-LICENSING.md`) and GSS-010's pre-merge Gate-A rights condition. No file-level redistribution/commercial-reuse clearance is recorded anywhere in GSS-001…010 for this source (`redistribution_rights: not approved/unresolved` in GSS-002; `rights_status: unassessed` in GSS-005 source register).
- **Therefore public redistribution cannot currently be established.** This is a containment finding, not a legal conclusion; no finding of unlawful reproduction is asserted.

## Containment applied in GSS-011

1. **No new redistribution:** GSS-011 contains only independently structured candidate records (values + locators), this disposition, and hashes — no source PDF, printed-text or table images are added or copied.
2. **No deletion, no history rewrite:** nothing under `seed-standards-India/` is modified or removed, and no history operation is performed, per owner instruction. Residual exposure via `main` HEAD and commit `b5583f5` history therefore **remains** until the owner separately authorises an exposure-restricting operation (e.g. repository visibility change and/or a history-remediation plan executed under separate authority). Deleting files in a new commit alone would not remove history exposure and is not represented as remediation.
3. **Machine-readable flags:** every canonical record carries `rights_status: restricted-evidence; redistribution not approved pending file-level rights assessment`; `evidence/SOURCE-REGISTRY.json` records `redistribution_rights: not-established`.
4. **Freeze:** no further transcription/extraction from this source into public artefacts beyond GSS-011's bounded, locator-only candidate records until the file-level rights assessment is signed off.

## Required separate owner actions (outside GSS-011)

- Commission file-level rights assessment (PDF, printed-text layer, transcription tables, flowchart images, reader annotations) covering public display, derivative structured data, and commercial reuse.
- Decide exposure restriction mechanism with awareness of Git-history persistence; record the decision and execute under separate authorisation/PR.
- Assign the rights reviewer by name/version before any Gate-B publication consideration (GSS-009/010 gates remain open).

Until those actions complete, treat `seed-standards-India/` as restricted evidence that happens to be reachable from `main`, not as a published standard.
