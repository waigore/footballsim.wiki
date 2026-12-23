# Evidence — issue #2291

- Issue: https://github.com/waigore/footballsim/issues/2291 (container https://github.com/waigore/footballsim/issues/2290)
- PRs: none (wiki-only issue)
- Platform(s) exercised: wiki documentation

## Expected

Write the Asian continental rules on the wiki before the Data, Sim and UX
sub-issues of #2290 land:

- A new Design Record, a Design Changelog entry and a new AFC Continental
  Competitions page, with 2026/27 AFC sources.
- ACL Elite and ACL Two formats, the fixed 2026/27 East/West access table,
  title-holder places, qualification from Japan, South Korea and Australia
  with domestic-cup pass-down (no New Zealand clubs), multi-cycle timing,
  Asian prize money in pounds, no foreign-player cap and a bounded
  query-ceiling allowance.
- Season, Finances, Multi-season, Simulation rules and Home updated.

## Proof

### Wiki pages published / updated

| Page | What was added |
|------|----------------|
| [AFC Continental Competitions](../afc) | New page: both competitions, East/West zones, the access table with field arithmetic, who fills each place, title holders, every stage with dates and deciders, drops, cycles and the 1 August draw, the frozen season-one field, registration, bans and money, out of scope, constraints plan |
| [DR-20261223-02](../dr-20261223-02) | New Design Record with sources, the five open points and how each was settled |
| [Design Records](../design-records) | Index row |
| [Design Changelog](../design-changelog) | Entry |
| [Season](../season) | Australian, Japanese and South Korean Asian bands turned live (new Japan 1st–4th / 5th / cup and Korea 1st–3rd / 4th / cup counts; `ACLE PO` → `ACLE PS`); new §AFC competitions across the Asia-Oceania cycles; live AFC places in §Projected qualification |
| [Finances](../finances) | New §AFC prize money (dollar figures and pound conversions, wins only, paid once, worked champion total) and the query-ceiling allowance; Japanese and Korean "display only" lines updated |
| [Multi-season](../multi-season) | AFC competitions across cycles (1 August draw, latest archive, Korea feeds the following autumn, no removal mid-campaign); frozen CONMEBOL/AFC access tables |
| [Simulation rules](../simulation-rules) | AFC club competitions domain row |
| [Home](../Home) | Continental play links, including the AFC page |
| [Domestic cups and supercups](../domestic-cups) | Australia Cup, Emperor's Cup and Korea Cup rows now name a live ACL Two place; cup pass-down note; Levain Cup byes tied to the AFC draw |

### Figure check

| Figure from the issue | Where |
|-----------------------|-------|
| ACL Elite: 32 clubs, 16 West + 16 East, 8 matches each inside the zone, top 8 per zone | AFC §ACL Elite league stage |
| ACL Elite: two-leg Round of 16 inside each zone | AFC §Round of 16 |
| ACL Elite: centralised single-leg Finals (QF, SF, final), East meets West | AFC §Finals |
| ACL Two: 32 clubs, Groups A–D West and E–H East of 4, top 2 advance | AFC §Group stage |
| ACL Two: two-leg R16, QF and SF inside each zone; single-leg East v West final | AFC §Knockouts, §Final |
| August preliminaries for both | AFC §Preliminary stage (both) |
| Fixed 2026/27 East/West association access table | AFC §Access |
| Title-holder places | AFC §Title holders |
| Active-nation qualification and cup pass-down | AFC §Who fills each place; Season bands; Domestic cups |
| New Zealand clubs never take Australian places, with pass-down | AFC §Playable nations; Season §Australian place bands |
| Japan and Australia feed the upcoming autumn; South Korea the following autumn | AFC §Calendar and cycles; Season §AFC competitions across the Asia-Oceania cycles; Multi-season |
| Prize tables converted to pounds (ACL Elite and ACL Two) | Finances §AFC prize money |
| No foreign-player matchday cap | AFC §Registration, bans and money |
| Query-ceiling allowance | Finances §AFC prize money |
| Sources | DR-20261223-02 §Sources; AFC §For agents |

## Notes

- All acceptance boxes on #2291 are covered and pushed to the wiki. Formal
  verification is not needed on this docs-only issue; the `afc-access`
  predicates land on the Sim sub-issue of #2290, and the record lists them.
- **Prize figure correction.** The issue quoted a $4m ACL Elite champion
  prize and win/draw bonuses. The 2026/27 AFC regulations (Articles 52–53) pay
  the champion $10m and the runner-up $4m, and pay a bonus for wins only. The
  wiki follows the regulations; the record says why.
- **Final shape.** In ACL Elite the quarter-finals are always East v West; the
  AFC bracket allows a same-zone final, and the wiki keeps that. The ACL Two
  final is always West v East.
- **Changed bands.** Japan and South Korea now fill the real 2026/27 counts
  (4 + 1 and 3 + 1), replacing the display-only bands of DR-20261222-07 and
  DR-20261222-08. The Data, Sim and UX sub-issues should follow the new counts.
- Blocking containers #2257, #2279 and #2285 are still open, but their wiki
  rules (DR-20261222-03, -07, -08) are published, so these rules can build on
  them.
