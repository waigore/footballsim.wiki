# Evidence — issue #874

- Issue: https://github.com/waigore/footballsim/issues/874
- PRs: https://github.com/waigore/footballsim/pull/889
- Platform(s) exercised: Linux desktop (1600x900, Godot 4.7.2 under xvfb) for
  the chrome shots; headless Godot 4.7.2 (`gd-tools`) for the door, key and
  release checks

## Expected

`CREATE SEASON`, `CONTINUE` and every `BACK` flip their door to a loading label,
block the rest of the league screen while they work, and always restore the
label and input afterwards — success, failure and early return alike. A double
press or another door during the busy window does nothing.

## Proof

### Screenshots

The hub, ready. `CONTINUE` is the live gold door:

![hub ready](images/issue-874-league-hub-ready.png)

A `CONTINUE` that is waiting on its day advance. The door reads `◌ CONTINUING`
in the dimmed, disabled style a clip's `◌ LOADING` uses, and the rest of the
screen takes nothing:

![hub busy continue](images/issue-874-league-hub-busy-continue.png)

The wizard's `CREATE SEASON` while the season is being built:

![wizard busy create](images/issue-874-league-wizard-busy-create.png)

### Logs

`tools/league_busy_shots.gd` holds the busy window open and presses other doors
inside it:

```text
SHOT league_hub_ready
BUSY busy=true door=continue held_mode=true held_date=true
SHOT league_hub_busy_continue
BUSY released=true
SHOT league_hub_after_continue
SHOT league_wizard_busy_create
EXIT season=busy-evidence
```

`held_mode` is the table door that did nothing; `held_date` is the second
`CONTINUE` that did not move the clock.

`tests/test_league_busy.gd`:

```text
Test Results
Total  Passed  Failed  Skipped  Duration
    6       6       0        0   18.2s
```

Covers: create flips `◌ CREATING` and blocks `BACK` until it lands on the hub;
continue flips `◌ CONTINUING`, swallows a second press and holds the clock; a
repaint keeps the flip; a busy screen takes no door, key, text key or scroll and
its doors are not hit-hot; a work that returns early still releases the gate; and
`BACK` locks during the navigation and leaves the screen unlocked afterwards.

The impacted tier-1 set (56 suites, `python tools/select_impacted_tests.py
--base origin/main`) passes, including the door suites that drive create,
continue and back through the real shell
(`test_league_doors`, `test_league_ui`, `test_league_system`,
`test_league_panel_ui`, `test_league_cup_ui`, `test_league_europe_ui`,
`test_league_nav_stack`, `test_multi_league`, `test_market_ui`).

## Notes

- One gate, one place: `scripts/ui/league_busy.gd` claims the door, remembers
  which door is waiting, flips that door in `LeagueScreenPages.refresh()`, and
  releases on every exit path.
- Create and Continue paint the flip on the pressed frame and run their work on
  the next `_process` tick. `BACK` is a navigation, not a wait: it takes the same
  lock and runs inside it, so it never flashes a waiting label — a one-frame
  flash on an instant page change is flicker, not feedback.
- The long wait itself is #875's job (defer or chunk create and continue); this
  page covers the chrome, the lock and the guaranteed restore.
- Wiki: [UX — League season](../ux/league-season) carries the busy door in its
  chrome list and its States table.