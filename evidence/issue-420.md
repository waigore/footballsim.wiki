# Evidence — issue #420

- Issue: https://github.com/waigore/footballsim/issues/420
- PRs: https://github.com/waigore/footballsim/pull/464 (merged, squash `b90c99b`)
- Platform(s) exercised: desktop Linux (1600 × 900 real window); the same code
  paths run on Android/iOS (the league sheets are shared, containers + anchors;
  the phone poses are pinned by `tests/test_league_sheets.gd` and
  `tests/test_ux_parity.gd`)

## Expected

Serie A and Serie B ship as one linked Italian pyramid the player can run in
New League, alone or beside other countries: 20 clubs and 38 matchdays each,
Serie A's 4 / 1 / 1 Europe cut with three direct drops, and Serie B's own end
of season — two automatic promotions, a six-team bracket for the third place,
the 14-point skip, three direct `RELEGATED` labels and a 16th–17th play-out for
one more. Rules documented in the wiki; desktop and mobile both.

## Proof

### Screenshots

![The Italian pair's hub, both leagues on one calendar](images/issue-420-hub-1600.png)

![Serie B's table with the UP / PLO / PLAY-OUT / RELEGATION bands](images/issue-420-table-serie-b-1600.png)

![The encyclopedia's Serie A hub, ten competitions in the index](images/issue-420-encyclopedia-serie-a-1600.png)

### Logs

```text
$ gd-tools test tests/test_italian_pyramid.gd
12 tests, 12 passed — the seed's pair, the tier graph, the rules row, the four
bands, both calendars, the bracket shape, the play-out, the swap, the 14-point
skip and the reopen.

$ python tools/pl_snapshot.py verify
seed: 17 competitions, 354 clubs, 7905 players, starters 3894,
      metadata {'schema_version': '3', 'db_version': '14', ...}
verify: OK

$ godot --headless --path . --script res://tools/smoke/all_leagues.gd
SMOKE2 OK leagues=10 start=2026-08-08 end=2026-09-01 days=24 steps=4
played=328 due=PL=30,CH=48,L1=48,L2=48,NL=48,LL=30,BL=9,BL2=27,SA=20,SB=20
wall=10.2s
```

## Notes

| Sub-issue | What landed |
|-----------|-------------|
| #421 wiki | New [DR-20261128-18](dr-20261128-18); [Season](season) lists the pair, its bands, the bracket, the 14-point skip and the play-out, and names Serie C / a German-style Relegation / cups as out of scope |
| #422 sim | `LeagueTiers` Italian chain; `SA`/`SB` rules rows; `serie_b_six` bracket and the play-out in `LeagueSerieB`; three-up/three-down swap stamped once |
| #423 UX | New League lists Italy and cascades B over A; the table paints `UP`/`PLO`/`PLAY-OUT`/`RELEGATION`; the podium lists the bracket (or the skip) and the play-out; the encyclopedia carries both hubs |
| #424 data | `SA` (`ita.1`) and `SB` (`ita.2`) in the snapshot with country-stable `ITA-` ids and UUID players, Italian grounds and the sim's own rules; seed rebuilt at `db_version` 14 and verified |

One deviation from #424's own dependency note: the pair is seeded through the
same shared ESPN path every shipped competition used, with the game's own
role-based ratings, and `#413`'s "remap all competitions" pass will re-derive
Italy's ratings with everyone else's when it lands. Waiting for #413 would have
left #420's own acceptance ("start and finish a season with Serie A and/or
Serie B") unmeetable.
