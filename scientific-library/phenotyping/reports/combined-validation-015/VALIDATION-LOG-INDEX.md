# Validation-log index

The executable run at https://github.com/denishdholaria/bijmantra-library/actions/runs/48534154151 contains the complete step log (Git merges, validation output and unit-test results). The artifact-preserving rerun is at https://github.com/denishdholaria/bijmantra-library/actions/runs/48534306655.

Generated artifacts are named mission-015-combined-integration-evidence and include:
- results.json — machine-readable stages, tested commit inputs, final counts and final tree/commit hashes.
- command-log.json — exact commands, return codes and retained output excerpts.
- 14 generated Mission 015 Markdown evidence reports.

The initial successful run produced the reports locally, but the uploader omitted the hidden .mission015-results directory; this omission was subsequently corrected in commit 2b8e374e9d47a26a23014867182276486387b0e1. Do not claim the original run included a downloadable artifact. If the later upload fails, the engineering run logs remain the record, but artifact-delivery gate stays open.
