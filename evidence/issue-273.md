# Evidence — issue #273

- Issue: https://github.com/waigore/footballsim/issues/273
- Platform(s) exercised: macOS arm64 at the 411-unit phone design space
  (1600x900 window, overlay scaled as a handset) and desktop 1600x900

## Expected

On a phone the nav plate never covers a control on the New League or Load League
forms, and its painted square matches the area that answers a tap.

## Proof

### Screenshots

A season with its drawer left open on the hub — the state that used to follow a
player to the front door:

![Drawer left out on the hub](images/issue-273-drawer-left-out-phone.png)

The New League form reached from that season: no plate on the left edge, and the
`PREMIER LEAGUE` chip's left end is its own again:

![New League form on a phone](images/issue-273-new-league-form-phone.png)

Desktop league hub, and the same hub with the drawer out (where the plate is
useful and sits over the body's own scrolling rows):

![League hub desktop](images/issue-273-league-hub-desktop.png)

![League hub drawer desktop](images/issue-273-league-hub-drawer-desktop.png)

### Logs

```
$ HOME=/tmp/gdhome godot --path . --resolution 1600x900 --script res://tools/android_fix_shots.gd
HUB   pose=fixtures drawer_open=true
PLATE vp=(730.6667, 411.0) mode=wizard pose='' drawer_open=false
      plate=[P: (16.0, 181.5), S: (48.0, 48.0)] answers='' controls_under=["wleague:PL", "wleague:L1"]
```

The two controls the old plate sat on are `wleague:PL` and `wleague:L1`, i.e.
the New League form's first league toggles — exactly the chip the report named.

`test_the_drawer_never_sits_on_a_front_door_form` walks the real path (open the
drawer on a season, leave, open NEW LEAGUE) and asserts the form has no reading,
the drawer is shut and settled, the plate's centre and the strip beside it
answer nothing, no nav row answers, and the form's own control under that corner
still answers its own press. It then re-opens a season and checks the plate that
is painted is the plate that answers.

## Notes

- A pose with no reading now draws no plate at all, and `hit` refuses every
  press while there is no reading — so a drawer left out on the last season
  cannot eat a press on the form that replaced it.
- `league_screen.refresh()` puts the drawer away whenever the pose has no
  reading, so it can never slide open over the form.
- The desktop plate used to be painted 6 units wider than the rect that
  answered it; it is now painted on exactly `tab_rect`.
