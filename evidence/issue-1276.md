# Evidence — issue #1276

- Issue: https://github.com/waigore/footballsim/issues/1276
- PRs: [#1317](https://github.com/waigore/footballsim/pull/1317) — merged `09ad3312`
- Platform(s) exercised: macOS 27.2.1 (Apple M5), Godot 4.7.2 — the real game scene at 1600×900, New League opened from the main menu.
- Playtest finding: F3 on [ux-playtest-20261206](ux-playtest-20261206).

## Expected

The cups reason is readable at 1600×900, or the wizard drops it and relies on the disabled tick (`REQ-P1-07` / `RUB-P1-07`).

## Proof

### Before — the reason is clipped mid-glyph

![Cups cell before](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1276-cups-before.png)

The row is 40 units tall and both lines are painted at 20 units (the reading scale lifts `REASON_SIZE = 8` to `ChromeDensity.MIN_READ` × density), so `_layout`'s fixed 55/45 split pushed the caption's line past the cell's bottom edge.

### After — the caption sits whole inside its row

![Cups cell after](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1276-cups-after.png)

### Measured

```text
before: TickTick1 rect=S:(189.0, 40.0) text_px=20 hint_px=20 hint_on=true hint_h=24.0 hint=CUPS NEED A LEAGUE
after:  TickTick1 rect=S:(189.0, 52.0) text_px=20 hint_px=20 hint_on=true hint_h=28.0 hint=CUPS NEED A LEAGUE
```

Before: the hint's 24-unit box started at y=23 in a 40-unit row (17 units of room for 24 units of type). After: the row takes the height a captioned tick needs (`TickButton.caption_height()`), the label gets its own 24-unit line and the hint a 28-unit one. Ink-row scan of the after-shot: the caption's 15 ink rows sit at y 313–327 inside the cell that ends at 336.

## Notes

- `TickButton._layout` now lays the two lines out from the heights it actually paints and, when a row genuinely cannot hold them, drops the caption instead of clipping it. The New League nation rows (cups and continental) ask `TickButton.caption_height()` for their height, so the same fix covers `NEEDS A SOUTH AMERICAN NATION` and `ADDS UCL · UEL · UECL`.
- At the design scale the row is still 40 units, so the Linux catalogue capture is unchanged; only a dense display grows the row.
