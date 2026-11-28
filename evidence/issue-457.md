# Evidence — issue #457

- Issue: https://github.com/waigore/footballsim/issues/457
- PRs: https://github.com/waigore/footballsim/pull/467
- Platform(s) exercised: seed build and verify (headless)

## Expected
Cup and supercup competitions in the seed, stub clubs for the entry pools below
the shipped tiers, frozen 2025/26 priors, and membership that names the round
each club enters.

## Proof

### Entry pools
```text
FAC: 124 entrants {'R1': 80, 'R3': 44}
EFLC: 92 entrants {'R1': 68, 'PR': 4, 'R2': 11, 'R3': 9}
CS: 2 entrants {'F': 2}
CDR: 126 entrants {'R32': 4, 'R1': 102, 'PR': 20}
SCE: 4 entrants {'SF': 4}
DFBP: 64 entrants {'R1': 64}
DFLS: 2 entrants {'F': 2}
```

### Verify
```text
seed: 15 competitions, 314 clubs, 6865 players, starters 3454, db_version 12
verify: OK
```

### Tests
`tests/test_pl_seed.gd` adds the cup catalogue, every entry pool, the 142 stubs,
the priors (Arsenal v Manchester City, Bayern v Dortmund, the four-team Supercopa)
and the Europe slots. `tests/test_league_save.gd` proves the save copies all 314
clubs.

## Notes
The seed keeps cups out of `leagues()`, so the picker, wizard and encyclopedia
stay league-only until the cup screens land. Priors are the real 2025/26
results: Arsenal champions, Manchester City the FA Cup and Carabao winners,
Barcelona and Real Madrid the La Liga top two, Real Sociedad and Atlético the
Copa finalists, Bayern the double and Dortmund the Bundesliga runners-up.
