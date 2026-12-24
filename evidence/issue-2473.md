# Evidence — issue #2473

- Issue: https://github.com/waigore/footballsim/issues/2473 (sub-issue of #2472)
- PR: https://github.com/waigore/footballsim/pull/2479 (merged)
- Platform(s) exercised: desktop 1600×900, compact touch 410×492; Godot 4.7.2

## Expected

Projection renders as one connected dashed line with no missing segments on
desktop and mobile, and a legend plus axis captions are visible without hover on
all wiki chart surfaces.

## Proof

- `ui/components/wiki_row_chart.gd` replaces the segment skip with a screen-space
  dash walker (6 on / 4 off), anchors history and projection at the gold NOW dot,
  draws the always-visible legend, OVR/AGE (and POS/DAY 1/FIXTURE DAYS/NOW)
  captions, flips PEAK and NOW near the right edge, and keeps all chart text ≥10.
- `scripts/ui/wiki_body_layout.gd` raises curve rows to 156/136 and spark rows to
  116/96; curve notices are separate note rows.
- Tests: `tests/test_ui_wiki_row.gd` (11 tests), `tests/test_wiki_development.gd`
  (12 tests) passed in the combined 185-test impacted run logged on
  [evidence/issue-2472](issue-2472).
- Screenshots: [desktop curve](images/issue-2472-player-desktop-curve.png),
  [compact curve with wrapped legend](images/issue-2472-player-phone-curve.png),
  [desktop position race](images/issue-2472-team-desktop-race.png),
  [compact position race](images/issue-2472-team-phone-race.png).
- Wiki follow-up: [Player development](../player-development),
  [UX — Player dashboard](../ux/player-dashboard),
  [UX — Team dashboard](../ux/team-dashboard), [DR-20261224-03](../dr-20261224-03).

## Notes

No sim or schema change in this sub-issue; constraint work stays on #2474.
