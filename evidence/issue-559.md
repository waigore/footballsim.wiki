# Evidence — issue #559

- Issue: https://github.com/waigore/footballsim_all/issues/559
- PRs: (opening)
- Platform(s) exercised: macOS arm64 render at the 411x914 dp and 640x360 dp handset design spaces, and the desktop 1600x900 sheet

## Expected
The league table's column headings stay visible while the rows are scrolled on
a phone, so a row read after a drag is still labelled.

## Proof
### Screenshots
![411 dp after a drag: # CLUB P W D L GF GA PTS stays pinned above rows 3-8](images/ux20261129-issue559-table-411.png)

![640x360 dp: the same heading pinned above the scrolled rows](images/ux20261129-issue559-table-360.png)

![1600x900: the heading pinned while the desktop sheet is scrolled](images/ux20261129-issue559-table-1600.png)

### Logs
```text
411 dp: scroll=140 head=[P: (0.0, 0.0), S: (682.7, 22.0)] body=293.0
360 dp: scroll=140 head=[P: (0.0, 0.0), S: (592.0, 22.0)] body=242.0
1600:   scroll=300 head=[P: (0.0, 0.0), S: (1160.0, 22.0)]
gd-tools test tests/test_wiki_render.gd: 15 passed
gd-tools test (14 impacted suites, --coverage): 178 passed
patch coverage 95% (20/21)
```

## Notes
- `WikiBody.layout` marks a table's `thead` row `sticky` and records the table's
  end, so the body knows where the heading belongs and when to let it go.
- `_draw` paints the rows first, then the pinned heading over them, so the
  heading is never hidden behind a row. It pins to the body's top edge and
  rides up with the table once the last row reaches the head.
- Regression test `test_the_league_table_keeps_its_heading_while_the_rows_scroll`
  asserts the row is sticky, stays at the body's top after a scroll, and stays
  inside the body at the end of the table.
- The desktop table uses the same body, so its heading stays put too; the
  desktop sheet only hid the problem because twenty rows fit at once.
