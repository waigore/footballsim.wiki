# Evidence — issue #792

- Issue: https://github.com/waigore/footballsim/issues/792
- PRs: https://github.com/waigore/footballsim/pull/876 (merged)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2 test harness
  (the runner does not paint, so the proof is engine and oracle output rather
  than screenshots)

## Expected

Every side always has exactly one body in the keeper slot: a club with both
keepers out starts with a named stand-in between the posts, and a keeper hurt
with no change left (or no bench keeper) is replaced in goal by a stand-in
chosen by the published order on the remaining on-field outfielders — never an
empty net. The stand-in's saves use his own card's glove bars, and the Poisson
path still prices him as the outfielder he is.

## Proof

### Screenshots

Pre-match briefing, Brentford with both keepers out — `IN GOAL · E. PINNOCK ·
STAND-IN` under the pitch:

![pre-match stand-in](images/issue-792-prematch-cta.png)

Club page — the squad row reads `GK` with `STAND-IN`:

![club page stand-in](images/issue-792-club.png)

### Nomination order and the saved XI

`tests/test_keeper_stand_in.gd`:

```text
[OK] All 8 test(s) passed
```

Covers: keeperless kick-off puts a named stand-in in goal (`pos_label == "GK"`,
exactly one marked keeper), the stand-in is the highest-`def` body in the XI,
the order breaks ties by `phy`, then `overall`, then shirt number, a no-change
injury is covered by a stand-in with both counters unchanged and one typed
`stand_in_keeper` event, a no-bench-keeper injury is covered by a stand-in, a
bench keeper spends one change and no window, the briefings only name a
stand-in when no card keeper starts, and the Poisson path is blind to a
stand-in's keeper bars.

`tests/test_lineup_constraints.gd` (18 tests) proves the saved keeperless XI
names the same stand-in and that a saved XI naming a different keeper trips
`C-LINEUP-04`. `tests/test_lineup_fuzz.gd` (3 tests, 40 seeded draws including
masks that rule out every keeper) proves the slot always holds the highest-`def`
fit outfielder.

### Predicates

```text
$ python tools/check_substitutions_constraints.py --check --print-summary
7 predicates, 7 with tiers, 0 deferred
$ python tools/check_lineup_constraints.py --check --print-summary
4 predicates, 4 with tiers, 0 deferred
$ python tools/check_constraints_all.py --check
11 registries, 147 facts, 0 pending
```

Plants: `keeperless_goal` (C-SUB-06), `stand_in_change` and
`bench_keeper_window` (C-SUB-07), `keeperless_slot_drift` (C-LINEUP-03), each
probed green by its suite.

### Alloy (tier C)

```text
$ python tools/check_alloy.py --jar alloy.jar --model tools/formal/lineup/model.als \
    --broken-from data/lineup_plants.json
alloy: model.als clean and satisfiable; 4 broken variant(s) caught
$ python tools/check_alloy.py --jar alloy.jar --model tools/formal/substitutions/model.als \
    --broken-from data/substitutions_plants.json
alloy: model.als clean and satisfiable; 6 broken variant(s) caught
```

### Match laws and the briefing

```text
test_engine_rules.gd              29 passed
test_pre_match.gd                 44 passed
```

## Notes

Design record: [DR-20261201-06](dr-20261201-06). Wiki follow-ups done on
Substitutions, Injuries, Lineup constraints, Substitutions constraints, Season,
Match, Player attributes, UX — Pre-match and UX — Match screen. The auto path
(Poisson) was not changed; a test proves it never reads glove bars for an
outfielder.
