# Evidence — issue #370

- Issue: https://github.com/waigore/footballsim/issues/370
- PRs: https://github.com/waigore/footballsim/pull/392 (merged)
- Platform(s) exercised: the phone design space measured by the issue itself —
  914×410 design units (the handset's 411 dp body at 1 unit = 1 dp), the narrower
  640×360 dp pose, and the desktop sheet at 1600×900. Godot 4.7.2, the real
  `scenes/main.tscn`, shot in-engine with `tools/wiki_phone_table_shots.gd`.

## Expected

On a phone the encyclopedia's league page opens on a workable slice of the
20-club table — several club rows under the column heads, not one — with the
competition chips and the `LEAGUE TABLE` heading no longer eating 140 of the
body's 227 units. Desktop reading is unchanged and the body stays scrollable.

## Proof

### 411 dp (914×410 design units)

Five club rows are fully visible under the column heads at the page's opening
scroll position, with the eight-competition strip on one row in the header:

![league page at 411 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-370-league-411.png)

### 640×360 dp

Four club rows at the narrowest phone pose the issue measured:

![league page at 640x360 dp](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-370-league-360.png)

### Desktop, 1600×900

The desktop pose is unchanged: the 168-unit header keeps its title block and
crumbs, the chips are still the body's first block, and all 20 club rows are on
the sheet:

![league page at 1600x900](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-370-league-1600.png)

### Geometry log

`godot --path . --script res://tools/wiki_phone_table_shots.gd` on `main`
(after #399) prints the same metric that feeds `WikiHeader.body_rect`:

```text
POSE issue370_league_411 design=(914.0, 410.0) header=84.0 body=292.0 club_rows=5 strip=8
POSE issue370_league_360 design=(640.0, 360.0) header=84.0 body=242.0 club_rows=4 strip=8
POSE issue370_league_1600 design=(1600.0, 900.0) header=168.0 body=698.0 club_rows=22 strip=8
```

`header` is the y where the body starts, `body` its height, `club_rows` the
table rows wholly inside it (on desktop that count includes the two top-scorer
rows the same sheet is showing). Before the fix the phone body started at 150
and held one row; it now starts at 84.

### Tests

```text
gd-tools test --timeout 240 --parallel 4 tests/test_wiki_screen.gd tests/test_wiki_render.gd \
  tests/test_wiki_entry.gd tests/test_wiki_model.gd tests/test_wiki_interest.gd \
  tests/test_wiki_season.gd tests/test_wiki_upcoming.gd
Total 77  Passed 77  Failed 0  Skipped 0  1.55s
```

`test_a_phone_league_page_opens_on_the_table` asserts the body starts above 120
units and at least four club rows are inside it at both phone poses;
`test_the_desktop_header_keeps_its_title_and_dense_rows` pins the 168-unit
header, the 34-unit footer and the 22-unit desktop row pitch.

## Notes

How #392 meets the issue's three acceptance bullets:

| Acceptance | Where |
|---|---|
| At 411 dp the page opens with ~5 club rows | measured above: 5 (4 at 640×360) |
| Trade one of: one chip row, shorter header, pinned chips | all three, not one: the compact header is measured from what it draws (84 units), the eight competition chips live in a single header strip, and the body skips that block |
| Desktop unchanged, body scrollable | 168-unit header and 22-unit rows unchanged; the strip is compact-only and `max_scroll() > 0` on both poses |

The compact header is no longer a constant: `WikiHeader.metrics(..., has_strip)`
adds the strip's own height to the `‹ BACK` / `✕` row and the crumb band, and
`body_rect` reads that same number, so the band and the body cannot disagree
(#392). The wiki side is [UX](https://github.com/waigore/footballsim/wiki/ux)
§Reading size, [UX — League
dashboard](https://github.com/waigore/footballsim/wiki/league-dashboard), and
[DR-20261128-06](https://github.com/waigore/footballsim/wiki/dr-20261128-06).

Evidence was captured on the current `main` (after the #393 refactor and the
#399 club-page work that touched the same screen), so the result is not a
reading of the merged commit alone.
