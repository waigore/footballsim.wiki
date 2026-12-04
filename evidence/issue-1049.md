# Evidence — issue #1049

- Issue: https://github.com/waigore/footballsim/issues/1049
- PR: https://github.com/waigore/footballsim/pull/1063
- Platform(s) exercised: Linux capture from the `ux-vlm` CI job (Godot 4.7.2 `opengl3`,
  1600 × 900), plus headless layout suites at 1600 × 900, 913 × 411 and 730 × 411.

## Expected

A day that carries two UEFA competitions names each of them, so the marks can be told
apart, and the month line explains the marks once.

## Proof

### Screenshots

League Calendar, July 2026, 1600 × 900. Day 7 and day 14 sit on the mixed UEFA night.
Each cell now reads `UCL14 · UECL26` on one fitted line, clear of the `0/40`
played/total counter, instead of the old `C14C26`. The month line reads
`UCL CHAMPIONS LEAGUE · UECL CONFERENCE LEAGUE · FIXTURES PLAYED / TOTAL`,
so every mark it draws is explained once.

![League Calendar: mixed UEFA day marks and the month legend](images/issue-1049-league-calendar.png)

### Logs

```text
ux-vlm live capture (CI): screens=league-calendar, 1600x900, artifact ux-vlm-shots
gd-tools impacted suites: test_ui_calendar_board, test_league_sheets,
test_league_surface, test_multi_ui, test_ui_result_lines — 197 passed
patch coverage: 69/70 lines (99%) against origin/main
```

## Notes

Cup-only days keep their `CUP n` mark. A single-competition day keeps its counter
alone. Long ids shorten to initials; a competition with no name keeps its id in the
month legend.

Mark: the CI `ux-vlm` check reads this screenshot through the PR's `## UX screenshots`
table, and its SHA-256 must match the live capture exactly.
