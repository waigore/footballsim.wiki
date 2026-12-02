# Evidence — issue #902

- Issue: https://github.com/waigore/footballsim/issues/902
- PRs: https://github.com/waigore/footballsim/pull/923 (merged)
- Platform(s) exercised: desktop Linux (xvfb live capture, 1600x900 window on the
  1280x720 desktop canvas, plus a 730x411 handset design space)

## Expected

One score line at the top, then one column per club listing only that side's
goals, cards and injuries as single lines, each with its icon — an assist in
brackets, `(OG)` on an own goal, and a `▶ PLAY` chip on a goal that has a clip.
The lines fit inside the window. Report layout:
[UX — League season](https://github.com/waigore/footballsim/wiki/ux/league-season).

## Proof

### Screenshots

After the fix, a played Premier League report (Arsenal 3–1 AFC Bournemouth,
generated season seed 2026) at 1600x900: one scoreline, two columns of line-only
event rows, four `▶ PLAY` chips, and the away column's text ends before its chip.

![report 1600x900](images/issue-902-report-1600.png)

Before the fix, the same fixture and window: every event settles as a full
result card, so both club names and `3 – 1` repeat down the page — four
scorelines where one belongs.

![report before the fix](images/issue-902-report-before-1600.png)

The same report at a 730x411 design space, where the lines and chips still fit:

![report handset](images/issue-902-report-phone.png)

### Logs

`tools/report_event_lines_shots.gd` settles the season's first fixture day,
opens the report from the results list and prints the strip it drew. On the fix
(desktop pose):

```text
REPORT mode=report fixture=gw01-ENG-ARS1-ENG-BOU1 score=[3, 1] events=11 vp=(1280.0, 720.0)
REPORT issue-902-report-desktop vp=(1280.0, 720.0) | score=3 – 1 visible=true | result_cards=0
rows: event (24,142) 608x40 room=556 · play (588,143) 44x26
      event (648,142) 608x40 room=556 · play (1212,143) 44x26
      event (24,183) 608x40 room=556 · play (588,184) 44x26
      event (648,183) 608x20 room=600 · event (648,204) 608x20 room=600
lines=8 | comments=4 | kinds={ "event": 8, "play": 4 }
```

Every line ends at or before `x = 1256` inside a 1280-wide canvas, and each of
the four goals keeps its commentary line and its play chip on the same row.

Before the fix, the same probe on `419b05b` reported `result_cards=8 | lines=0`
— eight full result cards, one per event, and no line rows.

### Tests

`tests/test_ui_result_lines.gd` and `tests/test_ui_report_board.gd` (24 cases)
now assert, at 1600x900 and 913x411, that no report event settles a result card,
each event lands one line on its row, a clipped goal's line fills its row up to
its own play chip while its text stays clear of it, an unclipped line keeps its
full column, and every line and play door stays inside the window. The calendar's
played and pending fixture rows still settle one `ResultCard` each.

Mutation-checked: restoring the per-event result card reds
`test_a_report_settles_one_line_per_event_and_no_result_card` and
`test_each_event_line_lands_on_its_layout_row`.

Tier 1: 38 impacted suites pass (3m24s), patch coverage 52/53 changed lines
(98%), e2e smoke and the UX visual gate pass.

## Notes

Pure presentation: no simulation rule, save field or input changes, so the wiki
mechanics pages and formal verification are N/A, as the issue records. The
`▶ PLAY` chip still plays the stored clip; only the row that carries it changed.
