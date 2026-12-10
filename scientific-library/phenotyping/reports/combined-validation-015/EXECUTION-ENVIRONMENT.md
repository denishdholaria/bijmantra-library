# Execution environment and reproducibility

Initial local container check: git ls-remote to github.com failed due to DNS resolution; no live local clone could be made. GitHub Actions was chosen as the safe executable fallback.

Executed runner: GitHub Actions ubuntu-latest, Python 3.11.18, Git 2.56.1, actions/checkout@v4 with full Git history, actions/setup-python@v5; validated installed dependencies from the repository's unmodified requirements.txt. The dedicated job has **contents: read**, does not persist checkout credentials, and issues no Git push.

The committed run_rehearsal.py creates temporary detached Git worktrees from the pinned main and original finger millet commits; it performs real git merge --no-ff --no-edit commands, runs Python scientific-library validation, records the exact local commits/tree hashes, runs additional identity checks and cleans up disposable worktrees. The combined merge commit is intentionally not a remote object.

Executed workflow: https://github.com/denishdholaria/bijmantra-library/actions/runs/48534154151. Evidence-preserving rerun: https://github.com/denishdholaria/bijmantra-library/actions/runs/48534306655. Machine results and command logs are generated as results.json and command-log.json. The first run's artifact upload missed hidden files; this did not alter its successful test execution. The workflow now includes include-hidden-files: true and if-no-files-found: error.

To reproduce, push a new authorized update to the isolated mission branch and inspect the read-only GitHub Actions workflow. Do not run a real PR merge to reproduce this rehearsal.
