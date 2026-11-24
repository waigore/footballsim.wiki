# Evidence — issue #99

- Issue: https://github.com/waigore/footballsim/issues/99
- PR: [#101](https://github.com/waigore/footballsim/pull/101) (squash merged) · follow-up
  [#112](https://github.com/waigore/footballsim/pull/112) (bubble placement + the capture script)
- Rules: [UX — date display](ux) · [ux/league-season — Dates](ux/league-season)
- Platform(s) exercised: macOS desktop, real windowed run at 1600×900 (overlay
  scale 1.25, design space 1280×720); the handset design space was rendered at
  overlay scale 2.19 (411 design units high); the touch arm was driven through
  the held-press state the touch host sets. **No physical handset run** in this
  pass — a phone install is the remaining check.

## Expected

Every player-facing calendar date reads `D/MMM/YYYY` with no zero padding;
hovering it shows the weekday; touch has an equivalent path; one shared
formatter and its tests; no ad-hoc date strings left in the UI.

## Proof

`tools/date_shots.gd` (a real windowed run, not headless) built a generated
season with eight matchdays played, walked each surface that shows a date, put
the pointer on that date and shot the frame. Each line is the date the sheet
registered and the weekday it asks the bubble for:

```text
SHOT  issue99_hub_plain
HOVER issue99_hub_hover        date=2026-10-17 weekday=SAT at=(1140.5, 27.0)
HOVER issue99_table_hover      date=2026-10-17 weekday=SAT at=(1233.5, 27.0)
HOVER issue99_load_hover       date=2026-10-17 weekday=SAT at=(55.5, 113.5)
HOVER issue99_roundup_hover    date=2026-10-17 weekday=SAT at=(95.0, 44.0)
HOVER issue99_report_hover     date=2026-10-17 weekday=SAT at=(46.0, 109.0)
HOVER issue99_hub_touch_hold   date=2026-10-24 weekday=SAT at=(1136.0, 27.0)
HOVER issue99_hub_phone_hover  date=2026-10-24 weekday=SAT at=(586.6, 27.0)
HOVER issue99_wiki_snapshot    date=2026-11-23 weekday=MON at=(130.0, 123.5)
SHOT  issue99_wiki_results
```

Every date above is the real weekday of its ISO day (2026-10-17 and 2026-10-24
are Saturdays, 2026-11-23 a Monday).

### Hover only, and only the bubble

Hub, pointer off the sheet, then on the date. Pixel diff of the two frames is one
region, 34×23 px, directly under the date, and its only gold content is the
bubble:

```text
band y=44..66 x=1397..1430 pixels=730      # the SAT bubble, nothing else moved
```

![Hub with no hover: 17/OCT/2026](images/issue-99-hub-plain.png)
![Hub hovered: the same date with its SAT bubble](images/issue-99-hub-hover.png)

### Every surface

![League table header](images/issue-99-table-hover.png)
![Load league rows](images/issue-99-load-hover.png)
![Roundup header](images/issue-99-roundup-hover.png)
![Match report kick-off line](images/issue-99-report-hover.png)

### Touch equivalent and phone layout

A phone has no hover, so a held press reveals the same bubble. Handset design
space (overlay scale 2.19) with the press held:

![Held press on the hub date (touch arm)](images/issue-99-hub-touch-hold.png)
![Handset design space: 24/OCT/2026 with its SAT bubble](images/issue-99-hub-phone-hover.png)

### Encyclopedia

![Snapshot date in the league page header](images/issue-99-wiki-snapshot.png)
![Results table: date cells read 24/MAY/2026](images/issue-99-wiki-results.png)

### Tests

- `tests/test_date_labels.gd` (9 cases): the formatter, `day_label` on real,
  single-digit and non-date input, `weekday_label`, the strip registry
  (dedupe, clear, lookup), strip geometry, the overlay's two row spaces and the
  mouse-vs-held-press rule.
- `tests/test_fixture_calendar.gd`: `day_label` and `weekday_label` expectations.
- `test_league_ui.test_the_hub_date_reveals_its_weekday_on_hover` and
  `test_wiki_screen.test_a_snapshot_date_reveals_its_weekday_on_hover` drive the
  real sheets and assert the hovered strip reaches the overlay.
- Impacted tier-1 suites: 209 cases green; patch coverage gate 100%.

## Notes

- One formatter (`FixtureCalendar.day_label`) and one hint
  (`weekday_label`) serve both seasons and the encyclopedia; `_short_date` and
  the `kickoff.substr(5)` fallback are gone.
- Out of scope and unchanged: calendar month titles, month-grid day numbers,
  kickoff times and player ages — they are not calendar dates.
- Wiki tasks done: [UX](ux) gained the date display principle;
  [ux/league-season](ux/league-season) gained its Dates section and a platform
  note for the hold path.
