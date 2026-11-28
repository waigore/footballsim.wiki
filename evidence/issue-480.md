# Evidence — issue #480

- Issue: https://github.com/waigore/footballsim/issues/480
- PRs: https://github.com/waigore/footballsim/pull/487
- Platform(s) exercised: seed build, verify and sim suites (headless Linux); desktop screenshots at 1600x900 (Linux under Xvfb)

## Expected

- `CI` and `SCI` exist in the seed with verify passing.
- The Coppa Italia runs end-to-end beside Serie A and Serie B.
- The Supercoppa settles in January.
- The Italian cups switch appears in New League when Serie A is on.

## Proof

### Entry pools
```text
CI: 44 entrants {'PR': 8, 'R1': 28, 'R16': 8}
SCI: 2 entrants {'F': 2}
```

### Verify
```text
seed data/pl_seed.sqlite: 22 competitions, 564 clubs, 11685 players, db_version 17
verify: OK
```

### Priors
The Supercoppa pairs the 2025/26 double winner with the Serie A runner-up:
```text
SCI entrants: ITA-INT1 (Internazionale), ITA-NAP1 (Napoli)
CI round-of-16 seeds: ITA-ATA1, ITA-BOL1, ITA-COMO1, ITA-INT1,
                      ITA-JUV1, ITA-MIL1, ITA-NAP1, ITA-ROMA1
```

### Tests
`tests/test_pl_seed.gd` pins nine cups, the Coppa entry pool (8 preliminary,
28 first-round, 8 seeded), the four Italian stubs, the `SCI` prior
(Internazionale v Napoli), `CI → UEL` and a `SCI` that earns nothing.
`tests/test_league_cups.gd` proves a Serie A save runs `["CI", "SCI"]` with a
four-tie preliminary round. `tests/test_cup_season.gd` settles the Coppa
round-by-round to a winner beside both Italian leagues, settles the Supercoppa
on its January date, and reads both cups on the podium.
`tests/test_league_cup_ui.gd` shows the `DOMESTIC CUPS — ITALY` switch arriving
with Serie A and leaving with it. `tests/test_league_save.gd` copies all 564
clubs.

Local runs of the impacted suites: all touched suites green (64/64 across
`test_cup_season`, `test_league_cups`, `test_league_cup_ui`, `test_pl_seed`,
`test_league_save`; 107/107 across the four suites that only hit local
timeouts at load ~22 on a 4-core box shared with eight other agent runs).

### Screenshots
![New League with Serie A on and the DOMESTIC CUPS - ITALY switch](images/issue480-italy_wizard-1600.png)
![The cups hub naming the Coppa Italia and the Supercoppa](images/issue480-italy_cups_hub-1600.png)
![The Coppa Italia rounds page](images/issue480-italy_coppa_rounds-1600.png)
![The Coppa Italia bracket](images/issue480-italy_coppa_bracket-1600.png)
![The Supercoppa page with its January final](images/issue480-italy_supercoppa-1600.png)
![The calendar on a Coppa cup night](images/issue480-italy_calendar_coppa-1600.png)
![The calendar on the Supercoppa night](images/issue480-italy_calendar_supercoppa-1600.png)
![The encyclopedia Coppa Italia page](images/issue480-italy_coppa_encyclopedia-1600.png)

## Notes

- The Coppa pools are the real 2026/27 ones: the preliminary round plays
  Vicenza, Ascoli, Arezzo and Benevento from the shipped Serie B, plus four
  Serie C stubs (Catania, Potenza, Ravenna, Union Brescia) that complete the
  lower pool as identities and rating bands. The round of 16 waits for the
  2025/26 holders Internazionale and the league's ranked 2-8.
- The Coppa winner fills the Europa League league-phase slot the wiki's frozen
  access list names; season one's slot already reads the double winner
  Internazionale, whose place passed down the 2025/26 table to Juventus in the
  UEFA seed.
- Wiki follow-up: none. The wiki's documented Coppa entry pools (4 Serie B +
  4 Serie C; 12 Serie A + 16 Serie B; eight seeded clubs) are exactly the
  seeded counts, so no stub table changed.
- The PR also scopes the seed builder's cups re-run to the cup catalogue: a
  re-run used to delete every UEFA-seeded stub club and entry row it did not
  own.
