# Evidence — issue #935

- Issue: https://github.com/waigore/footballsim/issues/935
- PRs: https://github.com/waigore/footballsim/pull/1084 (merged), https://github.com/waigore/footballsim/pull/1087 (merged into the same lane)
- Platform(s) exercised: desktop headless Godot 4.7.2 (the watched engine, its
  report oracle and the UX captures)

## Expected

A ball between the posts and under the bar is one goal for the attacking side,
whoever touched it last, the defending keeper included — never a corner, never
returned to play. A defender's own goal names him with `(OG)`, keeps the
benefiting side's last touch inside sixteen seconds as the helper, and does not
raise his goals tally. A direct penalty goal is the taker's and marked `(PEN)`;
a penalty held and carried over the line is an own goal with no penalty mark.
The stored watched row is `kind='goal'` plus `own_goal=1`, with its flag and
helper surviving a save and a reopen.

## UX screenshots

| screen | url |
|--------|-----|
| match-hud | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261204-935-match-hud.png |
| match-hud-hidden | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261204-935-match-hud-hidden.png |
| match-report | https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/ux-20261204-935-match-report.png |

## Proof

### Engine rules

`MatchEngine` now credits a keeper's last touch in his own net and a carried
ball over the line as own goals, names the benefiting side's last touch as the
helper, drops a clearance's helper, marks a direct penalty goal `(PEN)`, and
treats a held and carried penalty as an own goal with no mark. The defender's
`own_goals` rises and his `goals` does not.

```text
test_match_laws + test_engine_rules: 134 passed
```

### Report and clip

A watched penalty goal keeps `penalty=1`; a watched own goal stores its flag and
helper row under the benefiting club; the player line reads `1 OWN GOAL`; the
persisted row passes `C-MATCH-28`; and the clip block compares the own-goal flag.

```text
test_match_report_constraints: 45 passed
test_goal_highlights: 55 passed
test_league_sheets: 93 passed
```

### Alloy and plants

```text
check_match_phase_constraints --check: 15 predicates, 15 with tiers
check_match_report_constraints --check: 28 predicates, 28 with tiers
check_match_report_constraints --plants: every named plant caught
check_constraints_all --check: 223 facts, 0 pending
lint_arch OK; lint_docs_words all docs within the limit
```

## Notes

The design record is [DR-20261203-13](dr-20261203-13). The wiki pages Open play,
Match and Season were updated to match.
