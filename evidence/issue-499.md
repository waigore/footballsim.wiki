# Evidence — issue #499

- Issue: https://github.com/waigore/footballsim/issues/499
- Parent: #496 — shipped by [PR #507](https://github.com/waigore/footballsim/pull/507).
- Platform(s) exercised: macOS desktop, 1600×900 windowed shots from the shipped
  `tools/spanish_pyramid_shots.gd` harness; the phone poses use the same sheets
  and the `LL2` chip label is pinned by a test.

## Expected

A player can pick La Liga and La Liga 2 (with cascade) on desktop and mobile; the
table bands and podium match the Spanish place counts; the encyclopedia and
chips name La Liga 2 distinctly from La Liga.

## Proof

### Screenshots

Wizard — clicking `LA LIGA 2` under SPAIN brought `LA LIGA` with it; both read
selected and `CREATE SEASON` is in place:

![New League with Spain's pair](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-499-wizard-1600.png)

Hub — one calendar with both Spanish tiers, `GW 7` fixtures under `LA LIGA` and
`LA LIGA 2`, `CONTINUE` as the primary door:

![The Spanish pair's hub](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-499-hub-1600.png)

Table — the Segunda table's 22 rows, green `UP` on 1–2, amber `PLO` on 3–6, red
on 19–22, and the `UP / PLO / RELEGATION` legend:

![The La Liga 2 table](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-499-table-laliga2-1600.png)

Podium — one block per Spanish tier; La Liga's Europe band and its three drops,
then La Liga 2's promotion block, `Córdoba beat Leganés in the final`, and the
four-club floor (including both filiales, 21st and 22nd):

![The Spanish podium](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-499-podium-1600.png)

Encyclopedia — the competition strip lists `LA LIGA` and `LA LIGA 2` as separate
chips, and the page reads `LA LIGA 2 · 22 CLUBS · SNAPSHOT`:

![The La Liga 2 encyclopedia page](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-499-encyclopedia-1600.png)

### Harness output

```text
$ godot --path . --script res://tools/spanish_pyramid_shots.gd
WIZARD competitions=["PL", "LL", "LL2"]
HUB competitions=["LL", "LL2"]
TABLE tab=LL2 bands=["promotion", "playoff", "relegation"] labels=["UP", "PLO", "REL"]
FILIAL RC Celta Fortuna at 15
ENCYCLOPEDIA title=LA LIGA 2 subtitle=22 CLUBS · SNAPSHOT chips=20
PODIUM sections=2 lower=LL2 ladder=2/4 bracket=Córdoba beat Leganés in the final
```

### Tests

```text
$ gd-tools test tests/test_spanish_pyramid.gd
16 tests, 16 passed

$ gd-tools test tests/test_league_sheets.gd tests/test_multi_ui.gd tests/test_pl_competitions.gd
141 tests, 141 passed
```

- `tests/test_league_sheets.gd` pins the wizard: eleven league doors, `SPAIN`
  listing `LL` and `LL2`, `LL2` bringing `LL` and `LL` clearing both.
- `tests/test_pl_competitions.gd` and `tests/test_multi_ui.gd` pin the eleven
  competition hubs and the spotlight's 234-club pool.
- The `LL2` chip label (`LL2` narrow, `LA LIGA 2` wide) and the encyclopedia chip
  are pinned in `tests/test_spanish_pyramid.gd`.
- Nothing critical is hover-only: every new door is a wizard choice, a table tab
  or an encyclopedia chip, all of which take a press.
