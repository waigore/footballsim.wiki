# Youth intake

Squads must be replenished and the player pool must have an exit, or a save that
runs season after season fills with the same faces and the free-agent list grows
without bound. Each rollover every club generates **2–8 youth players**, and
ageing **retires** the oldest. The screens live in
[UX — Transfer hub](transfer-hub); retirement and the no-development rule are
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
| Registration | U21-exempt at signing, so no slot is consumed until the submission after the 21st birthday |

- Names come from `data/youth_names.json` by nationality, picked
  deterministically — a fixed seed produces the same names.
- A generated player enters the contract, registration and market systems like
  any other player: he can be picked, valued, loaned and sold.
- About **860 new players per season** across the shipped world.
- **Intake never drops a boy.** A club at or past its ceiling still signs every
  boy it generates. The list reads `provisional` rather than illegal, new
  signings are refused with `list_full` until it is repaired, and selection and
  play carry on. From season four the exemptions lapse in bulk, so a club opens
  some seasons `provisional`; it repairs by leaving a player off its list, who
  then reads `unlisted` ([Registration and associations](registration) §Squad
  lists, [DR-20261129-02](dr-20261129-02)).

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
