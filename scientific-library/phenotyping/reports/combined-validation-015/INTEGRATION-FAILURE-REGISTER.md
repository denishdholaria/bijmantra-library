# Integration failures and limitations

**Engineering merge and validator failures in initial executed run: NONE.** The script reported zero errors, all required crop and review merges returned exit code 0, and the combined identity checks returned PASS.

Operational evidence issue OBS-015-01: the first workflow run's upload-artifact step logged "No files were found" because hidden paths were excluded by default. Root cause was the uploader configuration, not failure of the integration itself. Corrected to include-hidden-files: true and if-no-files-found: error; verification target: https://github.com/denishdholaria/bijmantra-library/actions/runs/48534306655.

Review gates still open (not test failures): foundation canonical identity, original external ontology references, candidate-versus-approved semantics, copyright/source rights, historical record approval policy, and scientific quality of crop-specific methods and finger millet source distinctions. Keep these as human decisions, not validator errors.

No original candidate record was deleted or altered to obtain a passing run.
