# Evidence — issue #2094

- Issue: https://github.com/waigore/footballsim/issues/2094
- PRs: https://github.com/waigore/footballsim/pull/2116 (merged as 833512d)
- Platform(s) exercised: desktop (headless sim + watched-match path); no platform-specific code touched, so mobile plays the same

## Expected

Every starter and every active on-pitch player stands in his own unique shirt's
slot of the live catalogue formation — never stacked on another player and never
placed on a generic fallback coordinate — at kick-off, on the briefing pitch,
after a mid-match formation change, across substitutions, stand-in keepers and
snapshots ([DR-20261220-01](dr-20261220-01)).

## Proof

### Screenshots

Live pre-match capture (`shots/ux_vlm/pre-match.png`) from CI run 50567281642:

![Pre-match briefing seating](images/ux-pr2116-pre-match.png)

### Logs

The repro from the issue — SpVgg Greuther Fürth (`GER-SGF1`) in `3-4-2-1` with
the picked XI `GK, RCB, LCB, LCB, RB, RDM, LDM, LB, CAM, RW, ST` and no shirt
keys — now seats both `LCB`s in their own slots of the back three and the `RW`
in the second `CAM` shirt:

```text
before (role lookup): two LCBs both at (0.16, 0.34); RW at FALLBACK (0.6, 0.2)
after  (shirt seat):  LCB (0.16, 0.66) · LCB (0.16, 0.34) · RW/CAM shirt 10 at (0.57, 0.32)
```

Tier A engine audit plus the seeded corpus (all twelve catalogue shapes,
duplicate/off-shape XIs, short sides `7..10`, shape changes, substitutions and
stand-in promotions) in `tests/test_match_laws.gd` and `tests/test_pre_match.gd`:

```text
$ gd-tools test tests/test_match_laws.gd
[OK] all match-law tests passed (including the 12 seating regressions)
$ gd-tools test tests/test_pre_match.gd
[OK] all pre-match tests passed
```

Formal verification (Tier A lint + plants + oracle + drift, Tier C Alloy):

```text
$ python tools/constraints/check.py --domain lineup --check --alloy tools/formal/lineup/model.als
11 predicates, 11 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps
$ python tools/formal/alloy_check.py --model tools/formal/lineup/model.als \
    --broken-from data/lineup_plants.json
alloy: model.als clean and satisfiable; 10 broken variant(s) caught
```

Impacted suites (tier 1 selection):

```text
$ gd-tools test --parallel 4 tests/test_match_laws.gd tests/test_tactics.gd \
    tests/test_pre_match.gd tests/test_managers.gd tests/test_engine_rules.gd \
    tests/test_injury_replacement.gd …
[OK] All 298 test(s) passed.
```

## Notes

- Kick-off: `PLRepositoryPlayers.team` now stamps each saved starter row with its `1..N` slot-order shirt; `MatchEngine._build_squads` seats by unique explicit shirt (row order fallback) with the nominated keeper swapped into shirt `1`, and every base is `slot_at(formation, shirt − 1)`.
- Briefing: `PreMatchPitch` falls back to row order when `shirt` is absent, so briefing and kick-off always match.
- Mid-match: `MatchManagerTactics._reseat` fills contiguous `1..N` in three passes (exact job → same family → remaining) with one shared role-family map (`AttrRoles`); `FALLBACK_SLOTS` is never used for a catalogue shape.
- Continuity: `_bring_on` inherits the outgoing shirt; `_promote_stand_in` takes shirt `1` and the keeper slot; `MatchPlayer.snapshot`/`restore` and `sides_dict()` carry the shirt and base.
- Formal verification: `C-LINEUP-07` text extended in the registry and prose mirror; the shared `LineupSeating` runtime audit, the seeded corpus, and the strengthened Alloy model (`Seat` sig, injective seating, keeper in slot 1) with a strengthened `broken/shared_shirt.als` counterexample all pass.
- Wiki follow-ups: [Live tactics](tactics) (§Seating by shirt, §Defaults), [Lineup constraints](Lineup-constraints) (`C-LINEUP-07` + Tier A), [Match](match) (§Construction), [Substitutions](substitutions), Design Record [DR-20261220-01](dr-20261220-01), index and changelog updated.
