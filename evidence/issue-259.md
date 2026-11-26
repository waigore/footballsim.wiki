# Evidence — issue #259

- Issue: https://github.com/waigore/footballsim/issues/259
- PRs: [262](https://github.com/waigore/footballsim/pull/262) (code, merged),
  [263](https://github.com/waigore/footballsim/pull/263) (docs follow-up, merged),
  [264](https://github.com/waigore/footballsim/pull/264) (podium paint, merged)
- Platform(s) exercised: macOS arm64 headless (seed tool + suite)

## Expected

Championship, League One, League Two and the National League ship in the seed
with full club sets, so a New League save can run the English pyramid and build
its calendars; gaps are synthetic fill only; old saves open unchanged.

## Proof

```
$ python3 tools/pl_snapshot.py build
seed data/pl_seed.sqlite: 8 competitions, 172 clubs, 4309 players, 2202080 bytes, db_version 8
```

```
$ python3 tools/pl_snapshot.py verify
seed: 8 competitions, 172 clubs, 4309 players, starters 1892, metadata
  {'schema_version': '2', 'db_version': '8', 'season_label': '2026-27',
   'source': 'ESPN', 'competition_ids': 'PL,CH,L1,L2,NL,LL,BL,BL2', ...}
verify: OK
```

Per tier (from the rebuilt snapshot):

| Competition | ESPN league | Clubs | Fixtures | Matchdays |
|-------------|-------------|------:|---------:|----------:|
| Championship | eng.2 | 24 | 552 | 46 |
| League One | eng.3 | 24 | 552 | 46 |
| League Two | eng.4 | 24 | 552 | 46 |
| National League | eng.5 | 24 | 552 | 46 |

## Notes

- Clubs, squads and calendars are ESPN's for the 2026/27 window; ids carry the
  competition namespace (`CH-`, `L1-`, `L2-`, `NL-`), so nothing collides with
  the Premier League, La Liga or the German pair.
- Grounds come from ESPN's venue where it publishes one; capacity uses the
  tier's documented band (ESPN publishes no attendance figures for these
  leagues). Where ESPN publishes no current coach the club's manager reads
  `THE MANAGER` — a role, never an invented name.
- `verify` pins the fixture count to `clubs * (clubs - 1)` per competition, the
  eleven starters per club and unique ids across all eight competitions.
- Old saves are copies of an older seed and open unchanged (they simply do not
  carry the new competitions).
