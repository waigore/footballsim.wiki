# Evidence — issue #1340

- Issue: https://github.com/waigore/footballsim/issues/1340
- PRs: https://github.com/waigore/footballsim/pull/1402 (the load row: id badge,
  save clock, CURRENT) and https://github.com/waigore/footballsim/pull/1405 (the
  name question: `find_by_name`, `OVERWRITE SAVE?`)
- Platform(s) exercised: macOS Retina desktop at 1600×900 through the real
  `main.tscn` scene (in-engine viewport capture, `tools/shots/league_save_shots.gd`),
  the CI `ux-vlm` live capture on Linux, and the load-sheet / start-board /
  save / surface suites.

## Expected

A load row carries the short id badge (`PL`, `PL+CH+L1+L2+NL`, UEFA ids
appended when on), the last-saved clock from the save's own stamp, and
`CURRENT` on the season that is open. Two saves of the same set-up and season
date stay distinguishable. A taken display name raises `OVERWRITE SAVE?` on
`CREATE SEASON` and on `SAVE AS`, and a name never ends up on two saves.

## Proof

### The rows

Painted by the real load sheet:

```text
Europe Run   | 7/JUL/2026 · IN PROGRESS · PL+UCL+UEL+UECL · JUST NOW
Pyramid Run  | 8/AUG/2026 · CURRENT · IN PROGRESS · PL+CH+L1 · JUST NOW
```

Neither row paints a catalogue or full competition name; the open season is
marked `CURRENT`; the clock comes from `saved_at` (the driver creates both
saves a moment apart, so both read `JUST NOW`).

![Load league rows](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1340-load-rows.png)

### `CREATE SEASON` with a taken name

Names the save it would replace, with its season date and status, and waits:
`OVERWRITE` on `Enter`, `CANCEL` / `Esc` leaves the wizard untouched, and a
press, scroll or key behind the dialog does nothing.

![Create season asks before overwriting](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1340-create-question.png)

### `SAVE AS` with another save's name

Same question from the System sheet (`SAVE AS asked=true` in the driver log);
on confirm the copy lands and the file that held the name is removed.

![Save as asks before taking a name](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1340-save-as-question.png)

### The suites

```text
tests/test_ui_start_board.gd   25 passed   (badge ids, save stamp, CURRENT, ago labels)
tests/test_league_save.gd      find_by_name: exact, trimmed, case-sensitive, every twin
tests/test_league_surface.gd   create/save-as questions, cancel keeps the wizard and the old save,
                               confirm removes the old file, own name is a silent quick-save
tests/test_league_ui.gd        the wizard's CREATE door now confirms a taken name
```

## Notes

The write order is create-then-remove (and copy-then-remove), so a failed create
leaves the old saves intact; `QUICK SAVE` never asks. Slugs stay the only
identifier on disk and are never displayed. Wiki follow-up:
[UX — League season](ux/league-season) (Load league) with
[DR-20261208-05](dr-20261208-05).
