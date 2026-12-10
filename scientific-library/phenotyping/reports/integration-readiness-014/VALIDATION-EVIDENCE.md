# Engineering validation evidence and limitations
## Supported commands (foundation README)
```sh
python -m pip install -r scientific-library/phenotyping/validation/requirements.txt
python scientific-library/phenotyping/validation/validate.py
python -m unittest discover -s scientific-library/phenotyping/validation -p 'test_*.py' -v
```
The dependency list pins `jsonschema==4.23.0`; requires Python 3.11 or newer.

## Verified separate GitHub Actions outcomes
| Scope | Head commit | Successful push workflow run |
|---|---|---|
| Foundation | `4461e24e43eaa96678999a488586fb99f3ba7460` | [48525111061](https://github.com/denishdholaria/bijmantra-library/actions/runs/48525111061) |
| Cotton | `1cda8e1cbb2f885485fdc8e07205de13e204903e` | [48490696161](https://github.com/denishdholaria/bijmantra-library/actions/runs/48490696161) |
| Rice | `676190868cedad647c8d188f0f27150815428603` | [48492956444](https://github.com/denishdholaria/bijmantra-library/actions/runs/48492956444) |
| Wheat | `9ef6f57a86cbcdfa7a64c708ce273a962bda13cf` | [48499608111](https://github.com/denishdholaria/bijmantra-library/actions/runs/48499608111) |
| Maize | `e39254005b549c44554d0c54cd4946bb27cd5af6` | [48501803518](https://github.com/denishdholaria/bijmantra-library/actions/runs/48501803518) |
| Chickpea | `f0cc22b1b459c49f64e62cbc3bde6f1a64fb6390` | [48506154185](https://github.com/denishdholaria/bijmantra-library/actions/runs/48506154185) |
| Pigeonpea | `fb7c17c8bd274f8b4f2b208a7774a3b7af3e2d8c` | [48508158615](https://github.com/denishdholaria/bijmantra-library/actions/runs/48508158615) |
| Groundnut | `c2c4759e0762eb396e9ad99a573399146eba349e` | [48516328024](https://github.com/denishdholaria/bijmantra-library/actions/runs/48516328024) |
| Sorghum | `2efef4c488f57967f1d70ebf06c9cca6d377d9e2` | [48518188353](https://github.com/denishdholaria/bijmantra-library/actions/runs/48518188353) |
| Pearl millet | `0dd3eaca6665beb2076efcb4c0e5fdbd2148a181` | [48521956385](https://github.com/denishdholaria/bijmantra-library/actions/runs/48521956385) |
| Finger millet (corrected) | `fe086c9e2427956874e2feaf9bd258bbd20d86f9` | [48527930038](https://github.com/denishdholaria/bijmantra-library/actions/runs/48527930038) |
| Finger millet original | `9249f82014ebbc1ed0d5c7596d2211ad682df526` | [48526748088](https://github.com/denishdholaria/bijmantra-library/actions/runs/48526748088) |
| Finger millet independent review | `f5a1bd19ebdcca5da5b3c22c2c25fb6c1753ea2b` | [48525388108](https://github.com/denishdholaria/bijmantra-library/actions/runs/48525388108) |

**Status:** Every listed workflow reported completed/success at inspection. Candidate manifest counts and `candidate` status were also read directly, and ten representative records were checked for explicit scientific definition, kind and status. This does not re-execute or independently prove those checks.

## Gap preventing integration sign-off
The entire combined set of all ten crops was **not built or validated**. Global duplicate `(id,version)`, same-code concept conflicts, original evidence digests, source rights, library orphan rules and composite SHA-256 closures must still be checked on a disposable combined tree. No tests were weakened or validation files modified to achieve a pass.
**Evidence limit (10 December 2026):** GitHub branch, pull request, file lists, selected original repository documents and representative records were inspected. The full combined candidate tree was NOT checked out; a local Git merge, complete record-by-record cross-pack check, Python validation of the combined tree and independent scientific or rights review were NOT executed. All integration recommendations are conditional; no approval is implied.
