# Evidence — issue #326

- Issue: https://github.com/waigore/footballsim/issues/326
- PRs: https://github.com/waigore/footballsim/pull/329
- Platform(s) exercised: Linux desktop (xvfb, 1600×900) and the same pose at a
  handset's 411 design units

## Expected

From the issue:

- Hub Continue on a fixture day lands on that day's Results.
- Results Continue lands on Today's Fixtures for the next day — fixtures
  visible, Watch/Auto available — not another Results sheet, and settles
  nothing.
- Watch path unchanged: hub Continue → pre-match → match → FT → hub (same day).
- A roundup opened from Stats leaves back to Stats, and no season advance comes
  from a Results sheet.
- Empty / non-fixture days: hub Continue still moves the clock; Results
  Continue only returns to the hub when a roundup was shown.
- Tests that encoded #180 ("Results Continue settles the next day") match the
  new rule.
- Wiki updated (UX — League season; the sheet-chrome rule on UX).

## Proof

### Screenshots

The day's Results — BACK top-left, `CONTINUE` top-right, the settled day's
results (15/AUG/2026):

![results roundup](images/issue-326-results-roundup.png)

`CONTINUE` on Results — Today's Fixtures for the day the clock already stands on
(22/AUG/2026), ten upcoming games, an `AUTO` chip on every row:

![hub next day](images/issue-326-hub-next-day.png)

The same hub at a handset's design height (411 dp):

![hub next day, phone](images/issue-326-hub-next-day-phone.png)

### Logs

`tools/issue326_shots.gd` walks the real season screen and reads each pose back
from the screen's own state:

```text
POSE 1 today's fixtures: mode=[hub] date=[2026-08-15] back_disabled=[true] plan=[BHA v HUL pending AUTO, ... MUN v MCI pending AUTO, SUN v LEE pending AUTO]
PRESS hub continue -> mode=[report] roundeday=[2026-08-15] clock=[2026-08-22]
POSE 2 the day's results: mode=[report] back_disabled=[false]
PRESS results continue -> mode=[hub] clock=[2026-08-22] played=10
CHECK clock held=true ledger held=true
POSE 3 today's fixtures, next day: mode=[hub] date=[2026-08-22] back_disabled=[true] plan=[ARS v FUL pending AUTO, ... TOT v HUL pending AUTO]
```

`PLAYED` stays at 10 across the Results Continue, the clock stays on
22/AUG/2026, and the hub comes back as the season's root (`back_disabled=true`):
the Results page left the history instead of a second day being settled.

Covering suites, one invocation with coverage:

```text
gd-tools test --coverage --no-cache tests/test_league_panel_ui.gd
  tests/test_league_doors.gd tests/test_league_nav_stack.gd tests/test_league_ui.gd
[OK] All 71 test(s) passed.

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
scripts/ui/league_season_doors.gd  11/11 changed lines (100%)  PASS
```

Red proof: with the new Results branch disabled (`if false and screen.mode ==
screen.MODE_REPORT`), the same suites fail on the two new assertions —
`CONTINUE on the Stats roundup left Stats` and `a root Results reading did not
land on the hub` / the continuing "settled no next day" path. Restored, they
pass.

## Notes

- Merged in `c58771a` (PR [#329](https://github.com/waigore/footballsim/pull/329));
  the UX — League season and UX sheet chrome pages were pushed with it.
- `LeagueSeasonDoors.leave_results` is the Results door: it pops the reading's
  own page (Today's Fixtures, or Stats when that list opened the roundup) and
  refreshes. It never calls `season.advance()`, so it cannot settle a day.
- `continue_day` routes a press made on a Result reading to that door; the hub
  branch (settle / pending watch / roundup / podium) is untouched.
- The report sheet's `CONTINUE` is still painted on a roundup in the hub's
  corner — the chrome rule from #180 stands; only its meaning changed, which is
  what the UX pages now say.
- Wiki: UX — League season (Roundup row, sheet-chrome bullet, Flow step 3,
  Actions table) and UX sheet chrome (the primary-door bullet) now state that
  Results Continue leaves the reading and settles nothing.
