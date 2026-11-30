# Evidence — issue #718

- Issue: https://github.com/waigore/footballsim/issues/718
- PRs: https://github.com/waigore/footballsim/pull/734 (merged)
- Platform(s) exercised: Linux desktop, Godot 4.7.2, real `scenes/main.tscn` rendered at
  1600×900 through `xvfb-run`; headless suite for the test proof. The phone pose is
  unaffected — the change is text inside chrome that both poses already draw.

## Expected

One league fixture names its round the same way on every surface that shows it:

- the hub's league heading,
- the pre-match briefing caption,
- the match HUD's top-left metadata line,

and a test pins the three surfaces to one answer for the same fixture.

## Actual before this change

The same fixture (gameweek 9, 17/OCT/2026) read:

- hub: `PREMIER LEAGUE  ·  GW 9`
- briefing: `PREMIER LEAGUE · MATCHDAY 9 · 17/OCT/2026 · 12:30`
- HUD: `PREMIER LEAGUE  ·  ATT. 42,857` — the round was dropped, because
  `MatchBilling.round_label()` answered nothing for a league matchday.

## Proof

### Screenshots (same fixture, one pass, 1600×900)

Hub league heading — `PREMIER LEAGUE · GW 9`:

![Hub league heading](images/issue-718-hub-gw9-1600.png)

Pre-match briefing caption — `PREMIER LEAGUE · GW 9 · 17/OCT/2026 12:30`:

![Briefing caption](images/issue-718-briefing-gw9-1600.png)

Match HUD top-left — `PREMIER LEAGUE · GW 9 · ATT. 25,486` (the round is back):

![Match HUD top-left](images/issue-718-hud-gw9-1600.png)

Captured with a throwaway `tools/` script that builds a generated season, plays eight
rounds, shows the hub, watches the next fixture's briefing and kicks it off. The script
was deleted before the PR, as `tools-hygiene` requires.

The season calendar draws its league heading through the same helper, so it keeps
reading `GW 9` — one league on the day carries no heading in this pose:

![Season calendar](images/issue-718-calendar-1600.png)

### Logs

```text
HUB md=9 date=17/OCT/2026
BRIEFING open=true caption=PREMIER LEAGUE · GW 9
SHOT issue718_hub / issue718_briefing / issue718_hud
```

```text
gd-tools test tests/test_pre_match.gd tests/test_hud_chrome.gd \
  tests/test_ui_plan_rows.gd tests/test_ux_parity.gd tests/test_league_sheets.gd
175 tests, 175 passed
```

```text
gd-tools test --coverage --parallel 3 --timeout 240 <impacted suites>
<pending>
```

## Notes

- One label, one owner: `MatchBilling.matchday_label()` is now the only place a league
  round is written. `round_label()` answers with it when a fixture carries no cup round,
  so the briefing caption and the match HUD read the same string, and the hub and the
  calendar headings call the same helper.
- The hub's `GW` spelling won over the briefing's `MATCHDAY`: it is the word the hub
  heading and the club page's fixture table already use ([DR-20261127-03](dr-20261127-03)),
  and it is the word the player reads first when picking the game.
- `tests/test_hud_chrome.gd` asserts the three surfaces agree on one fixture, and
  `tests/test_pre_match.gd` pins the league, league-phase and cup round labels.
- Wiki pages updated to match the code: [UX — Pre-match](ux/pre-match) and
  [UX — Match screen](ux/match-screen).
