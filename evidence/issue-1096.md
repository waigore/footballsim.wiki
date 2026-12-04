# Evidence — issue #1096

- Issue: https://github.com/waigore/footballsim/issues/1096
- PRs: https://github.com/waigore/footballsim/pull/1111 (merged)
- Platform(s) exercised: macOS arm64 desktop at 1600×900 with screen scale 2.0, and
  phone density 2.625 at 913×411 (the reproducing poses), plus the `ux-vlm` job's
  Linux 1600×900 capture.

## Expected

On Results, each competition head (`UEFA NIGHT · CHAMPIONS LEAGUE · …`) sits fully
above the first compact result card beneath it, with clear space between the
painted head text, its trailing rule and the card border — at desktop and phone
densities.

## Cause

`LeagueReportCompact.append_rows` reserved a fixed 16-unit rect (and advanced 18)
for a head, but `ReportRows.league_head` paints the gold label through
`ChromeRhythm`/`ChromeDensity.read_size`. On a dense screen the reading floor
lifts size 10, so the glyphs and rule ran past the band and the first card's
border cut through them. Layout and paint read different numbers.

## Proof

### Measured clearance at the first card (from the fixture harness)

```text
desktop-before vp=(1600, 900) head_h=16.0 band=32.0 ink_end=142.0 card_top=136.0 clear=-6.0
desktop-after  vp=(1600, 900) head_h=32.0 band=32.0 ink_end=142.0 card_top=150.0 clear=8.0
phone-before   vp=(913, 411)  head_h=16.0 band=69.0 ink_end=179.0 card_top=136.0 clear=-43.0
phone-after    vp=(913, 411)  head_h=69.0 band=69.0 ink_end=179.0 card_top=187.0 clear=8.0
```

`clear` is the distance from the bottom of the painted glyphs to the first card's
top edge. Before the fix it was negative at both densities (the card border sat on
the head text); after, it is exactly the 8-unit clear floor.

### Before and after — desktop 1600×900, density 2.0

![before](images/issue-1096-results-before-desktop.png)

Before: the first card's border runs through the bottom of the gold head.

![after](images/issue-1096-results-after-desktop.png)

After: the head, its rule and the card border each have their own space.

### Before and after — phone density 2.625 at 913×411

![before](images/issue-1096-results-before-phone.png)

![after](images/issue-1096-results-after-phone.png)

### UX screenshots (CI capture, byte-identical to the PR's Evidence URLs)

| screen | image |
|--------|-------|
| league-hub | ![league-hub](images/ux-pr1111-72efe2d4-league-hub.png) |
| new-league | ![new-league](images/ux-pr1111-72efe2d4-new-league.png) |
| load-league | ![load-league](images/ux-pr1111-72efe2d4-load-league.png) |
| match-report | ![match-report](images/ux-pr1111-72efe2d4-match-report.png) |

The match-report catalogue pose shows a single-fixture report, not a mixed Results
roundup, so the head-band proof above is the harness measurement and the crops.

### Tests

```text
tests/test_ui_report_board.gd  13 passed   (1 new: a_competition_head_clears_the_first_card_below_it)
tests/test_hud_chrome.gd       35 passed   (1 new: a_continental_head_drops_an_empty_stage_badge)
impacted tier-1 suites         590 passed
patch coverage                 15/17 (88%) vs 80% required
```

Restoring the 16/18 pair fails the new board case at every viewport/density
(`a card border crowds its head at (1600.0, 900.0) x2.625: 136.0 vs ink end 149.0`),
and nothing else.

## Notes

- Acceptance 1 (heads clear the first card on desktop and phone) — measured
  clearance above, positive at both densities, plus the crops.
- Acceptance 2 (board-level regression test) —
  `test_a_competition_head_clears_the_first_card_below_it` fails if any head band
  is shorter than its painted ink or if the first card's top edge does not clear
  the ink by the 4-unit pad; `test_league_sheets.gd` rect-order asserts stay green.
- Acceptance 3 (code) — `ReportBoard.head_band_h()`,
  `LeagueReportCompact.append_rows`, `LeagueExtra.league_head_text`.
- Acceptance 4 (wiki) — N/A: the rules say nothing about chrome spacing; no rules
  change and no Design Record for the band formula.
