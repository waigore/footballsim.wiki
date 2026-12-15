# Evidence — issue #1796

- Issue: https://github.com/waigore/footballsim/issues/1796
- Covers: #1797 (FULL table contrast, zebra, club/stats width) and #1798
  (competition chips: codes with full-name reveal)
- PRs: https://github.com/waigore/footballsim/pull/1817 (merged)
- Platform(s) exercised: desktop 1600×900 and phone portrait (450-unit design
  space), Godot 4.7 macOS renderer; headless suites for the layout properties.

## Expected

The FULL league table reads clearly on dark chrome: no `dim` ink in the grid,
zebra guides that follow the displayed row after sorting, a club column capped
by its measured content, and the 22 number columns sharing the rest at a floor
pitch. The table's competition strip always paints a unique short code, never
an ellipsized full name, scrolls sideways when it outgrows the sheet, stays
pinned while the heads pan, and reveals the full competition name on hover or
hold without filtering on that release.

## Proof

### Screenshots

FULL table on desktop with eight competitions: soft captions and unsorted heads,
text numbers, a content-capped club column and zebra bands, with `PL` / `LL` /
`BL` / `SA` / `ER` / `FRA` / `POR` / `SPL` codes in the strip.

![FULL table, desktop](images/issue-1796-full-desktop.png)

Sorted by goals scored: the zebra bands follow the displayed row index, not the
official place.

![FULL table sorted by goals](images/issue-1796-full-sorted.png)

Phone portrait: the strip keeps readable codes and clips at the sheet edge
while the full table pans sideways to the home and away columns.

![Phone portrait table and chip strip](images/issue-1796-phone-portrait.png)

### Logs

```text
gd-tools test --timeout 300 $(python3 tools/ci/select_impacted_tests.py --base origin/main)
Total 848  Passed 848  Failed 0

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage: 87% (required 80%)
```

Property tests cover the club cap and floor pitch at 411 / 913 / 1600 widths,
zebra parity after sorting, the ink ladder (FULL soft/text/gold, COMPACT stays
dim/soft), globally unique competition codes over the whole catalogue including
`LL3` / `LL4`, no ellipsis at the chip's minimum width, the selected chip in
view after a sideways scroll, the strip staying put while the table pans, the
pinned strip leaving sticky heads to the board, and a long press on a hint
consuming its release while a short tap still filters.

## Notes

- One Design Record covers both sub-issues: [DR-20261215-06](../dr-20261215-06).
- Wiki: [UX — League season](../ux/league-season) §Table readings now names the
  club/number share, zebra parity and ink ladder; §Results filters and
  §Today's Fixtures filters say a narrow chip falls back to a catalogue-unique
  short code.
- The Full zebra uses one shared `LeagueColumns.ZEBRA` ink (white at 0.035) so
  the table module owns the single token.
