# Multi-season

A save runs **season after season**, not one podium and stop. Season 2 is the
same save with season 1 archived; the rollover is one idempotent step on the
shared clock. The screens live in [UX — Transfer hub](transfer-hub) and
[UX — League season](ux/league-season); the schema and rollover order are
[DR-20261128-30](dr-20261128-30), ageing is
[DR-20261128-25](dr-20261128-25) and development is
[DR-20261208-07](dr-20261208-07).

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
| Clock | `save_meta.season_index` and `season_label` bump **together**; a two-continent or calendar-year save keeps one pair **per cycle** |

## Settle, then roll over

`SeasonSettle.apply(season)` is the one step that closes a season. It is
**idempotent**: running it twice leaves a byte-identical save, and it is keyed
through `linked_end`. It owns the play-offs, the pyramid swap and relegation.
Building the summary is a **pure read** — it mutates no row.

The pyramid the settle walks is a registry: the shipped chains plus each
installed custom league's `link` (standalone, attached below a bottom tier or
another custom league, or replacing a tier). Which adjacent tiers swap directly
is read from their rules, not a list of ids: a direct swap needs a lower tier
with no `playoff_format` (or `argentina_apn`) and an upper tier with no
relegation play-off. Mid-season splits, promedio relegation, zoned schedules
and cup entrants follow the same rules-first reading; see [Custom
competitions](Custom-Competitions#in-a-save) ([DR-20261224-02](dr-20261224-02)).

## One cycle or more

The rollover takes one of three paths, and which one is decided by the save,
never by a setting a player toggles mid-season:

| Save | Rollover |
|------|----------|
| **Single-continent** (Europe only, or South America only) | The existing single-save path, unchanged. When no active competition has a fixture pending, the season settles and rolls over once. |
| **Two-continent** (Europe **and** South America both active) | **Per-hemisphere rollover.** The two hemispheres keep their own `season_index` and `season_label` on one monotonic `current_date`; each settles and rolls over when *its own* competitions finish, while the other hemisphere keeps playing. |
| **Calendar-year cycle** (Norway's Eliteserien and OBOS-ligaen, or Sweden's Allsvenskan and Superettan, active beside August–May competitions) | **Per-cycle rollover.** Each calendar-year pair settles and rolls in December on its own cycle; the NM Cupen, Svenska Cupen and the other European competitions roll in June. Each cycle is scoped to its own competitions and clubs, and `current_date` never moves backward. |
| **Australian cycle** (A-League Men and the Australia Cup, active beside any other cycle) | **Per-cycle rollover.** The `australia` cycle runs July–June with its own split-year label, settles after the early-June Grand Final and rolls on **15 June**, scoped to `ALM`, `AUC` and their clubs. |

The distinction is deliberate. Europe runs July/August–May and South America
January/February–November/December, so a single clock cannot wait for the later
hemisphere before rolling the earlier one without either stopping the game for
months or moving the clock backward. Norway adds the same problem inside one
hemisphere: its leagues finish in November while its cup runs to May. A scoped
rollover therefore follows the **cycle**, and the scoping rule is limited to
saves that run more than one cycle; a save that runs one cycle takes exactly the
path it took before South America existed, so no existing save changes behaviour
and no existing proof is disturbed.

**Per-hemisphere rollover, in detail.** When every active competition of one
hemisphere finishes, that hemisphere settles, presents its Cycle Podium, and on
rollover runs all the steps below **scoped strictly to its own competitions and
clubs** — archive, promotion/relegation, ageing, condition reset, contracts,
loans, jobs review, youth intake, FFP settle and apply, continental entries, cup
pools, and next season's fixtures. The other hemisphere's live fixtures,
standings and clubs are untouched, and `current_date` never moves backward. A
club is never aged twice for one season, and a competition is never rolled while
it still has a fixture pending.

**Calendar-year cycle, in detail.** The same scoping generalizes from continents
to season **cycles**. A competition belongs to one cycle: `europe`,
`south_america`, or `norway` for the March–November pair. Norway's Eliteserien
and OBOS-ligaen finish in November, settle and roll in December, and take their
own season label (the year); the NM Cupen and the rest of Europe keep playing
their August–May season. When the European cycle rolls in June, Norway's
continental places read the most recently completed Eliteserien archive table
and the May NM Cupen winner
([UEFA club competitions §Entrants](uefa),
[DR-20261219-01](dr-20261219-01)). Each cycle runs the declared steps scoped to
its own competitions and clubs, so a December rollover mutates nothing in an
August–May season in progress.

**Sweden shares the calendar-year path.** Allsvenskan and Superettan belong to
their own cycle, `sweden` (April–November, labelled by the year), and run
through the same calendar-year path as Norway: the cycle key, season label and
cross-cycle UEFA lookup are read per nation rather than from Norway-only
constants. The `sweden` cycle settles after the November play-off and rolls in
December, scoped to `ASV`, `SUP` and their clubs; it never moves Norway's cycle
or an August–May season, and neither of those moves it. Svenska Cupen stays on
the August–May cycle. When the European cycle rolls in June, Sweden's places
read the most recently completed Allsvenskan archive table and the May Svenska
Cupen winner ([DR-20261223-03](dr-20261223-03)).

**Australia runs its own split-year cycle.** A-League Men and the Australia Cup
belong to the `australia` cycle, which is independent of Europe even though both
use split-year labels (`2026/27` → `2027/28`). The Australia Cup starts in late
July, the league runs mid-October to late April, and the live Finals Series ends
with the Grand Final in early June. The cycle settles once the Grand Final is
played — crowning the Premiers (regular-season 1st) and the Champions (Grand
Final winner) — and rolls on **15 June**, before the 24 June transfer window.
The rollover is scoped to `ALM`, `AUC` and the 12 A-League Men clubs: it never
moves Europe, South America, Norway, Sweden or South Korea, and none of them
moves it. A-League Men is a closed league, so the rollover skips promotion,
relegation and every play-off step for it. In a save that starts in January
2026, Australia's first season begins forward in July 2026
([DR-20261222-03](dr-20261222-03)).

**AFC competitions across cycles.** ACL Elite and ACL Two belong to the
August–May cycle and roll over with it in June, but their next field is not
built at that rollover: it is built at the **AFC draw on 1 August**, after the
Japanese (June) and Australian (15 June) rollovers. At the draw each
association reads its **most recently archived** season, so Japan and Australia
feed the upcoming autumn and South Korea's December-rolled calendar year feeds
the following autumn (the 2026 K League 1 feeds AFC 2027/28). A cycle that has
not archived a newer season by then contributes from its previous archive, and
an active nation with none re-enters its season-one clubs. A rollover of a
club's own league during an AFC campaign never removes its AFC entry
([AFC Continental Competitions](afc), [DR-20261223-02](dr-20261223-02)).

Every clock move routes through `LeagueClock.move(season, from, to)`, which calls
`SeasonAvailability.month_tick()` and `MarketTick.advance()`. Those ticks walk
each skipped day, so no move can skip a window
([Registration and associations](registration)).

**Rollover order** lives in exactly one place: the `steps` array of
`data/rollover_constraints.json` (mirrored on [Rollover constraints](rollover-constraints)).
`SeasonRollover.apply` runs those steps in that order and appends **one row per
step** to `save_meta['rollover_trace']`; `RolloverConstraints` compares the trace
to the registry, so this page must not restate a second list
([C-ROLL-02](rollover-constraints)). In a save with more than one cycle (two
continents, or a calendar-year cycle beside August–May competitions) the same
steps run per cycle, scoped to the finishing cycle's competitions and clubs
(`C-ROLL-01`, `C-ROLL-02`); a save with one cycle runs them once for the whole
save, exactly as before. In outline the declared steps, in order:
close the finished season (settle, archive, uefa_coefficients, amortise); move the
calendar and age the squads (calendar, age, dispose, loans, contracts,
jobs_review, youth); write the season's money and clear live state (finance_tick,
clear_live, reset_wars); bump the
season and rebuild the competitions (season_bump, cup_pools_reset,
europe_entries, cup_pools, fixtures); apply sanctions, lists and the XI
(ffp_sanctions, lists, standings, xi, finance_roll); then start the clock and the
new season's competition state (clock, cup_state, uefa_state, interest,
market_scan). The **lists** step re-freezes the exemption and makes every club
repair itself — shedding back to its ceiling, selling a shed-eligible player
where it can, releasing as a last resort, and listing a previously unlisted
player again when there is room ([DR-20261130-04](dr-20261130-04)).

