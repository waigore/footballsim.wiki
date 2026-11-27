# Evidence — issue #310

- Issue: https://github.com/waigore/footballsim/issues/310
- PR: https://github.com/waigore/footballsim/pull/336 (merged, `fad43bc`)
- Platform(s) exercised: Linux xvfb, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900 (desktop) and in the phone design space, plus the headless suite
  (`test_league_sheets.gd`, `test_interest_long_press.gd`)

## Expected

Both loci read `CLICK` on desktop and keep `TAP` on touch — the split #278 made
for the table footer and the hub caption.

## Proof

### Screenshots

The hub surface the UX catalogue grades, with its `CONTINUE` door, from the same
run that took the two loci.

![Hub, desktop](images/issue-310-hub-desktop.png)

Desktop: the System sheet's `ADVANCE: FIXTURE DAYS` row now says
`click to switch to every day`.

![System sheet, desktop](images/issue-310-system-desktop.png)

Desktop: the club long-press popup's footer says `CLICK ELSEWHERE TO CLOSE`.

![Club popup, desktop](images/issue-310-popup-desktop.png)

Touch: the same row keeps `tap to switch to every day`.

![System sheet, phone](images/issue-310-system-phone.png)

Touch: the same popup keeps `TAP ELSEWHERE TO CLOSE`.

![Club popup, phone](images/issue-310-popup-phone.png)

### Read back from the live game

`tools/issue310_shots.gd`, a generated season, the System sheet and a raised
club popup, then the same poses with the screen's `touch` flag on:

    SYSTEM desktop hint=click to switch to every day
    SYSTEM phone hint=tap to switch to every day
    POPUP desktop footer=CLICK ELSEWHERE TO CLOSE touch=false
    POPUP phone footer=TAP ELSEWHERE TO CLOSE touch=true

### Suite

`gd-tools test tests/test_league_sheets.gd tests/test_interest_long_press.gd` —
77 passed. `test_the_system_advance_hint_names_the_pointer` pins the row's copy
on both devices and the mode it names; `test_the_footer_names_the_pointer_that_dismisses`
pins the popup's footer both ways.

## Notes

The System sheet's view now carries the screen's own `touch` flag, so the hint
names the mode as well as the pointer. The popup is painted by one module on
every surface; the hosting screen hands its device over when the card is up, so
the league sheets, the picker, the encyclopedia and the match HUD all read the
same split.
