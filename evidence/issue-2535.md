# Evidence — issue #2535

- Issue: https://github.com/waigore/footballsim/issues/2535
- PRs: https://github.com/waigore/footballsim/pull/2560, https://github.com/waigore/footballsim/pull/2634
- Platform(s) exercised: desktop (live Godot capture at 1600×900); phone layouts exercised in the headless UI suite at 411×914 and 913×411.

## Expected
Custom Club Wizard Academy step (Step 8) and the Team Dashboard Academy block explain the three grades with their words and meanings, show all five live effect rows, show the mentor rule and what these grades do not change, wrap long text without ellipsis, and use the exact sim figures for every Facilities/Coaching/Mentoring combination.

## Proof

### Screenshots

**Custom Club Wizard Academy step (Step 8) — desktop (live capture, default 3/3/3 grades)**

![Custom Club Wizard Academy step desktop](images/issue-2535-wizard-academy-desktop.png)

Shows the three `n · Average` steppers, each one-line meaning, `EFFECT AT THESE GRADES`
with all five rows (`Average`, `Average`, `+15 to +19 above starting rating (cap 99); 1 in 25 gets +6 more`,
`Mentored players improve 12% faster`, `6 of 12 developing players (est.)`), the mentor rule note with
its estimate sentence, and the `WHAT THESE DON'T CHANGE` heading. The scrolled
effect-block capture is on [evidence/issue-2536](issue-2536) (`images/issue-2536-wizard-academy-effects.png`).

**Team Dashboard Academy block — desktop (live capture, Manchester United in a generated PL save)**

![Team Dashboard Academy block desktop](images/issue-2535-team-academy-desktop.png)

Shows `FACILITIES`, `COACHING`, `MENTORING` each as `4 / 5 · GOOD` with its wrapped meaning,
the five effect rows (`15% faster than average`, `7.5% slower than average`,
`+18 to +22 above starting rating (cap 99); 1 in 25 gets +6 more`,
`Mentored players improve 16% faster`, `13 of 17 developing players`), both notes,
and the existing youth table below.

The full 37-screen PR-gate catalogue capture set from CI is also stored under
`evidence/images/ux-pr2560-<screen-id>.png`. Each file is linked here so the
daily evidence prune keeps it:

- [ux-pr2560-custom-club-editor.png](images/ux-pr2560-custom-club-editor.png)
- [ux-pr2560-custom-clubs.png](images/ux-pr2560-custom-clubs.png)
- [ux-pr2560-custom-competition-editor.png](images/ux-pr2560-custom-competition-editor.png)
- [ux-pr2560-custom-competitions.png](images/ux-pr2560-custom-competitions.png)
- [ux-pr2560-encyclopedia.png](images/ux-pr2560-encyclopedia.png)
- [ux-pr2560-fixture-picker.png](images/ux-pr2560-fixture-picker.png)
- [ux-pr2560-league-afc-stage.png](images/ux-pr2560-league-afc-stage.png)
- [ux-pr2560-league-afc.png](images/ux-pr2560-league-afc.png)
- [ux-pr2560-league-calendar.png](images/ux-pr2560-league-calendar.png)
- [ux-pr2560-league-conmebol.png](images/ux-pr2560-league-conmebol.png)
- [ux-pr2560-league-cups.png](images/ux-pr2560-league-cups.png)
- [ux-pr2560-league-europe.png](images/ux-pr2560-league-europe.png)
- [ux-pr2560-league-hub.png](images/ux-pr2560-league-hub.png)
- [ux-pr2560-league-interest-news.png](images/ux-pr2560-league-interest-news.png)
- [ux-pr2560-league-interest.png](images/ux-pr2560-league-interest.png)
- [ux-pr2560-league-jobs-pick.png](images/ux-pr2560-league-jobs-pick.png)
- [ux-pr2560-league-jobs.png](images/ux-pr2560-league-jobs.png)
- [ux-pr2560-league-news.png](images/ux-pr2560-league-news.png)
- [ux-pr2560-league-placement.png](images/ux-pr2560-league-placement.png)
- [ux-pr2560-league-player-interest.png](images/ux-pr2560-league-player-interest.png)
- [ux-pr2560-league-podium.png](images/ux-pr2560-league-podium.png)
- [ux-pr2560-league-pulse.png](images/ux-pr2560-league-pulse.png)
- [ux-pr2560-league-rules.png](images/ux-pr2560-league-rules.png)
- [ux-pr2560-league-setup.png](images/ux-pr2560-league-setup.png)
- [ux-pr2560-league-stats.png](images/ux-pr2560-league-stats.png)
- [ux-pr2560-league-system.png](images/ux-pr2560-league-system.png)
- [ux-pr2560-league-table.png](images/ux-pr2560-league-table.png)
- [ux-pr2560-league-transfers.png](images/ux-pr2560-league-transfers.png)
- [ux-pr2560-load-league.png](images/ux-pr2560-load-league.png)
- [ux-pr2560-main-menu.png](images/ux-pr2560-main-menu.png)
- [ux-pr2560-match-hud-hidden.png](images/ux-pr2560-match-hud-hidden.png)
- [ux-pr2560-match-hud.png](images/ux-pr2560-match-hud.png)
- [ux-pr2560-match-report.png](images/ux-pr2560-match-report.png)
- [ux-pr2560-new-league.png](images/ux-pr2560-new-league.png)
- [ux-pr2560-pre-match.png](images/ux-pr2560-pre-match.png)
- [ux-pr2560-quit-confirm.png](images/ux-pr2560-quit-confirm.png)
- [ux-pr2560-settings.png](images/ux-pr2560-settings.png)