## Ageing, retirement and development

- Age comes from `date_of_birth` where present, otherwise the stored age + 1.
- **Retirement:** chance `0.4 + 0.15 × (age − 35)` from 35, and certain at 40. A
  retiring player frees his contract and every registration.
- **Development:** every card grows and declines on a seeded monthly curve,
  shaped by club facilities, coaching and mentoring; youth stage in a separate
  academy until promoted ([Player development](player-development),
  [DR-20261208-07](dr-20261208-07)). Training schedules stay out of scope.
- **The treatment room carries; the book does not fully close:** a rolled-over
  season resets every yellow tally, but an **open injury carries** into the new
  season with its remaining days and keeps healing by calendar days, and an
  **unserved ban carries** into that competition's next fixture, including next
  season
  ([DR-20261129-12](dr-20261129-12)). At the boundary a ban the club can no
  longer serve is **re-scoped** once to the same kind of football at the club's
  new level, or **lapses** if there is nowhere to serve it ([Suspensions](suspensions),
  [DR-20261130-05](dr-20261130-05)).
- **The contract review:** an expiring player stays if he is one of his club's
  eleven highest rated or above his competition's median rating — an option year
  is exercised first (+10% wage) — and the rest become free agents
  ([DR-20261128-32](dr-20261128-32)).
