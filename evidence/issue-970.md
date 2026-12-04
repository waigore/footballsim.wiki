# Evidence — issue #970

- Issue: https://github.com/waigore/footballsim/issues/970
- PRs: https://github.com/waigore/footballsim/pull/1103
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900 and 2540x1420; headless suite (`test_ui_plan_rows.gd`)
- Design record: [DR-20261203-11](dr-20261203-11) (Reservations clause amended)

## Expected

Every fixture row paints its left gutter. A pending row prints its kick-off
time; a played row prints `FT` in the same slot, and a forfeit or void row names
that instead. No row starts an unlabelled 30-unit indent, and the club names keep
one left edge whether the row is pending or settled.

## What was wrong

The gutter was sized and reserved but never painted on a settled row. Two
separate faults:

- `PlanCompactCard` (the hub's played scorecard) had no status label at all, so
  the reserved slot stayed blank.
- `PlanRow.show_result` did place `FT`, but with `width = 0.0` into a
  `clip_text = true` label, so the token was clipped away; it also hard-coded
  `FT` for a forfeit.
- `LeaguePlanRows.token` preferred `kickoff_time` over the played state, so a
  settled row on a save that stores times would have printed the time it was due
  to start instead of `FT`, and the gutter could shrink at the whistle.

## Proof

### Pending rows — the time is painted

A generated season's opening day holds `12:30` / `15:00` / `17:30`:

![pending, 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-hub-pending-1600.png)

The same list at 2540x1420:

![pending, 2540x1420](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-hub-pending-2540.png)

### Played rows — `FT` in the same gutter

The same list after the day settles. Every row now reads `FT` in gold at the
gutter inset, on one column, with the club names on one left edge:

![played, 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-hub-played-1600.png)

At 2540x1420:

![played, 2540x1420](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-hub-played-2540.png)

### The calendar day list reads the same token

A played day's cards under the month grid, `FT` before each home name:

![calendar day, 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-calendar-played-1600.png)

![calendar day, 2540x1420](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-calendar-played-2540.png)

### Europe Tonight shares the gutter

The Europe sheet's plan list is the same `PlanRowStrip`, so it settles the same
way:

![Europe tonight, 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-europe-1600.png)

![Europe tonight, 2540x1420](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-970-europe-2540.png)

### Read back from the live game

`tools/gutter_shots.gd` boots the real scene, creates a generated season, measures
the hub rows, advances the clock to a fully played day, and re-measures:

    pending   1600x900  lead=42  row kick=12:30  x=8  w=38  home_x=54
    played    1600x900  lead=42  card home_x=54  (FT painted at KICK_INSET)
    pending   2540x1420 lead=29  row kick=12:30  x=8  w=26  home_x=41
    played    2540x1420 lead=29  card home_x=41

The lead is unchanged between the pending and played poses at both sizes, so
settling the day does not move a single club name.

### Suite

`tests/test_ui_plan_rows.gd` pins the contract — a played hub row prints `FT` at
the gutter inset with a non-zero width, never a stored kick-off time; a forfeit
reads `FORFEIT` and a void `VOID`; the gutter never shrinks at the whistle; every
token a list prints fits the gutter; Europe Tonight sizes its gutter from the
shared helper; the revealed result row and the calendar day card both place the
token with its own measured width.

Each new case was proven red first by restoring the pre-fix body, then green.

Full impacted set (22 suites, 442 tests): all passed.

    gd-tools test --coverage --timeout 300 --parallel 4 $(
      python tools/select_impacted_tests.py --base origin/main)

## Notes

Layout only; the simulation rules are untouched. The wiki's `ux/league-season`
bullet on where a plan row's left edge falls now says the gutter is always
painted, and DR-20261203-11's Reservations clause is amended in place rather than
superseded.
