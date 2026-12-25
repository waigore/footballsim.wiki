# Footballsim wiki

Sources of truth for product behavior. In-repo `docs/` stay short (pillars, rubric, process).

| Area | Role |
|------|------|
| [Simulation rules](simulation-rules) | Mechanics / outcomes SoT. Turkey is the twelfth nation, with a 1. Lig play-off ladder and a January Super Kupa ([DR-20261220-02](dr-20261220-02)). Italy runs a four-tier pyramid through Serie C (3×20) and Serie D (9×18, closed floor) ([DR-20261225-19](dr-20261225-19)); Scotland runs a four-tier pyramid through League One and League Two with the `scottish_lower_playoff` bracket ([DR-20261225-20](dr-20261225-20)); Switzerland joins with the Swiss Super League 33+5 split, Challenge League, two-leg Barrage, 64-club Swiss Cup and FC Vaduz cross-border rules ([DR-20261225-21](dr-20261225-21)). Continental play: [UEFA](uefa), [CONMEBOL](conmebol) and [AFC Continental Competitions](afc) — ACL Elite and ACL Two in East and West zones ([DR-20261223-02](dr-20261223-02)) |
| [AI](ai) | Non-player systems (cite rules; do not redefine them) |
| [UX](ux) | Screens, flows, control behavior SoT |
| [Design Records](design-records) | Accepted design decisions |
| [UI architecture](dr-20261128-37) | Controls-first chrome, reactive bus, one Theme, canvas budget |
| [Sim architecture](dr-20261128-39) | Sim package map, one-way dependency DAG, the season bridge |
| [Data access architecture](dr-20261209-03) | UI data doors, runtime SQL-loop ban, cold-open query ceilings |
| [Design Changelog](design-changelog) | Newest-first digest of records |
| [Evidence](Evidence) | Issue proof (screenshots, logs) |
| [Profiling](profiling) | Hot CPU profiling playbook: scenarios, Perfetto/Tracy recipes, before/after loop |

**Same-change rule:** behavior, rules, or player-facing UX changes update the matching wiki pages with the code.
