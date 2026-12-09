# Evidence — issue #1383

- Issue: https://github.com/waigore/footballsim/issues/1383
- PRs: https://github.com/waigore/footballsim/pull/1459 (merged as `47a85fc2`)
- Platform(s) exercised: desktop 1600x900 capture; headless Linux CI for the sim, seed and constraints.

## Expected

Belgium ships as a licensed nation: the Belgian Pro League (`JP`), the Challenger
Pro League (`CPL`), the Croky Cup (`CC`) and the Belgian Super Cup (`BSC`), with
U23 promotion and cup blocks, the CPL 2nd–5th two-leg bracket, the champion's-ground
Super Cup, and live UEFA rank-8 places from the Pro League and Croky Cup.

## Proof

### Screenshots

| Screen | Image |
|--------|-------|
| League hub | ![league hub](images/issue-1383-league-hub.png) |
| Encyclopedia | ![encyclopedia](images/issue-1383-encyclopedia.png) |

### Logs

Seed rebuild and verification:

```text
seed data/pl_seed.sqlite: 53 competitions, 1624 clubs, 31797 players, db_version 43
verify: OK
```

Tier-1 impacted suites (CI selection):

```text
test_belgium_pyramid
test_belgium_cups
test_pl_seed
test_portugal_pyramid
test_league_rules
test_league_sheets
test_english_pyramid
test_market_windows
test_multi_ui
test_pl_stats
test_jobs
test_youth_intake
test_portugal_cups
test_impact_map
```

Other checks:

```text
python tools/constraints/run_constraints_lint.py  -> 27 domains passed
python tools/lint/lint_docs_words.py               -> 36 docs <= 500 words
python tools/lint/lint_no_comments.py              -> comment-free
python tools/lint/lint_arch.py                     -> arch-lint OK
python tools/lint/lint_tools_hygiene.py            -> clean
```

## Notes

- The seed ships 25 leagues, 22 cups, 614 real clubs and 54 real UEFA entrants
  (183 stubs). Belgium's five UEFA stubs resolve to Club Brugge, Union
  Saint-Gilloise, Sint-Truiden, Anderlecht and Gent.
- U23 sides (Club NXT, Jong Genk, Jong KAA Gent, RSCA Futures) never take a
  promotion or play-off place and do not enter the Croky Cup. A senior relegated
  into the U23's tier sends the U23 out as `RELEGATED` with `SENIOR ARRIVES`; the
  Challenger runs one club smaller with no refill.
- Croky Cup ties settle extra time then penalties, the semi-finals are two legs,
  the final is at the Koning Boudewijnstadion, and the winner enters the UEL
  play-off round. The Super Cup is at the champion's ground and sends the cup
  runner-up on a double.
- Wiki rules updated on Season, Domestic cups and supercups, UEFA club
  competitions and Registration and associations. Constraint prose extended for
  `C-GEOM-03/04/05/08/10` and `C-UEFA-09`.
