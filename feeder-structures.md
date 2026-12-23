# Feeder structures

Clubs can be joined by a **club link**: a lasting relationship between a
**parent** club and a **feeder** club, usually a European club and a South
American one. Links shape money, transfer wars, loans and friendlies, and god
can forge, edit or end any of them. Record: [DR-20261222-06](dr-20261222-06).
Domestic reserve B sides are a separate rule ([Season](season)).

## Three kinds

| Kind | What it is | Annual retainer | First option | Sell-on | Pair loan ceiling |
|------|-----------|----------------:|:------------:|--------:|------------------:|
| Multi-club group | Clubs under one owner (City Football Group, Red Bull) | none | no | 0% | 4 |
| Strategic affiliation | The parent pays the feeder for first refusal | £1.2m | yes | 20% | 3 |
| Scouting pact | A light regional link | none | no | 15% | default (2) |

These are defaults from `data/market_rules.json` §`feeder`. A seeded or god-made
link may set its own values within the bands below.

| Field | Band |
|-------|------|
| Annual fee | 0 or more |
| Sell-on rate | 0%–50% |
| Parent's share of a loan wage | 0%–100% |
| Pair loan ceiling | 0–4 (0 means the default pair cap) |

## Seeded networks

Each new save seeds 19 links from `data/club_links.json`, once:

- **City Football Group:** Manchester City → Girona, Palermo, Bahia, Montevideo
  City Torque, Lommel, Troyes.
- **Red Bull:** Leipzig → Salzburg, Bragantino; Salzburg → Liefering.
- **Eagle Football:** Lyon → Botafogo. **BlueCo:** Chelsea → Strasbourg.
- **Affiliations:** Real Madrid → Palmeiras; Benfica → Flamengo, River Plate;
  Porto → Atlético Nacional; Brighton → Independiente del Valle.
- **Scouting pacts:** Sporting CP → Palmeiras; Brighton → Boca Juniors;
  Ajax → Nacional.

A link to a club that is not in the save's database is skipped.

## Rules

- **Well formed:** a club never links to itself. Two clubs share at most one
  active link, whichever way round. Affiliations never form a loop (A pays B,
  B pays C, C pays A).
- **Retainer:** at each season rollover, every active affiliation with a fee
  posts one `affiliation` line on the parent's ledger (minus the fee) and one
  on the feeder's (plus the fee). It posts once per pair per season, and the
  two lines cancel out. See [Finances](finances).
- **Renewal:** at rollover a computer-made affiliation ends when its parent
  has less cash than the fee. Seeded and god-made links do not lapse this way.
- **New pacts:** at rollover the computer forms up to two scouting pacts. Each
  joins the most reputable unlinked European club (reputation 60 or more) with
  the most reputable unlinked South American club, from the save's active
  leagues only.
- **First option:** see [Transfers](transfers#first-option).
- **Linked loans:** a link's pair ceiling replaces the default pair cap of 2
  for those two clubs. The global caps of 6 loans in and 6 out still hold.
- **Friendlies:** when the pre-season one-off pairing chooses an opponent, a
  linked club is preferred after the cross-nation preference
  ([Friendlies](friendlies)).
- **Pipelines** ([DR-20261223-04](dr-20261223-04)): a link puts its feeder's
  prospects at the top of the parent's prospect search, sets the sell-on on a
  young player bought from the feeder, and makes the feeder the first stop
  for the parent's development loans ([Market AI](market-ai)). A young South
  American bought from a feeder may be loaned straight back
  ([Transfers](transfers#south-america--europe-pipelines-dr-20261223-04)).

## God actions

| Action | Effect | Refused when |
|--------|--------|--------------|
| Forge | Creates an active link of a kind, starting from that kind's defaults | self link, unknown club, unknown kind, duplicate pair, affiliation loop, a field off its band |
| Edit | Changes kind, group, fee, sell-on, first option, wage share or ceiling; marks the link `god` | the link is not active, or the change breaks a rule above |
| End | Sets the link `ended` with today's date | the link is not active |

### Surfaces

- **Club Page NETWORK**:
  - A ROLE / CLUB / KIND / TERMS table. The role is PARENT, FEEDER, SISTER (multi-club) or PARTNER (pact).
  - Per-link doors: FIRST OPTION toggles; LOANS cycles the ceiling from default through 1, 2… up to the market ceiling, then back to default; END ends the link.
  - To forge, pick a club **as parent**. Every other club page then offers AFFILIATE TO / PACT WITH / SISTER OF that club, or CANCEL. A refusal prints its reason.
  - PIPELINE FLOW lists signed moves with linked partners over the last three seasons, with fee and sell-on (loans read LOAN).
- **Market hub PIPELINES**:
  - Networks are grouped by `group_name`, or by the parent when the group is blank. The hub is the parent with the most links. Rows are paged and open the hub club.
  - The season's top four cross-border corridors show deal count and fees.
- **FIRST OPTION**: the parent's matching bid carries a FIRST OPTION note in the war view and its timeline, and Interest News reads "FIRST OPTION — *parent* matched the lead".

## Invariants

[Feeder network constraints](feeder-network-constraints): `C-FEED-01` (well
formed), `C-FEED-02` (retainers conserve cash, once per season), `C-FEED-03`
(buy-and-loan-back commits whole), `C-FEED-04` (linked loans inside their
ceilings), `C-FEED-05` (sell-on cascades pay the original feeder) and
`C-FEED-06` (residency passports flip only on the clock).

## For agents

- Code: `ClubLinks` (read, validate, forge, edit, end), `ClubLinkSeed`,
  `ClubLinkSeason` (renew, form, pay), `ClubLinkWars` (first option),
  `ClubLinkFlows` (networks, corridors, pipeline moves).
- UI: `WikiTeamNetwork`, `WikiLinkDoors` (`link:` doors), `LeagueTransferSheet._pipelines`.
- Pipelines: `MarketPipeline`, `MarketProspects`, `MarketLoanBack`, `MarketAiLoans`, `MarketResidency`, `FeederPipelineChecks`.
- Data: `data/club_links.json`, `data/market_rules.json` §`feeder` and §`pipeline`.
