# Evidence — issue #1892

- Issue: https://github.com/waigore/footballsim/issues/1892
- Sub-issues: [#1893 wiki](issue-1893), [#1894 data](issue-1894), [#1895 simulation](issue-1895), [#1896 screens](issue-1896)
- Design record: https://github.com/waigore/footballsim/wiki/dr-20261217-04
- Merged PRs: #2090, #2091, #2092, #2110, #2188, #2190, #2192, #2193, #2199, #2202, #2212 (and #2197, which split CI test shards so these suites fit the 8-minute cap)
- Platform(s): desktop captured; mobile shares the same layout code and the landscape phone viewport is covered by unit tests, but has not been exercised on hardware

## Expected

From #1892, a player can include Czechia in New League and play Chance Liga
(`CZ1`), Chance Národní Liga (`CZ2`) and the MOL Cup (`CZC`). Matchday 30 locks a
three-band split (1–6 play on, 7–10 stay locked, 11–16 play on), the final table
stays in band order, and two-leg barrages pair Chance Liga 14th with Chance
Národní Liga 3rd and 15th with 2nd. Slavia Prague B and Baník Ostrava B follow
the reserve rules. The MOL Cup is a 48-club single-leg knockout with a neutral
final, and Czechia has no Super Cup. The five Czech UEFA stubs become real
Chance Liga clubs. The FAČR 5-non-EU matchday cap and the LFA head-to-head
order are live.

## Proof

A Czechia save played through matchday 32 and the MOL Cup semi-finals on desktop
(1600×900):

![Chance Liga table after the split](images/issue1892-czech-table_split.png)

The table shows the two locked dividers, `1-6 / 7-10 LOCKED` and
`7-10 LOCKED / 11-16`. The middle band stays on 30 games while the other two
bands reach 32.

![MOL Cup at the semi-finals](images/issue1892-czech-cup.png)

![Domestic cups: the MOL Cup only, no Super Cup](images/issue1892-czech-cups.png)

![Chance Liga rules with the LFA head-to-head order](images/issue1892-czech-rules_h2h.png)

![Club registration reads MATCHDAY MAX 5 NON-EU](images/issue1892-czech-registration.png)

![Today's fixtures for Chance Liga](images/issue1892-czech-hub.png)

Per-area proof is on the sub-issue pages linked above.

## Notes

The legend overlap at the foot of the table is a local macOS capture artifact.
CI's Linux capture of the same legend code renders cleanly (PR #2202).
PR #2212 reconciled the FAČR cap to the agreed on-pitch rule: a Czech club's
starting eleven and every live substitution keep at most five non-EU players
on the pitch, with the named bench uncapped, matching the wiki, design record
and `C-LINEUP-13`. The four Czech suites (32 tests) pass on `main`.
ČFL / MSFL stay cup stubs, and the 7th–10th prize bracket is out of scope
([DR-20261217-04](../dr-20261217-04)).
