# PACK-EXPAND-024 validation report

**Mission:** PACK-EXPAND-024 — apple characterization descriptor completion.
**Workflow:** direct commit to `main` (authorized by the repository owner on
2026-12-21); no branch or pull request.
**Start commit:** `562d658a2f55250183583b0e225cd15fa4355268`.
**Date:** 2026-12-22.

All commands below were run from the repository root. Results are copied from
the actual terminal output of the final runs, not reconstructed.

## Commands and results

| Check | Command | Result |
| --- | --- | --- |
| 024 regression tests | `python3 -m unittest scientific-library/phenotyping/validation/test_pack_expand_024.py` | **OK** — 8 tests |
| Repository validator | `python3 scientific-library/phenotyping/validation/validate.py` | **PASS** — 20 locked fixtures, 2 synthetic examples, 45 candidate packs, 9 legacy mutations |
| Phenotyping test suite | `python3 -m unittest discover -s scientific-library/phenotyping/validation` | **OK** — 217 tests |
| Knowledge-operations suite | `python3 -m unittest discover -s scientific-library/phenotyping/knowledge-operations/tests` | **OK** — 28 tests |
| CO ingestion suite | `python3 -m unittest discover -s scientific-library/phenotyping/external-sources/co-ingestion -p 'test*.py'` | **OK** — 26 tests |
| Post-merge integrity checker | `python3 scientific-library/phenotyping/reports/postmerge-integrity-018/check_postmerge.py --out /tmp/opencode/postmerge-024.json` | 0 defects; 3,486 records, 158 sources, 3,486 unique ID/version pairs, 45 packs |
| Source hash verification | `sha256sum /tmp/opencode/manuals/apple.pdf` | **MATCH** — `905f829157aee385f6f4caae21d38ee85107fb502f647127a675086458e2cb16` |

The validator prints the standing notice that all scientific definitions are
synthetic candidates and that no scientific, licence or architectural
publication approval is granted. That notice applies to this mission.

## What the 024 tests prove

`scientific-library/phenotyping/validation/test_pack_expand_024.py` adds eight
offline, deterministic tests:

1. **Counts, slugs and ID continuity** — the pack moves from 64 to 112 records
   and from 16 to 28 trait slugs; the 48 new records occupy ID/file suffixes
   65–112 with no gaps; the twelve new slugs are exactly the selected
   characteristic set; each slug has one trait, method, scale and variable
   record; source list stays at one source (`sources/01-source.json`); all
   IDs and local codes are unique.
2. **Pre-existing records and source byte-unchanged** — all 64 pre-024 record
   files still match the SHA-256 captured before generation, those earlier
   hashes remain in the lock file, and source 01 matches its pre-mission hash.
3. **Source metadata unchanged** — existing source 01 still carries release
   `TG/14/10 (2023-10-24)`, `licence_status: unverified`,
   `redistribution_allowed: false`, the UPOV publisher/title/URL and its
   original locator with the PDF SHA-256; the baseline records the exact PDF
   SHA-256 and hash match.
4. **New-record integrity** — every new record is `candidate` with
   `evidence_class: verified-primary`, cites only source 01, carries the full
   PDF SHA-256 and expected characteristic/type/method/key/stage/page locator,
   sets `source_release: "TG/14/10 (2023-10-24)"` and accessed date
   `2026-12-22`, contains no review/approval wording anywhere in its JSON,
   uses *Malus domestica* scope, and resolves variable chains to
   trait/method/scale records with the same local-code base and namespace,
   with `experimental_verification: none`, `comparability: insufficient
   evidence` and `documentation_level: D2`.
5. **Scale semantics** — all twelve scales have consecutive integer
   `allowed_values` `1..N`, no `unit`, no invented minimum/maximum, and state
   descriptions matching the printed UPOV states; the four PQ characteristics
   (3, 13, 30, 33) are nominal, the eight QN characteristics are ordinal, and
   the 13-state eating-maturity and 6-state over-colour-pattern scales are
   exact.
6. **Method caveats preserved** — every new method has procedure, sampling
   unit and assumptions containing an explicit declaration requirement; tests
   check characteristic-specific caveats including ramified-only tree habit,
   vernier caliper and middle-third dormant shoots, leaf Ad. 7 references,
   distal-half predominant margin incisions, flat versus flat-with-reflexed
   margins, second/subsequent flowers at anther dehiscence, no Ad. 25, bloom
   removal and no absent over-colour state, Ad. 33 state-3 “only stripes (no
   flush)” label, penetrometer without printed force unit, and tree/cold-chamber
   eating maturity with starch degradation and no printed BBCH stage.
7. **Programme threshold and totals** — all 45 packs remain at or above 16
   distinct trait slugs, and the programme total is at least the 3,486-record
   snapshot (append-only).
8. **Pack report, locks and docs** — report total, `coverage_domains`, the
   new unresolved items (ramified/PQ/grouped-state caveats, sampling methods,
   bloom/absent-state issue, penetrometer and eating-maturity caveats,
   CO_370 none-found/incompatible rationale, legacy locator disclosure and
   operational supersession of record 18's deferred note) and validation note
   match; every lock hash matches the current file and earlier lock values
   are unchanged; README records the mission and 112-record total; crosswalk
   records all twelve lookups and the verified CO_370 incompatibilities; every
   new trait domain appears in the report.

## Updates to earlier regression tests (append-only tolerance)

Adding apple records changes live counts that earlier snapshot tests pinned:

- `test_pack_expand_004.py`: `cutoff` now includes `"apple": 64` so era-004
  assertions scope to suffixes ≤ 64 and allow the append-only 024 additions
  while keeping exact snapshot checks for other packs and all pre-existing
  record hashes unchanged.
- `test_pack_expand_014.py`: `post_014_growth` now includes `"apple"` so the
  014 coverage snapshot allows append-only growth; exact snapshot checks for
  all other packs remain.
- `test_pack_expand_015.py`: `post_015_growth` now includes `"apple"` so the
  015 coverage snapshot allows append-only growth; exact snapshot checks for
  all other packs remain.
- No expected SHA-256 or lock value was changed. No test was deleted.
- `test_pack_expand_024.py` fixes the post-024 record count and suffixes, and
  was run before writing this report.

## What was not done

- No source PDF, table, figure or long quotation is committed. The UPOV
  TG/14/10 manual was read from the verified local copy; only paraphrases with
  characteristic/explanation and printed-page locators are recorded.
- No re-measurement, field trial or laboratory assay was performed.
  `experimental_verification` remains `none`.
- No CO mapping was accepted; CO_370 was inspected locally and no compatible
  candidate was found for the twelve characteristics.
- No reviewer approval, licence determination, regulatory verdict or
  publication approval was requested or granted.

## Structural pass is not scientific approval

`validate.py` and the unit suites check schema, references, counts, hashes and
lock integrity. They do **not** establish that the paraphrases are
scientifically complete, that the grouped UPOV states or sampling protocols
are suitable for a particular trial, or that the source may be redistributed.
Those remain human questions.
