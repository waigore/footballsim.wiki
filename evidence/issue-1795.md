# Evidence — issue #1795

- Issue: https://github.com/waigore/footballsim/issues/1795
- PRs: [#1809](https://github.com/waigore/footballsim/pull/1809) (merged)
- Platform(s) exercised: macOS desktop 1600x900 and phone-landscape 913x411 (design space, touch copy)

## Expected

A season Watch briefing shows `SKIP` in the header beside the gold `CONTINUE`,
with no bottom bar, countdown or hold copy. `SKIP` records the fixture through
the AUTO path, clears the watch and returns to the hub without opening the
broadcast or report. A friendly briefing keeps `BACK` and `KICK OFF` only, and
`S` does nothing there.

## Proof

### Screenshots

Desktop season Watch briefing: `SKIP` sits one 12-unit gutter to the left of
`CONTINUE`; the bottom bar is gone and the news strip holds the bottom inset.

![Desktop season Watch briefing](images/issue-1795-pre-match-desktop.png)

Phone-landscape season Watch briefing: `BACK`, `SKIP` and `CONTINUE` in one
44-unit header band, with no bottom bar.

![Phone season Watch briefing](images/issue-1795-pre-match-phone.png)

Friendly briefing: `BACK` and gold `KICK OFF` only, with no `SKIP` door.

![Friendly briefing](images/issue-1795-pre-match-friendly.png)

UX catalogue captures for the `ux-vlm` hash gate (`pre-match` and the
`league-hub` screen affected through `league_watch.gd`):

![UX catalogue pre-match](images/issue-1795-pre-match.png)

![UX catalogue league hub](images/issue-1795-league-hub.png)

### Logs

The pre-match suites pin the four named checks:

```text
test_skip_settles_the_watch_as_auto_once_and_clears_it
test_a_friendly_briefing_has_no_skip_and_s_is_inert
test_a_cup_watch_briefing_offers_skip_only_for_its_own_fixture
test_the_briefing_never_advances_itself

Total 70 | Passed 70 | Failed 0 | Skipped 0
```

The impacted suite run is green:

```text
gd-tools test --parallel 4 --timeout 240 tests/test_clip_wait.gd \
  tests/test_goal_highlights.gd tests/test_league_sheets.gd \
  tests/test_lineup_constraints.gd tests/test_match_floor.gd \
  tests/test_match_laws.gd tests/test_multi_ui.gd tests/test_pre_match.gd \
  tests/test_season_availability.gd tests/test_ui_pre_match.gd

Total 447 | Passed 447 | Failed 0 | Skipped 0
```

Screenshot driver:

```text
godot --path . --script res://tools/shots/run.gd -- --theme=pre_match_shots
BRIEFING open=true fixture=gw02-ENG-BRE1-ENG-IPS1 date=22/AUG/2026 md=2
SHOT prematch_desktop
SHOT prematch_phone
SHOT prematch_friendly
```

## Notes

- `SKIP` is offered only when `season.watching_fixture` equals the briefed
  fixture. It settles exactly once through `LeagueSeasonSim.fixture` in a
  transaction, then clears `watching_fixture`, `captured` and pending bench
  conditions.
- Other Watch fixtures on the same day stay pending; the clock never moves, so
  `C-INT-05` is unchanged.
- Wiki follow-ups are done: [UX — Pre-match](ux/pre-match), [UX](ux), [UX —
  League season](ux/league-season), [DR-20261215-05](dr-20261215-05) with the
  Design Records index and Design Changelog, and the controls clause of
  [DR-20261125-14](dr-20261125-14) marked superseded.
