# Scientific crop-pack validator (Mission 001B)

Requires Python 3.11 or newer and the JSON Schema dependency in validation/requirements.txt.

From the repository root, run:

    python -m pip install -r scientific-library/phenotyping/validation/requirements.txt
    python scientific-library/phenotyping/validation/validate.py
    python -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py' -v

The main command preserves validation of the 20 legacy synthetic cotton/rice records, their Git-blob SHA-1 fixture locks and nine deliberate mutations. It also invokes crop_packs.py, which recursively discovers every independent candidate crop pack under scientific-library/phenotyping/crops.

Each new pack must contain a manifest, report, source records, scientific records, README and initial record-locks.sha256.json. Manifest record_files, source_files, report_file and optional workflow_files must enumerate all scientific JSON files, with no orphans, symlinks or unsafe file references. For a NEW pack only, create initial locks using:

    python scientific-library/phenotyping/validation/crop_packs.py --write-locks scientific-library/phenotyping/crops/cotton/0.1.0

The lock creator refuses to overwrite an existing lock. A change to locked contents, even if scientifically well intentioned, requires a new version and independent review. A developer who edits BOTH the file and its lock can evade self-contained hash comparison; branch review and controlled release signing are therefore necessary for immutable historical releases.

For explicitly referenced dependencies, exact local pack ID, version and raw manifest SHA-256 digest are mandatory. Remote dependency fetching is not supported. Source publisher/releases and external IDs must agree; type-specific references, namespaces, scales, safe arithmetic syntax and optional workflow references are checked. No formula is executed by the validator.

The adversarial tests verify cotton, rice and a from-scratch independent maize candidate pack, plus negative mutation cases. All run in the GitHub Actions scientific library workflow.

Passing structural validation is NOT scientific correctness, qualified reviewer approval, proof of redistribution rights, or permission to deploy a candidate into the applied G1 vocabulary service.
