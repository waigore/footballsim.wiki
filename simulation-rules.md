# Simulation rules

Mechanics and outcomes source of truth (P2). Undocumented house rules ≠ done.

## Domains

| Domain | Page | Status |
|--------|------|--------|
| Match lifecycle | [Match](match) | playable — code-faithful ([DR-20261122-02](dr-20261122-02)) |
| Open play | [Open play](open-play) | playable — chance xG, on target and residual threat defined there ([DR-20261127-08](dr-20261127-08)) |
| Restarts | [Restarts](restarts) | playable |
| Live tactics | [Live tactics](tactics) | playable ([DR-20261122-05](dr-20261122-05)) |
| Substitutions | [Substitutions](substitutions) | playable |
| Added time | [Added time](added-time) | playable ([DR-20261122-03](dr-20261122-03)) |
| Injuries | [Injuries](injuries) | playable ([DR-20261122-03](dr-20261122-03), season carryover [DR-20261125-14](dr-20261125-13)) |
| Suspensions | [Suspensions](suspensions) | playable ([DR-20261125-14](dr-20261125-14), competition-scoped [DR-20261128-34](dr-20261128-34)) |
| Handball | [Handball](handball) | playable ([DR-20261122-03](dr-20261122-03), box booking + mark [DR-20261201-05](dr-20261201-05)) |
| Officiating | [Officiating](officiating) | playable ([DR-20261122-03](dr-20261122-03)) |
| Outcome model | [Poisson outcome model](poisson-model) | playable ([DR-20261122-04](dr-20261122-04)) |
| Season (god-mode league) | [Season](season) | playable ([DR-20261124-01](dr-20261124-01)); Turkey is the twelfth nation, with a 1. Lig play-off ladder and a January Super Kupa ([DR-20261220-02](dr-20261220-02)); Czechia is the fourteenth nation ([DR-20261217-04](dr-20261217-04)); Austria is the fifteenth nation, with a full-points 6/6 split and a Conference League play-off ([DR-20261221-02](dr-20261221-02)); Poland is the sixteenth nation ([DR-20261221-01](dr-20261221-01)); Norway is the seventeenth, on a calendar-year league cycle ([DR-20261219-01](dr-20261219-01)); Denmark joins with full-points 6/6 splits in the 3F Superliga and Betinia Liga, a dynamic European play-off and the DBU Pokalen ([DR-20261223-01](dr-20261223-01)); Sweden joins with Allsvenskan and Superettan on a shared calendar-year cycle, a two-stage play-off and Svenska Cupen ([DR-20261223-03](dr-20261223-03)); Australia is the eighteenth nation, with a closed 12-club A-League Men, a live May–June Finals Series with separate Premiers and Champions, its own July–June cycle and an A$3.0m salary cap ([DR-20261222-03](dr-20261222-03)); Italy runs a four-tier pyramid through Serie C (3×20) and Serie D (9×18, closed floor), with a 12-club Serie C promotion play-off, six play-outs and the Serie A U23 filial law ([DR-20261225-19](dr-20261225-19)); Scotland runs a four-tier pyramid through League One and League Two, with an open Championship floor and the `scottish_lower_playoff` cross-tier bracket ([DR-20261225-20](dr-20261225-20)); Switzerland joins with the 12-club Swiss Super League (`SSL`, 33+5 full-points split), the 10-club Swiss Challenge League (`SCL`, closed floor), the two-leg Barrage and FC Vaduz's cross-border rules ([DR-20261225-21](dr-20261225-21)) |
| Player attributes | [Player attributes](player-attributes) | specified — sub-stats derive the face bars and overall ([DR-20261128-20](dr-20261128-20)) |
| UEFA club competitions | [UEFA club competitions](uefa) | playable — UCL, UEL, UECL ([DR-20261128-15](dr-20261128-15)); live Swiss rank-17 access and FC Vaduz's `LIE` `CUP_ONLY` slot ([DR-20261225-21](dr-20261225-21)) |
| CONMEBOL club competitions | [CONMEBOL club competitions](conmebol) | specified — Libertadores, Sudamericana, Recopa, the 2026 field and stubs ([DR-20261204-01](dr-20261204-01)) |
| AFC club competitions | [AFC Continental Competitions](afc) | specified — ACL Elite and ACL Two in East and West zones, the fixed 2026/27 access table, live places from Japan, South Korea and Australia (no New Zealand clubs), multi-cycle qualification at a 1 August draw, Asian prize money, no foreign-player cap ([DR-20261223-02](dr-20261223-02)) |
| Domestic cups and supercups | [Domestic cups and supercups](domestic-cups) | playable — FA Cup, Carabao Cup, Community Shield, Copa del Rey, Supercopa, DFB-Pokal, DFL-Supercup, Türkiye Kupası, Süper Kupa, Greek Football Cup, Greek Super Cup, MOL Cup (no Czech Super Cup), ÖFB-Cup (no Austrian Supercup), NM Cupen (no Norwegian Super Cup), DBU Pokalen (no Danish Super Cup), Svenska Cupen (no Swedish Super Cup), Puchar Polski, Superpuchar Polski, Australia Cup (32 clubs, no New Zealand clubs, neutral final at AAMI Park; no Australian Super Cup) ([DR-20261128-17](dr-20261128-17), [DR-20261220-02](dr-20261220-02), [DR-20261217-03](dr-20261217-03), [DR-20261217-04](dr-20261217-04), [DR-20261219-01](dr-20261219-01), [DR-20261221-01](dr-20261221-01), [DR-20261221-02](dr-20261221-02), [DR-20261223-01](dr-20261223-01), [DR-20261223-03](dr-20261223-03), [DR-20261222-03](dr-20261222-03)); the Coppa Italia keeps a 44-club field with a live Serie C preliminary pool ([DR-20261225-19](dr-20261225-19)); Switzerland ships the Swiss Cup (64 clubs, neutral Wankdorf final, no Super Cup) ([DR-20261225-21](dr-20261225-21)) |
| Transfers | [Transfers](transfers) | specified — three records with the war and bid span, the deal lifecycle and bidding wars, loans, clauses, clearance and the god verbs ([DR-20261128-23](dr-20261128-23), [DR-20261128-27](dr-20261128-27), [DR-20261128-28](dr-20261128-28), [DR-20261129-05](dr-20261129-05)) |
| Managerial jobs | [Managerial jobs](manager-jobs) | playable — first-class managers, exits, vacancy and caretaker, search, retirement, the career ledger and the god verbs ([DR-20261203-06](dr-20261203-06), [DR-20261203-07](dr-20261203-07)) |
| Finances | [Finances](finances) | specified — one pound unit and three displays, the ledger, domestic FFP ([DR-20261128-24](dr-20261128-24), [DR-20261128-29](dr-20261128-29)) |
| Multi-season | [Multi-season](multi-season) | specified — season-scoped schema and one ordered rollover ([DR-20261128-30](dr-20261128-30)) |
| Registration and associations | [Registration and associations](registration) | specified — windows, per-competition lists, homegrown, permits ([DR-20261128-23](dr-20261128-23)) |
| Market AI | [Market AI](market-ai) | specified — valuation, shortlists, activity, determinism ([DR-20261128-31](dr-20261128-31)) |
| Player development | [Player development](player-development) | playable — monthly per-stat curves, club grades, academy staging, promotion and graduation ([DR-20261208-07](dr-20261208-07)) |
| Youth intake | [Youth intake](youth-intake) | specified — academy intake, promotion, retirement ([DR-20261208-07](dr-20261208-07)) |
| Custom clubs | [Custom clubs](custom-clubs) | in progress — file format, store, stature defaults and squad generator; list/editor screens and New League placement follow ([DR-20261222-04](dr-20261222-04)) |
| Custom competitions | [Custom competitions](Custom-Competitions) | file format, validation, templates and profile store ([DR-20261224-01](dr-20261224-01)); installed competitions run from their rules: pyramid links, direct swaps, splits, promedio, zones and cup entrant sources ([DR-20261224-02](dr-20261224-02)); New League selection, placement hiding, load checks and pyramid rollover ([Choosing in New League](Custom-Competitions#choosing-in-new-league)) |
| Feeder structures | [Feeder structures](feeder-structures) | playable — club links, seeded networks, retainers, first option, linked loans, god forge/edit/end, Club Page NETWORK and Market hub PIPELINES ([DR-20261222-06](dr-20261222-06)); prospect scouting, development loans, buy-and-loan-back, default sell-on and residency passports ([DR-20261223-04](dr-20261223-04)) |

## Conventions

- One domain per page; cite from UX/AI instead of duplicating outcomes.
- Mark deferred / out-of-scope explicitly when a domain is not in the playable slice.
- Behavior changes update the relevant page in the same change.
