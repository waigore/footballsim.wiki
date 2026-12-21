# Evidence — issue #1896

- Issue: https://github.com/waigore/footballsim/issues/1896
- Parent: [#1892](issue-1892)
- Merged PRs: #2199 (encyclopedia labels, LFA RULES caption), #2202 (three-band split dividers)
- Platform(s): desktop captured in-game; the phone viewport (913×411) is covered by `test_ui_table_board.gd`; mobile hardware not exercised

## Expected

Czechia shows on every surface its peers use. The split bands, barrage sheet
and MOL Cup bracket are readable with no Super Cup. The 5-non-EU limit is
visible where lineups are managed. No critical UX is hover-only.

## Proof

![Chance Liga table with locked split dividers](images/issue1892-czech-table_split.png)

The table uses the shared three-band dividers (#2202). It reads
`SPLIT AFTER MD 30 · 1-6 / 7-10` before the lock and `1-6 / 7-10 LOCKED` /
`7-10 LOCKED / 11-16` after it. Greece keeps its `HALVED PTS` cue and Czechia
does not, because every Czech point carries over.

![MOL Cup round list](images/issue1892-czech-cup.png)

![Domestic cups lists the MOL Cup and no Super Cup](images/issue1892-czech-cups.png)

![RULES caption: points, head-to-head points / GD / GF, GD, GF, club name](images/issue1892-czech-rules_h2h.png)

![Registration: MATCHDAY MAX 5 NON-EU](images/issue1892-czech-registration.png)

- Encyclopedia short labels `CHANCE LIGA`, `CHANCE NARODNI LIGA`, `MOL CUP`
  (#2199; CI shot `ux-pr2199-encyclopedia.png`).
- League-table CI shot for #2202: `ux-pr2202-league-table.png`.
- The barrages render on the shared play-off bracket sheet, using the
  `BARRAGE` legend band seen on the table.
- Every control above is a tap or click target; none needs hover.
