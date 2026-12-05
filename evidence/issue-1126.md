# Evidence — issue #1126

- Issue: https://github.com/waigore/footballsim/issues/1126
- PRs: [#1204](https://github.com/waigore/footballsim/pull/1204) (merged)
- Platform(s) exercised: desktop 1600x900 (CI live capture, Linux/X11), phone copy pinned by unit test

## Expected

On desktop the league drawer footer names the pointer's verb — `HOLD A TEAM NAME TO MARK IT`
(or `CLICK AND HOLD`) — matching `CLICK A GAME TO SWITCH AUTO / WATCH` and
`CLICK A COLUMN TO SORT`. Touch keeps `LONG-PRESS`, where the gesture is real.

## Proof

### Screenshots

Drawer footer, desktop 1600x900 (drawer open):

![league drawer footer reading HOLD A TEAM NAME TO MARK IT](images/issue-1126-drawer.png)

Touch keeps the long-press word; pinned by
`test_the_footer_speaks_the_verb_its_pointer_owns` (phone copy) and
`test_the_empty_shortlist_speaks_the_verb_its_pointer_owns`.

Teams of Interest empty note, desktop 1600x900 (`league-interest` pose):

![Teams of Interest with the empty note reading hold](images/ux-pr1204-2f94b77b-league-interest.png)

### Logs

```text
gd-tools test --coverage --parallel 4 <impacted jobs_rail + interest_ui + league_ui>
275 passed, 0 failed
Patch coverage: league_panel_view.gd 4/4 (100%), league_interest_sheet.gd 4/4 (100%)
```

## Notes

- `LeaguePanelView.footer_hint(touch)` returns `HOLD …` on desktop and `LONG-PRESS …` on
  touch; the drawer footer reads it. `LeagueInterestSheet.empty_note(touch)` does the same
  for the empty shortlist note.
- `test_the_footer_speaks_the_verb_its_pointer_owns` and
  `test_the_empty_shortlist_speaks_the_verb_its_pointer_owns` pin both copies.
- The wiki rules are silent on this copy (cosmetic string), so no rules or Design Record
  change was needed.
- A separate trunk fix ([#1203](https://github.com/waigore/footballsim/pull/1203)) repaired
  a stale `test_league_panel_ui.gd` assertion that #1168 left red and that this PR's
  impact set runs.
