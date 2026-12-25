# Evidence — issue #2536

- Issue: https://github.com/waigore/footballsim/issues/2536
- PRs: https://github.com/waigore/footballsim/pull/2560 (merged 2026-12-25), https://github.com/waigore/footballsim/pull/2634 (merged 2026-12-25)
- Platform(s) exercised: desktop (live Godot capture at 1600×900); compact phone layout exercised in the headless UI suite at 411×914 and 913×411.

## Expected
The Custom Club Wizard Academy step (Step 8 now; Step 7 when the issue was written) shows each grade as `n · Word` with its one-line meaning, a live `EFFECT AT THESE GRADES` block with all five rows, the mentor rule and what-these-grades-do-not-change notes, updates on every stepper press, wraps on narrow phones, and matches the sim formulas for every grade combination. Sim monthly development results stay unchanged after extracting the shared mentor rule. The wiki Custom clubs step-8 row and Player development Club grades section document the grade words, effects, mentor count and notes.

## Proof

### Screenshots

**Custom Club Wizard Academy step — desktop (live capture, default 3/3/3 grades)**

![Custom Club Wizard Academy step desktop](images/issue-2535-wizard-academy-desktop.png)

Shows `3 · Average` steppers with their one-line meanings, `EFFECT AT THESE GRADES`
with all five rows including the estimated developing-player count, the mentor rule
with its estimate sentence, and `WHAT THESE DON'T CHANGE`.

**Custom Club Wizard Academy step — scrolled to the effect block**

![Custom Club Wizard Academy effects](images/issue-2536-wizard-academy-effects.png)

Shows all five effect rows with the corrected mentor count `6 of 12 developing players (est.)`
for the Redwood Athletic draft squad, plus the mentor rule and what-these-don't-change notes.

The compact phone layout (411×914, touch) is exercised by
`test_academy_info_rows_wrap_on_a_narrow_phone` in the headless UI suite: long
effect values wrap to their measured row height, keep the full text, and do not
clip or trim with ellipsis.

### Logs

```text
$ gd-tools test --timeout 240 tests/test_development_tick.gd tests/test_wiki_development.gd tests/test_ui_custom_club_wizard.gd tests/test_ui_wiki_body.gd
Total 124 | Passed 124 | Failed 0 | Skipped 0 | Duration 143.22s
[OK] All 124 test(s) passed.

$ python tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python tools/lint/lint_no_comments.py
All 1396 in-scope .gd files are comment-free.

$ python tools/lint/lint_docs_words.py
All 41 docs ≤ 500 words.
```

```text
$ gd-tools test --timeout 240 tests/test_development_tick.gd tests/test_ui_custom_club_wizard.gd tests/test_wiki_development.gd tests/test_ui_wiki_body.gd
Total 129 | Passed 129 | Failed 0 | Skipped 0 | Duration 97.50s
[OK] All 129 test(s) passed.

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1400 in-scope .gd files are comment-free.

$ python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
```

### What the tests prove

- `tests/test_development_tick.gd` checks every Facilities+Coaching pair (1–5) and
  every Mentoring grade against the live sim formulas, the shared named
  youth-potential constants, the extracted mentor rule (including no
  self-mentoring), the five effect rows and notes, the draft-club scope that counts
  players with no saved club id as one team, and does not alter monthly development results.
- `tests/test_ui_custom_club_wizard.gd` checks the Academy step shows `n · Word` and the exact `6 of 12 developing players (est.)` mentor count
  while keeping the raw grade, shows the three descriptions, all five effect rows
  and both notes, updates the effects immediately on each stepper press, and wraps
  effect rows on a 411×914 phone without ellipsis or clipping.
- `tests/test_wiki_development.gd` and `tests/test_ui_wiki_body.gd` check the
  shared helper output, wrapped notes/descriptions and compact stacking.

**PR gate captures (CI live capture, 1600×900)**

- [ux-pr2634-custom-club-editor.png](images/ux-pr2634-custom-club-editor.png)
- [ux-pr2634-custom-competition-editor.png](images/ux-pr2634-custom-competition-editor.png)

## Notes
- Implementation merged in PR #2560 (squash commit `0d25c08c`); the revised draft mentor count landed in PR #2634 (merge commit `7aa216c3`).
- Wiki follow-ups done: `custom-clubs` (Step 8 row: grade words, effect block,
  mentor count, notes), `player-development` (Club grades: grade words,
  descriptions, formulas, position groups), plus `youth-intake`,
  `ux/team-dashboard`, DR-20261225-08 and the design changelog.
- Formal verification: N/A — display-only helper plus a self-mentoring guard,
  covered by exhaustive unit tests.
- The sibling team-dashboard sub-issue #2537 is covered in
  [evidence/issue-2535](issue-2535); this page records the wizard sub-issue proof.
