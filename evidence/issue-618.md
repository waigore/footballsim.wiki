# Evidence — issue #618

- Issue: https://github.com/waigore/footballsim/issues/618
- PRs: https://github.com/waigore/footballsim/pull/645 (the phone scroll proof,
  this pass); https://github.com/waigore/footballsim/pull/626 (hub band, war
  sheet, god doors and encyclopedia blocks); https://github.com/waigore/footballsim/pull/642
  (wiki corrections).
- Parent: #613 (transfer bidding wars)
- Platform(s) exercised: headless desktop suites (Godot 4.7). The layout is the
  same page at both sizes: the phone case runs with `touch = true` at 360 x 640,
  the desktop case at 1600 x 900.

## Expected

From the issue:

- Open wars appear on the hub and open a war sheet.
- Settled wars stay readable on the hub for 7 days.
- God can force a winner or block for the window while open.
- A closed war shows both doors disabled with the reason and the opening date.
- Player and club encyclopedia blocks reflect live wars.
- Desktop and mobile parity; a six-bid war scrolls on a 360 dp phone.
- Wiki updated if rules change.

## Proof

### A full six-bid war on a 360 dp phone

`tests/test_market_ui.gd::test_a_six_bid_war_scrolls_on_a_phone_and_fits_on_desktop`
takes the registry's own cap — `MarketRules.count("war", "max_bidders", 6)`, which
is 6 — and lays out that many bids plus six timeline steps at `360 x 640` with
`touch = true`:

- every row (title, caption, bid, step, door) starts at x ≥ 0 and ends at
  x ≤ 360, so nothing runs off the phone;
- `LeagueBody.set_sheet` reports a positive `max_scroll()`, so the sheet scrolls
  instead of dropping rows;
- the `BLOCK WINDOW` door ends at y = 788 on a 640-tall phone, i.e. below the
  first screen (the body window is y = 58 to 640). Scanning to the bottom brings
  it to y = 600 to 640, and `LeagueBody.hit` at that point returns
  `god:blockwar:war:phone:1` — the door is pressable, not just painted;
- the same six-bid war at `1600 x 900` needs no scroll (`max_scroll() == 0`), so
  the desktop reading is the same page, not a second sheet.

### The rest of the level (shipped earlier)

- Hub band and doors: `test_live_interest_opens_the_war_and_god_doors` (LIVE
  INTEREST row is a `war:<id>` door, `LeagueMarketDoors.press` opens `MODE_WAR`,
  the view carries `can_act`, FORCE names the war and bid).
- Closed war: `test_the_war_sheet_lays_out_empty_and_live` — no FORCE row, BLOCK
  disabled, the closed note and `THE WAR IS CLOSED · OPENED <date>` line.
- Encyclopedia blocks: `WikiTeam.war_blocks` and `WikiPlayer` are covered in the
  same suite.

### Suites

```
$ gd-tools test tests/test_market_ui.gd
17 passed

$ gd-tools test tests/test_league_sheets.gd tests/test_league_touch_targets.gd
78 passed
```

### Lints and impact map

```
$ python3 tools/lint_no_comments.py     # All 458 in-scope .gd files comment-free
$ python3 tools/lint_arch.py            # arch-lint OK
$ python3 tools/lint_tools_hygiene.py   # All 91 tools/**/*.gd filenames clean
$ python3 tools/lint_docs_words.py      # All 14 docs ≤ 500 words
$ python3 tools/select_impacted_tests.py --check-complete
impact map complete (468 paths)
```

## Notes

- No production code changed: `LeagueWarSheet` lays the rows out and
  `LeagueBody` scrolls them. This pass pins that path with a test rather than
  assuming the body scrolls for free.
- Wiki follow-up done: [UX — Transfer hub](transfer-hub) now states that a full
  six-bid war scrolls on a phone and that a scrolled door stays pressable.
  [Transfers](transfers) already carries the war lifecycle and the god verbs,
  and [Market AI](market-ai) the kind names, from #626 and #642.
