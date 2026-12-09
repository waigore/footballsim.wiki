# Evidence — issue #1363

- Issue: https://github.com/waigore/footballsim/issues/1363
- Sub-issues: #1364 (wiki), #1365 (data), #1366 (sim), #1367 (UX)
- PRs: #1404 (data, sim and UX; merged `6bca5068`), #1466 (reserve cohabitation
  drop; merged `8cff6018`)
- Platforms exercised: desktop at 1600x900, and the phone layout at the 913x411
  design space rendered at 2x. The phone captures come from the shared
  desktop/mobile path, the no-device route
  [docs/android-debug.md](https://github.com/waigore/footballsim/blob/main/docs/android-debug.md)
  describes.

## Expected

Portugal ships as the ninth licensed nation: Liga Portugal 1 and Liga Portugal 2
(18 clubs each), the Taça de Portugal, the Taça da Liga and the Supertaça, with B
teams that never promote, a two-leg 16th-vs-eligible-LP2 play-off, a closed LP2
floor, and live UEFA rank-7 access that reads Liga Portugal 1 and the Taça de
Portugal. A player can include Portugal in New League and play it on desktop and
mobile.

## Proof

### New League

Portugal's floor list offers `LIGA PORTUGAL · 1 LEAGUE` and
`LIGA PORTUGAL 2 · 2 LEAGUES`, with `CUPS` ticked:

![New League, Portugal floor](images/issue-1363-wizard-desktop.png)

![New League on the phone layout](images/issue-1363-wizard-phone.png)

### Hub

Liga Portugal 1 and 2 fixtures on the same day, including the Benfica B and
Porto B reserve sides:

![Hub](images/issue-1363-hub-desktop.png)

![Hub on the phone layout](images/issue-1363-hub-phone.png)

### Tables

Both tiers are 18 clubs, with European, play-off and relegation bands. Porto B
reads `FILIAL` in the Liga Portugal 2 table:

![Liga Portugal 1 table](images/issue-1363-table-lp1-desktop.png)

![Liga Portugal 2 table](images/issue-1363-table-lp2-desktop.png)

![Liga Portugal 1 on the phone layout](images/issue-1363-table-lp1-phone.png)

![Liga Portugal 2 on the phone layout](images/issue-1363-table-lp2-phone.png)

### Podium

At season complete, Liga Portugal 1 shows its European places, the bottom two
relegated, and the play-off line (`Sporting CP beat Chaves in the final`). Liga
Portugal 2 shows its two promotions and the reserve side sent out of the closed
floor reading `RELEGATED` with the named reason `SENIOR ENTERED THE TIER`, so the
tier still holds 18:

![Podium](images/issue-1363-podium-desktop.png)

![Podium on the phone layout](images/issue-1363-podium-phone.png)

### Domestic cups

The cups hub lists the Taça de Portugal (24 clubs in R1), the Taça da Liga (8
clubs in the quarter-finals) and the Supertaça (2 clubs, final):

![Cups hub](images/issue-1363-cups-desktop.png)

![Cups hub on the phone layout](images/issue-1363-cups-phone.png)

The Taça de Portugal bracket carries the lower-tier clubs, the LP2 non-reserve
clubs and the LP1 clubs in its 24/16/18 stagger:

![Taça de Portugal](images/issue-1363-tdp-desktop.png)

![Taça de Portugal on the phone layout](images/issue-1363-tdp-phone.png)

### Europe

Season-one entry lists read the Portuguese association: FC Porto and Sporting CP
in the Champions League, Torreense and Benfica in the Europa League, and the
Conference League list carries the remaining place:

![Europe hub](images/issue-1363-europe-desktop.png)

![Champions League entrants](images/issue-1363-europe-ucl-desktop.png)

![Europa League entrants](images/issue-1363-europe-uel-desktop.png)

![Conference League entrants](images/issue-1363-europe-uecl-desktop.png)

![Europe hub on the phone layout](images/issue-1363-europe-phone.png)

### Encyclopedia

The Taça de Portugal and Taça da Liga pages read their Portuguese rules (the
lower club hosts, penalties only):

![Encyclopedia](images/issue-1363-encyclopedia-desktop.png)

![Encyclopedia on the phone layout](images/issue-1363-encyclopedia-phone.png)

### Checks

```text
$ python3 tools/seed/pl_snapshot.py verify
seed: 49 competitions, 1577 clubs, 30951 players, starters 17347, metadata
{'schema_version': '3', 'db_version': '42', ... 'competition_ids':
'...,LP1,LP2,TDP,TDL,SCO'}
verify: OK

$ gd-tools test tests/test_portugal_pyramid.gd tests/test_portugal_cups.gd
35 passed

$ gd-tools test tests/test_uefa_live_access.gd tests/test_season_geometry_constraints.gd
45 passed

$ python3 tools/constraints/domain_season_geometry.py --check --print-summary
10 predicates, 10 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
```

## Notes

PR #1466 closes the reopened gap: the reserve no longer just records the drop,
it leaves LP2 for the lower-tier Taça pool and a lower-tier reserve fills the
tier back to 18. `C-GEOM-03` and `C-GEOM-10` name the reserve rule and the
geometry oracle reports a reserve at or above its senior. The scene captures
above use the real game UI on `main` after both merges; the phone pass is the
documented no-device layout path, not a separate mobile code branch.
