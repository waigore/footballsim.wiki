# Match

Single-fixture continuous-time match simulator. Not a discrete score resolver; no season/calendar fixture engine.

Established by [DR-20261122-02](dr-20261122-02). Related: [Open play](open-play), [Restarts](restarts), [Substitutions](substitutions), [Match AI](match-ai), [Poisson outcome model](poisson-model).

## Scope (playable slice)

| In | Out |
|----|-----|
| 90' + stoppage in **both** halves; HT/FT; extra time and shootouts when a winner is required ([DR-20261126-12](dr-20261126-12)) | VAR |
| 22 agents + benches; Laws-style restarts | Player-controlled players; user tactics/XI |
| [Injuries](injuries), [handball](handball), [added time](added-time), [weather](poisson-model) | Player-controlled players |
| Seeded RNG; FC26 attrs; live [tactics](tactics) board | Multi-fixture calendar |
| Real managers making in-match tactics/sub decisions | Player-controlled tactics/XI |
| Six formation shapes; home advantage; kit clash | |
| Named [official](officiating) on the pitch (presentation only) | Referee bias in outcomes |

## Construction

`MatchEngine.new(seed, home_id, away_id, narrator, bench_rules)`:

1. Seeds RNG; loads both clubs (default `MUN`/`MCI`); assigns kits. `bench_rules` is the competition bundle from `MatchBenchRules` (named bench, changes, stoppages, extra-time grants); empty uses five changes and three stoppages.
2. Builds starters from team data, seats each man in his own shirt's slot of the club formation — saved starter rows carry their `1..N` row order as the shirt, the nominated keeper holds shirt `1`, and a short side of seven to ten fills shirts `1..N` contiguously with trailing slots empty ([Seating by shirt](tactics#seating-by-shirt), [DR-20261220-01](dr-20261220-01)).
3. Creates `MatchManager` (the dugout: identity profile + live [tactics](tactics) board) and `MatchAI` (the pitch brain); calls `setup_kickoff` (random kicking side).
4. `start()` is a no-op — kick-off already armed.

Caller advances with `tick()` every step. On `half_time`, caller must invoke `begin_second_half()`; on `et_break` (after 90 or after the first extra-time period), it invokes `resume_after_break()`. A competition that cannot end level sets `requires_winner = true` before kick-off.

## Timing

| Item | Value |
|------|-------|
| Step | `DT = 1/60` s of match clock per `tick()` |
| Half 1 end | `clock >= 2700 + added[0]` |
| Half 2 end | `clock >= 5400 + added[1]` |
| Extra time | two 15-minute periods, `5400–6300` and `6300–7200`, each with its own added time |
| Shootout | clock frozen at 7200; one kick every 3 s until decided |
| Display | `45:00 +mm:ss` / `90:00 +mm:ss` once into added time; `91:00–105:00` and `106:00–120:00` in extra time; `PENALTIES` during a shootout |

**The limit is a floor, not a wall.** A period cannot end while a penalty awarded
in it is pending or live. The whistle waits for the kick, the clock may read past
the limit, and the posted added-time board is unchanged by the wait. After the
kick the period ends on the strict end-of-period completion rule ([Restarts](restarts),
[DR-20261201-08](dr-20261201-08)); only penalties extend a period. Proved by
[Match clock constraints](match-clock-constraints) (`C-CLOCK-01..04`).

**Stoppage:** every period earns its own added time, and the post-2022 stoppage catalog and tally resets live on [Added time](added-time) ([DR-20261201-07](dr-20261201-07)); Match only cites them. The ninety's stoppage tally does not carry into extra time.

