# Evidence — issue #278

- Issue: https://github.com/waigore/footballsim/issues/278
- PRs: https://github.com/waigore/footballsim/pull/296 (merged)
- Platform(s) exercised: macOS arm64, Godot 4.7.2, the real `scenes/main.tscn` at
  1600x900 (desktop) and at the phone design space (`ui_scale` handset overlay)

## Expected

The league footers and captions name the pointer a player is holding: `CLICK`
on a desktop build, `TAP` on a touch one — the same split the fixture picker's
footer already made.

## Proof

### Desktop (1600x900)

The table's bottom bar reads `CLICK A COLUMN TO SORT · COLOURED BAND = PLACE`,
and the reading chips COMPACT / FULL keep their place beside the legend:

![table footer](images/issue-278-table-footer.png)

The hub's caption under `TODAY'S FIXTURES` reads `CLICK A GAME TO SWITCH AUTO /
WATCH`:

![hub caption](images/issue-278-hub-caption.png)

### Touch build (handset overlay, same poses)

The table footer keeps the finger's verb:

![table footer, touch](images/issue-278-table-footer-phone.png)

### Logs

```
TABLE sentence=CLICK A COLUMN TO SORT · COLOURED BAND = PLACE
TABLE phone sentence=TAP A COLUMN TO SORT · COLOURED BAND = PLACE
HUB hint= · CLICK A GAME TO SWITCH AUTO / WATCH can_suggest=true
```

Both sentences are one string with one word swapped, so the two builds can
never drift apart again.
