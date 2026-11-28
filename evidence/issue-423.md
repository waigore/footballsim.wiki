# Evidence — issue #423

- Issue: https://github.com/waigore/footballsim/issues/423
- Parent: #420 — shipped by [PR #464](https://github.com/waigore/footballsim/pull/464); screenshots in [evidence/issue-420](issue-420).

## Expected

Italy can be picked at New League (B implies A), the table legend and podium
match the Italian bands, the encyclopedia lists both competitions when the seed
carries them, and nothing critical is hover-only.

## Proof

- Desktop shot of the hub: both leagues on one calendar, `CONTINUE` in place —
  `images/issue-420-hub-1600.png`.
- Desktop shot of the Serie B table: `UP` / `PLO` / `PLAY-OUT` / `RELEGATION`
  legend and the `PLY` band on 16th–17th — `images/issue-420-table-serie-b-1600.png`.
- Desktop shot of the encyclopedia's Serie A hub, ten competitions in the index
  — `images/issue-420-encyclopedia-serie-a-1600.png`.
- `tests/test_league_sheets.gd` pins the wizard: ten league doors, `ITALY` as a
  country header, `SB` bringing `SA` and `SA` clearing both.
- `tests/test_league_table_chrome.gd`, `tests/test_pl_competitions.gd` and
  `tests/test_wiki_model.gd` pin the legend, the hubs and the chips.
