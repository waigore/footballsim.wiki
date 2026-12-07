# Evidence — issue #1307

- Issue: https://github.com/waigore/footballsim/issues/1307
- PRs: https://github.com/waigore/footballsim/pull/1319 (merged as d0cafd97)
- Platform(s) exercised: macOS desktop renderer at 1600×900 (desktop pose
  1600×900, phone pose 730×411 at `ui_scale` 2.19, short pose 640×360) against
  `main` and against this branch, plus the CI `ux-vlm` live capture for the same
  commit on the Linux renderer.

## Expected

On the New League (god-mode season setup) screen, `CREATE SEASON` sits top right
in the header, on desktop and on a phone, with the same shared primary door the
other league sheets use. It stays visible without scrolling; its disable and
empty-nation rules do not change; the wizard's layout tests move with it.

## Proof

### Desktop, before and after

Before (main): the door is pinned to a bottom bar. The bar takes 58 design units
off the form, which then needs 186 units of scroll, and the strip paints the bar's
rows over the foot of the window.

![Before: CREATE SEASON in the pinned bottom bar](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1307-before-desktop.png)

After: the same pose has no bar, the window grows to 842 units, the form needs
128 units of scroll (the rows main ships are taller than the window either way)
and `CREATE SEASON` is the header's top-right door.

![After: CREATE SEASON in the header's top-right corner](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1307-after-desktop.png)

### Phone, before and after

Before (730×411 pose): `CREATE SEASON` is a 240×46 door at the foot in a
reserved bar, so the scrolling list is 295 units tall.

![Before on the phone pose](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1307-before-phone.png)

After: the door is a 140×44 header door at `(567, 6)` — the corner every other
league sheet uses — and the scrolling list grows to 353 units.

![After on the phone pose](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1307-after-phone.png)

The shortest supported pose (640×360) keeps the same header door at `(476, 6)`
with the form under it:

![After on the 640×360 pose](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1307-after-short.png)

### Logs

```text
main, desktop 1600x900: body=[P: (0.0, 58.0), S: (1600.0, 784.0)] scroll=0 max=186
  cue=true pinned=2 create=240x46@24,848 back=96x32@24,12
main, phone 730.7x411: body=[P: (0.0, 58.0), S: (730.7, 295.0)] scroll=0 max=509
  cue=true pinned=2 create=240x46@24,359 back=96x44@24,6
branch, desktop 1600x900: body=[P: (0.0, 58.0), S: (1600.0, 842.0)] scroll=0 max=128
  cue=true pinned=2 create=140x32@1436,12 back=96x32@24,12
branch, phone 730.7x411: body=[P: (0.0, 58.0), S: (730.7, 353.0)] scroll=0 max=451
  cue=true pinned=2 create=140x44@567,6 back=96x44@24,6
branch, short 640x360: body=[P: (0.0, 58.0), S: (640.0, 302.0)] scroll=0 max=502
  cue=true pinned=2 create=140x44@476,6 back=96x44@24,6
```

### UX VLM live capture

The CI `ux-vlm` capture for this PR (screen `new-league`):

![new-league live capture](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-pr1319-447e01e8-new-league.png)

## Notes

- The door is `LeagueExtra.primary_rect(vp, CREATE_W, touch)` with
  `CREATE_W = 140`, the same width and corner as `CONTINUE` on the hub and the
  other league sheets; the header reserves `LeagueExtra.primary_right` for it and
  `LeagueView.header_primary` counts the wizard, so the centred search band
  moves clear of the button instead of under it.
- The bottom bar, its inset, the pin-shuffle of the tail rows and the `fold`
  helper that fed them are removed; `LeagueWizardNations.open_list` no longer
  takes an inset, so the form scrolls to the window's foot. The refusal line now
  sits under the door in the header band.
- Disable and empty-nation rules are unchanged: an empty form still dims the door
  and prints "Pick at least one nation to include.", and a busy create still
  flips the label to `… CREATING` and blocks other doors.
- Pinned by `test_create_season_holds_the_header_corner_on_every_sheet`,
  `test_no_wizard_row_hides_under_the_header_door`,
  `test_the_wizard_paints_create_season_in_the_header_without_a_bar` in
  `tests/test_league_sheets.gd`,
  `test_the_wizard_field_clears_create_season` in `tests/test_league_search.gd`
  and `test_a_phone_new_league_presses_create_in_the_header` in
  `tests/test_league_ui.gd`.
- The phone header's search magnifier still sits over the tail of the `NEW
  LEAGUE` title in both the before and the after capture: that overlap is the
  shared search band's own geometry, untouched here.
