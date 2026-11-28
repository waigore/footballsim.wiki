# Youth intake

Squads must be replenished and the player pool must have an exit, or a save that
runs season after season fills with the same faces and the free-agent list grows
without bound. Each rollover every club generates **2–8 youth players**, and
ageing **retires** the oldest. The screens live in
[UX — Transfer hub](ux/transfer-hub); retirement and the no-development rule are
[DR-20261128-25](dr-20261128-25).

## Intake

At each rollover, every club generates 2–8 youth, weighted by reputation:

| Property | Rule |
|----------|------|
| Count | 2–8 per club, weighted by `reputation` |
| Age | 16–18 |
| Overall | drawn from a tier distribution |
| Contract | a three-year youth contract |
| `homegrown_club_id` | the generating club |
| Registration | U21-exempt, so no slot is consumed |

- Names come from `data/youth_names.json` by nationality, picked
  deterministically — a fixed seed produces the same names.
- A generated player enters the contract, registration and market systems like
  any other player: he can be picked, valued, loaned and sold.
- About **860 new players per season** across the shipped world.
- After intake no club exceeds its list; a club already at the ceiling signs its
  intake and marks the list `provisional` rather than dropping a boy.

## Retirement

Retirement lives in the rollover ([Multi-season](multi-season)):

- Age 35+: chance `0.4 + 0.15 × (age − 35)`.
- **Certain at 40.**
- A retiring player frees his contract and every registration, and leaves the
  market. He is not recreated as a youth.

## No development

A youth's OVR is the OVR he will retire with. Ageing changes his age, his wage
eligibility and eventually his retirement; it never improves or declines a card.
Training and player growth stay out of scope ([DR-20261128-25](dr-20261128-25)).

## What the player reads

A new season's squads show their intake with ages and contracts; a retired
player is gone from his club and the encyclopedia, and the news feed names the
retirement.

## For agents

- Code: intake generation and retirement under `scripts/sim/market/`, the name
  data in `data/youth_names.json`; the `youth` sandbox verb
  ([DR-20261128-31](dr-20261128-31)).
- Rules landed by #439; code by #451 (L13).
