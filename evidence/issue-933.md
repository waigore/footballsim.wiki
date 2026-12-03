# Evidence — issue #933

- Issue: https://github.com/waigore/footballsim/issues/933
- Parent: #930. Supersedes #928.
- PRs: https://github.com/waigore/footballsim/pull/958 (merged as `e777080`), calibration census https://github.com/waigore/footballsim/pull/990
- Platform(s) exercised: Linux x86_64; Godot 4.7.2; shipped seed `db_version 24`

## Expected

Before each fixture a side picks its preferred shape or its second by scoring
both against today's eligible and available pool, keeps the preferred unless the
second clears the manager's stubbornness bar, fills shirts best-first with the
+12/+5 score, and stands each man in his shirt on the briefing and at kick-off.
The remaining acceptance line was the calibration claim: with fewer options, a
flexible manager switches shape more often than a stubborn one.

## Proof

### Matchday pick (#933)

`StrongestXI.choose` keeps the preferred unless the second's shirt score clears
`clamp(4 + 16·stubborn − 4·reactive − 2·risk, 0, 24)`; `apply` writes the chosen
shape and the XI together, and the engine and briefing seat each man by his
shirt. Tests: `test_the_bar_matches_the_agreed_reference_values`,
`test_a_stubborn_manager_keeps_his_shape_and_a_flexible_one_switches`,
`test_the_shirt_score_reads_overall_and_the_fill_is_stable`. Predicates
`C-LINEUP-06/07/09/10/11` are registered and proved (Alloy: 10 broken variants
caught).

### Calibration census (PR #990)

`tests/test_lineup_calibration.gd` measures the switch rate on the shipped seed.
For each of the 104 league clubs with a distinct catalogue second shape it
removes every preferred-XI starter in turn and records whether the pick leaves
the preferred shape, bucketed at the shipped stubbornness boundaries.

```text
CALIBRATION one-out clubs=104 low=46/297 (15.5%) mid=26/561 (4.6%) high=1/286 (0.3%) margin=15.1 points
```

The flexible quartile (stubborn `<= 0.35`) switches more than the middle band and
the middle more than the stubborn quartile (`>= 0.55`); the top quartile stays
within the 10% cap and the bottom leads the top by more than 10 points. This is
the relative claim the shipped rule satisfies. The absolute 50%/10% target and
the whole-family-out case are deferred to a follow-up calibration issue (scope
update on #933), and the `shirt_score_sum` unit decision rides that follow-up.

### Checks

```text
gd-tools test tests/test_lineup_calibration.gd   →  1/1 passed (~8 s)
gd-tools test tests/test_impact_map.gd           →  14/14 passed
python tools/check_lineup_constraints.py --check --plants --oracle
11 predicates, 11 with tiers, 0 deferred; 12 plants, 1 control, 10 alloy maps
```

## Notes

The census runs in CI tier 2 with the rest of the full suite; its impact domain
`lineup_calibration` keeps it off the tier-1 merge gate like the other seeded
corpora.
