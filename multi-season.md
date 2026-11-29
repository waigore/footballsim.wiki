# Multi-season

A save runs **season after season**, not one podium and stop. Season 2 is the
same save with season 1 archived; the rollover is one idempotent step on the
shared clock. The screens live in [UX — Transfer hub](transfer-hub) and
[UX — League season](ux/league-season); the schema and rollover order are
[DR-20261128-30](dr-20261128-30), and ageing is
[DR-20261128-25](dr-20261128-25).

## Season-scoped data

Every market table carries a `season_index`, and the season-specific tables gain
an archive row set:

| What | Rule |
|------|------|
| `season_index` | on every market table; a season 1 line never reads as season 2 |
| `league_player_stat` key | `(player_id, competition_id, club_id)` — a line belongs to the club he played for |
| Archive | `season_archive` (final table per competition) and `player_season_archive` (per-player season line) |
| History | `player_history` — spells across clubs and seasons, and a retired player's exit |
| Rules | `competition.season_label` and each `league_rules` row rewritten per season |
| Clock | `save_meta.season_index` and `season_label` bump **together** |

## Settle, then roll over

`SeasonSettle.apply(season)` is the one step that closes a season. It is
**idempotent**: running it twice leaves a byte-identical save, and it is keyed
through `linked_end`. It owns the play-offs, the pyramid swap and relegation.
Building the summary is a **pure read** — it mutates no row.

Both clock paths route through `LeagueClock.move(season, from, to)`, which calls
`SeasonAvailability.month_tick()` and `MarketTick.advance()`. A fixture jump can
therefore never skip a window ([Registration and associations](registration)).

**Rollover order**, once per new season:

1. settle the finished season;
2. archive its tables and player lines, and book next season's `season_penalty`;
3. age every player from `date_of_birth`, then retire;
4. expire contracts, open free agency, run AI renewals;
5. youth intake and the AI squad top-up ([Youth intake](youth-intake));
6. rebuild fixtures for the new season, with membership from the applied pyramid;
7. refill the domestic cup pools from the finished season's tables and cup finals
   ([Domestic cups](domestic-cups) §Season two and later) and regenerate the UEFA
   entry pools from the frozen access list (its pot bands stay put);
8. submit every club list, freezing the under-21 slot count for the new season;
   a club whose exemptions have lapsed reads `provisional`
   ([Registration and associations](registration) §Squad lists);
9. write the windows, prize money and opening balances;
10. bump `season_label` and `season_index`, set the clock to the first fixture,
    and set status `in_progress`.

## Ageing, retirement and no development

- Age comes from `date_of_birth` where present, otherwise the stored age + 1.
- **Retirement:** chance `0.4 + 0.15 × (age − 35)` from 35, and certain at 40. A
  retiring player frees his contract and every registration.
- **No development:** OVR is static across seasons. A 24-year-old and a
  34-year-old with the same card play the same. Training and player growth stay
  out of scope ([DR-20261128-25](dr-20261128-25)).
- **The treatment room opens fit; the book does not fully close:** a rolled-over
  season clears every injury and resets every yellow tally, but an **unserved
  ban carries** into that competition's next fixture, including next season
  ([DR-20261129-12](dr-20261129-12)).
- **The contract review:** an expiring player stays if he is one of his club's
  eleven highest rated or above his competition's median rating — an option year
  is exercised first (+10% wage) — and the rest become free agents
  ([DR-20261128-32](dr-20261128-32)).

## New season on the podium

The podium gains **NEW SEASON** beside `TABLE` and `MAIN MENU`. Pressing it runs
the rollover and sets the clock to the first fixture of season 2. Season 1's
table, results and player lines stay readable, because they belong to the season
that played them.

## New saves only

The market schema arrives at a **`db_version` bump** and only in a new save. A
save written before the theme refuses to open, with a clear message and a
new-save prompt; nothing is backfilled or migrated
([DR-20261128-30](dr-20261128-30)).

## What multi-season does not do

- No training, no development, no player decline.
- No mid-season seed refresh of a live save.
- No live coefficients: the UEFA access list is frozen at 2026/27 and entry
  pools are regenerated from the season's own league places and cup winners.

## For agents

- Code: `SeasonSettle`, `LeagueClock`, the archive tables and the podium door;
  market tables gain `season_index`.
- Rules landed by #439; code by #440 (L1) and #451 (L13).

## Constraints

The rollover's declared step order and its trace are
[Rollover constraints](rollover-constraints); what survives the boundary is
[Availability constraints](availability-constraints) (`C-AVAIL-05`).
