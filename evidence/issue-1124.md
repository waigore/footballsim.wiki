# Evidence — issue #1124

- Issue: https://github.com/waigore/footballsim/issues/1124
- PRs: https://github.com/waigore/footballsim/pull/1163 (merged)
- Platform(s) exercised: desktop Linux (X11, Xvfb), Godot 4.7.2, 1600x900 live capture

## Expected

Leaving a watched fixture with `MENU` (M) finishes it behind the hub the way the `LEAGUE` / `Esc`
path does after #986: the result is recorded, `FINISHING THE WATCHED MATCH` clears, and `CONTINUE`
advances the day. At the very least the watched row should read as live and open the match again.

## What was wrong

The hub's fast-forward is deliberately time-sliced (`LeagueWatch.tick`, 30 ms per frame), so a
watch left with several minutes still to play stays on `FINISHING THE WATCHED MATCH` for a while.
The hub painted nothing to say the match was live: the watched row still printed its kick-off time
and a gold `WATCH` chip, the same as every unplayed fixture. `CONTINUE` correctly returned early
while the season was finishing, so the screen read as a permanent wedge, and the only way back into
the match was the main menu's `RESUME MATCH`.

## Fix

`LeagueSeason.plan()` marks the watched fixture `live` while the season is finishing. The hub's
plan strip paints that row's chip as `LIVE`, and both the row and the chip hand the match back:

- `LeagueSeasonDoors.toggle_fixture` (chip) and `press_fixture` (row) call
  `LeagueWatch.resume()`, which clears `season.finishing`, drops the fast-forward engine and
  un-hides the pitch, the HUD and live play.
- Left alone, the #986 settle still runs to full time behind the hub, records the fixture and lets
  `CONTINUE` move the clock on.

## Tests

`tests/test_league_ui.gd::test_a_leftover_watch_shows_live_and_reopens_the_match` starts a watched
fixture, leaves it with `KEY_M`, checks the hub row carries `live`, then presses the chip and the
row in turn (both hand the match back) and finally finishes the resumed match to prove the result
is still recorded and the watch clears.

Tier-1 impacted run: 547 tests passed, patch coverage 83% (gate 80%).

## Screenshot

![Today's Fixtures hub after the fix](images/ux-pr1163b-league-hub.png)

The capture is the live `league-hub` catalogue shot from the `ux-vlm` PR gate; the hub layout is
unchanged, and the `LIVE` chip only appears on the row the season is currently settling.
