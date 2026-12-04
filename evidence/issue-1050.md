# Evidence — issue #1050

- Issue: https://github.com/waigore/footballsim/issues/1050
- Design: [DR-20261127-03](dr-20261127-03) — the line under the hub header is the hint alone
- PR: https://github.com/waigore/footballsim/pull/1057
- Platform(s) exercised: Linux capture from the `ux-vlm` CI job (Godot 4.7.2 `opengl3`,
  1600 × 900), plus headless layout suites at 1600 × 900 and 913 × 411.

## Expected

- On Today's Fixtures, the line under the header always explains the AUTO / WATCH chips
  while fixtures are on screen: `CLICK A GAME TO SWITCH AUTO / WATCH` on a desktop,
  `TAP …` on a phone — whether or not SUGGEST WATCHES has unlocked yet.
- While a watched fixture is waiting, that line reads `CONTINUE OPENS THE NEXT WATCH`,
  even when the armed fixture is on an earlier day than today's list.
- A day with no fixtures paints no hint line, and the no-fixtures note sits in its own lane.

## Proof

### Screenshot

A brand-new season, 7 JUL 2026, 0 of 476 played, 34 fixtures pending: the hint line paints
between the header and the first competition heading, and the AUTO chips below it now have
their explanation on the opening matchday (the case the playtest caught empty).

![Today's Fixtures on a fresh season, 1600 × 900](images/issue-1050-ux-league-hub.png)

### Tests

- `tests/test_league_sheets.gd` — `body_hint` returns the click hint with suggestions locked,
  the tap hint on a phone, the CONTINUE line for a watch pending on an earlier day, and
  nothing on an empty day; the hub lays the hint above the first row at 1600 × 900 and
  913 × 411 with `can_suggest` false.
- `tests/test_ui_body_board.gd` — the pooled strip puts the hint and the empty-day note inside
  the lanes the hub laid out (the note placement bug that hid the line).
- Impacted tier-1 selection: 12 suites, all green (`tests` job 2m52s).

### Root cause

`PlanRowStrip._note_at` set the label from the item rect and then `WikiText.fill` repositioned
it at `(0, 14)` in strip space, above the clipped body. Every hub note — the hint and the
no-fixtures note — was laid out and never visible. The hint also only returned text when
`can_suggest` was true, so the first five matchdays of a new season painted nothing.
