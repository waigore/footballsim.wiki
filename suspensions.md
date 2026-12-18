# Suspensions (season disciplinary)

What a card costs after the match. Cards themselves are the sims' own — see
[Match](match) and [Officiating](officiating); this page only turns them into
bans.

| Field | Value |
|-------|-------|
| **Domain** | availability / disciplinary |
| **Status** | live ([DR-20261125-14](dr-20261125-14), competition-scoped by [DR-20261128-34](dr-20261128-34), house table by [DR-20261129-12](dr-20261129-12)) |
| **Code** | `scripts/sim/league/season_availability.gd`, `scripts/sim/league/league_settle.gd` |

## The table (every domestic league)

Card counts and ban lengths are one house table for every domestic league in the
save — the Premier League, the Championship, La Liga, the Bundesliga and every
other league you can open. What changes per league is the cut-off the cards must
reach before the league season ends.

| Offence | Cut-off | Ban |
|---------|---------|-----|
| 5 yellows | by matchday **19** (or the league's last matchday, if shorter) | **1** match |
| 10 yellows | by matchday **32** (or the league's last matchday, if shorter) | **2** matches |
| 15 yellows | by the league's **last matchday** | **3** matches |
| Straight red | any matchday | **1** match |
| Second yellow in one match | any matchday | **1** match |

- Matchday 19 and matchday 32 are absolute where the league runs that long; when
  a league is shorter, the cut-off becomes that league's last scheduled
  matchday. The fifteen-card step is always the league's own last matchday, never
  a fixed matchday 38, so a 46-game Championship pays a fifteen-card ban on
  matchday 40 and a 34-game Bundesliga never pretends matchday 38 exists.
- Yellow cards **accumulate** across the league season; serving a ban does not
  reset the count, so a player on five carries on towards ten.
- A threshold reached **after** its cut-off spends itself without a ban: five
  cards on matchday 25 ban nobody, and the next threshold the player can pay is
  ten. The mark is kept, so ten never pays twice for five.
- In a watched match, the live booking commentary names a suspension only when
  the booking actually triggers a ban under this same domestic-league
  `5 / 10 / 15` cut-off law (`J. Rodri — 5TH BOOKING, MISSES NEXT LEAGUE
  MATCH`). A booking after the cut-off, a cup or European booking, and a
  second-yellow red never produce a league-ban line.
- A second yellow is a red card for the match and counts as **two** yellows
  towards the accumulation table. Both
  outcome paths count it the same way, so a watched send-off and a background one
  ban alike ([Match report constraints](match-report-constraints)).
- A **box handball** yellow counts exactly like a foul yellow: it rides the same
  card path into the report and the season book, and a second handball booking is
  a send-off and a one-match ban ([Handball](handball)).
- A **last-man (DOGSO) red** is a straight red like any other: one match, no
  separate length ([Open play](open-play)).
- The sims do not separate types of red card, so every straight red is the same
  one-match ban.

## Which competition a ban belongs to

A ban is booked by the competition the card was shown in and served only in
that competition ([DR-20261128-34](dr-20261128-34)).

| Competition | Yellows recorded | What bans | Served by |
|-------------|------------------|-----------|-----------|
| League | counted towards the 5 / 10 / 15 table above | a threshold, a straight red, a second yellow | the club's next fixture **in the league** |
| Domestic cups and supercups ([Domestic cups](domestic-cups)) | recorded per competition for the encyclopedia, no threshold | a straight red or a second yellow only, **1** match | the club's next fixture in **that** cup |
| Europe ([UEFA](uefa)) | recorded per competition, no threshold | a straight red or a second yellow only, **1** match | the club's next fixture in **that** tournament |

- A league ban never empties a cup XI, and a cup or European red never empties
  the league XI.
- **Injuries are body-wide**: a knock keeps the player out of every competition
  until his return date ([Injuries](injuries)).
- **An unserved ban carries.** When the competition has no fixture left for the
  club this season — an early cup exit, a European elimination — the remaining
  matches stay on the player and are served in that competition's next fixture
  the club plays, including next season.
- One player can hold an injury and bans in two competitions at once: each is
  its own row.
- The scoping, OUT-list and boundary predicates are [Availability
  constraints](availability-constraints).

## When the competition leaves the player

A ban follows the man, not the fixture list. When his club no longer plays the
competition that booked it — relegation or promotion at the season boundary, a
sale or loan to a club outside it — the remaining matches **re-scope once** to
the same kind of football at his current club, keeping their count:

| Booked as | Re-scopes to |
|-----------|--------------|
| League ban | his club's domestic league, whatever tier (a Premier League ban on a relegated player is served in the Championship) |
| Domestic-cup ban | his club's next tie in its own country's domestic cups |
| UEFA ban | his club's next UEFA fixture — the Champions, Europa and Conference Leagues are one pool, as for cup-tied |

- **Two bans travel differently.** A yellow-accumulation ban is a tally of one
  league's cards, so it re-scopes only inside its own country and a move to
  another association **voids** it. A red-card or second-yellow ban is a match
  ban for misconduct and re-scopes into any association.
- **A ban with nowhere to go lapses** at the season boundary: a Carabao Cup ban
  on a club relegated to the National League, or a UEFA ban on a club that did
  not qualify, ends with the season it was booked in instead of waiting forever.
- **The screens never print a ban the pitch does not enforce.** OUT, the club
  STATUS and the player STATUS name the competition that will serve the ban and
  project the date from that competition's fixtures; a ban due to lapse says
  `LAPSES AT SEASON END`, and the line is gone once it has lapsed.
- **Yellow tallies are not bans.** The `league_discipline` tally keeps its own
  competition and follows the player to a new club inside it; it is never
  rewritten to another competition.

## When a ban applies

- After **every** finished fixture, on both outcome paths, for both clubs
  (`LeagueSettle.auto` and `LeagueSettle.watch` hand the squad and the fixture's
  competition to `SeasonAvailability.apply_fixture`). A watched cup tie and the
  UEFA league phase settle the same way as a league game.
- The club's **next** fixture **of the same competition** serves one match of
  the ban: a ban taken today starts tomorrow, in that competition.
- A banned player is **unavailable for that competition**: neither the expected
  XI nor the named bench holds him ([Season — Lineups](season)), the pre-match
  briefing lists him under `OUT` as `N MATCHES`, and the encyclopedia reads the
  day his ban ends (`BACK 5/SEP/2026`, the fixture that serves the last match of
  it, or `BACK AFTER SEASON` when the competition has none left). No exception:
  a club with fewer than seven eligible fit bodies never borrows a banned body;
  it forfeits or voids ([Lineup constraints](lineup-constraints), `C-LINEUP-02`,
  `C-SUB-13`).
- A **forfeited or voided competitive fixture** serves one match of pending bans
  in that competition for **both sides**, so a ban cannot deadlock a club into
  permanent forfeits. A friendly serves no competitive ban.

## Save

| Table | Holds |
|-------|-------|
| `league_absence` | one row per absent player **per competition**: `kind = 'suspension'`, the competition that booked it, the reason in `grade` (`red`, `second_yellow`, `yellow`) and `matches_left`. An injury is the same table with an empty competition. |
| `league_discipline` | per player and competition: `yellows` counted from the fixtures, and `yellow_mark` — the highest league threshold already punished, so accumulation pays once |

The rows live in the save, so a suspension survives Save, Load and a resumed
season; a save written before competitions were recorded gets both tables
rebuilt on open, taking a suspension's competition from the club's league.