### Logs

```text
$ gd-tools test --timeout 240 --parallel 4 $(python3 tools/ci/select_impacted_tests.py --base origin/main)
Total 198 | Passed 198 | Failed 0 | Skipped 0 | Duration 248.61s
[OK] All 198 test(s) passed.

$ gd-tools test --timeout 240 tests/test_development_tick.gd tests/test_wiki_development.gd tests/test_ui_custom_club_wizard.gd tests/test_ui_wiki_body.gd
[OK] All 69 test(s) passed.

$ python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

$ python3 tools/lint/lint_no_comments.py
All 1368 in-scope .gd files are comment-free.

$ python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK

$ python3 tools/lint/lint_pr_size.py --base origin/main --estimate
PR size: 15 files (max 64), 1149 churn (max 2880), 9 suites (max 80)
estimate: under cap — OK to open one PR for this diff

$ python3 tools/ci/select_impacted_tests.py --check-complete
graph impact complete (1091 .gd files, 4 hubs)
```

### What the tests prove

- `test_academy_grade_effects`-style checks in `tests/test_development_tick.gd` cover all 25
  `(Facilities, Coaching)` pairs, all 5 Mentoring grades, percentage formatting, the named
  youth-potential constants, all seven mentor position groups, no self-mentoring, top-two
  senior tracking, zero developing players, estimated vs live developing counts, and the shared
  row/note strings.
- `tests/test_development_tick.gd` also compares `DevelopmentTick.mentor_index` with the full
  teammate rule over a real generated save and confirms a sole senior never mentors himself.
- `tests/test_ui_custom_club_wizard.gd` confirms the stepper shows `n · Word` while the draft keeps
  the raw integer, all five effect rows update on each press, and long info rows wrap and grow on a
  411×914 phone.
- `tests/test_wiki_development.gd` confirms the Team Dashboard block's grades, effect rows, notes,
  youth table and zero-developing-players wording, plus compact stacking.
- `tests/test_ui_wiki_body.gd` confirms the old 130-character note cut-off is gone, notes wrap to
  their measured height, and wrapped grade descriptions and effect rows keep full text on desktop
  and compact phones.

## Notes
- Wiki Design Record: DR-20261225-08; updated Player development, Custom clubs, Youth intake and
  UX — Team dashboard.
- No formal verification was required (issue marks it N/A; display helper plus a small
  self-mentoring guard, covered by exhaustive unit tests).
