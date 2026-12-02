# Evidence — issue #942

- Issue: https://github.com/waigore/footballsim/issues/942
- PRs: https://github.com/waigore/footballsim/pull/962 (merged, `9e81dca`)
- Platform(s) exercised: desktop macOS arm64 / Godot 4.7.2 live capture at
  1600×900; phone canvas 913×411 in the suite

## Expected

On a wide desktop the New League league grid uses more than two columns (cap
four); a narrow window keeps today's two-column form. Load League's save rows
use the extra width when the viewport allows. LEAGUES and ENGLAND each get a
readable line with no shared pixels, and FIXTURES / ADVANCE sit fully above
their chip rows with no shared pixels.

## Proof — wide desktop (1600×900)

![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-942-new-league-wide.png)

Four chip columns: England's five leagues fill one row of four plus a fifth
under the first column. LEAGUES sits on its own line above ENGLAND, and
FIXTURES / ADVANCE each own a band above their two-chip rows.

```
wizard 1600x900  cols=4  chip_w=271  pinned_bar=0
```

## Proof — narrow / phone canvas (913×411)

![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-942-new-league-narrow.png)

Still two columns at 254-wide chips, with LEAGUES and ENGLAND on separate
lines.

```
wizard 913x411"   cols=2  chip_w=254
```

## Proof — Load League (1600×900)

![](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-942-load-league-wide.png)

The save rows widen to the 1120 cap (previously 620), so a wide desktop no
longer leaves the right half empty. The delete door stays inside its row.

## Logs — the geometry the suites assert

`tests/test_ui_start_board.gd` (16 cases, green) pins the acceptance rows:

```
test_the_wide_wizard_uses_more_than_two_columns          ok  (cols >= 3, <= 4)
test_the_narrow_wizard_keeps_its_two_column_form         ok  (cols == 2)
test_the_league_heading_and_the_first_country_never_share_pixels  ok
test_the_fixture_and_advance_captions_clear_their_chips   ok
test_the_load_list_widens_on_a_wide_viewport             ok
```

Patch coverage on the three touched UI files: 59/59 lines (100% vs 80%
required). Impacted selection: 345 tests green locally; CI `tests` 2m49s green,
`ux-vlm` green on the live Linux capture.

## Notes

No wiki rule change; this is pure layout. The start board now paints a heading
from its own rect instead of a fixed drop, so the painted ink matches the rect
the tests measure. The FIXTURES / ADVANCE captions ride the pinned tail, so
they cannot sit over a chip on any window height.