- **The dugout review:** the same rollover runs `jobs_review` after `contracts`:
  the end-of-season review, manager contract expiry, age-based retirement,
  close-season appointments and the unemployed-pool top-up, then new trophies are
  credited to the men seated on the day ([Managerial jobs](manager-jobs),
  [DR-20261203-06](dr-20261203-06)).

## New season on the podium

The podium gains **NEW SEASON** beside `TABLE` and `MAIN MENU`. Pressing it runs
the rollover and sets the clock to the first fixture of season 2. Season 1's
table, results and player lines stay readable, because they belong to the season
that played them.

In a **two-continent** save the podium is a **Cycle Podium** per hemisphere: it
titles the finishing hemisphere (`EUROPE SEASON COMPLETE` / `SOUTH AMERICA SEASON
COMPLETE`) and its continue/rollover door rolls **only that hemisphere** over,
leaving the other hemisphere's season live and its clock forward
([UX — League season](ux/league-season)). A save with a calendar-year cycle
works the same way: the December door titles the finishing cycle
(`NORWAY SEASON COMPLETE`) and rolls only Eliteserien and OBOS-ligaen; Sweden's
reads `SWEDEN SEASON COMPLETE` and rolls only Allsvenskan and Superettan. The
June Australian podium reads `AUSTRALIA SEASON COMPLETE`, names the Champions
and the Premiers separately, shows no relegation block, and rolls only A-League
Men and the Australia Cup.

## New saves only

The market schema arrives at a **`db_version` bump** and only in a new save. A
save written before the theme refuses to open, with a clear message and a
new-save prompt; nothing is backfilled or migrated
([DR-20261128-30](dr-20261128-30)).

- **Season one grandfathers the permit.** The season-one auto-registration signs
  every contracted player without running the labour permit; the permit is applied
  to signings the deal engine writes, so a seeded squad never opens with a wave of
  `PERMIT · 68 / 72` rows. A later signing is judged normally
  ([Registration and associations](registration), [DR-20261130-03](dr-20261130-03)).

## What multi-season does not do

- No training schedules. Player growth and decline are live
  ([Player development](player-development)).
- No mid-season seed refresh of a live save.
- No mid-season shape rewrite: the UEFA access list rolls only at the rollover,
  under the two-season base lag and the one-season EPS/title-holder lag. The
  CONMEBOL and AFC access tables never roll: they stay frozen at 2026 and
  2026/27.

## For agents

- Code: `SeasonSettle`, `LeagueClock`, the archive tables and the podium door;
  market tables gain `season_index`.
- Rules landed by #439; code by #440 (L1) and #451 (L13).

## Constraints

The rollover's declared step order and its trace are
[Rollover constraints](rollover-constraints); what survives the boundary is
[Availability constraints](availability-constraints) (`C-AVAIL-05`).
