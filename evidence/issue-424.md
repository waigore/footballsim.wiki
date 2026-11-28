# Evidence — issue #424

- Issue: https://github.com/waigore/footballsim/issues/424
- Parent: #420 — shipped by [PR #464](https://github.com/waigore/footballsim/pull/464);
  see [evidence/issue-420](issue-420).
- Remap carried by [PR #468](https://github.com/waigore/footballsim/pull/468),
  which ships #411 / #413 and rebuilt the seed on top of Italy.
- Platform(s): data only (authoring time); seed read by desktop and mobile.

## Expected

`SA` and `SB` come from ESPN (`ita.1` / `ita.2`) with 20 clubs and a 2026–27
calendar each, and their ratings come through the same Sofifa-sheet remap as
every other competition — scraped where matched, synthesized where not, every
card derived from its own sub-stats. The seed is rebuilt at a new
`db_version` and `verify` is green.

## Proof

The remap runs from the committed sheet, so the whole pass is offline:

```text
$ python tools/pl_snapshot.py ratings --bump-version
ratings PL: XI 212/220 (96.4%), squad 350/366 (95.6%)
ratings LL: XI 200/220 (90.9%), squad 451/520 (86.7%)
ratings BL: XI 184/198 (92.9%), squad 422/468 (90.2%)
ratings SA: XI 186/220 (84.5%), squad 420/520 (80.8%)
ratings SB: XI 175/220 (79.5%), squad 365/520 (70.2%)
ratings: 18405 sheet rows, db_version 15
$ python tools/pl_snapshot.py build && python tools/pl_snapshot.py verify
seed: 17 competitions, 354 clubs, 7905 players, starters 3894, db_version 15
verify: OK
```

Italy on the shipped seed (`data/pl_snapshot.json`):

```text
SA  20 clubs  520 players  all 34 sub-stats 520/520  sheet-matched 420  fixtures 380 (2026-08-22 → 2027-05-30)
SB  20 clubs  520 players  all 34 sub-stats 520/520  sheet-matched 365  fixtures 380 (2026-08-21 → 2027-05-14)
```

`metadata.ratings_source` reads `Sofifa-sourced EA FC 26 player sheet
(fc_sheet.csv), every card derived from sub-stats`, and `verify` refuses a seed
whose player is missing a sub-stat or whose stored card does not re-derive from
its own sheet — the same gate the English, Spanish and German competitions pass.

The 100 SA and 155 SB players the sheet does not name are synthesized from their
role and club baseline, then derived through the same formulas; no competition
ships a private ratings scheme (see [player-attributes](player-attributes)).

## Notes

- One source per run: ESPN for league data, the committed FC sheet for ratings.
- The calendar and rules (20 clubs, 38 matchdays, Serie B's playoff and playout
  rules) landed in #464; this page covers the ratings path on top of them.
