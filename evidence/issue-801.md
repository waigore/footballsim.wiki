# Evidence — issue #801

- Issue: https://github.com/waigore/footballsim/issues/801
- PRs: https://github.com/waigore/footballsim/pull/824 (guard test, merged `8e0e90e`)
- Fix: #821 (merged `073b88f`) — pooled-row identity in `WikiBody._place`
- Platform(s) exercised: desktop 1600x900 capture; headless phone-viewport suite

## Expected

After a drag-scroll on the phone club page, the season snapshot keeps each of
its ten stats exactly once (POSITION, POINTS, PLAYED, WON, DRAWN, LOST, GOALS
FOR, GOALS AGAINST, CAPACITY, FORMATION) and the POSITION · 35 FIXTURE DAYS
chart still draws its red sparkline ending at 19th.

## Proof

### Desktop encyclopedia, club page

The shared `WikiBody` now repaints a pooled row whenever its source row changes,
so the snapshot shows ten distinct stats and the chart's marker:

![Manchester United club page after the fix](images/issue-801-encyclopedia-after.png)

### Regression

`tests/test_ui_wiki_body.gd::test_a_scrolled_club_page_keeps_its_snapshot_and_chart`
opens the club page on the phone viewport, step-scrolls to the bottom and back,
and asserts the painted text is unchanged, with one CAPACITY, one FORMATION and
`19th` still present. It fails on the pre-#821 repaint and passes on `main`.

### Logs

```text
gd-tools test tests/test_ui_wiki_body.gd
15 passed, 0 failed
```

## Notes

#821 is the code fix (shared with the league table case #800). This issue keeps
its own club-page test because the season snapshot and chart are a different
surface from the league table.
