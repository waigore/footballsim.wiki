# Evidence — issue #1890

- Issue: https://github.com/waigore/footballsim/issues/1890
- Parent: https://github.com/waigore/footballsim/issues/1886
- PRs: [#2014](https://github.com/waigore/footballsim/pull/2014), [#2023](https://github.com/waigore/footballsim/pull/2023), [#2022](https://github.com/waigore/footballsim/pull/2022) (merged); gap-fix PR [#2098](https://github.com/waigore/footballsim/pull/2098) (open)
- Platform(s) exercised: desktop 1600×900 shots (macOS and CI); mobile shares the same table, encyclopedia and registration paths

## Expected

Greece appears on every nation, league, cup, Super Cup, Europe and registration
surface at peer-nation parity: New League cascade, league hub and three-band
table dividers with the 5–8 halved-points cue, cup and Super Cup screens that
open from the Cups tab, RULES head-to-head tiebreaks, encyclopedia names, and
Squad / Lineup non-EU cues (`8 (5+3)` / `5` / matchday `5`).

## Proof

### Gap fixes (PR #2098)

- `league_cup_view.gd` and `league_screen_pages.gd` read
  `LeagueCupActive.ids`, so the Greek Football Cup and Greek Super Cup open
  from the Cups tab; `COUNTRY_LEAGUES`/`LEAGUE_TIER` include Greece.
- `competition_projection_rules.gd` gives Greek leagues the head-to-head
  tiebreak caption (without regular-season finish for Super League 2).
- CI `ux-vlm` captures for `league-cups` and `league-hub` are linked from PR
  #2098; their SHA-256 matches the live captures.

### Screenshots (Greek surfaces)

New League with Greece selected and Super League 2 open:

![Wizard](images/issue-1890-wizard-1600.png)

League hub with Greece selected:

![League hub](images/issue-1890-league-hub-1600.png)

Super League table with three-band dividers:

![League table](images/issue-1890-league-table-1600.png)

RULES head-to-head tiebreaks:

![Rules](images/issue-1890-rules-1600.png)

Cups tab with Greek Football Cup and Greek Super Cup:

![Cups](images/issue-1890-cups-1600.png)

Greek Football Cup semi-final round:

![Greek Cup](images/issue-1890-cup-1600.png)

Greek Football Cup bracket:

![Greek Cup bracket](images/issue-1890-cup-bracket-1600.png)

Greek Super Cup:

![Greek Super Cup](images/issue-1890-super-cup-1600.png)

Registration non-EU cues:

![Registration](images/issue-1890-registration-1600.png)

### UI suites

```text
$ gd-tools test tests/test_greece_ux_labels.gd tests/test_greece_registration_ui.gd
part of the passing Greece suites on #2098 / #2099
```

### PRs

| Theme | PR |
|-------|----|
| Three-band table dividers | #2014 |
| Encyclopedia competition names | #2023 |
| Senior and matchday non-EU cues | #2022 |
| Greek cup reachability, RULES H2H caption, screenshots | #2098 |

## Notes

Gap-fix PR #2098 is open; this page will be marked ready once it merges.
Container evidence: https://github.com/waigore/footballsim/wiki/evidence/issue-1886
