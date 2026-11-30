# Evidence — issue #514 (stats screen slice)

- Issue: https://github.com/waigore/footballsim/issues/514
- Parent: #512 (UI architecture: Controls, reactive bus, Theme, CI)
- Status: league-sheet slice; the stats screen on Controls
- PRs: this branch's PR (see the issue comment)
- Platform(s) exercised: 1600x900 window and a 913x411 phone window

## Expected

From #514 and the owner's landing order (… → league hub sheets → encyclopedia,
the league-sheet family last): the STATS screen leaves the paint path. Every
chip, the month stepper, the GOALS/ASSISTS pills, the team filter, the
MATCHDAY REPORTS door, the matchday rows and the leaders become Controls laid
out from the same geometry `LeagueStatsSheet.layout` already computes, so the
doors, the field, the day rows and the long-press zones keep their rects.
Desktop and phone both stay readable.

## Proof

### New widget

`scripts/ui/stats_board.gd` — `StatsBoard` pools one Control per kind and
settles them onto the layout items:

- chips and pills (gold fill and ink text when selected, panel fill and soft
  ink when not),
- doors (gold primary, panel-light secondary),
- the team field (gold edge, typed club or the placeholder),
- captions and notes,
- matchday rows (MATCHDAY n, the date label, the competition marks, the result
  count),
- leaders (rank, name, club line fitted to the row, the stat value on the
  right).

It hides what the board no longer carries, so a filtered or empty season
leaves no stale row.

### Wiring

`LeagueStatsSheet` exposes the board as its `strip`, settles it inside
`layout`, keeps its header chrome, and loses `draw_body`; the stats pose in
`LeagueView.sheets()` carries an empty painter. `LeagueScreenPages` already
attaches a sheet's `strip` to the body's scrolled content layer (#748), so the
board rides the same door the cups list and podium use.

A narrow `stats_ui` impact domain (the board suite plus the four suites that
mount or click through the screen) keeps a stats edit inside the tier-1
budget instead of the 40-suite league catch-all.

Canvas points: the stats sheet already scored 0 (its body drew through shared
helpers), so the total is unchanged at **205, 34 outside the allowlist in 15
files** — this slice moves pixels onto Controls, not points.

### Screenshots

The hub the stat screen opens from (its CONTINUE door is the screen's primary
action, as the UX rubric asks):

![the league hub the stats screen opens from, 1600x900](images/issue-514-stats-hub-desktop.png)

![the stats screen on Controls at 1600x900](images/issue-514-stats-desktop.png)

![the same screen at a 913x411 phone window, 2x](images/issue-514-stats-phone.png)

### Logs

```text
MODE stats
DOORS statsleague:, statsleague:PL, statsmonth:-1, statsmonth:1, statsstat:goals,
statsstat:assists, statsteam, stats:reports, statsday:2026-08-15, ..., statsday:2026-09-19, back
STRIP nodes=25
SHOT issue514_stats_hub_desktop (1600, 900)
SHOT issue514_stats_desktop (1600, 900)
SHOT issue514_stats_phone (1826, 822)
EXIT ok
```

```text
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
canvas points: 205 (outside allowlist: 34; fixed ceiling 180)
patch coverage vs base: scripts/ui/stats_board.gd 190/190 (100%),
scripts/ui/league_stats_sheet.gd 6/6 (100%)
```

## Notes

Shot with `tools/stats_board_shots.gd` after six generated matchdays, so the
board carries both league chips, the month stepper, the GOALS/ASSISTS pair, six
matchday rows and the leaders. Hit-testing still reads the layout rects, so the
stats doors, the day rows and the BACK door answer exactly as before; the
board suite pins each pool's node geometry against its layout rect at both
window sizes.

Remaining on #514 after this slice: the table, calendar, report, start/system,
interest and Europe screens, the shared marks/blocks/chrome helpers, and the
pinned bar.
