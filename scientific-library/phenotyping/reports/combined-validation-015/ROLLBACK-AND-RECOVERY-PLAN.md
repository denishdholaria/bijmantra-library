# Rehearsal rollback and future recovery

Mission 015 simulates Git commits only inside disposable detached worktrees and removes those worktrees at the end of execution. Nothing is pushed from the workflow; no remote rollback is required.

For any future owner-authorized real integration, record pre-merge branch head, exact source commit, merged tree hash, review approvals and a successful combined validation. Use branch protection and merge-through-PR procedures. If validation fails after an authorized merge, freeze further admissions and use an owner-reviewed git revert of the merge commit (with correct mainline parent for a merge); do not force-push, rewrite source ancestry, remove historical candidate versions or regenerate locks. Re-run all validators and audit downstream dependencies before resuming.

This document supplies a recovery policy, not operational authorization to perform a revert.
