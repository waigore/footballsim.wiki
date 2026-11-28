# Evidence — issue #497

- Issue: https://github.com/waigore/footballsim/issues/497 (container #496)
- PRs: wiki `master` `c6e2017` (rules + record) and this page; repo docs merged
  [footballsim#502](https://github.com/waigore/footballsim/pull/502)
- Design: [DR-20261128-33](dr-20261128-33)
- Platform(s) exercised: none — documentation only, so no screen and no runtime
  path is claimed

## Expected

From the issue's acceptance list:

1. Design Record accepted and linked from Season.
2. Season states Spain's bands, Spanish bracket settle, B-team block and floor
   in plain English.
3. Out of scope (Primera Federación, Copa/Supercopa for this theme) is explicit.
4. Deferred / requirements non-goal note updated when the pair ships, or
   prepared in the same change.
5. Behaviour playable on desktop and mobile (or explicitly scoped otherwise).
6. Wiki updated if rules change (follow-up confirmed).

## What was written

| Page | Change |
|------|--------|
| [DR-20261128-33](dr-20261128-33) | New record: Spain is a pair — six ambiguities, the cascade, the bracket settle, the filial block, the floor, the Copa handover |
| [Season](season) | Competitions list, the own-rules row, the standings note, the linked-tier paragraph and table (Spain `La Liga · La Liga 2 (20 · 22)`), a new §Spanish place bands with the bracket and the filial block, the play-off format table row, the level-tie exceptions, the deepest-tier floor, and Out of scope |
| [Design Records](design-records) | Newest-first index row |
| [Design Changelog](design-changelog) | Newest-first entry |
| `docs/requirements.md` | Licensed-data non-goal reads "beyond the English chain and Spanish, German and Italian pairs", cites DR-28-33 |
| `docs/deferred.md` | Same row names the pairs and DR-28-33; the out-of-scope row adds the Primera Federación |

Copa del Rey and Supercopa stay under
[#455](https://github.com/waigore/footballsim/issues/455); the rule page records
only the handover — when both ship, real `LL2` clubs feed the Copa entry pool.

## Logs

`python3 tools/lint_docs_words.py` on the PR branch:

```text
docs/deferred.md        499  ok
docs/requirements.md    500  ok
All 12 docs ≤ 500 words.
```

Wiki push:

```text
c6e2017 Spain is a pair: La Liga drops three, La Liga 2 promotes through its bracket (#497)
```

## How the rules were grounded

- **The chain.** La Liga 20 clubs, three direct drops; Segunda División 22
  clubs, 42 matchdays, 1st–2nd up automatically and 3rd–6th into a four-club
  bracket for the third place. That is three up against three down, so the
  existing pyramid swap needs no new arithmetic.
- **The bracket.** RFEF `Bases de competición` for Segunda División 2025/26
  (Circular 98, arts. 13–15), as recorded on the issue: two-leg semi-finals with
  the lower-placed club at home first, a two-leg final, no away-goals rule, and
  no penalties — an aggregate level after the return's 90 minutes goes to extra
  time and then to the higher regular-season place.
- **The filial block.** Reserve sides cannot be promoted, so the two automatic
  places and the four bracket places are filled with the highest-placed eligible
  clubs; the next eligible club takes a filial's slot. The seed has no flag to
  read, so the record adds `club.reserve_of` rather than a name test in the
  season loop — that column is data workstream #500's to fill.
- **The floor.** Primera Federación is out of scope, so La Liga 2's 19th–22nd
  read `RELEGATED` with nowhere to go, exactly as the National League and Serie B
  already do.

## Notes

This run closed the **wiki** workstream of #496. The rules page is now the
source of truth the sim (#498), UX (#499) and data (#500) sub-issues implement
against; nothing in `scripts/`, `ui/` or `tests/` changed, and acceptance item 5
(playable on desktop and mobile) belongs to #498/#499, not here.
