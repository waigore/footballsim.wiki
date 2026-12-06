# Evidence — issue #1217

- Issue: https://github.com/waigore/footballsim/issues/1217
- PRs: https://github.com/waigore/footballsim/pull/1237 (merged)
- Platform(s) exercised: desktop (1600x900) and phone layout (913x411 design, 2x), headless capture

## Expected

While `ADVANCE TO DATE` runs, the Calendar shows live progress and the player can
stop it cleanly on a settled day:

- The top-right primary door reads `STOP · <N>` (days remaining) and the header
  caption reads `<CURRENT_DATE> · <N> LEFT`, counting down.
- Clicking/tapping the door (or `Esc` on desktop) flips it to dimmed `… STOPPING`
  and stops at the next clean day boundary with no half-played day. On touch the
  phone's Back key/swipe does not stop it; `Backspace` does not stop on desktop.
- Stopping lands on the Calendar at the settled `current_date` with rebuilt grid
  counts, that day selected and unplayed, and the notice `STOPPED AT <date>`.
- Fits desktop (140-unit) and narrow phone (96-unit) door widths without clipping.

## Proof

### Screenshots

Ready to advance (`ADVANCE TO DATE` in the header):

![calendar ready](images/advance_1217_calendar_ready.png)

Running — live `STOP · 40`, caption `15/AUG/2026 · 40 LEFT`, `BACK` dimmed:

![running](images/advance_1217_running.png)

Stopping — dimmed `… STOPPING`, caption `STOPPING AFTER 15/AUG/2026`:

![stopping](images/advance_1217_stopping.png)

Stopped — `STOPPED AT 16/AUG/2026`, day 16 selected and unplayed (15 shows `10/10`):

![stopped](images/advance_1217_stopped.png)

Narrow phone layout — the live `STOP · 28` door fits the 96-unit width:

![phone running](images/advance_1217_phone_running.png)

### Logs

```text
ADV running busy=true label=STOP · 40 caption=15/AUG/2026 · 40 LEFT
ADV stopping busy_stop=true label=… STOPPING
ADV landed date=2026-08-16 notice=STOPPED AT 16/AUG/2026 mode=calendar
ADV phone running busy=true label=STOP · 28 caption=19/AUG/2026 · 27 LEFT
```

The landed pose proves the mid-day stop: the run started on 15/AUG/2026 with the
target 40 days out; stopping finished day 15 (it reads `10/10` played) and landed
the clock on 16/AUG/2026, whose own fixtures remain unplayed.

## Notes

- Code: `league_busy.gd` (live door/caption, `stop`, `advance_state`),
  `league_season_advance.gd` (cooperative day-boundary stop), `league_busy_job.gd`
  (`stop_requested`), `league_screen_input.gd` (door hit, desktop `Esc`),
  `league_calendar_view.gd` (`STOP · <N>` / caption), `league_season_doors.gd`
  (`STOPPED AT` landing), `back_press.gd` (phone Back quiet during an advance).
- Formal (`season-advance`): `C-ADV-02` (stopped-run bounds) and `C-ADV-03`
  (`end <= target`, no fixture on or after the landed clock) in the registry, prose
  mirror, oracle, Alloy model, a new `stop_outside` plant, and seeded stopped-run
  fuzz.
- Wiki: [Season](season), [UX — League season](ux/league-season), [UX](ux),
  [Season advance constraints](season-advance-constraints),
  [Constraints registry](constraints-registry), [DR-20261206-01](dr-20261206-01).

Captured by `tools/advance_stop_shots.gd`.
