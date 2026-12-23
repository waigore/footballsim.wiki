# Evidence — issue #2281

- Issue: https://github.com/waigore/footballsim/issues/2281 (container https://github.com/waigore/footballsim/issues/2279)
- PRs: none (wiki-only issue)
- Platform(s) exercised: wiki documentation

## Expected

Write Japan's 2026/27 rules on the wiki before the Data, Sim and UX sub-issues
of #2279 land:

- A new Design Record and Design Changelog entry with sources.
- Season, Domestic cups and supercups, Registration and associations, and
  Finances pages updated with every figure: 20-club J1 and J2 (38 matchdays
  each), the August–May schedule and the mid-December to February winter
  break, 3 down from J1 (18th–20th), 2 up plus the J2 3rd–6th play-offs where
  the higher seed goes through on a draw after 90 minutes (no extra time), 3
  down from J2 against the J3 stub floor, the J1 table order (points, goal
  difference, goals scored, head-to-head, disciplinary points, lots),
  display-only Asian bands, the 64-club Emperor's Cup ending in early December
  before the break, the 60-club Levain Cup with Asian byes and single-leg
  rounds, unlimited foreign registration with matchday caps of 5 (J1) and 4
  (J2) in league matches only and uncapped cup ties, the eight Partner Nation
  exemptions, transfer windows, prize pools and the query-ceiling allowance.

## Proof

### Wiki pages published / updated

| Page | What was added |
|------|----------------|
| [DR-20261222-07](../dr-20261222-07) | New Design Record with real 2026/27 J.League and JFA sources |
| [Design Records](../design-records) | Index row |
| [Design Changelog](../design-changelog) | Entry |
| [Season](../season) | §Japan on the August–May cycle (Season Start, winter break dates, no cup tie inside the break, late finish) and §Japanese place bands (clubs, 18th–20th down from J1, table order, disciplinary points, J1 Promotion Play-offs, Asian bands) |
| [Domestic cups and supercups](../domestic-cups) | 64-club Emperor's Cup and 60-club Levain Cup rows, entry pools, single-leg rounds, round dates, byes, calendar note and the display-only ACL Two place |
| [Registration and associations](../registration) | Japan (JFA) in the associations list, windows row, §Japanese foreign-player rules with the 5 / 4 league matchday caps, uncapped cup ties and the Partner Nations |
| [Finances](../finances) | §Japanese prize pools, windows and query ceilings (+30 at most, ratchet to measured + 2) |

### Figure check

| Figure from the issue | Where |
|-----------------------|-------|
| 20-club J1 and J2, 38 matchdays | Season §Japanese place bands |
| August–May schedule, mid-December to February break | Season §Japan on the August–May cycle |
| J1 18th–20th down; J2 top 2 up; J2 3rd–6th single-leg play-offs, higher seed hosts and goes through on a draw, no extra time | Season §Japanese place bands; DR-20261222-07 §Change 4–5 |
| J2 18th–20th against the J3 stub floor | Season §Japanese place bands |
| Tiebreakers: points, goal difference, goals scored, head-to-head, disciplinary points, lots | Season §Japanese place bands |
| Display-only Asian bands | Season §Japanese place bands; Domestic cups §Cup winners and Europe |
| Emperor's Cup: 64 clubs (20 J1 + 20 J2 + 20 J3 stubs + 4 prefectural stubs), all enter round 1, single-leg rounds, early-December final before the break | Domestic cups §What a save runs and §Entrants; DR-20261222-07 §Change 7 |
| 60-club Levain Cup with Asian byes and single-leg quarter-finals and semi-finals | Domestic cups §Entrants; DR-20261222-07 §Change 8 |
| Unlimited registration; matchday caps 5 (J1) and 4 (J2) in league matches only; cup ties uncapped | Registration §Japanese foreign-player rules; DR-20261222-07 §Change 9 |
| Partner Nations `THA`, `VIE`, `MYA`, `CAM`, `SIN`, `IDN`, `MAS`, `QAT` | Registration §Japanese foreign-player rules |
| Windows 29 June – 16 September and 1 February – 3 March | Registration §Windows; Finances |
| Prize pools | Finances §Japanese prize pools |
| Query-ceiling allowance | Finances §Japanese prize pools, windows and query ceilings |

## Notes

All acceptance boxes on #2281 are covered and pushed to the wiki. Formal
verification is not needed on this docs-only issue; the predicates land on the
Sim sub-issue of #2279. The record notes the places where the accepted container
design deliberately differs from the real 2026/27 regulations (disciplinary
points in the table order, Qatar as a Partner Nation, a 64-club Emperor's Cup
with an early-December final, single-leg Levain Cup quarter-finals and
semi-finals, and uncapped cup ties).

## Revision

After review, the page and Design Record were corrected to match the accepted
container design (#2279): J1 relegation is 18th–20th (not 16th–18th), the
Emperor's Cup is a 64-club field with all clubs entering round 1 and an
early-December final before the winter break (not 88 clubs with a New Year's Day
final inside the break), the Levain Cup quarter-finals and semi-finals are
single-leg (not two-leg), and Emperor's Cup and Levain Cup ties are uncapped
(not keeping each club's league cap).

## Revision 2 (wiki commit `23f6d99`)

The reviewer flagged two problems on [Domestic cups and supercups](../domestic-cups):
the Emperor's Cup semi-finals and the Levain Cup quarter-finals were both on
11 November 2026, which clashes because the two cups share the same 60 clubs;
and the calendar paragraph put the Emperor's Cup quarter-finals in November
while the round-dates table says 21 October.

What changed:

- Emperor's Cup semi-finals moved from 11 November to **18 November 2026**
  (a Wednesday). The Levain Cup quarter-finals stay on 11 November.
- The calendar paragraph now reads: round of 16 and quarter-finals in October,
  semi-finals on 18 November, final in early December; Levain Cup
  quarter-finals on 11 November, then a pause until the March semi-finals.

All twelve season-one round dates of the two cups are now on different days,
and each cup's rounds run in order (Emperor's Cup: 19 Aug, 26 Aug, 7 Oct,
21 Oct, 18 Nov, 9 Dec; Levain Cup: 2 Sep, 29 Sep, 28 Oct, 11 Nov, 24 Mar,
8 May). Season, Registration, Finances and DR-20261222-07 give no round dates
beyond the early-December final, so they needed no change. J1/J2 rules are
unchanged.
