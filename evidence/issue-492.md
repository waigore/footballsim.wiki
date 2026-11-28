# Evidence — issue #492

- Issue: https://github.com/waigore/footballsim/issues/492
- PR: [#503](https://github.com/waigore/footballsim/pull/503) — merged into `main` as `292639a`
- Platform(s) exercised: macOS arm64 — Godot 4.7.2 headless suites, plus one
  windowed 1600×900 run for the poses below.

## Expected

- An injury from any competition keeps the player out of every competition until
  the return date.
- Suspensions are scoped to the competition that booked them: a league ban does
  not empty a cup XI, and a cup red does not empty the league XI.
- Cup and UEFA cards are recorded per competition; only a straight red or second
  yellow bans, for one match in that competition.
- A ban unserved when the competition ends carries into next season.
- Pre-match `OUT`, Strongest XI and encyclopedia absence marks follow the
  fixture's competition.

## Proof

### Screenshots

Chelsea carry a Carabao Cup red (R. Sánchez) and a muscle injury (R. James) on
24/AUG/2026. The cup briefing lists **both**; the league briefing for the same
club lists **only the injury**; the encyclopedia marks both with their return.

![Chelsea's Carabao Cup briefing lists the cup ban and the injury](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-492-prematch-cup.png)

![Chelsea's league briefing lists the injury but not the cup ban](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-492-prematch-league.png)

![Chelsea's club page marks the ban and the injury in the STATUS column](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-492-encyclopedia-squad.png)

![The club page above the squad table](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-492-encyclopedia-club.png)

The ban reads `BACK AFTER SEASON` because the Carabao Cup ran out of fixtures for
Chelsea in this save — the row survives and would be served in the club's next
Carabao Cup tie, which is the carryover rule.

### Logs

The two suites that pin the rules (21 cases in `test_season_availability.gd`,
17 in `test_season_rollover.gd`):

```text
$ HOME=/tmp/gdhome gd-tools test tests/test_season_availability.gd tests/test_season_rollover.gd
                  Test Results
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│    38 │     38 │      0 │       0 │    9.33s │
└───────┴────────┴────────┴─────────┴──────────┘
[OK] All 38 test(s) passed.
```

The whole tier-1 impacted set for the change (52 suites):

```text
$ HOME=/tmp/gdhome gd-tools test --parallel 4 --timeout 240 $(python tools/select_impacted_tests.py --base origin/main)
│   744 │    744 │      0 │       0 │   75.35s │
[OK] All 744 test(s) passed.
```

The pose harness's own output (the shot script is a scratch tool, not shipped):

```text
BAN R. Sánchez INJ R. James
SHOT issue492_prematch_cup 1600x900
SHOT issue492_prematch_league 1600x900
SHOT issue492_encyclopedia_club 1600x900
SHOT issue492_encyclopedia_squad 1600x900
CUP EFLC CLUB ENG-CHE1 DATE 2026-08-24 LEAGUE gw02-ENG-MCI1-ENG-CHE1
```

## Notes

- `test_season_availability.gd` pins: a cup red bans the cup and leaves the
  league XI alone (and is served by the next cup fixture, not the next league
  one); a league ban leaves the cup XI alone; a cup injury keeps the player out
  of the league and of Europe; four cup yellows plus four league yellows ban
  nobody until the fifth league yellow, and that ban never appears in the cup;
  a player holds an injury plus bans in two competitions; the cup briefing lists
  only the cup ban while the league briefing lists only the injury; and an
  old-shape save rebuilds both tables on open.
- `test_season_rollover.gd` pins that a two-match ban survives the season
  boundary with its length while the injury is cleared.
- Wiki follow-ups for the issue are done in the same push: Suspensions (new
  "Which competition a ban belongs to" table, the "only the league exists in v1"
  line removed), Injuries (body-wide carryover), Season (Availability and
  Lineups), Domestic cups and UEFA (cross-links), Design Record
  [DR-20261128-34](../dr-20261128-34) with the index and changelog rows, and
  DR-20261125-14's ban-serving clause amended in place.
- The briefing caption in the cup pose still reads the home club's league
  ("League One · matchday 3"): `MatchBilling` captions a fixture from the club's
  own competition. That caption is a separate concern from availability and is
  left untouched here.
