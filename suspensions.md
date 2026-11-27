# Suspensions (season disciplinary)

What a card costs after the match. Cards themselves are the sims' own — see
[Match](match) and [Officiating](officiating); this page only turns them into
bans.

| Field | Value |
|-------|-------|
| **Domain** | availability / disciplinary |
| **Status** | live ([DR-20261125-14](dr-20261125-13)) |
| **Code** | `scripts/sim/season_availability.gd`, `scripts/sim/league_settle.gd` |

## The table (Premier League 2026-27)

| Offence | Cut-off | Ban |
|---------|---------|-----|
| 5 yellows | by matchday **19** | **1** match |
| 10 yellows | by matchday **32** | **2** matches |
| 15 yellows | any matchday | **3** matches |
| Straight red | any matchday | **1** match |
| Second yellow in one match | any matchday | **1** match |

- Yellow cards **accumulate** across the season; serving a ban does not reset the
  count, so a player on five carries on towards ten.
- A threshold reached **after** its cut-off spends itself without a ban: five
  cards on matchday 25 ban nobody, and the next threshold the player can pay is
  ten. The mark is kept, so ten never pays twice for five.
- A second yellow is a red card for the match and counts as **two** yellows
  towards the accumulation table.
- The sims do not separate types of red card, so every straight red is the same
  one-match ban.

## When a ban applies

- After **every** finished fixture, on both outcome paths, for both clubs
  (`LeagueSettle.auto` and `LeagueSettle.watch` hand the squad to
  `SeasonAvailability.apply_fixture`).
- The club's **next** fixture serves one match of the ban: a ban taken today
  starts tomorrow. Only the league exists in v1, so "the next fixture" is
  always a league game.
- A banned player is **unavailable**: the expected XI skips him
  ([Season — Lineups](season)), the pre-match briefing lists him under
  `OUT` as `N MATCHES`, and the encyclopedia reads the day his ban ends
  (`BACK 5/SEP/2026`, the fixture that serves the last match of it).

## Save

| Table | Holds |
|-------|-------|
| `league_absence` | one row per absent player: `kind = 'suspension'`, the reason in `grade` (`red`, `second_yellow`, `yellow`) and `matches_left` |
| `league_discipline` | `yellow_mark` — the highest threshold already punished, so accumulation pays once |

The rows live in the save, so a suspension survives Save, Load and a resumed
season; a save written before this feature gets both tables on open.
