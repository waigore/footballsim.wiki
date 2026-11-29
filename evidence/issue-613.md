# Evidence — issue #613 (transfer bidding wars, L1–L5)

- Issue: https://github.com/waigore/footballsim/issues/613
- Levels: #614 (L0 wiki), #615 (L1 schema), #616 (L2 AI), #617 (L3 news),
  #618 (L4 UX), #619 (L5 verb/tests)
- PR: https://github.com/waigore/footballsim/pull/626
- Design Record: [DR-20261129-05](dr-20261129-05)
- Platform(s) exercised: headless desktop (Godot 4.7) and the market sandbox.
  Mobile shares the same code paths and the same touch/desktop sheets; no
  mobile-only code changed.

## Expected

From the container:

- A meaningful bid opens interest until the governing fee-window eve; rivals
  join and raise; bidders may withdraw; the seller picks; god can force a
  winner or block the move for that window.
- Wars persist across Continue and save/load, show on the Transfer Hub and the
  war sheet, and leave one headline per event.
- Winner signs through the normal commit path; a cap-hit club never falls back
  to a same-day seal.
- A war block also stops a next-day clause sale.
- Deterministic transcripts match across `every_day` and `fixture_days`; war
  rows appear in the `ai` transcript.
- The save schema arrives once (`db_version` 20 → 21) and season settle clears
  the war tables.

## Proof

### Lifecycle, save/load, budget and block

```
$ gd-tools test tests/test_market_wars.gd
13 passed
  open-or-join is one war per player
  open wars persist across a snapshot restore
  raise lifts the bid; withdraw clears the active bid
  eve resolve signs through MarketDeals with deal.war_id set
  a club cap refuses and writes no same-day deal
  committed money nets off MarketNeeds.budget
  a block writes the player-level veto and stops another buyer
  the seller matrix excludes wage; derby is English-only
  records and lifecycle guards; empty and closed refusals
  a sole withdrawal collapses; force picks a bid
  a clause bid and a quiet sole bid settle on the tick
  loan obligations score on the seller matrix

$ gd-tools test tests/test_market_ui.gd
16 passed
  the LIVE INTEREST band opens the war sheet
  the war sheet lays out open and closed wars, and paints its body
  the god doors force a winner and block the window
  the player IN DEMAND and club LIVE INTEREST blocks read the war
```

### Existing market suites after the change

```
$ gd-tools test tests/test_market_ai.gd tests/test_market_news.gd tests/test_market_deals.gd
42 passed

$ gd-tools test tests/test_market_ui.gd tests/test_league_ui.gd \
    tests/test_league_doors.gd tests/test_league_panel_ui.gd \
    tests/test_league_table_order.gd tests/test_league_sheets.gd \
    tests/test_league_nav_stack.gd tests/test_league_save.gd \
    tests/test_wiki_model.gd tests/test_wiki_render.gd tests/test_wiki_season.gd \
    tests/test_market_contracts.gd tests/test_market_windows.gd \
    tests/test_market_finance.gd tests/test_market_ffp.gd \
    tests/test_market_registration.gd tests/test_market_move.gd \
    tests/test_squad_list.gd tests/test_strongest_xi.gd \
    tests/test_youth_intake.gd tests/test_attr_view.gd tests/test_hud_layout.gd
334 passed
```

### The sandbox verb and the AI transcript

```
$ godot --headless --path . --script res://tools/market_sim.gd -- war
war: 3 bidders, state settled, fingerprint 2924338771
  open {"action":"opened","bidders":1,"state":"open"}
  join {"action":"joined","bidders":2,"state":"open"}
  join_two {"action":"joined","bidders":3,"state":"open"}
  raise {"state":"open"}
  withdraw {"state":"open"}
  resolve {"state":"signed"}
market_sim war: ok=true isolated=true
```

```
$ godot --headless --path . --script res://tools/market_sim.gd -- ai \
    --clubs 20 --days 60 --json
ok true, signed 5, wars 6, fingerprint 1693975347
```

### Lints

```
$ python3 tools/lint_arch.py            # arch-lint OK
$ python3 tools/lint_docs_words.py      # All 13 docs ≤ 500 words
$ python3 tools/lint_no_comments.py     # All 433 in-scope .gd files comment-free
$ python3 tools/lint_tools_hygiene.py   # All 89 tools/**/*.gd filenames clean
```

## Notes

- L0 delivered no code; its wiki push is the deliverable and is covered by
  [evidence/issue-614](evidence/issue-614).
- L5 opens no Design Record: DR-20261129-05 is accepted and immutable.
