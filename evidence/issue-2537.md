# Evidence — issue #2537

- Issue: https://github.com/waigore/footballsim/issues/2537
- PRs: https://github.com/waigore/footballsim/pull/2560 (merged 2026-12-25, squash `0d25c08c`)
- Platform(s) exercised: desktop (live Godot capture at 1600×900); phone at 411×914 portrait and 914×411 compact landscape (live Godot capture); narrow 360-wide compact layout in the headless UI suite.

## Expected
The Team Dashboard Academy block explains each grade as `n / 5 · WORD` with its one-line
description, shows the five live effect lines (growth speed, decline after peak, new youth
potential, mentor boost, players with a mentor now) from the shared helper, shows the mentor
rule and what-these-grades-don't-change notes, keeps the existing youth table, omits the block
for stub clubs, wraps long text on narrow screens without hover-only text, and the wiki
Team dashboard Academy row documents it.

## Proof

### Screenshots

**Team Dashboard Academy block — desktop (1600×900, Manchester United in a generated PL save)**

![Team Dashboard Academy block desktop](images/issue-2537-team-academy-desktop.png)

Shows `FACILITIES`, `COACHING`, `MENTORING` as `5 / 5 · ELITE`, `5 / 5 · ELITE` and
`4 / 5 · GOOD` with their wrapped meanings, the five effect rows (`30% faster than average`,
`15% slower than average`, `+22 to +26 above starting rating (cap 99); 1 in 25 gets +6 more`,
`Mentored players improve 16% faster`, `12 of 16 developing players`), both notes, and the
existing youth table below.

**Team Dashboard Academy block — phone portrait (411×914, touch)**

![Team Dashboard Academy block phone portrait](images/issue-2537-team-academy-phone.png)

Grade meanings wrap inside the columns; effect labels sit above their values; the mentor rule
and what-changes notes wrap to the full width; the youth table stays below.

**Team Dashboard Academy block — compact phone landscape (914×411, touch)**

![Team Dashboard Academy block phone landscape](images/issue-2537-team-academy-phone-landscape.png)

The compact layout stacks the three grades vertically as `FACILITIES · 5 / 5 · ELITE`, with
each meaning wrapped underneath.

The headless UI suite also exercises the 360-wide compact stack (`WikiBodyLayout.build` at 360
with compact on), where the three grade rows stack one per line and long notes grow their row
height instead of trimming.

### Logs

```text
$ gd-tools test --timeout 300 tests/test_wiki_development.gd tests/test_development_tick.gd
Total 48 | Passed 48 | Failed 0 | Skipped 0 | Duration 55.57s
[OK] All 48 test(s) passed.

$ gd-tools test --timeout 300 tests/test_wiki_season.gd tests/test_ui_wiki_body.gd
Total 71 | Passed 71 | Failed 0 | Skipped 0 | Duration 31.00s
[OK] All 71 test(s) passed.

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1396 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_docs_words.py
All 41 docs ≤ 500 words.

$ xvfb-run -a godot --path . --script res://tools/shots/run.gd -- --theme=issue2537_shots
POSE issue2537_team_academy_desktop design=(1600.0, 900.0) touch=false academy=true scroll=1784.0 max=2290.0
POSE issue2537_team_academy_phone design=(411.0, 914.0) touch=true academy=true scroll=2864.0 max=3808.0
POSE issue2537_team_academy_phone_landscape design=(914.0, 411.0) touch=true academy=true scroll=2788.0 max=3927.0
```

### What the tests prove

- `tests/test_wiki_development.gd` (`test_the_club_academy_block_explains_grades_effects_and_mentors`)
  checks the team page Academy section has the three `n / 5 · WORD` grade rows with descriptions,
  all five effect rows matching `AcademyGradeEffects.effect_rows` for the club's live players,
  the mentor rule and what-changes notes, the preserved youth table, the long-note wrap, and that
  the compact layout stacks the three grades. `test_the_academy_block_reads_zero_developing_players_cleanly`
  covers the zero-developing-players wording.
- `tests/test_wiki_season.gd` checks that an empty club and a stub club omit the block entirely,
  that blocked-row labels are unchanged, and that an academy with no youth keeps its note.
- `tests/test_development_tick.gd` checks the shared helper across all 25 Facilities+Coaching
  pairs and all 5 Mentoring grades, the extracted mentor rule (including no self-mentoring),
  and the effect/note strings the team page displays.
- `tests/test_ui_wiki_body.gd` checks long notes and wrapped grade descriptions/effect rows keep
  full text on desktop and compact phones.

## Notes
- Implementation merged in PR #2560 (`0d25c08c`) under container #2535; no further code change
  was needed for this sub-issue.
- Wiki follow-up done: the UX Team dashboard Academy row documents the grade words, meanings,
  effect lines, mentor count and both notes (updated in PR #2560).
- No formal verification required (issue marks it N/A — display-only, no new sim rule).
