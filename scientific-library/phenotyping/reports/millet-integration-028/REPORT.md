# Mission 028 — Millet Integration Rehearsal & Candidate Baseline 0.2.0 Proposal

- **Status:** `CANDIDATE_READY` (rehearsal evidence only — **no merge, tag, baseline release or approval**)
- **Branch:** `research/millet-integration-readiness-028` · **Base:** `8259a47…`

## Disposable rehearsal (actual merges, then discarded)
Worktree from `origin/main`, sequential `--no-ff` merges, no conflicts:

| Order | Branch head merged |
|---|---|
| 1 | foxtail `e266f480a794885b16e52eb69a53ed2129d69b06` |
| 2 | little `700b7f0d54ae68eb6e27cbdb174ba0d329e44c98` |
| 3 | barnyard `6a1c72cdd0eb05380ac9ff82582df9509211b640` |
| 4 | kodo `1539c7dc817040eb565a10261efc33e43a77f475` |
| 5 | proso `59d3193db83037ded805ebc0ad59a33b5695a57d` |

Disposable combined HEAD `54e249bf829ed01bd1db4328e6fa12751d1b5798`, tree `5099272797a2b01ad200bede49ec992e3a9dec26` (**discarded after testing — not pushed, not merged**).

Results on combined tree: `validate.py` **PASS (15 packs)**, 30 unit tests **OK**, 571 records / 571 unique `(id,version)`, 0 duplicates. No pack excluded.

## Candidate Baseline 0.2.0 proposal (not published)
Admit-to-repository-wave (pending M027 human review + rights): foxtail (20 rec), little (16), barnyard (16), kodo (16), proso (16) = 84 new candidate records on top of Baseline 0.1.0 proposal (487). Merge order above is conflict-free. Proposal only — naming "0.2.0" becomes official only with owner authorization after M027 gates close.

**Gate:** BLOCKED_HUMAN_REVIEW for any actual merge/tag (M027 packets). Reproduce: checkout main `8259a47…`, merge the 5 heads in order, run validator + unit tests.
