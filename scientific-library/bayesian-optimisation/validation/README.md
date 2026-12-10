# BTO-002 candidate contract tests

Use the scientific-library foundation's pinned jsonschema dependency rather than a duplicated requirements file.

    python -m pip install -r scientific-library/phenotyping/validation/requirements.txt
    python scientific-library/bayesian-optimisation/validation/validate_bto002.py

All examples are fully synthetic, with no accepted plant growth regulator concentrations, laboratory claims, scientific approval or production integration. The 18 negative cases must fail closed; validator exit 0 requires all to be rejected. See BTO-002-VALIDATION.md for field coverage and limitations.
