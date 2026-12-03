# Evidence — issue #965

- Issue: https://github.com/waigore/footballsim/issues/965
- PRs: https://github.com/waigore/footballsim/pull/1002
- Platform(s) exercised: desktop (headless simulation) and the save schema

## Expected

Every player carries one condition number, spent by what the body actually does
across a match, carried between fixtures and readable on screen. A player's own
stamina rating decides how fast he drains; a tired body is slower, more
injury-prone and first to the bench; a man who played ninety on Wednesday is not
fresh on Saturday.

## Measurement (the law separates bodies instead of pinning the floor)

Before this change a tick scan (seed 4242, MUN–MCI, default rules) pinned every
outfielder at the 0.25 floor inside about twenty minutes, so a centre-back
covering 5.8 km and a midfielder covering 21.1 km finished identical. The
`test_stamina_law.gd` suite drives the drain law directly and proves a running
body loses strictly more than a standing one:

```text
test_an_exerted_span_separates_a_static_body_from_a_runner   PASS
  -> jogger.stamina - runner.stamina > 0.02, runner never under the 0.25 floor
```

Fatigue is one law on both paths — the watched engine ticks it and the auto path
uses `condition -= 0.42 × (minutes/90) × fit` — so a body tires the same whether
or not the fixture is watched (`test_the_auto_path_drains_with_the_same_law`).

## Proof

### Screenshots

The catalogue captures the UX gate grades:

![Pre-match briefing](images/issue-965-pre-match.png)

![Encyclopedia](images/issue-965-encyclopedia.png)

The stamina UI itself — the pre-match `TIRED` chip and the club squad table's
`CONDITION` column (TIRED / FRESH) — read on a live season:

![Pre-match briefing with a TIRED chip](images/issue-965-pre-match-tired.png)

![Club squad table with a CONDITION column](images/issue-965-squad-condition.png)

### Tests

```text
tests/test_stamina_law.gd    18 passed   (bounds, starts, drain, carry-over, selection, both paths)
tests/test_stamina_fuzz.gd    4 passed   (seeded matches stay in band; drain orders by STA and venue)
tests/test_attributes.gd      pass       (STA drives the drain factor and the move scale)
tests/test_strongest_xi.gd    pass       (a fresher equal-overall body is never passed over)
tests/test_pre_match.gd       pass       (the briefing reads the same carried condition)
```

### Registry

```text
python tools/check_stamina_constraints.py --check --plants --print-summary
8 predicates, 8 with tiers, 0 deferred, 9 plants, 1 controls, 6 alloy maps
```

## Notes

Condition is a season quantity: `player_condition(player_id, condition,
updated_on)` carries it between matches, `+0.10` a calendar day (capped at 1.0),
reset to 1.0 at the season boundary. It reads on the club roster (a CONDITION
column banded FRESH / GOOD / TIRED / SHOT), the pre-match briefing (a TIRED chip
on any starter below 0.75) and the player page (a CONDITION row beside PHY), so
rotation reads as a decision rather than a bug.
