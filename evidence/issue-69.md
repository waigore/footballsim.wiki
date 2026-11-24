# Evidence — issue #69

- Issue: https://github.com/waigore/footballsim/issues/69
- PRs: [pull/76](https://github.com/waigore/footballsim/pull/76) (merged 2026-11-24, squash `09eb843`);
  [pull/77](https://github.com/waigore/footballsim/pull/77) (merged 2026-11-24, squash `0a8758e`)
- Platform(s) exercised: Linux x86_64 at 1600×900 under Xvfb (Mesa llvmpipe),
  driven as a phone (`--ui-scale=2.2` → 727×409 design space); headless suites

## Expected

Every player-facing screen whose laid-out content is taller than the viewport
scrolls, on touch and desktop alike. The league table, calendar, hub, reports
and load list included; the encyclopedia already passed. A finger drag (and the
desktop wheel, trackpad pan, drag and keys) reaches everything below the fold.
The rubric gains an explicit overflow-scroll criterion and the league UX notes
document the same rule.

## Cause

`LeagueHost` tracked a drag and then threw the travel away, ignored
`InputEventPanGesture` and never read the wheel. The sheets had no scroll
offset: `table_layout` squeezed 20 rows into whatever height was left, the hub
capped the fixture list at "what fits", and every other pose drew straight past
the bottom bar with nothing to move it.

## Proof

### League table, top of the page (phone design space)

![table at the top](images/issue-69-table-top.png)

Positions 1–13 are on screen; positions 14–20 (including the relegation band)
are below the fold and were unreachable before the fix.

### Same table after one finger drag

![table scrolled](images/issue-69-table-scrolled.png)

The drag reached positions 7–20 and the relegation band. The header and the
`BACK` door did not move, no row is drawn over them, and the drag did not open
the club row it started on.

### Hub caption and fixture list

![hub](images/issue-69-hub-top.png)

The AUTO/WATCH hint now rides the "today's fixtures" caption instead of printing
through the first fixture row, and the list scrolls when a day has more fixtures
than the phone shows.

The calendar's month label and `<`/`>` chips moved onto the header line so they
no longer paint through the weekday initials on a phone (follow-up PR #77);
the grid still scrolls in the same body.

### Log from the capture run

`tools/league_scroll_shots.gd`, one drag through `LeagueHost.handle_input`:

```text
VP (727.2727, 409.0909) SCALE 2.2
HUB scroll 37.9 of 37.9
TABLE scroll 0.0 of 161.9
TABLE scroll 161.9 of 161.9
TABLE end 161.9 of 161.9
```

### Tests

`gd-tools test` on the league domain — 80 passed, 0 failed:

```text
tests/test_fixture_calendar.gd tests/test_league_rules.gd
tests/test_league_save.gd tests/test_league_season.gd
tests/test_league_sheets.gd tests/test_league_ui.gd
tests/test_match_events.gd tests/test_strongest_xi.gd
```

Patch coverage on the change: **87%** (167/192 changed lines; 80% required).
Paint-only lines stay out of the plan under the existing `# gd-tools: no cover`
policy.

## Acceptance

| Issue bullet | Evidence |
|--------------|----------|
| Every player-facing screen whose content exceeds the viewport scrolls (league sheets included; encyclopedia already passes) | `LeagueBody` gives table, calendar, hub, load list, report and podium one clipped window; `test_every_phone_sheet_overflows_into_the_scroll_window` pins the overflow and the pinned doors; shots above |
| Finger drag (and existing desktop wheel/drag/key patterns) reaches content below the fold | `test_a_phone_table_scrolls_by_drag_wheel_pan_and_keys` drives a drag, a wheel notch, a pan gesture, `End`, `Home` and `Page Down`; the capture run drags through the real host |
| A tap after a scroll hits the row that is drawn there | `test_a_row_scrolled_into_view_is_the_one_that_opens` presses the last club after scrolling to the end; `LeagueBody.hit` rejects points outside the window and moves with the offset |
| Rubric gains an explicit criterion; UX notes document the rule | `REQ-P5-08` / `RUB-P5-08` in [`docs/rubric.md`](https://github.com/waigore/footballsim/blob/main/docs/rubric.md); [ux](ux) scroll contract; [UX — League season](ux/league-season) actions and platform notes |

## Notes

The encyclopedia path (`WikiBody`) is unchanged; the league now shares its
contract. Every door that must not move (bottom bar, `BACK`, calendar month
chips) is tagged `pinned` in the sheet layouts, so a future pose cannot
accidentally lose it.
