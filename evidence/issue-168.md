# Evidence — issue #168

- Issue: https://github.com/waigore/footballsim/issues/168
- Parent: [#167](https://github.com/waigore/footballsim/issues/167)
- PR: [#179](https://github.com/waigore/footballsim/pull/179) (squash-merged as 1ae620f)
- Platform(s) exercised: macOS desktop at 1600×900 and the phone design space at 913×411

## Expected

- Hub, roundup, report and calendar day rows show full club names; the league table keeps
  abbreviations.
- Events sit under the correct team in minute order with icons; assists in brackets; own
  goals on the side that gained them and marked.
- No filler text for empty goal lists; cards and injuries still print when they exist.

## Proof

Screenshots and the run log live on the container page:
[evidence/issue-167](issue-167).

| Check | Where |
|-------|-------|
| Hub block: full names, `FT`, two event columns | `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-hub.png`, `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-hub-phone.png` |
| Calendar day rows | `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-calendar.png`, `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-calendar-phone.png` |
| Report: club columns, icons, assist brackets, `(OG)` on the gaining side | `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-report.png`, `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-report-phone.png` |
| Roundup rows | `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-roundup.png`, `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-roundup-phone.png` |
| Table keeps abbreviations | `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-table.png`, `https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-167-table-phone.png` |

`tests/test_league_sheets.gd` pins the reading: sides split by club, minute order,
assist folding, `(OG)` credit, an empty result block with no placeholder row, columns that
do not overlap at 913×411, and the table's `club_label` abbreviation.

## Notes

Rule recorded in [DR-20261125-17](dr-20261125-17); the mixed-run rule of
[DR-20261125-07](dr-20261125-07) still holds where no column names a side — which is now
only a row that names neither club.
