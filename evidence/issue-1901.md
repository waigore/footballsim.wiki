# Evidence — issue #1901

- Issue: https://github.com/waigore/footballsim/issues/1901
- Container: https://github.com/waigore/footballsim/issues/1897
- PRs: https://github.com/waigore/footballsim/pull/2211 (merged)
- Platform(s) exercised: CI ux-vlm desktop captures plus headless suites; layouts are the shared container/anchor UI, so mobile uses the same scenes. Mobile hardware was not exercised.

## Expected

Austria appears on every nation, league, cup and Europe surface its peers use; the Bundesliga 6/6 split bands, the Austrian Conference League play-off line and the 64-club ÖFB-Cup bracket are readable; no Super Cup is shown; no hover-only critical UX.

## Proof

- League table: the 12-club divider reads the league's own `split_after` — "TOP 6 / BOTTOM 6 SPLIT AFTER MD 22" for the Bundesliga (Scotland keeps MD 33) and "TOP SIX / BOTTOM SIX" once the Austrian lock exists.
- Season podium: the play-off line comes from `EuropePlayoffs.for_league`, so the Austrian play-off shows under the Bundesliga with its own name.
- League picker narrow labels `AUT` / `AUT2` / `OFC`; encyclopedia names `BUNDESLIGA AUT`, `2. LIGA`, `ÖFB-CUP`.
- RULES sheet shows the Austrian tie-break chain.
- The ÖFB-Cup uses the shared cup bracket (64 in round one); there is no Austrian Super Cup entry anywhere.
- All of the above are tap/click surfaces; nothing relies on hover.
- The divider is kept to single-line statements so the coverage instrumenter can load `league_table_view.gd`; CI patch coverage passed on the final head.

```text
$ gd-tools test tests/test_austria_ux_labels.gd
Total 4  Passed 4  Failed 0
$ gd-tools test --parallel 6 <20 impacted UI suites>
Total 619  Passed 619  Failed 0
```

### UX captures (CI ux-vlm, PR #2211)

| Screen | Capture |
|--------|---------|
| league-hub | ![league-hub](images/ux-pr2211-league-hub.png) |
| league-podium | ![league-podium](images/ux-pr2211-league-podium.png) |
| league-table | ![league-table](images/ux-pr2211-league-table.png) |
| encyclopedia | ![encyclopedia](images/ux-pr2211-encyclopedia.png) |
