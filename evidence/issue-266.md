# Evidence — issue #266

- Issue: https://github.com/waigore/footballsim/issues/266
- Platform(s) exercised: macOS arm64 at the 411-unit phone design space
  (1600x900 window, overlay scaled as a handset) and desktop 1600x900

## Expected

At a phone height the `SELECT FIXTURE` heading and the league chips do not
overlap.

## Proof

### Screenshots

Phone: the heading is dropped, the chips hold the band under the gold rule, and
`HOME`/`AWAY` start below them:

![Picker header on a phone](images/issue-266-picker-header-phone.png)

Desktop: the heading is kept, and the chips ride above the rule rather than
through the title's ink:

![Picker on desktop](images/issue-266-picker-desktop.png)

### Logs

```
$ HOME=/tmp/gdhome godot --headless --path . --script res://tools/probe_android4.gd
PICKER vp=(914.0, 411.0)   compact=true  title=false chips=63.7..87.7   rule=55.5 overlap=false
PICKER vp=(1096.0, 493.0)  compact=true  title=false chips=76.4..100.4  rule=66.6 overlap=false
PICKER vp=(1280.0, 720.0)  compact=false title=true  chips=103.2..127.2 rule=133.2 overlap=false
PICKER vp=(1600.0, 900.0)  compact=false title=true  chips=136.5..160.5 rule=166.5 overlap=false
PICKER vp=(411.0, 914.0)   compact=false title=true  chips=139.1..163.1 rule=169.1 overlap=false
PICKER vp=(640.0, 360.0)   compact=true  title=false chips=55.8..79.8   rule=48.6 overlap=false
```

`test_the_picker_chips_never_cut_through_the_heading` reads the heading's own
ink from `BarlowCondensed-SemiBold.ttf` at the size the sheet paints, and fails
if the chip band intersects it at any of six sizes. `test_every_painted_chip_answers_a_press`
checks the chips come from the same rect list the paint uses, so a chip can
never be drawn where nothing answers.

## Notes

- One geometry — `LeagueChrome.picker_header` and `picker_chip_rects` — feeds
  both the paint and the tests, so the band cannot drift again.
- The chips keep the same band they always had on a phone; only the ghosted
  heading is dropped, because the heading and the club cards leave no room for
  both.
