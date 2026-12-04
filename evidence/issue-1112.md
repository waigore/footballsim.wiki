# Evidence — issue #1112

- Issue: https://github.com/waigore/footballsim/issues/1112
- PRs: https://github.com/waigore/footballsim/pull/1119 (merged as ad3d888d)
- Platform(s) exercised: macOS arm64 desktop at 1600×900, driven at screen
  densities 1.0, 2.0 and 2.625 (the issue's reproducing densities), plus the
  `ux-vlm` job's Linux 1600×900 capture.

## Expected

The fixture card's brand line is set at its design size like every other row in
the card, so the measure and the paint agree, and its ink stays inside the card
rect at every reachable density.

## Cause

`HudTopBand.meta` painted the brand line through `UiChrome.wordmark` →
`HudPrimitives.wordmark` → `HudPrimitives.text`, which draws at
`ChromeDensity.read_size`. The venue, attendance and referee rows on the same
panel go through `HudPaint.text` → `HudChrome.text`, which draws at the size it
is handed. On a dense screen the reading floor lifted size 13 while its
neighbours stayed at their design size, and at `min_units` 27 the brand ink
started above the card's top edge.

## Proof

### Brand ink measured from rendered pixels

Card top edge is y=24; the text column starts at x=38. `brand` and `venue` are
the rows of the panel's text column that carry at least two ink pixels.

```text
                brand ink (y)     height    venue ink (y)   height
before d=2.000  25 .. 39          15        48 .. 56        9
before d=2.625  21 .. 39          19        48 .. 56        9   <- 3 units above the card
after  d=2.000  31 .. 39           9        48 .. 56        9
after  d=2.625  31 .. 39           9        48 .. 56        9
```

After the fix the brand line paints at 9 units on both dense poses — the same
height as the venue line beneath it — and starts at y=31, seven units inside the
card's top edge.

### Before and after — card at density 2.625 (min_units 27)

![brand line before, density 2.625](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1112-before-density2.625.png)

![brand line after, density 2.625](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1112-after-density2.625.png)

### Before and after — card at density 2.0 (the Retina desktop pose)

![brand line before, density 2.0](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1112-before-density2.0.png)

![brand line after, density 2.0](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue1112-after-density2.0.png)

### Live HUD at the shipped density

![match HUD after the fix](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-1112-match-hud-desktop.png)

## Notes

- Code: `scripts/ui/hud_primitives.gd` (`span_at` — a span measured at the size
  handed to it), `scripts/ui/hud_chrome.gd` (`HudChrome.wordmark` — the
  overlay's own wordmark, no floor), `scripts/ui/hud_paint.gd`
  (`HudPaint.wordmark` forwards it), `scripts/ui/hud_top_band.gd`
  (`meta_rect()` and `META_BRAND_SIZE` — one rect and one size for the card).
- `tests/test_hud_chrome.gd` pins both acceptance claims at densities 1.0, 2.0
  and 2.625: the painted size of both brand words equals `META_BRAND_SIZE` and
  the venue row's size, the brand ink top is at or below the card's top edge,
  and the painted gap between FOOTBALL and SIM is the design span. A second
  case scans the `hud*` band scripts and fails if any of them calls the
  non-match paint primitives again.
- Wiki: DR-20261125-05 is amended in place (the clause said the overlay keeps
  `HudChrome` sizing but one string did not), with a note in
  [design-changelog](design-changelog) and the amended
  [design-records](design-records) row; [UX](ux) § Reading size now states that
  match-overlay type never takes the floor.
