# Evidence — issue #1383

- Issue: https://github.com/waigore/footballsim/issues/1383
- Sub-issues: #1384 (wiki), #1385 (data), #1386 (sim), #1387 (UX)
- PRs: #1459 (seed, sim, chrome; merged `47a85fc2`), #1483 (market-rows pairing; merged `98fb02c2`)
- Platforms exercised: desktop at 1600x900, and the phone layout at the shared
  desktop/mobile path (the overlay scaled to the handset design space). The
  phone captures are not a separate mobile code branch.

## Expected

Belgium ships as a licensed nation: the Belgian Pro League (`JP`, 18 clubs), the
Challenger Pro League (`CPL`, 16 clubs), the Croky Cup (`CC`) and the Belgian
Super Cup (`BSC`), with U23 promotion and cup blocks, the CPL 2nd–5th two-leg
bracket, the champion's-ground Super Cup, and live UEFA rank-8 places from the
Pro League and Croky Cup. A player can include Belgium in New League and play
the nation on desktop and the phone layout.

## Proof

### New League

Belgium's floor list offers `PRO LEAGUE · 1 LEAGUE` and
`CHALLENGER PRO LEAGUE · 2 LEAGUES`; picking the Challenger carries both tiers
and the `CUPS` tick:

![New League, Belgium floor list](images/issue-1383-wizard-desktop.png)

![New League, Challenger Pro League picked with cups](images/issue-1383-wizard-picked-desktop.png)

![New League on the phone layout](images/issue-1383-wizard-phone.png)

### Hub

Pro League GW1 with real Belgian clubs, and Challenger GW1 with the four U23
sides (`Club NXT`, `Jong Genk`, `Jong KAA Gent`, `RSCA Futures`):

![Pro League hub](images/issue-1383-hub-jp-desktop.png)

![Challenger Pro League hub](images/issue-1383-hub-cpl-desktop.png)

![Pro League hub on the phone layout](images/issue-1383-hub-jp-phone.png)

### Played matches

A Pro League match (`Westerlo 3–1 La Louvière`), a Challenger match
(`KMSK Deinze 3–6 RSCA Futures`), the Croky Cup early professional round
(`RFC Tournai 0–4 Patro Eisden`) and the Belgian Super Cup
(`Club Brugge 1–0 Union Saint-Gilloise`) all play to full time in-client:

![Pro League match report](images/issue-1383-match-jp-desktop.png)

![Challenger match report](images/issue-1383-match-cpl-desktop.png)

![Croky Cup match report](images/issue-1383-match-cc-desktop.png)

![Belgian Super Cup match report](images/issue-1383-match-bsc-desktop.png)

### Tables and podium

The Pro League table paints its UCL/UEL/UECL and relegation bands; the
Challenger table paints `UP`, `PLO` and `RELEGATION` and marks U23 sides
`FILIAL`:

![Pro League table](images/issue-1383-table-jp-desktop.png)

![Challenger Pro League table](images/issue-1383-table-cpl-desktop.png)

![Pro League table on the phone layout](images/issue-1383-table-jp-phone.png)

![Challenger Pro League table on the phone layout](images/issue-1383-table-cpl-phone.png)

At season complete the podium reads Anderlecht as Pro League champion with four
European places and two relegated, Beerschot as Challenger champion with the
promotion order and the promotion play-offs (`Beveren beat Eupen in the final`),
and the Super Cup honour:

![Podium](images/issue-1383-podium-desktop.png)

![Podium on the phone layout](images/issue-1383-podium-phone.png)

### Domestic cups

The cups hub lists the Croky Cup (32 clubs in the early professional round,
draw ready) and the Belgian Super Cup (Club Brugge winner):

![Cups hub](images/issue-1383-cups-desktop.png)

![Cups hub on the phone layout](images/issue-1383-cups-phone.png)

### Europe

The Europe hub reads the Belgian association; the Champions League entrants
carry Club Brugge, the Europa League entrants carry Sint-Truiden in the play-off
round and Anderlecht in Q2, and the Conference League entrants carry Gent in Q2:

![Europe hub](images/issue-1383-europe-desktop.png)

![Champions League entrants](images/issue-1383-europe-ucl-entrants-desktop.png)

![Europa League entrants](images/issue-1383-europe-uel-entrants-desktop.png)

![Conference League entrants](images/issue-1383-europe-uecl-entrants-desktop.png)

![Europe hub on the phone layout](images/issue-1383-europe-phone.png)

### Encyclopedia

The Belgian Pro League page reads 18 clubs and the Croky Cup page reads six
rounds, extra time, the lower club hosts and the played early round. The index
strip carries `CROKY CUP` and `BELGIAN SUPER CUP` beside the peer nations:

![Belgian Pro League encyclopedia page](images/issue-1383-wiki-jp-desktop.png)

![Croky Cup encyclopedia page](images/issue-1383-wiki-cc-desktop.png)

![Belgian Pro League on the phone layout](images/issue-1383-wiki-jp-phone.png)

![Croky Cup on the phone layout](images/issue-1383-wiki-cc-phone.png)

### Checks

Market-rows pairing (#1483):

```text
$ python3 tools/lint/lint_market_rows.py --self-test
self-test: 7 seeded-row cases proven

$ python3 tools/lint/lint_market_rows.py
market rows: OK (53 seeded competitions)

$ python3 tools/constraints/check.py --domain market --check --print-summary
71 predicates, 71 with tiers, 0 deferred

$ python3 tools/constraints/check.py --all --check
27 registries, 288 facts, 0 pending

$ python3 tools/seed/seed.py pl-snapshot verify
verify: OK

$ gd-tools test tests/test_market_constraints.gd
37 passed
```

Seed and sim from #1459:

```text
seed data/pl_seed.sqlite: 53 competitions, 1624 clubs, 31797 players, db_version 43
verify: OK

python tools/constraints/run_constraints_lint.py  -> 27 domains passed
python tools/lint/lint_docs_words.py               -> 36 docs <= 500 words
python tools/lint/lint_no_comments.py              -> comment-free
python tools/lint/lint_arch.py                     -> arch-lint OK
python tools/lint/lint_tools_hygiene.py            -> clean
```

## Notes

- The seed ships 25 leagues, 22 cups, 614 real clubs and 54 real UEFA entrants
  (183 stubs). Belgium's five UEFA stubs resolve to Club Brugge, Union
  Saint-Gilloise, Sint-Truiden, Anderlecht and Gent.
- U23 sides (Club NXT, Jong Genk, Jong KAA Gent, RSCA Futures) never take a
  promotion or play-off place and do not enter the Croky Cup. A senior relegated
  into the U23's tier sends the U23 out as `RELEGATED` with `SENIOR ARRIVES`; the
  Challenger runs one club smaller with no refill.
- Croky Cup ties settle extra time then penalties, the semi-finals are two legs,
  the final is at the Koning Boudewijnstadion, and the winner enters the UEL
  play-off round. The Super Cup is at the champion's ground and sends the cup
  runner-up on a double.
- `C-DATA-01` now states the market-rows pairing for every seeded domestic
  league, cup and supercup; the boot oracle and the seed lint both prove it.
- Wiki rules updated on Season, Domestic cups and supercups, UEFA club
  competitions and Registration and associations. Constraint prose extended for
  `C-GEOM-03/04/05/08/10`, `C-UEFA-09` and `C-DATA-01`.
