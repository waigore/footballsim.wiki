# Managerial jobs

Managers move between clubs through a real-world-shaped job market, on the same
clock as the season and the player market. Managers are first-class save
entities; the persona travels with the person, not the club
([DR-20261203-06](dr-20261203-06)). The hub lives in
[UX — Jobs hub](ux/jobs-hub).

## The seat

| Field | Meaning |
|-------|---------|
| `manager` | Opaque `manager_id` (`MGR-…`), name, association, date of birth, reputation, status, five temperament bars, levers, mentality, preferred and second shape, formation source, trait, `generated` |
| `club_seat` | One row per active club: `seated` (exactly one permanent manager) or `vacant` (no permanent manager and exactly one active caretaker); `vacant_since`, `desperation`, `board_patience` |
| `manager_contract` | The live employment: role (`permanent` / `caretaker`), wage, started and expires dates |
| `manager_spell` | One row per stint: club, role, dates, exit reason, W/D/L, GF/GA, points, trophies |
| `manager_career` | Totals: seasons, games, W/D/L, goals, points, trophies by competition |

A dugout is never empty. The market scope is the **234 clubs of the active save
competitions**; the 352 cup and UEFA stub rows (`STUB-*`, blank manager) get no
seat and stay out of the market.

Two numbers called patience are never merged ([DR-20261203-07](dr-20261203-07)):
the manager's `patience` bar paces his in-match tactical changes; the seat's
`board_patience` is how long the board tolerates a bad run.

## Bootstrap and the pool

- **One manager per active club.** The persona is minted from today's effective
  `ManagerData.profile(club_id)` and the club's shape, frozen onto the manager
  row, so season one is bit-identical.
- **The unnamed 158.** Clubs whose seed role is `The Manager` get a deterministic
  name from `data/youth_names.json` by country, a spread date of birth (no cohort
  retires in year one) and a seeded persona, flagged `generated = 1`.
- **The unemployed pool.** About 15–20 % of the active club count, spread across
  associations and reputation tiers; every rollover adds new coaches to offset
  retirements and keeps a floor, so a multi-season save never runs dry.

## Exits

| Driver | When |
|--------|------|
| Performance sack | On matchday settle, outside the honeymoon window, when the club's points pace and place fall short of its reputation target and the board's patience |
| Board patience | The seat's tolerance read by the same law ([DR-20261203-07](dr-20261203-07)) |
| Mutual consent | Rare, after sustained pressure |
| Resignation | Rare, when a club is doing well but the man wants out |
| Contract expiry | Inside the `jobs_review` rollover step |
| End-of-season review | Inside `jobs_review`, for a finish well below target |
| Retirement | Inside `jobs_review`: soft annual rise from about 58, sharp from 65, terminal past the cap, no comebacks; unemployed managers retire too |

The summer is **one instant**: the clock jumps from a season's last fixture to
the next opener, so close-season business resolves inside the rollover and only
mid-season searches are paced per day.

## Seat pressure and living arcs

A seat carries four plain-English pressure bands read from the exact
`JobExitLaw` sack chance `c = clamp((pressure - (board_patience - 0.40)) * 0.20,
0, 0.20)`: `Secure` is `c = 0`, including fewer than 6 league games and the
28-day honeymoon; `Scrutiny` is `c in (0, 0.10]`; `Under Pressure` is
`c in (0.10, 0.20)`; `On the Brink` is the `0.20` cap or `pressure > 0.75`.
Vacant seats emit no band. Bands use the shared `live`, `soft`, `gold` and
`danger` theme colours.

World Pulse turns current-season stored rows into three living-arc families:
Hot Seat (Scrutiny and above, vacancy and appointment transitions), Clubs
(unbeaten/winless runs, 5-matchday swings, title/relegation run-ins, FFP and
financial crises) and Players (form and scoring streaks, Golden Boot and assist
races, youngster breakthroughs, one-yellow suspension tightropes). Cards read
newest 2–4 dated beats oldest-first with `+N earlier beats`, group one entity
per family, and rank by urgency tier then `Hot Seat > Club > Player`, family
severity, club id and `arc_key`. `WORLD` and `MY TEAMS` use the shared interest
set and each lens × category view caps at 12 cards. The detector is read-only
and proves `C-PULSE-01..03` ([Pulse constraints](pulse-constraints),
[DR-20261217-05](dr-20261217-05)); the Jobs hub shows `UNDER PRESSURE` at #2
and Manager pages show the live band chip plus `SEAT` and `TABLE` beside
`BOARD <n>%` ([UX — Jobs hub](ux/jobs-hub),
[UX — Manager dashboard](ux/manager-dashboard)).

## Search and appointment

- Vacant clubs search each tick. Desperation rises with vacant days, widens the
  reputation band and permits cross-border looks; same-association is preferred.
- A shortlist ranks candidates by fit (reputation against the club's, association
  bonus, desperation-widened). An appointment clears the vacancy and closes the
  search; a caretaker is promoted once the interim record clears the bar over a
  minimum sample.
- **Money.** A sack pays severance; a poach pays compensation. Both post through
  `MarketFinance` under the `management` ledger kind — one cash writer
  ([C-MONEY-01](market-constraints)). AI clubs that cannot afford it or are in
  arrears fall back to caretaker or unemployed.
- **God has three verbs** — `SACK`, `APPOINT`, `BLOCK` — with the same commit path
  as the sim. God's appoint bypasses the cash and consent gates; `BLOCK` is
  reversible from the same door.

## Career ledger

Every competitive fixture (league, cup, UEFA) accrues W/D/L, GF/GA and 3/1/0
points to the manager seated for that club at settle, on the auto, watched and
forfeit paths. A forfeit counts as the awarded result; a 0–0 double void accrues
nothing. Kick-off stamps `home_manager_id` / `away_manager_id` on the fixture, so
an appointment between a fixture and its settle cannot reattribute a result, and
a `job_accrued` flag makes accrual idempotent across a save reload. Trophies
accrue at the rollover to the seated man. The page shows points, PPG and a
league-season pace rather than pretending a mid-season spell is a full season.

## Determinism

All rolls draw a `jobs|`-salted stream off the save seed, never the season RNG, so
no player-market draw or fixture seed shifts. Seed 1000 season one stays
bit-identical; the first job move is the only visible change.

## Constraints

Registry `data/jobs_constraints.json` (`C-JOB-01..09`), oracle
`scripts/sim/jobs/jobs_constraints.gd`, checker
`tools/check_jobs_constraints.py`. `ConstraintOracles` runs the oracle on
`settle` and `rollover`; the rollover declares `jobs_review` after `contracts`.
