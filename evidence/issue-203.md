# Evidence — issue #203

- Issue: https://github.com/waigore/footballsim/issues/203
- Playtest finding: F5 on [ux-playtest-20261126](ux-playtest-20261126)
- PR: [#233](https://github.com/waigore/footballsim/pull/233) (squash merged)
- Platform(s) exercised: phone design space 1096×493 (a 2400×1080 handset at
  420 dpi) with the touch flag on, and the desktop sheet at 1600×900; frames shot
  through the shipped game scene, not a headless stub.

## Expected

- Touch builds show a hint that names no keys.
- Surfaces with nothing to open do not advertise `TAP A ROW TO OPEN`.

## Proof

The footer is now built from three facts: is this a touch build, is a tappable
table row inside the body window, does the body overflow it. Each line below is
what the shipped code composed for that pose.

```text
FOOTER phone league table      touch=true  open=true  scroll=true  TAP A ROW TO OPEN  ·  DRAG TO SCROLL
FOOTER phone club page top     touch=true  open=false scroll=true  DRAG TO SCROLL
FOOTER phone club page squad   touch=true  open=true  scroll=true  TAP A ROW TO OPEN  ·  DRAG TO SCROLL
FOOTER desktop league table    touch=false open=true  scroll=true  CLICK A ROW TO OPEN  ·  ESC BACK  ·  WHEEL, DRAG OR KEYS SCROLL
FOOTER desktop club page top   touch=false open=false scroll=true  ESC BACK  ·  WHEEL, DRAG OR KEYS SCROLL
```

No touch line contains `KEYS`, `ESC`, `WHEEL` or `CLICK`. A page shorter than the
body drops the scroll clause as well, and one with nothing left to say paints no
strip at all.

### Frames

`shots/` is gitignored, so reproduce with:

```text
xvfb-run -a godot --path . --script res://tools/wiki_footer_shots.gd
```

| Frame | Shows |
|-------|-------|
| ![phone league table](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue203_phone_league.png) | League table on the phone: `TAP A ROW TO OPEN · DRAG TO SCROLL` under real link rows |
| ![phone club page top](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue203_phone_club_top.png) | Top of a club page: record and tactical bars only, footer reads `DRAG TO SCROLL` alone |
| ![phone club page squad](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue203_phone_club_squad.png) | The same page scrolled onto the squad: the row hint comes back |
| ![desktop league table](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue203_desktop_league.png) | Desktop table keeps its keys and the escape door |
| ![desktop club page top](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue203_desktop_club_top.png) | Desktop club page top: no row clause, keys stay |

### Tests

`tests/test_wiki_screen.gd` pins the copy: the touch line names no key word, the
desktop line keeps `ESC BACK` and `KEYS`, a stat-only page drops the row clause,
a fitting page drops the scroll clause, and `WikiBody.has_open_row_in_view` is
false at the top of a club page and true once its squad is on screen. The
impacted suites (`test_wiki_*`, `test_hud_chrome`, `test_hud_layout`,
`test_pl_competitions`, `test_touch_flow`) run 109 tests, all passing.

## Notes

Pure UX copy; the wiki rules say nothing about the footer, so no rules page
changed. The desktop branch is unchanged for a page with link rows on screen.
