# #382 — The calendar's day counters need a legend

- Issue: [#382](https://github.com/waigore/footballsim/issues/382)
- Finding: F3 of [ux-playtest-20261128](ux-playtest-20261128)
- Record: [DR-20261128-09](dr-20261128-09)
- Wiki: [UX — League season](ux/league-season) §Calendar

## What changed

The month grid prints `0/10` in the corner of every fixture day — fixtures
played out of the fixtures due — and the sheet never said so, while the hub
words the same idea in full (`15/AUG/2026 · 120 OF 760 PLAYED`). The month
band's empty lane now carries the pair once, `FIXTURES PLAYED / TOTAL`, in
ten-unit `C_DIM` on the month label's own baseline, 12 units after the label's
ink and 12 before the `<` door. A tight lane takes `PLAYED / TOTAL`; a month
with no counters, or a sheet too narrow for either string, draws nothing.
`LeagueCalendarView.legend_rect` owns the geometry and `draw_chrome` paints it,
so it is chrome over the body's clip and a scrolled grid leaves it standing.

## Measured

`tools/calendar_legend_shots.gd` prints the geometry it shot:

```text
LEGEND desktop_1600 vp=(1280.0, 720.0) touch=false month=AUGUST 2026 24.0..85.0 legend=FIXTURES PLAYED / TOTAL [P: (97.0, 71.0), S: (92.0, 12.0)] doors=1124.0 grid=108.0
LEGEND phone_411 vp=(730.6667, 411.0) touch=true month=AUGUST 2026 24.0..85.0 legend=FIXTURES PLAYED / TOTAL [P: (97.0, 71.0), S: (92.0, 12.0)] doors=610.7 grid=126.0
LEGEND phone_360 vp=(640.0, 360.0) touch=true month=AUGUST 2026 24.0..85.0 legend=FIXTURES PLAYED / TOTAL [P: (97.0, 71.0), S: (92.0, 12.0)] doors=520.0 grid=126.0
```

The legend's foot is `HEADER + 25` — the month label's baseline — and its right
edge (189) is 319 units clear of the `<` door on the narrowest pose and 410 on
a 411 dp handset.

## Screenshots

![Calendar at 1600x900: `FIXTURES PLAYED / TOTAL` beside AUGUST 2026](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-calendar-legend-1600.png)
![The same sheet in the 411 dp handset design space](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-calendar-legend-411.png)
![The same sheet at 640x360 dp, the narrowest pose](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261128-calendar-legend-360.png)

## Test

`tests/test_league_sheets.gd` — a month with a fixture day carries the legend
at 1280×720, 730.7×411 and 640×360 in both the mouse and the touch pose: the
text names the pair, the roomy sheet is not shortened, the rect sits beside the
month label's ink on the month's baseline, above the day grid and clear of the
month doors and the sheet's margin. An empty month, a month whose only day has
no fixtures, and a 240-unit-wide sheet carry none.