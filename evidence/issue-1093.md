# Evidence — issue #1093

- Issue: https://github.com/waigore/footballsim/issues/1093
- PRs: https://github.com/waigore/footballsim/pull/1095 (merged)
- Platform(s) exercised: macOS arm64 desktop at 1600×900 with screen scale 2.0
  (the reproducing pose), plus the `ux-vlm` job's Linux 1600×900 capture.

## Expected

The match card's brand line reads **FOOTBALL** (white) then **SIM** (gold) side by
side with a clear gap, at every display density. No high-density desktop paints
gold SIM on top of white FOOTBALL.

## Cause

`HudPrimitives.wordmark` measured the head width and the inter-word gap at the raw
design size, while `HudPrimitives.text` paints through `ChromeDensity.read_size`.
At density 2.0 the reading floor lifts size 13 to 20, so the words were measured at
13 and painted at 20 — the tail landed inside the head.

## Proof

### Before and after, density 2.0 (fixture card crop, 286×96)

![before](images/issue-1093-wordmark-before-density2.png)

Before: `FOOTBASIM` — the yellow S and I sit over the two L's of FOOTBALL.

![after](images/issue-1093-wordmark-after-density2.png)

After: a clean gap between FOOTBALL and SIM.

### UX screenshots (CI capture, byte-identical to the PR's Evidence URLs)

| screen | image |
|--------|-------|
| match-hud | ![match-hud](images/ux-20261204-1093-match-hud.png) |

### Logs

```text
dens=1.000 scale=1.25 px=13 head=46.0 gap=2.9 tail=16.0 total=64.9
dens=2.000 scale=1.00 px=20 head=71.0 gap=4.4 tail=24.0 total=99.4
dens=2.625 scale=1.25 px=21 head=74.0 gap=4.6 tail=25.0 total=103.6
```

The lifted rows are the bug: the head widens with the painted size, and the gap
grows with it, so the tail starts after the head instead of on it.

```text
tests/test_chrome_density.gd  19 passed   (1 new: measures_at_the_size_it_paints)
impacted tier-1 suites       267 passed  (hud_chrome, shell, hud_layout)
```

Reverting `wordmark_span` to the raw size fails only the new case, at its
`read_size` and raw-size-measure assertions — the test is red without the fix.

## Notes

- Acceptance 1 (no overlap at the lifted size) — shown by the crops above.
- Acceptance 2 (measure and paint use one effective size) — `wordmark_span`
  returns the painted size and both the paint and `UiChrome.wordmark_width` read it.
- Acceptance 3 (optional density coverage) — `test_the_wordmark_measures_at_the_size_it_paints`
  drives `ChromeDensity.sync` at density 2.0 and pins the span to `read_size(13)`.
