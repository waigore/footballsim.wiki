# Evidence — issue #453

- Issue: https://github.com/waigore/footballsim/issues/453
- PR: https://github.com/waigore/footballsim/pull/553 (merged, with #452's feed)
- Platforms exercised: desktop 1600×900 and phone pose 914×411 (touch), captured
  in-engine
- Wiki SoT: [UX — Transfer hub](ux/transfer-hub) · [Transfers](transfers)
- Code: `scripts/ui/league_market_*`, `league_transfer_sheet.gd`,
  `league_news_sheet.gd`, `league_deal_sheet.gd`, the TRANSFERS nav row and the
  club/player blocks; `tools/market_sim/ui_fixture.gd`

## Expected

The stateless TRANSFERS panel and Transfer Hub expose force, block and rewrite
through the same engine. Force skips consent, cash and FFP but never the window
or the list; a full-list signing still signs and reads `ineligible`. Block kills
the instance and vetoes the player to that buyer for the window. Rewrite re-runs
every validator and can fail. The panel has no club context, inbox or tasks. A
closed window disables it with the reason and the opening date. Every door is at
least 44 dp, no action is hover-only, and overflow scrolls. Every surface is
reachable from the nav row and returns through the back stack. The inspector
shows the state a deal reached and the reason code it failed with. Every market
UI suite opens a `ui-fixture` save, not a live season.

## Proof

### The Transfer Hub with window bands, feed, free agents and movers (desktop)

![Transfer Hub](images/issue-453-transfer-hub.png)

### The deal inspector: terms, validation checklist, timeline and god doors

![Deal inspector with state and reason code](images/issue-453-deal.png)

### A club page gains its domestic SQUAD LIST

![Club page squad list](images/issue-453-club-squad.png)

### A closed window disables the panel with the reason and opening date

![Closed-window panel](images/issue-453-closed-window.png)

### Reachable from the league hub (desktop) and phone pose

![League hub with the TRANSFERS surface](images/issue-453-league-hub.png)

![Transfer Hub on the phone pose](images/issue-453-transfer-hub-phone.png)

### Logs

```text
$ gd-tools test tests/test_market_ui.gd
Test Results
 Total  Passed  Failed  Skipped  Duration
    13      13       0        0     0.58s
[OK] All 13 test(s) passed.
  test_force_skips_consent_cash_and_ffp_but_not_the_window
  test_a_forced_signing_past_a_full_list_reads_ineligible
  test_block_kills_the_instance_and_vetoes_the_buyer_for_the_window
  test_rewrite_reruns_every_validator_and_can_fail
  test_the_hub_surfaces_windows_news_free_agents_and_movers
  test_the_inspector_names_the_state_the_reason_and_the_god_doors
  test_a_closed_window_disables_the_panel_with_its_reason_and_opening_date
  test_every_market_surface_is_reachable_from_the_nav_and_returns
  test_a_phone_market_sheet_keeps_every_door_finger_sized_and_scrolls
  test_the_market_panel_exposes_no_club_context_inbox_or_tasks
  test_the_fixture_save_is_what_the_market_suites_open
  test_the_club_and_player_pages_read_the_list_and_contract
  test_the_market_views_and_their_edge_states
```

```text
$ godot --headless --path . --script res://tools/market_sim.gd -- \
    ui-fixture --out <save>
market_sim ui-fixture: {"deals":8,"news":17,"ok":true,"out":"<save>"}
```

Every market UI suite opens this fixture through `tests/test_market_ui.gd`
(`test_the_fixture_save_is_what_the_market_suites_open`).

## Notes

All acceptance behaviours are asserted by the sim and UI suites: force, block,
rewrite, the closed-window state, touch targets, navigation and the fixture
contract. The wiki follow-up is in place: [UX — Transfer hub](ux/transfer-hub)
names the surfaces, the god matrix and the states, and [Transfers](transfers)
covers the three verbs and the lifecycle. The #553 image links are kept in the
issue comment; this page is the home for the proof.
