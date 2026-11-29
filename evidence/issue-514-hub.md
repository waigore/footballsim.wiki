# Evidence — issue #514 (league hub plan rows slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: sixth slice; hub plan rows on Controls, merged
- PRs: https://github.com/waigore/footballsim/pull/684 (merged)
- Platform(s) exercised: macOS arm64, 1600x900 window; phone pose forced at
  `--ui-scale=2.0` (design space 800x450)

## Expected

From #514 and the owner's landing order (… → fixture picker → pre-match chrome →
**league hub sheets** → encyclopedia): the hub's "Today's Fixtures" surface
leaves the paint path. Every fixture the day carries becomes a Control — a
pending row or a played result block — together with its AUTO / WATCH pill and
its league heading, laid out from the same geometry the sheet already computes.
The club-name long-press zones must keep working, and desktop + phone both keep
their readable pitch and tap floor.

## Proof

### New widgets

`ui/components/plan_row.gd` is one fixture card. A pending game reads kick-off
time, home, `v`, away and an optional TOP-6 tag; a played game reads FT, the
score, both club headings and one line per event under the club that earned it.

`ui/components/result_mark.gd` draws the goal / own-goal / yellow / red /
injury mark from shapes (`Panel` dot, `ColorRect` bar) instead of `draw_circle`
and `draw_rect`.

`ui/components/plan_chip.gd` is the AUTO / WATCH / FOLLOWED pill, styled from
the Theme like every other door.

`scripts/ui/plan_row_strip.gd` pools rows, chips and league headings, settles
them from `LeaguePlanSheet.layout`'s items, hides what the day no longer needs,
and republishes the club name zones the long-press menu reads.

### Scrolling

`LeagueBody` gains a content layer (`attach_layer`); `LeagueScreenPages`
settles the strip into it and the body offsets the layer by `-TOP - scroll`, so
the Controls travel with the painted chrome instead of being redrawn.

### Desktop frame (1600x900)

| screen | image |
|--------|-------|
| league-hub | ![](images/issue-514-hub-desktop-1600.png) |

Two played results read `2 – 0` and `1 – 1` with their event lines (a gold goal
dot, a yellow card) under the correct club; the eight pending fixtures keep
their AUTO pill; the PREMIER LEAGUE · GW 2 heading sits above the block; BACK,
the drawer door and CONTINUE hold their header corners.

### Phone pose

At design ~800x450 the rows grow to the tap floor, the AUTO pills grow with
them, and the event lines stay inside their club column.
![](images/issue-514-hub-phone-1600.png)

### Logs

```text
$ gd-tools test tests/test_ui_plan_rows.gd
17 passed

$ gd-tools test --coverage --parallel 4 tests/test_ui_plan_rows.gd \
    tests/test_league_sheets.gd tests/test_league_ui.gd \
    tests/test_league_interest.gd tests/test_interest_long_press.gd \
    tests/test_multi_ui.gd tests/test_ux_parity.gd tests/test_league_doors.gd
202 passed

$ gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (93% vs 80% required)

$ python3 tools/lint_ui.py
canvas points: 274 (outside allowlist: 107; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views)

$ python3 tools/lint_no_comments.py
All 475 in-scope .gd files are comment-free.

$ python3 tools/select_impacted_tests.py --check-complete
impact map complete (490 paths)
```

## Notes

- Two paint functions retire: `LeaguePlanRows.paint_fixture` and
  `paint_toggle`, plus `LeaguePlanSheet.draw`. `LeaguePlanSheet.layout` stays —
  the Europe sheet still lays its "tonight" list out through it.
- The canvas total does not rise (274, 107 outside the allowlist): the hub's
  painted chrome is unchanged, only its rows moved.
- Two bugs the frames caught, both worth recording:
  1. The body's paint transform subtracts its own `position.y` (the 58-unit
     header), so the Control layer has to offset by `-TOP - scroll`, not
     `-scroll`; otherwise every row draws 58 units low.
  2. `refresh()` clears the name map before painting and the paint pass used to
     fill it, so the strip has to republish its zones from the paint pass or the
     long-press menu goes dead on the hub.
- The strip rides the narrow `league_ui` impact domain and the new suite is
  registered there, so tier 1 stays inside its five-minute budget.
- Still open on #514: the rest of the league sheets and the encyclopedia.
