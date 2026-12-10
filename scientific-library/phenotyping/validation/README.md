# Mission 001 validation

Requirements: Python 3.11+ and jsonschema>=4.18 (Draft 2020-12). From repository root:

    python -m pip install -r scientific-library/phenotyping/validation/requirements.txt
    python scientific-library/phenotyping/validation/validate.py

The checker validates all source, record, manifest, workflow and report schemas; source foreign keys; local record references and version; origin/rights restrictions; candidate status; duplicate definitions/external identifiers; type-specific variable references; method/scale revisions; and a deliberate set of mutation failures. It verifies Git blob SHA-1 locks for fixtures if a lockfile is supplied.

The 001 fixtures are synthetic. They test JSON validity, domain independence and contract invariants, NOT agronomic protocol validity or licence clearance. Separate scientific and rights approval remains necessary. A future production validator must additionally verify remote dependency digests, mathematical expression parsing, source term resolution and reviewer signatures.