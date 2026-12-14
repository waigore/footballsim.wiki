# Evidence — issue #1689

- Issue: https://github.com/waigore/footballsim/issues/1689
- Container sub-issues: #1690 (sim/data, merged #1705), #1691 (UX, open), #1692 (constraints/wiki/formal, partly merged #1705)
- PRs: https://github.com/waigore/footballsim/pull/1705
- Platform(s) exercised: headless Godot 4.7.2 (sim path shared by desktop and mobile)

## Expected

The player can turn Watch off on a Teams of Interest fixture, keep that choice across reload and re-sync, set a per-club watch preference, and let Continue / Auto Advance auto-sim opted-out ties. Two followed sides resolve watch-wins, refollow resets the preference to watch, and existing saves migrate with preference watch and unset markers.

## Proof

### Sim/data slice (merged #1705)

- `league_fixture.watch_choice` (`unset | watch | auto`) stores the per-fixture player choice.
- `league_watch_pref (club_id, watch)` stores the per-club preference beside the interest shortlist; a missing row means watch.
- `LeagueInterest.resync()` now updates only `unset` fixtures and applies watch-wins across the followed sides.
- Follow resets the preference to watch and re-forces Watch; unfollow deletes the preference and releases the flags.
- Continue / Auto Advance already sim any `watched = 0` fixture, so opted-out ties sim and move on.

### Tests

`gd-tools test --coverage` on the 12 impacted suites (the full PR selection):

```text
┏━━━━━━━┳━━━━━━━━┳━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━┓
┃ Total ┃ Passed ┃ Failed ┃ Skipped ┃ Duration ┃
┡━━━━━━━╇━━━━━━━━╇━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━┩
│   239 │    239 │      0 │       0 │  184.87s │
└───────┴────────┴────────┴─────────┴──────────┘
```

Patch coverage gate:

```text
scripts/data/league_interest.gd            32/33 (97%)
scripts/data/league_save_migrate.gd          2/2 (100%)
scripts/sim/league/interest_constraints.gd 14/15 (93%)
TOTAL                                      48/50 (96%)
Patch coverage gate: PASS (96% vs 80% required)
```

### Formal checks

```text
python3 tools/constraints/check.py --domain interest --check --print-summary
8 predicates, 8 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

python3 tools/constraints/check.py --domain interest --plants --print-summary
0 predicates, 0 with tiers, 0 deferred, 8 plants, 1 controls, 1 alloy maps

python3 tools/formal/alloy_check.py --model tools/formal/interest/model.als \
  --broken-from data/interest_plants.json
alloy: model.als clean and satisfiable; 1 broken variant(s) caught
```

### CI

PR #1705 merged with every required check green: `static-lints`, `constraints-lint`, `tests`, `build`, `e2e-smoke`, `ai-bench-report`, `ux-vlm`.

## Notes

This page covers the container. The UX confirm sheet and the ToI Watch all control (#1691), and the wiki follow-promise update (#1692), are still open. The wiki Interest constraints page and the Teams of Interest page will be updated with those slices.
