# Evidence — issue #2252 (container)

- Issue: https://github.com/waigore/footballsim/issues/2252
- Theme: South American leagues and European feeder structures
- Platform(s) exercised: Desktop (headless Godot 4.7.2 for sim runs); the same views use the shared phone layouts

## Expected
Players can switch on South American leagues in New Season and watch CONMEBOL competitions rebuild each season with prize money. They can manage European–South American feeder networks from the Club Page NETWORK view and the Market hub PIPELINES lane, and watch prospect pipelines (development loans, buy-and-loan-back, sell-on, EU residency) play out on the deal and player sheets.

## Sub-issues

| Sub-issue | Status | Merged PRs | Design Record | Evidence |
|-----------|--------|------------|---------------|----------|
| #2253 CONMEBOL foundations: dynamic access, prize money, calendar windows, youth talent | resolved, closed | #2263, #2318 | [DR-20261222-02](dr-20261222-02) | [evidence/issue-2253](issue-2253) |
| #2254 Colombia, Uruguay, Ecuador and Chile pyramids and cups | resolved, closed | #2280, #2327, #2334 | [DR-20261222-05](dr-20261222-05) | [evidence/issue-2254](issue-2254) |
| #2255 Club feeder links, multi-club networks, pipeline management | resolved | #2297, #2391, #2390 | [DR-20261222-06](dr-20261222-06) | [evidence/issue-2255](issue-2255) |
| #2256 Prospect scouting, development loans, buy-and-loan-back, residency | resolved | #2392 (with #2399–#2403) | [DR-20261223-04](dr-20261223-04) | [evidence/issue-2256](issue-2256) |

## Proof
- Each sub-issue page holds its own stills, logs and formal-check output.
- Formal checks across the theme: the CONMEBOL access constraints (#2253) and the feeder-network domain `C-FEED-01` to `C-FEED-06` (#2255, #2256). Each has a registry with a matching prose mirror, a Tier A oracle (the feeder domain runs at every rollover), a Tier B seeded fuzz, and Tier C Alloy where agreed. `python3 tools/constraints/check.py --all --check` reports 37 registries and 406 facts with 0 pending.
- Wiki across the theme: Design Records and Design Changelog (four records), Season, Domestic cups and supercups, CONMEBOL club competitions, Feeder structures, Feeder network constraints, Transfers, Market AI, Registration, Finances, Market constraints, Constraints registry and Simulation rules.
