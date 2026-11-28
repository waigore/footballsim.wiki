# Evidence — the table's form reading

Desktop and handset shots for [DR-20261128-12](dr-20261128-12). A generated
season (seed 1112) played six matchdays, the TABLE sheet open on its `FORM`
reading; `tools/league_form_shots.gd` prints each pose's head, pip lane and
scroll beside the pixels.

| pose | file |
|------|------|
| 1280 × 720 design space | [images/ux-20261128-table-form-1600.png](images/ux-20261128-table-form-1600.png) |
| 730.7 × 411 design space (compact) | [images/ux-20261128-table-form-411.png](images/ux-20261128-table-form-411.png) |

Measured: the desktop head is `#` at 34, `CLUB` at 56, `FORM` over the
`(1102, 106)` lane with a 26-unit `PTS` box at 1220; at 730.7 × 411 the lane is
`(552.7, 106)` with the points box at 670.7. The tool also logs a 411 × 231
pose — lane `(233, 106)`, points box ending at 377 — where the row still fits
without a pan. Every pose reads `hscroll 0`. Chelsea lead with `W W W D W` on 16
points, and the caption `LAST 5 · OLDEST FIRST` ends at the last pip.
