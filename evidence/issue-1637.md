# Evidence — issue #1637

- Issue: https://github.com/waigore/footballsim/issues/1637
- PRs: #1652 (open; re-cut onto merged ToI engine/news)
- Platform(s): desktop + phone layout suites; headless tests

## Expected

CREATE SEASON opens one setup step before Today's Fixtures; nation/league
browse, quick search, multi-select, per-club alerts, Auto advance toggle,
`START SEASON`/`SKIP`, and `BACK` abandon confirm. `setup_done` re-opens the
step once after a force-quit.

## Proof

### Tests

```text
gd-tools test tests/test_league_setup.gd
6 passed: entry/start, browse filters, alerts persist, abandon confirm,
phone tabs, mid-save Interest toggle.

gd-tools test (tier-1 impacted set)
808 passed, 0 failed.

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (81% vs 80% required).
```

The create-flow suites now consume the setup step:

```text
tests/test_league_busy.gd            create lands on MODE_SETUP, SKIP reaches the hub
tests/test_league_ui.gd              create_season_now skips setup
tests/test_league_cup_ui.gd          country-switched-off save skips setup
tests/test_league_surface_search.gd  overwrite confirm skips setup
```

### Lints

```text
lint_entity_doors       51 surfaces clean
lint_ui                 canvas 180/180 allowlisted; RUB-P3-06 OK
lint_no_comments        907 files comment-free
lint_arch_doors         door branch budget OK
lint_arch_fn_size       function-size ratchet OK
lint_query_ceilings     OK
lint_sql_loops          OK
lint_dupes              no duplicate scripts
lint_pr_closing_keywords no closing keywords
lint_tools_hygiene      tool filenames clean
test_catalogue          OK (setup scripts mapped to the new-league create flow)
```

## Notes

- The one-time step sits between `finish_create` and the hub; existing saves
  default `setup_done = 1`, so loading them never re-opens setup.
- Per-club transfer categories persist in `league_interest_alerts`; unfollow
  deletes the row, so re-follow starts from the all-on-except-rumours default.
- Auto advance is hidden at zero teams and shown from one team; the stored
  `save_meta.auto_advance` preference persists either way.
- The UX catalogue is capped at 26 screens, so the setup surface is mapped to
  the existing `new-league` create flow rather than adding a 27th screen; the
  dedicated `league-setup` shot remains available in the shots catalogue.
- Wiki follow-up already landed under #1640 (Setup, Interest, ToI News,
  Auto advance stop catalog and visibility/persistence rules).
