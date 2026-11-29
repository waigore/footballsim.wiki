# Evidence — issue #680

- Issue: https://github.com/waigore/footballsim/issues/680
- PRs: (fix PR linked from the issue)
- Platform(s) exercised: macOS arm64 — Godot 4.7.2 windowed run at 1600×900 (design space 1280×720, and the 730.7×411 handset pose forced with `scene.dev.ui_scale`)

## Expected

A settled day's `RESULTS` roundup opens as a compact grid of result rows —
Home | score | Away only, with no goals, cards or injuries on the list. Two
columns when the width allows, one when it does not, filled row-wise left then
right, each column keeping shared alignment bands with away names
right-aligned. League and competition headings and the `ALL` /
per-competition / `FOLLOWED` chips stay as they are, and clicking or tapping a
compact row opens that fixture's match report.

## Proof

### Screenshots

Single-league day, desktop (two columns):

![RESULTS desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-680-results-single-desktop.png)

Same day, handset pose (one column, thumb-height rows):

![RESULTS phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-680-results-single-phone.png)

Mixed day — Premier League then La Liga, each block starting its own grid under
its own heading, with the `ALL` / `PREMIER LEAGUE` / `LA LIGA` chips above:

![Mixed day desktop](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-680-results-mixed-desktop.png)

![Mixed day phone](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-680-results-mixed-phone.png)

A compact row still opens its own fixture's report, unchanged content:

![Report opened from a row](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-680-results-report-open.png)

### Logs

`tools/results_score_shots.gd` prints each pose's laid-out bands:

```text
RESULTS mode=report rows=10
CARDS results-desktop vp=(1280.0, 720.0) | result [P: (24.0, 128.0), S: (608.0, 30.0)] home_band=36.0 mid=328.0 center=328.0 away_r=620.0 | result [P: (648.0, 128.0), S: (608.0, 30.0)] home_band=660.0 mid=952.0 center=952.0 away_r=1244.0 | ...
CARDS results-phone vp=(730.6667, 411.0) | result [P: (24.0, 128.0), S: (682.6667, 44.0)] home_band=36.0 mid=365.3 center=365.3 away_r=694.7 | result [P: (24.0, 176.0), S: (682.6667, 44.0)] ...
MIXED mode=report rows=20
CARDS results-mixed-desktop vp=(1280.0, 720.0) | kinds={ "league_head": 2, "result": 20 } | result [P: (24.0, 408.0), S: (608.0, 44.0)] ...
REPORT mode=report fixture=gw01-ENG-BOU1-ENG-CRY1 shown=gw01-ENG-BOU1-ENG-CRY1
```

Four readings of the log:

- **Two columns, row-wise.** At 1280×720 the same line carries a row at x=24 and
  one at x=648 (608 wide each, 16-unit gutter); the next line starts back at
  x=24.
- **One column on a handset.** At 730.7×411 every row starts at x=24, 682.7 wide,
  and each row is 44 units tall — the touch floor.
- **Shared bands.** `home_band`, `mid` and `away_r` repeat identically down each
  column (`36 / 328 / 620` on the left, `660 / 952 / 1244` on the right), and
  `center` equals `mid`, so the score sits on the row's midline.
- **Correct grouping.** A mixed day lays out two `league_head` items ahead of 20
  compact rows, and the La Liga block restarts at x=24 on its own line.

## Notes

- Acceptance covered: compact Home | score | Away rows with no inline event
  columns; two columns when width allows and one when it does not; shared
  alignment bands with right-aligned away names; fixtures kept under their own
  league heading with filters unchanged; a tap opening the unchanged report.
- `tests/test_league_sheets.gd` pins the geometry: compact row height and band
  offsets, the two-column row-wise fill and one-column fallback, thumb height on
  touch, a long club name shortening into its band, a fresh grid per league
  heading, and each row carrying its own `match:` door. 78 tests in the suite
  pass; the 11-suite impacted selection and the patch-coverage gate (48/48
  changed lines) pass locally.
- Wiki updated: [UX — League season](https://github.com/waigore/footballsim/wiki/ux/league-season)
  — the Roundup row and a new **Results grid** section.
