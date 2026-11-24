# Match

Single-fixture continuous-time match simulator. Not a discrete score resolver; no season/calendar fixture engine.

Established by [DR-20261122-02](dr-20261122-02). Related: [Open play](open-play), [Restarts](restarts), [Substitutions](substitutions), [Match AI](match-ai), [Poisson outcome model](poisson-model).

## Scope (playable slice)

| In | Out |
|----|-----|
| 90' + stoppage in **both** halves; HT/FT | Extra time, shootouts, VAR |
| 22 agents + benches; Laws-style restarts | Player-controlled players; user tactics/XI |
| [Injuries](injuries), [handball](handball), [added time](added-time) | Weather |
| Seeded RNG; FC26 attrs; live [tactics](tactics) board | Multi-fixture calendar |
| Real managers making in-match tactics/sub decisions | Player-controlled tactics/XI |
| Six formation shapes; home advantage; kit clash | |
| Named [official](officiating) on the pitch (presentation only) | Referee bias in outcomes |

## Construction

`MatchEngine.new(seed, home_id, away_id)`:

1. Seeds RNG; loads both clubs (default `MUN`/`MCI`); assigns kits.
2. Builds starters from team data and slots them in the club formation.
3. Creates `MatchManager` (the dugout: identity profile + live [tactics](tactics) board) and `MatchAI` (the pitch brain); calls `setup_kickoff` (random kicking side).
4. `start()` is a no-op — kick-off already armed.

Caller advances with `tick()` every step. On `half_time`, caller must invoke `begin_second_half()`.

## Timing

| Item | Value |
|------|-------|
| Step | `DT = 1/60` s of match clock per `tick()` |
| Half 1 end | `clock >= 2700 + added[0]` |
| Half 2 end | `clock >= 5400 + added[1]` |
| Display | `45:00 +mm:ss` / `90:00 +mm:ss` once into added time |

**Stoppage (current):** both halves earn their own added time ([Added time](added-time)). The board goes up at 45:00 and `added[0]` is written then; `added[1]` is set in `begin_second_half()` and the tally resets at half time:

- `added[0] = 20 + U(0,50) + min(100, stoppages * 4)` seconds
- `added[1] = 90 + U(0,90) + min(120, stoppages * 8)` seconds

`stoppage_events` increments on goals, cards, and several restart kinds (throw-in, corner, free kick, penalty).

## Phases

| Phase | Behavior |
|-------|----------|
| `restart` | Dead ball; AI shapes; restart wait/execute → `play` |
| `play` | Manager poll → AI → move → ball physics → interactions → rules → possession → trails → emergency keeper |
| `goal` | Celebrate ~3.4s, then kick-off for conceding side |
| `half_time` | `tick()` returns until `begin_second_half()` |
| `full_time` | `finished = true`; no further ticks |

`begin_second_half()` swaps ends (`dir *= -1`), tops stamina (+0.06), other team kicks off.

## Home advantage

Default `home_advantage = 0.05`. Home factor `1+ha`; away `1-0.5*ha` on pass/shot σ. Tackle chance ± ~0.02; stamina drain 0.96 home / 1.02 away.

## Determinism

Same seed + same clubs + identical `tick` / `begin_second_half` sequence → same match. Manager decisions draw only from the match RNG, so the same seed reproduces the same tactics changes and changes from the bench. Snapshots store `rng.state`, both boards and the manager counters (`to_dict` / `from_dict`) for highlight rewind. Live commentary variants are deterministic (no RNG) so the HUD does not perturb the sim.

## Managers

Each side is managed by its real named manager ([AI](ai), [Match AI](match-ai)) with an identity profile that biases urgency, risk and preferred levers. Managers change the live [tactics](tactics) board at most three times a game and choose [substitutions](substitutions) inside IFAB limits; the viewer never controls them. All decisions are event-driven (goals, cards, injuries, stoppages, half-time) with a slow fatigue/momentum poll, never per-tick work.

## Outputs

| Output | Notes |
|--------|-------|
| Score | `score[0/1]` |
| Events | Typed log + `event_fired` (goal, shot, save, block, **woodwork**, foul, card, restarts, `tactics`, `substitution`, …) |
| Team stats | Possession time, shots, OT, goals, xG, passes, tackles, **interceptions**, fouls, corners, offsides, saves, cards, big chances, **woodwork**, … |
| Player stats | Passes/shots/goals/assists/tackles/**interceptions**/fouls/saves/touches/distance/involvements, **rating** |
| Goal sheet | `goal_sheet`: every goal in order — side, minute, scorer, own goal — written where the goal is scored, so a summary never reads it back from the (lossy) event log ([DR-20261125-04](dr-20261125-04)) |
| Summary / snapshots | `summary()` (score, half, clock, possession, stats, **momentum**), `to_dict`/`from_dict` |

Every reading above is written by the engine; `xt_gain` is withdrawn because no
rule defined a threat surface for it. What each reading means and the numbers
behind it: [DR-20261125-01](dr-20261125-01).

## Pitch constants

L=105, W=68, GOAL_W=7.32, GOAL_H=2.44, BOX_D=16.5, PEN_D=11, center (52.5, 34).
