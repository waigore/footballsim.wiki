# Evidence — issue #1901

- Issue: https://github.com/waigore/footballsim/issues/1901
- Container: https://github.com/waigore/footballsim/issues/1897
- PRs: https://github.com/waigore/footballsim/pull/2211 (merged); https://github.com/waigore/footballsim/pull/2226 (merged)
- Platform(s) exercised: desktop xvfb capture harness (1600x900) plus headless suites; the layouts are the shared container/anchor UI, so mobile uses the same scenes. Mobile hardware was not exercised.

## Expected

Austria appears on every nation, league, cup and Europe surface its peers use; the Bundesliga 6/6 split bands, the Austrian Conference League play-off line and the 64-club ÖFB-Cup bracket are readable; no Super Cup is shown; no hover-only critical UX.

## Proof

- League table: the 12-club divider reads the league's own `split_after` — "TOP SIX / BOTTOM SIX" after the Austrian MD 22 lock; the legend carries `UCL`, `UECL`, `ECL PLAY-OFF` and `RELEGATION`.
- 2. Liga table: the reserve sides carry the `FILIAL` suffix (Rapid Wien II, Sturm Graz II, Austria Wien II, FC Liefering).
- Rules what-if: the ECL play-off chip now follows the league's own `europe_playoff_places` instead of hard-coding the Eredivisie, so the Bundesliga offers `ECL PLAY-OFF · FOCUS WINS`; the tie-break row reads the Austrian chain.
- Cups: the cups hub shows only the ÖFB-Cup (no Super Cup entry), and its 64-club bracket runs round one through the final at Wörthersee Stadion.
- Season podium: the completed Bundesliga podium prints the `CONFERENCE LEAGUE PLAY-OFF` line ("Wolfsberger AC won the Conference League play-off").
- Transfer Hub: the AUT row reads `OPEN · CLOSES 2026-09-03` in the summer window and `OPEN · CLOSES 2027-02-08` in the winter window; the window table lists 2026-06-23 → 2026-09-03 and 2027-01-03 → 2027-02-08.
- League picker narrow labels `AUT` / `AUT2` / `OFC`; encyclopedia names `BUNDESLIGA AUT`, `2. LIGA`, `ÖFB-CUP`.
- All of the above are tap/click surfaces; nothing relies on hover.

### Austrian save captures

Captured from `tools/shots/run.gd -- --theme=austria_shots` on a generated Austrian save (`ABL` + `AL2` + `OFC`, UEFA on):

| Surface | Capture |
|---------|---------|
| New League wizard (Austria-only) | ![wizard](images/ux-issue1901-austria-wizard.png) |
| Austria hub | ![hub](images/ux-issue1901-austria-hub.png) |
| Bundesliga 6/6 split table | ![Bundesliga table](images/ux-issue1901-austria-table-split.png) |
| 2. Liga reserve markers | ![2. Liga](images/ux-issue1901-austria-table-al2-reserves.png) |
| Rules screen | ![rules](images/ux-issue1901-austria-rules.png) |
| Rules play-off what-if | ![play-off chip](images/ux-issue1901-austria-rules-playoff.png) |
| ÖFB-Cup hub (no Super Cup) | ![cups](images/ux-issue1901-austria-cups.png) |
| ÖFB-Cup round | ![cup round](images/ux-issue1901-austria-cup-round.png) |
| ÖFB-Cup bracket | ![cup bracket](images/ux-issue1901-austria-cup-bracket.png) |
| Transfer Hub — summer window | ![transfers summer](images/ux-issue1901-austria-transfers-summer.png) |
| Transfer Hub — winter window | ![transfers winter](images/ux-issue1901-austria-transfers-winter.png) |
| Season podium with play-off line | ![podium](images/ux-issue1901-austria-podium.png) |

### Live UX catalogue capture (`league-rules`)

![league-rules](images/ux-issue1901-league-rules.png)

```text
$ gd-tools test tests/test_league_rules_ui.gd
Total 13  Passed 13  Failed 0
$ gd-tools test tests/test_shots_catalogue.gd
Total 4  Passed 4  Failed 0
$ xvfb-run -a godot --path . --script res://tools/shots/run.gd -- --theme=austria_shots
SPLIT installed=true
TABLE tab=ABL bands=["ucl", "uecl", "europe_playoff", "relegation"] labels=["UCL", "UECL", "ECL PLAY-OFF", "REL"]
TABLE tab=AL2 bands=["promotion", "relegation"] filials=Rapid Wien II at 3, Sturm Graz II at 8, Austria Wien II at 12, FC Liefering at 16
RULES target=ABL playoff_places=4 chain=["POINTS", ..., "AWAY WINS", "AWAY GOALS FOR", "CLUB NAME"]
CUPS ["OFC"] rounds=R1, R32, R16, QF, SF, F
WINDOW AUT summer 2026-06-23 -> 2026-09-03
WINDOW AUT winter 2027-01-03 -> 2027-02-08
PODIUM status=complete mode=podium bracket=Wolfsberger AC line=Wolfsberger AC won the Conference League play-off
```

## Notes

- PR #2211 delivered the Austrian labels, split divider and podium play-off line.
- PR #2226 closes the remaining Rules what-if gap and adds the reproducible Austrian capture scenario (`austria_shots`) used for every screenshot above.
