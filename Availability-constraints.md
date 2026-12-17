# Availability constraints

The availability domain's named invariants: suspensions, injuries, the OUT list,
the season boundary, and where a ban is served after the club or player leaves
the competition. This page is the prose source of truth. The machine view
is `data/availability_constraints.json`, and the repo mirrors this page at
`data/availability_constraints.md`, so both move in the same change. The checker
`python tools/check_availability_constraints.py --check --print-summary` fails
when an ID is on one side and not the other, when an ID repeats, when an entry
has neither tiers nor a deferral, or when a tier is not A, B or C.

The domain owns the availability facts other domains read, and cites the
rollover order rather than restating it. A ban is scoped to one competition
(`C-AVAIL-01`); an injury is body-wide and no fixture fields an OUT body in the XI,
named bench, or a friendly (`C-AVAIL-02`); the briefing's OUT list is
the rows that apply (`C-AVAIL-03`); AUTO and WATCH settle through one function
(`C-AVAIL-04`); and the season boundary is `C-AVAIL-05`, which cites
`C-ROLL-02` from [Rollover constraints](rollover-constraints). The house yellow
table adds two more: only a domestic league thresholds on yellows
(`C-AVAIL-06`), and each league clamps those cut-offs to its own length
(`C-AVAIL-07`). A ban follows the man: when the competition leaves him it is
re-scoped once rather than stranded (`C-AVAIL-08`), it keeps its booked count and
a competitive forfeit or void serves one match for both sides (`C-AVAIL-09`),
the printed BAN line always names a competition the pitch enforces and no
fixture fields an OUT body (`C-AVAIL-10`), and an accumulation ban stays in its association while
a red or second-yellow ban may cross one (`C-AVAIL-11`). Every calendar advance
heals each open injury by the elapsed days times its recovery rate, including a
tick that crosses the season boundary (`C-AVAIL-12`), and its return date always
follows the live days left, with the player available again once that date is
reached (`C-AVAIL-13`). One fixture stores at most one injury row per player,
its drawn days sit inside the drawn grade, and the same fixture seed and player
identity rebuild the same injury (`C-AVAIL-14`).

## The predicates

Tiers name the proof that owns the predicate:

| Tier | Proof | Runs |
|------|-------|------|
| A | Runtime oracle, check only | sandbox and tests now; debug builds assert |
| B | Seeded property fuzz | CI tier 2, never the merge gate |
| C | Alloy model at `tools/formal/availability/` | CI tier 2, never the merge gate |

| ID | Meaning | Tiers |
|----|---------|-------|
| C-AVAIL-01 | A suspension is competition-scoped: it makes the player unavailable only for the competition it names, and only a fixture in that competition serves it. | A, B, C |
| C-AVAIL-02 | An injury is body-wide: an injured player is unavailable in every competition, and no fixture fields an OUT body in the XI, the named bench, or a friendly. | A, B, C |
| C-AVAIL-03 | The OUT list equals the rows that apply: every applicable injury or competition ban appears once, and nothing else is listed. | A, B |
| C-AVAIL-04 | AUTO and WATCH settle the same event set through one settle function, so the same well-formed absence rows result. | A |
| C-AVAIL-05 | After a season boundary, suspension rows survive with their matches left, injury rows survive with their remaining days, and league_discipline is empty. | A, B, C |
| C-AVAIL-06 | Only a domestic league applies the yellow accumulation table: a yellow-total ban is booked in a domestic league, never in a domestic cup, supercup or UEFA competition. | A, B, C |
| C-AVAIL-07 | Every domestic league reads the house yellow cut-offs against its own length: the fifteen-card cut-off is that league's last scheduled matchday, and no earlier cut-off passes it. | A, B, C |
| C-AVAIL-08 | No stranded ban: every pending suspension row names a competition the player's club plays, or is due to lapse at the next boundary; no row survives a boundary that no fixture can serve. | A, B, C |
| C-AVAIL-09 | A ban is served exactly as booked: each booked match decrements once, a re-scope neither duplicates the row nor resets the count, and a competitive forfeit or void decrements pending bans in that competition by one for both sides while a friendly serves none. | A, B, C |
| C-AVAIL-10 | Print matches the pitch: a BAN line names a competition the player is unavailable for, and no fixture (XI, named bench, or friendly) fields an OUT body for that competition or injured. | A, B, C |
| C-AVAIL-11 | An accumulation ban stays in its association; a red or second-yellow ban may cross one. | A, B, C |
| C-AVAIL-12 | Every calendar advance heals each open injury by the elapsed days times its recovery rate, including a tick whose span crosses a season boundary, and deletes a row whose remaining days reach zero in that same tick. | A, B, C |
| C-AVAIL-13 | An injury's live return date is the save date plus its remaining days, and the player is available again once a heal tick reaches that return date. | A, B, C |
| C-AVAIL-14 | At most one injury row is stored per player per fixture, its drawn days sit inside the drawn grade's range, and the same fixture seed and player identity draw the same injury. | A, B, C |

