# Repository coordination — mandatory preflight

This file applies to **all agents, research missions, and contributors** working in `bijmantra-library`. Read it before planning, creating, or modifying a mission. Its purpose is to prevent mission-number clashes, parallel-branch interference, and accidental promotion of scientific candidates to approved standards. Prioritize code correctness and clarity. Speed and efficiency are secondary priorities unless otherwise specified.

## Required preflight — before every mission

1. **Inspect live remote state.** Fetch the latest default branch, all relevant remote branches, open and recently updated pull requests, mission plans/registries, existing scientific-library governance, and changed-file scopes. Do not rely on a previously cached list or assume that the default branch represents unmerged work.
2. **Identify active and reserved missions.** Record all existing mission identifiers (including suffixes), active research streams, planned next missions, branch ancestry, owners when known, and files likely to overlap. Consider draft pull requests and unmerged branches authoritative coordination signals.
3. **Choose a collision-free identity.** Never reuse an existing global mission identifier or allocate the next number from the default branch alone. Preserve existing numbered phenotyping missions. For the separate Global Seed Standards research stream, use `GSS-001`, `GSS-002`, etc., **only after verifying that the selected identifier is not already in use or reserved**. Other new streams must define and verify their own unique prefix.
4. **Keep work isolated.** Prefer the established directory conventions and a dedicated branch. For Global Seed Standards, propose work under `scientific-library/seed-standards/`; verify the path is free and consistent with current governance before creating it. Do not mix seed-certification requirements into biological trait definitions or modify `scientific-library/phenotyping/` without an expressly approved cross-stream change.
5. **Respect dependencies and branch ancestry.** Identify the exact foundation branch/commit and schema version on which a mission depends. Where the foundation is an unmerged draft, do not silently substitute `main`, rebase other work, or treat the draft as approved. Pin the baseline and disclose its review status.
6. **Preserve other agents' work.** Do not modify, merge, close, force-push, rebase, or delete another mission's branch or pull request. Do not overwrite another agent's candidate pack, evidence, source registry, lockfile, governance, or validation contract. Treat concurrent changes as conflicts to report, not to resolve silently.
7. **Separate research from approval.** Scientific/regulatory evidence, source provenance, versions, effective dates, original identifiers, and reuse permissions must be explicit. Candidate research and passing automated validation do **not** constitute scientific, legal, regulatory, publication, or production approval. Observe the repository's human review and rights gates.
8. **Use the correct change-control route.** Normally submit mission work on a dedicated research branch via a **draft pull request** targeting its correct foundation, and stop at the independent review gate. A direct commit to `main` is permitted only when **explicitly requested by the repository owner** and scoped to the requested change; it does not authorize merging or rewriting unrelated research.
9. **Recheck immediately before writing.** Refresh the target branch head and competing branch/pull-request changes; ensure the chosen path, mission identifier, and intended files still do not collide. Never silently replace or overwrite a concurrent edit.
10. **Report the audit trail.** At completion, state the selected mission identifier and namespace, branch, base commit, touched files, validation results, remaining conflicts/uncertainties, pull-request link or direct-main commit link, and whether any merges or approvals occurred.

## Current collaboration model (check live state; never assume it is still current)

- Scientific phenotyping missions already occupy the global `Mission 001` onward series, including review suffixes such as `001B`, `003B`, and `005B`.
- The scientific-library foundation and crop research submissions may be on **draft, unmerged branches**. Inspect these before selecting a base.
- `scientific-library/phenotyping/` owns the existing phenotyping candidate research stream. Global Seed Standards is a distinct research stream and should use the verified `GSS-###` namespace.
- The repository holds candidate scientific knowledge, not application runtime data. Do not alter AuMatiKaya, Ambika, or BrAPI-GenX as an incidental part of a library mission.

**If the preflight cannot establish a safe mission identity, base, or non-overlapping scope, stop mutations and report the blocker.** Never claim an unverified absence of conflicts.