`stoppage_events` counts only the catalog credits — goals, injuries, cards, substitutions and significant restart delays (a held dead ball reaching 2.4 s before the half's board is posted) — and routine restarts never move it. The catalog and one-credit rule are on [Added time](added-time).

An out ball keeps its velocity for up to 3.0 m past the crossed line (or until it nearly stops) before the restart is set; the clock runs through the coast and the set-up, and changing ends moves corners and goal kicks with the defending end ([Restarts](restarts), [DR-20261205-02](dr-20261205-02)).

Offside is refereed only in `play`, and its whistle is an **indirect** free kick
to the defence ([Open play](open-play), [DR-20261201-03](dr-20261201-03)). The
auto resolver carries no stream of play, so it holds no offside detail.

## Weather and conditions

`MatchBenchRules.for_fixture` carries one `conditions` value on the bundle,
derived by `FixtureConditions.of(save seed, fixture id, kickoff)` and merged with
the neutral flatten, so the watched engine prices the same weather and side
multipliers as the [Poisson model](poisson-model) ([DR-20261203-02](dr-20261203-02)).
`_calibrate_finishing` applies the weather, side and total factor to each side's
`xg_form`; one physical carrier per rung rides alongside it:

| Condition | λ | Live carrier |
|-----------|---|--------------|
| clear | 1.00 | none |
| cloudy | 0.99 | the multiplier only |
| rain | 0.94 | pass σ ×1.06; keeper parry chance up |
| wind | 0.91 | pass and shot σ ×1.10; lofted pass scatter up |
| snow | 0.84 | pass σ ×1.10; player speed ×0.96 |

An empty bundle is a sandbox match at clear 1.0.

## Phases

| Phase | Behavior |
|-------|----------|
| `restart` | Dead ball; AI shapes; restart wait/execute → `play` |
| `play` | Manager poll → AI → move → ball physics → interactions → rules → possession → trails → emergency keeper |
| dead ball | At `restart`, `goal`, a break or a shootout the engine fills an empty keeper slot: a bench keeper (one change, no window) or a stand-in by the published order (free) |
| `goal` | Celebrate ~3.4s with the ball kept on the turf inside the conceding goal's net (2.1 m deep, 0.35 m inset), rebounding softly off the back and side netting; then kick-off for conceding side |
| `half_time` | `tick()` returns until `begin_second_half()` |
| `et_break` | After 90 or after the first extra-time period; `tick()` returns until `resume_after_break()`. Both breaks are free dugout moments: the manager may change without spending a stoppage |
| `shootout` | Clock frozen; a kick every 3 s, best of five then sudden death, until one side cannot be caught |
| `full_time` | `finished = true`; no further ticks |

`begin_second_half()` swaps ends (`dir *= -1`), other team kicks off. Extra time swaps ends at each period. Stamina is topped up at the breaks — see [Stamina](#stamina).

## Stamina

One condition number per player, spent by what the body does, carried between fixtures, and readable on screen ([DR-20261203-05](dr-20261203-05)); the named invariants are on [Stamina constraints](stamina-constraints) (`C-STAM-01..08`).

- **Fitness rating.** Condition is read from a player's own `STA` sub-stat, scaled `STA/100` into `[0, 1]`; `PHY/100` is the fallback when `STA` is absent.
- **Start.** Every player — XI and bench — begins each fixture at his own carried condition clamped to `[0.25, 1.0]`. A substitute enters at his own carried condition, not 1.0; a player with no saved row starts at 1.0.
- **Drain.** Each tick drains `0.00001 + intensity² × 0.00033` per second, where intensity is actual speed over the body's own top speed, times the body's fitness factor `1.30 − STA/100 × 0.50`, times the venue factor 0.96 home / 1.02 away / 1.00 neutral. Stamina never falls below 0.25 inside a match.
- **Recovery.** Only three refills: the half-time break tops every body +0.06 (capped at 1.0), each extra-time break +0.03, and a substitute enters at his own carried condition.
- **What reads it — exactly three things.** Movement speed cap and acceleration scale by `0.70 + 0.30 × stamina`; the fatigue-injury roll ([Injuries](injuries)) picks the most fatigued outfield player, distance-to-slot a tie-break only, and reads `0.25 + 0.55 × (1 − stamina)`; the dugout ([Match AI](match-ai), [Substitutions](substitutions)) scores who comes off by need (`1 − stamina` plus the chasing and booked nudges) and who comes on by condition-adjusted overall (`overall − (1 − condition) × 30`, heavy penalty below 0.40).
- **Carry-over.** A `player_condition(player_id, condition, updated_on)` row holds condition between matches; an absent row reads 1.0. The watch path writes each player's final stamina; the auto path uses the same law at one assumed exertion; a calendar day recovers +0.10 (capped at 1.0); the season boundary resets to 1.0 ([Season](season)).
- **Selection.** `StrongestXI` scores `ovr − (1 − condition) × 30`, and a body below 0.40 only starts when the side cannot field eleven.

**Floor of seven:** a side needs at least seven players able to take the field, the keeper slot counted, both at kick-off and after every removal. A side with 7–10 bodies kicks off short; below seven it forfeits 0–3, or two short sides is a 0–0 void with no points. If a side falls below seven mid-match the referee ends it at once, awards 3–0 to the side still at seven (or keeps a live lead already above 3–0), and plays no extra time or shootout ([DR-20261201-11](dr-20261201-11)).

**Extra time:** a level tie that must be won plays two 15-minute periods. When it begins the engine grants the competition's own extra change and/or stoppage ([Substitutions](substitutions)); unused changes and stoppages carry in. A goal in extra time settles it; level after 120 goes to penalties.

## Kicks from the penalty mark

Settled by [DR-20261126-12](dr-20261126-12) — stated here so Simulation rules carry the law, not only the record:

- Best of five, then sudden death; kicks alternate.
- **Best takers first** (outfielders sorted by shooting and overall).
- **Outfield players only** until none remain; the **keeper is a last resort**.
- Each taker on a side takes once before anyone takes twice. A side short of
  eligible takers takes no extra kick: both sides take the same number of kicks,
  and the round-by-round comparison starts from the shorter list.
- A kick that finds the net is **not a goal** in player or team stats. `score` stays the 120-minute score; `shootout_score` / `shootout` / `winner` carry the pens.
- The engine and the season's auto resolver share this one law (`ShootoutLaw`), so an auto tie and a watched tie between the same clubs settle the same way ([DR-20261130-02](dr-20261130-02)).

A round's own rule decides when the shootout happens: a round that goes straight
to penalties takes them at full time with no extra period, a round that allows
extra time plays it first, and a first leg of a two-legged tie plays neither. A
watched leg takes its decider on the pitch and the engine owns that result; the
Season draws no decider again for a leg the player played.

## Kits

Home always wears its primary home kit. An away side with configured away kits
tries **Away 1 → Away 2 → Away 3 → Home** and wears the first shirt that does not
clash with the home shirt; a kit object carries shirt colour, shorts colour and a
pattern. If every configured kit and Home clash, the existing automatic
change-kit ladder applies. Seeded clubs and clubs with no configured away kits
keep the original behaviour (Home unless it clashes, then the ladder)
([DR-20261225-13](dr-20261225-13)).

## Home advantage

Default `home_advantage = 0.05`. Home factor `1+ha`; away `1-0.5*ha` on pass/shot σ. Tackle chance ± ~0.02; stamina drain 0.96 home / 1.02 away.

## Determinism

Same seed + same clubs + identical `tick` / `begin_second_half` / `resume_after_break` sequence → same match. Manager decisions draw only from the match RNG, so the same seed reproduces the same tactics changes and changes from the bench; extra-time goals and every shootout kick do too. Snapshots store `rng.state`, both boards, the manager counters and the decider state (`to_dict` / `from_dict`), and the broadcast's snapshot ring uses them to cut a goal's report clip; a live rewind does not restore one and carry on — it plays the recorded frames back and then returns to the real match state ([DR-20261127-07](dr-20261127-07)). Each narrated event's commentary `pick` is drawn from the match RNG before the
narrator is called, so the same seed reproduces the same commentary; the
season-aware narrative layer adds no RNG draws of its own. Attaching or omitting
the pre-loaded Match Narrative Context therefore leaves the event stream (apart
from commentary text), goal sheet, stats, score and final `rng.state`
bit-identical.

## Managers

Each side is managed by its real named manager ([AI](ai), [Match AI](match-ai)) with an identity profile that biases urgency, risk and preferred levers. Managers change the live [tactics](tactics) board at most three times a game and choose [substitutions](substitutions) inside IFAB limits; the viewer never controls them. All decisions are event-driven (goals, red cards, injuries, stoppages, half-time and the extra-time break) with a 120-second poll that reads **clock, score margin and active outfielder average stamina** only — never momentum ([DR-20261125-01](dr-20261125-01), [DR-20261214-01](dr-20261214-01)). Yellow cards bias substitution priority; they never move the tactics board. Momentum stays a broadcast and summary reading.

## Outputs

| Output | Notes |
|--------|-------|
| Score | `score[0/1]`; `shootout_score[0/1]` when penalties decided the tie |
| Events | Typed log + `event_fired` (goal, shot, save, block, **woodwork**, foul, card, restarts, `tactics`, `substitution`, …); a foul card follows the [Open play](open-play) last-man geometry — a straight red outside the box, a yellow or second-yellow red and a penalty inside it |
| Team stats | Possession time, shots, OT, goals, xG, passes, tackles, **interceptions**, fouls, corners, offsides, saves, cards, big chances, **woodwork**, … |
| Player stats | Passes/shots/goals/assists/tackles/**interceptions**/**dispossessions**/fouls/saves/touches/distance/involvements, **rating** |
| Goal sheet | `goal_sheet`: every goal in order — side, minute, scorer, own goal — written where the goal is scored, so a summary never reads it back from the (lossy) event log ([DR-20261125-04](dr-20261125-04)). The scorer is the plain name; the sheet carries the own-goal and penalty flags, and ` (OG)` / `(PEN)` are appended only where the flag is shown ([DR-20261203-13](dr-20261203-13)) |
| Summary / snapshots | `summary()` (score, half, clock, possession, stats, **momentum**), `to_dict`/`from_dict` |

Every reading above is written by the engine; `xt_gain` is withdrawn because no
rule defined a threat surface for it. What each reading means and the numbers
behind it: [DR-20261125-01](dr-20261125-01).

## Debug trace (debug builds only)

Debug builds can record every simulated action (passes, claims, dribbles,
tackles, shots, saves, runs, press switches, keeper dives, restarts and every
match event) and 10 Hz ball, referee and player positions while a match plays.
Recording never changes the match: the same seed gives the same result with it
on or off ([Match trace constraints](match-trace-constraints),
[DR-20261221-03](dr-20261221-03)). How to turn it on and read it:
`docs/debug-mode.md` in the game repo.

## Pitch constants

L=105, W=68, GOAL_W=7.32, GOAL_H=2.44, GOAL_D=2.1, BOX_D=16.5, PEN_D=11, center (52.5, 34).
The match engine and the pitch renderer read the same `GOAL_D`, so the drawn
net and the simulated net never drift apart ([DR-20261219-05](dr-20261219-05)).
