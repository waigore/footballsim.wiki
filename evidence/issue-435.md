# Evidence — issue #435

- Issue: https://github.com/waigore/footballsim/issues/435
- PRs: https://github.com/waigore/footballsim/pull/474 (merged)
- Platform(s) exercised: headless Godot 4.7 on Linux, seed build (`db_version` 16)
- Rules page: [UEFA club competitions](uefa)

## Expected

The seed ships UCL, UEL and UECL with a complete 2026/27 entrant set. The four
shipped associations enter real clubs, every other association enters a stub, and
every entrant resolves to a club that can field eleven.

## Proof

### The seed

`python tools/pl_snapshot.py verify` — OK:

```text
seed: 20 competitions, 560 clubs, 11613 players, starters 6160,
metadata {'schema_version': '3', 'db_version': '16', 'season_label': '2026-27',
'snapshot_date': '2026-11-28', ...}
verify: OK
```

Read straight from `data/pl_seed.sqlite`:

```text
competition kind      UCL, UEL, UECL = continental (the other 17 stay league / cup / supercup)
club entrants         UCL 81, UEL 45, UECL 111  → 237 places
real vs stub          31 real, 206 stub
associations          54 in the access list; 50 of them enter stubs only
shipped associations  ENG 9, ESP 8, GER 7, ITA 7
stub rows             one per place, each with a country-stable id (FRA-PSG1)
unresolved entrants   0 — no member row lacks a club row
entrants without 11 starters  0
```

Real entrants by competition, all from the 2025/26 finishes and cup winners:

```text
UCL  ENG Arsenal, Aston Villa, Liverpool, Man City, Man United
     ESP Barcelona, Real Madrid, Atlético, Villarreal, Betis
     GER Bayern, Dortmund, RB Leipzig, Stuttgart
     ITA Inter, Napoli, AS Roma, Como
UEL  ENG Crystal Palace, Bournemouth, Sunderland
     ESP Real Sociedad, Celta Vigo   GER Hoffenheim, Leverkusen   ITA Juventus, Milan
UECL ENG Brighton   ESP Getafe   GER Freiburg   ITA Atalanta
```

### Tests

`gd-tools test tests/test_uefa_seed.gd tests/test_pl_seed.gd tests/test_uefa_season.gd`
— 32 passed, 0 failed, 91.6 s:

```text
test_uefa_seed    6 passed
  the three continental competitions; every entrant resolves to a club that fields
  eleven; the access-list counts per round; 31 real / 206 stub; a stub carries its
  own association; the league-phase shape is frozen at 36 clubs
test_pl_seed     20 passed
  the multi-competition set, country-stable club ids, UUID players, the full
  sub-stat sheet, the domestic cups and their European slots
test_uefa_season  6 passed
  the three competitions boot on the shared clock, the qualifying path opens,
  the league phase is 36 clubs, a full season crowns three winners, the draw is
  deterministic from the seed, a lost tie drops into the competition below
```

### Wiki

[UEFA club competitions](uefa) documents the frozen 2026/27 access list, the
stub-only policy for foreign entrants and the cup-winner cascade; this run added
the shipped counts (237 places, 31 real, 206 stubs, 50 associations).

## Notes

Data only: the Europe screens and the hub listing are #437, so a save still reads
the entrants through the repository and the encyclopedia's club pages rather than a
dedicated Europe screen. Nothing here is licensed data — stubs are a name, an
association, colours, a playable rating band and a synthetic squad.
