# Evidence — issue #1024

- Issue: https://github.com/waigore/footballsim/issues/1024
- PRs: https://github.com/waigore/footballsim/pull/1092 (merged `fe071e6`; two missing god doors)
- Earlier: https://github.com/waigore/footballsim/pull/1039 (hub, inspector, rail)
- Platform(s) exercised: desktop 1600×900 and phone 913×411

## Expected

The Jobs hub opens from the season rail on desktop and mobile; its bands and
feed show live vacancies, unemployed, moves and related rows; the inspector and
god doors work for the agreed verbs (`SACK`, `APPOINT`, `BLOCK`); the hub stays
a reading surface; and the wiki UX page matches what shipped.

## Resolution of the verification gap

Verification on #1024 found two agreed doors missing while the wiki page
documented them: the `APPOINT…` picker on a vacancy and the one-tap `APPOINT`
on rumour rows. PR #1092 lands both through the same `JobDoors` commit path.

| Door | Where | Effect |
|------|-------|--------|
| `APPOINT…` | A vacancy row | Opens the picker: `SHORTLIST`, `UNEMPLOYED`, and a filterable `EMPLOYED` set |
| `APPOINT` | A rumour row | Seats the named manager when the club is still vacant |
| filter | The picker | Typing a name or club narrows the employed set |
| `BACK` | The picker | Returns to the hub and restores the picker's club and filter |

## Proof

| Check | Result |
|-------|--------|
| `test_jobs_ui.gd` | 18 passed — hub picker door, one-tap rumour appoint re-seats the sacked man, picker bands at 1600 and 913, filter takes focus/text/backspace, nav snapshot round-trip |
| `test_ui_body_board.gd` | 9 passed — the picker settles its filter field, rows and doors into Controls |
| Impacted suites | Job / UI / market / panel / parity green (485 tests in the tier-1 selection) |
| Patch coverage | 89% vs 80% required |
| `lint_ui`, `lint_data_ids`, `lint_no_comments`, `lint_tools_hygiene` | OK |
| `tools/ux_vlm/catalogue.py` | OK with `league_job_pick_sheet.gd` mapped to `league-jobs` |

### Screenshots

Desktop 1600×900 — the hub with the vacancy `APPOINT…` and the rumour row's
one-tap `APPOINT`:

![Jobs hub desktop](images/issue-1024-league-jobs-1600.png)

Desktop 1600×900 — the picker: shortlist, unemployed and the filterable
employed set:

![Appoint picker desktop](images/issue-1024-league-jobs-pick-1600.png)

Phone 913×411 — both doors clear the zone and stay tappable:

![Jobs hub phone](images/issue-1024-league-jobs-913.png)

![Appoint picker phone](images/issue-1024-league-jobs-pick-913.png)

## Notes

- The one-tap rumour `APPOINT` is gated on the club still being vacant, so a
  rumour cannot overwrite a club that has since re-seated.
- The picker only reads seated managers for its employed set, so it never lists
  the vacancy's own caretaker or a club with no permanent man.
- No club-manager career chores: every door commits through `JobDoors`.
