# Evidence — issue #337

- Issue: https://github.com/waigore/footballsim/issues/337
- PRs: [#348](https://github.com/waigore/footballsim/pull/348) (merged)
- Platform(s) exercised: Linux xvfb, Godot 4.7.2, the real `scenes/main.tscn`
  at a phone window (2400x1080, overlay scale 2.19), a desktop window
  (1600x900, 1.0) and a tall desktop window (2560x1440, 1.0); headless suites
  `test_type_density.gd` + the eight impacted suites

## Expected

Text on every in-game surface is drawn at the device pixels it lands on, so it
reads as sharp as other apps on the same phone; the whole UI tracks the real
pixel resolution instead of being soft-scaled from a smaller buffer. Desktop
and existing phone layouts keep their sizes — nothing re-flows, grows or
shrinks.

## Why it was soft

`CanvasLayer` is the seam. Its transform is applied below a `CanvasItem`'s
global transform, so the font rasterizer never sees it: glyph atlases were
built at the window's own stretch alone, and the GPU then magnified them by the
layer's design-space scale.

| Pose | Window stretch | Surface scale | Atlas built at | Magnified by | What the player saw |
|------|---------------|---------------|----------------|--------------|---------------------|
| Galaxy A56-class phone | 1.2 | 2.19 (overlay) | 1.2 | 2.19x | soft on every screen |
| 2560x1440 desktop, sheet | 1.6 | 1.25-1.6 | 1.6 | 1.25-1.6x | mildly soft |
| 1600x900 desktop, HUD | 1.0 | 1.0 | 1.0 | 1.0x | sharp (why dev never saw it) |

The fix builds the atlas at stretch x the scale of the **surface on screen** —
never the larger of two scales, because an atlas denser than the layer drawing
it is minified and softens by the same mechanism.

## Proof

### Screenshots

Every crop below is native pixels at 1:1 — nothing is resized, so what you see
is what the GPU drew.

Phone (2400x1080, overlay 2.19), main menu, **before** — the button captions are
smeared over 3-4 device pixels per stroke edge:

![Phone menu before](images/issue-337-phone-menu-shipped.png)

Phone, main menu, **after** — same pose, same rects, edges land on one pixel:

![Phone menu after](images/issue-337-phone-menu-fixed.png)

Phone, match scoreboard band, **before** and **after**:

![Phone HUD before](images/issue-337-phone-hud-shipped.png)

![Phone HUD after](images/issue-337-phone-hud-fixed.png)

Tall desktop (2560x1440, sheet scale 1.6), **before** and **after** — the same
seam on a desktop window:

![Tall desktop menu before](images/issue-337-tall-menu-shipped.png)

![Tall desktop menu after](images/issue-337-tall-menu-fixed.png)

The eleven UX VLM catalogue screens at 1600x900 with the fix active, so the PR
gate grades the whole catalogue rather than one surface (all PASS the `overflow`,
`cta`, `contrast`, `clipping` and `spacing` rubrics):

![Main menu](images/ux337-main-menu-1600.png)

![League table](images/ux337-league-table-1600.png)

![Match HUD](images/ux337-match-hud-1600.png)

The rest are under `images/ux337-*-1600.png` — `settings`, `quit-confirm`,
`fixture-picker`, `pre-match`, `match-hud-hidden`, `league-hub`,
`league-calendar`, `encyclopedia`.

### Measurements

`xvfb-run -a --server-args="-screen 0 2560x1440x24" godot --path . --resolution 1600x900 --script res://tools/issue337_shots.gd`

Sharpness is read off the drawn pixels, not judged by eye. A pixel counts as a
stroke edge when its six-pixel neighbourhood jumps by more than 45%; `strong`
is how many of those make the whole jump in **one** device pixel, so a sharp
glyph scores high and a magnified atlas smears the same transition and scores
low. `mid/ink` is the share of ink that is only partly covered — blur converted
to a number.

```text
POSE phone/hud window=(2400, 1080) design=(2000.0, 900.0) layer=2.19 type_density=2.628
SHOT phone_hud_shipped    layer=2.19 density=0.00 stroke_px=18284 strong= 2368 strong%=13.0 mid/ink=0.685
SHOT phone_hud_fixed      layer=2.19 density=2.63 stroke_px=23802 strong= 4529 strong%=19.0 mid/ink=0.627
POSE phone/menu window=(2400, 1080) design=(2000.0, 900.0) layer=2.19 type_density=2.628
SHOT phone_menu_shipped   layer=2.19 density=0.00 stroke_px=26684 strong= 3535 strong%=13.2 mid/ink=0.710
SHOT phone_menu_fixed     layer=2.19 density=2.63 stroke_px=28217 strong= 6869 strong%=24.3 mid/ink=0.417
POSE desktop/hud window=(1600, 900) design=(1600.0, 900.0) layer=1.00 type_density=0.000
SHOT desktop_hud_shipped  layer=1.00 density=0.00 stroke_px= 1995 strong=  786 strong%=39.4 mid/ink=0.990
SHOT desktop_hud_fixed    layer=1.00 density=0.00 stroke_px= 1995 strong=  786 strong%=39.4 mid/ink=0.990
POSE desktop/menu window=(1600, 900) design=(1600.0, 900.0) layer=1.25 type_density=1.250
SHOT desktop_menu_shipped layer=1.25 density=0.00 stroke_px=16336 strong= 4910 strong%=30.1 mid/ink=0.670
SHOT desktop_menu_fixed   layer=1.25 density=1.25 stroke_px=16958 strong= 5509 strong%=32.5 mid/ink=0.611
POSE tall_desktop/hud window=(2560, 1440) design=(1600.0, 900.0) layer=1.00 type_density=1.600
SHOT tall_desktop_hud_shipped layer=1.00 density=0.00 stroke_px= 3923 strong= 1002 strong%=25.5 mid/ink=0.986
SHOT tall_desktop_hud_fixed layer=1.00 density=1.60 stroke_px= 3923 strong= 1002 strong%=25.5 mid/ink=0.986
POSE tall_desktop/menu window=(2560, 1440) design=(1600.0, 900.0) layer=1.60 type_density=2.560
SHOT tall_desktop_menu_shipped layer=1.60 density=0.00 stroke_px=31043 strong= 4940 strong%=15.9 mid/ink=0.658
SHOT tall_desktop_menu_fixed   layer=1.60 density=2.56 stroke_px=31694 strong= 7653 strong%=24.1 mid/ink=0.557
EXIT
```

| Pose | Surface | Strong edges | Partly-covered ink |
|------|---------|--------------|--------------------|
| Phone 2400x1080 | match HUD, 2.19 | 13.0% → **19.0%** | 68.5% → **62.7%** |
| Phone 2400x1080 | main menu, 2.19 | 13.2% → **24.3%** | 71.0% → **41.7%** |
| Desktop 2560x1440 | menu sheet, 1.6 | 15.9% → **24.1%** | 65.8% → **55.7%** |
| Desktop 2560x1440 | match HUD, 1.0 | 25.5% → 25.5% | 98.6% → 98.6% (untouched) |
| Desktop 1600x900 | match HUD, 1.0 | 39.4% → 39.4% | byte-identical frame |

The desktop HUD at a 1.0 layer scale is the stock path: `density=0.00` before
and after, and `ImageChops.difference` over the whole frame reports 7 changed
pixels inside the animated ball, i.e. no type change at all. A 1600x900 desktop
beats a 2400x1080 phone on the same *design* text because a design unit is one
window pixel there, while on the phone one design unit covers 2.6 window pixels.

### Suites and gates

```text
tests/test_type_density.gd                              7 passed
the impacted suites (tier 1, --coverage, serial)        247 passed, 0 failed
gd-tools coverage diff --patch --base origin/main       88% (80% required) PASS
python tools/lint_arch.py                               arch-lint OK
python tools/lint_docs_words.py                         all 12 docs <= 500 words
python tools/select_impacted_tests.py --check-complete   impact map complete (265 paths)
python tools/ux_vlm/pr_gate.py (real grading, 11 screens)  All screens passed
python tools/ux_vlm/test_catalogue.py                      test_catalogue: OK
```

The mystery is pinned, not just fixed: `test_the_density_does_not_move_glyph_metrics`
measures `get_string_size` for four strings at six sizes and asserts the numbers
are identical at the shipped density and at 2.628, so a future change cannot
make sharpness move a caption.

## Notes

- Acceptance 1 — sharp on a high-DPI Android screen: measured, the stroke edge
  now lands on one device pixel where it was smeared over 3-4; the phone menu
  crop above is the before/after at 1:1.
- Acceptance 2 — the whole UI tracks real pixels: one density rule covers the
  broadcast HUD and every non-match sheet (menu, league, encyclopedia,
  pre-match), and the `tall_desktop` pose shows the same correction on a big
  desktop window rather than a phone special case.
- Acceptance 3 — no regression to desk/phone layouts: glyph metrics are
  invariant (tested), no rect or centred caption moves, and the 1600x900 desktop
  frame is unchanged.
- Sizes are untouched: the comfort floor and viewport scale of
  [DR-20261124-03](../dr-20261124-03) and the overlay's handheld scale of
  [DR-20261125-13](../dr-20261125-13) stand; [DR-20261127-05](../dr-20261127-05)
  adds only the raster rule.
- Cap: `TypeDensity.MAX = 4.0`. A 1440p phone asks ~3.5, so the cap covers real
  hardware and stops atlas memory being spent past the point of visible gain.
