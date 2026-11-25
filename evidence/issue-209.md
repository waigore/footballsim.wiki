# Evidence — #209 one match names one competition (and #207 a place is an ordinal)

Captured from this worktree at the change's head, on a desktop run
(`tools/competition_shots.gd`, 1600×900). Reproduce with:

```bash
godot --path . --script res://tools/competition_shots.gd
```

## A picker match is a friendly on every surface

The briefing's caption and its desk blurb both say friendly — no matchday, no
league, no table — and the broadcast's fixture panel and opening team sheet read
the same word.

| Surface | Reads |
|---------|-------|
| Briefing caption | `FRIENDLY · SINGLE MATCH` |
| Briefing blurb | `◈ DERBY DAY — Manchester United host Manchester City at Old Trafford. Bragging rights are the whole prize in a friendly.` |
| Briefing manager line | a `FRIENDLY_LINES` run-out line, never "there is no friendly in this one" |
| Broadcast fixture panel | `FRIENDLY · ATT. 74,197` |
| Opening team sheet | `FOOTBALL SIM · FRIENDLY · OLD TRAFFORD · MANCHESTER` |

![Friendly briefing](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue209-briefing-friendly.png)
![Friendly broadcast panel and team sheet](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue209-card-friendly.png)

## A league watch names its competition and its round

The same two surfaces, bound to a real fixture: the caption reads the file's
competition and the round, and the blurb names the competition in prose.

| Surface | Reads |
|---------|-------|
| Briefing caption | `PREMIER LEAGUE · MATCHDAY 3` |
| Briefing blurb | `SURVIVAL WATCH — Both sides need the points at Selhurst Park. Crystal Palace sit 8th, Manchester United 16th.` |
| Broadcast fixture panel | `PREMIER LEAGUE · ATT. 74,197` |

![League briefing](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue209-briefing-league.png)
![League broadcast panel](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue209-card-league.png)

## The place reads as an ordinal

Before, every place took a hard-coded `TH` suffix (`2TH`, `1TH`, `3TH`); the club
strip and the prose blurb now share one formatter:

```
4-2-3-1 · 2ND · W D L W W          (club strip, chrome caps)
1st 2nd 3rd 11th 21st              (prose, sentence case)
```

Pinned by `tests/test_pre_match.gd` (`test_a_table_place_reads_as_a_real_ordinal`,
`test_the_briefing_strip_never_prints_a_hard_coded_suffix`).

## Related

- [DR-20261126-06](dr-20261126-06) — the decision.
- [UX — Pre-match](ux/pre-match), [UX — Match screen](ux/match-screen) — the
  surfaces this changes.