## The house yellow table

Every domestic league in the save shares one table of card counts and ban
lengths: five yellows ban one match, ten ban two, fifteen ban three; a straight
red or a second yellow bans one. What changes per league is the cut-off the cards
must reach. Matchday 19 and matchday 32 stay absolute where the league runs that
long, clamped to the earlier of the stated matchday and the league's last
scheduled matchday. The fifteen-card step has no fixed matchday: its cut-off
**is** that league's last scheduled matchday, so a Championship player who
reaches fifteen on matchday 40 still pays, and a Bundesliga season never
pretends matchday 38 exists. Cups and Europe keep only the red and second-yellow
bans and never threshold on an ordinary yellow count ([DR-20261129-12](dr-20261129-12)).

## The silent drift this domain fixes

Ban and injury rules live in `SeasonAvailability` and both settle paths. The
wiki tables and the dual settle can drift, so the player sees a wrong OUT list or
a ban that never serves. The oracle recomputes the visible set from the raw
`league_absence` rows and compares it with `SeasonAvailability.unavailable` and
`SeasonAvailability.absences`; the boundary scope reads the committed tables
after `SeasonArchive.clear_live`.

Two named exceptions are not breaches. A suspension names exactly one
competition, so it never empties another competition's XI. An injury has no
competition of its own, so it empties every XI. The boundary keeps suspension
rows (with their `matches_left`) and open injury rows (with their `days_left`)
and removes every
`league_discipline` row.

## Tier A: the runtime oracle

`scripts/sim/league/availability_constraints.gd` scopes: `ban`, `injury`, `out`,
`settle`, `boundary`, `heal`, `yellow`, `rehome`, `injury_row` and `forfeit`. It is check only: it writes
no absence row. With `audit_enabled` it runs from `after_settle`,
`after_boundary` and `after_move`; the suite and the plant probes turn it off so
a planted breach is reported, not fatal. A
breach is recorded once per `<domain>:<C-ID>` under
`save_meta['constraint_breaches']` (domain `availability`), capped at 64 per
domain, and a release build never aborts a match. The AUTO/WATCH parity is
proved by the Tier A suite:
the same events are settled against two restored saves and the committed rows
must be identical.

## Plant corpus

`data/availability_plants.json` names every known-defect plant once: `name`, its
expected `C-*` id, the `scope`, `sql` bound to the club, typed `overrides` and,
for the tier-C plants, an `alloy.broken` stem under
`tools/formal/availability/broken/`. A plant flagged `miss` is the must-miss
control: its SQL touches no checked value, so it must never report its id.
`--plants` fails when a plant id is absent from the registry, a scope is unknown,
a mapped broken variant is missing, a variant has no plant, or the corpus holds
no control.

## Tier C: the Alloy model

`tools/formal/availability/model.als` declares every tier-C ID and checks it at a
finite scope: an `Absence` with its kind, competition and pending bit, a
`Briefing` with the rows it lists, a `Settle` with its auto and watch sets, a
`Boundary` with the rows before and after it, a `Heal` with the rows before and
after a tick and the stale and due-reached sets, and a `League` carrying its last
matchday and clamped cut-offs, and a `Club` with its association and the kinds of
football it plays plus a `Ban` with its class, printed class, association, count
and accumulation bit, so the re-scope facts can be checked, plus `Fielding`
(eligible/available body bits) and `Forfeit` (pending-ban counts before and
after a fixture with its friendly flag). Each file under
`broken/` removes one fact (`ban_leaks`, `injury_scoped`,
`yellow_outside_league`, `fifteen_hardcoded`, `ban_stranded`,
`accumulation_crosses_association`, `ban_count_zero`, `forfeit_skips_serve`,
`ban_print_mismatch`, `heal_skips_same_month`, `due_date_skewed`,
`injury_row_duplicate`)
and must produce a counterexample; the model must also be satisfiable. It runs on CI tier 2 against a pinned Alloy 6.2.0 jar, never during
gameplay.

## Where the rules live

- What a ban costs and how long: [Suspensions](suspensions).
- Bodies out by injury: [Injuries](injuries).
- What survives the boundary: [Multi-season](multi-season).
- The season loop that fields the XI: [Season](season).

## For agents

- Registry: `data/availability_constraints.json`; mirror: this page.
- Checker: `python tools/check_availability_constraints.py --check
  --print-summary`, `--plants`, `--alloy tools/formal/availability/model.als`,
  `--oracle scripts/sim/league/availability_constraints.gd`.
- Domain id `availability`; family token `AVAIL`. Owns the fourteen `C-AVAIL-*`;
  cites `C-ROLL-02` for the boundary order. The settle and rollover dispatch
  hook lands with the shared hook in #676.
- Do not carry IDs in `.gd` comments; the comment ban forbids it. The registry is
  the machine view.
