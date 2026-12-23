# Evidence — issue #2368

- Issue: https://github.com/waigore/footballsim/issues/2368 (container https://github.com/waigore/footballsim/issues/2364)
- PRs: none (wiki-only issue)
- Platform(s) exercised: wiki documentation

## Expected

Publish Sweden's 2026/27 rules on the wiki before the Data (`#2366`), Sim (`#2365`) and UX (`#2367`) sub-issues land:

- New Design Record `DR-20261223-03` and Design Changelog entry, linked from the container theme (#2364).
- Season, Multi-season, Domestic cups and supercups, UEFA, Registration and associations, Finances, Season geometry constraints and Simulation rules updated with the Allsvenskan / Superettan calendar-year pyramid, the shared calendar-year rollover, the two-stage play-off, the 64-club Svenska Cupen (deferred group stage, no Super Cup), SvFF tiebreakers, the *hemmafostrade* matchday rule, transfer windows and UEFA rank-20 access.
- Evidence linked from the home index.

## Proof

### Wiki pages published / updated

| Page | What was added |
|------|----------------|
| [DR-20261223-03](../dr-20261223-03) | New Design Record for Sweden 2026/27 |
| [Design Records](../design-records) | Newest-first index row |
| [Design Changelog](../design-changelog) | Prepend entry |
| [Season](../season) | §Swedish calendar-year cycle (Sweden) (shared calendar-year path, December rollover, June handoff); §Standings Sweden named exception; Linked tiers row; §Swedish place bands (2026) (both leagues, club lists, bench of 9, two-stage play-off table, Europe cascade table, registration, simplifications); `sweden_playoff` format row; Shipped game count (56 leagues / 26 nations); Out of scope |
| [Multi-season](../multi-season) | Calendar-year cycle row covers Sweden; `sweden` cycle shares Norway's path; `SWEDEN SEASON COMPLETE` podium door |
| [Domestic cups and supercups](../domestic-cups) | Svenska Cupen in intro, What a save runs, Entrants (64 all-in-R1, draw-day tier, deferred group stage, no Super Cup), Draw, neutral Strawberry Arena final, Settling, Calendar, Cup winners → UEL Q2, season-one slot, Season two pool |
| [UEFA club competitions](../uefa) | Seventeen shipped associations, stub counts (97 real / 140 stubs), Sweden rank-20 subsection (season-one stubs, shape, cross-cycle lookup, carried-over fallback), season-two table and calendar-year bullet |
| [Registration and associations](../registration) | Twenty-six associations, Sweden (SvFF) windows row and calendar-year note, squad-list rule row, Sweden paragraph, §Swedish homegrown matchday rule, no permit floor |
| [Finances](../finances) | Swedish prize pools (`ASV`, `SUP`, `SVC`), market knobs and windows |
| [Season geometry constraints](../Season-geometry-constraints) | Sweden paragraph mapping the agreed shape to `C-GEOM-01/03/04/05/06/08`, the next free `C-GEOM` for `sweden_playoff`, `C-ROLL-01/02` and `C-UEFA-10` |
| [Simulation rules](../simulation-rules) | Season and Domestic cups rows name Sweden |
| [Evidence](../Evidence) | Home index row for #2368 |

### Figure check

| Figure from the issue | Where |
|-----------------------|-------|
| `ASV` 16 clubs, 30 matchdays, April–November, bench of 9, 15th–16th down, 14th to play-off final, `LINKED TIER INACTIVE` on an `ASV`-only save | Season §Swedish place bands |
| `SUP` 16 clubs, 30 matchdays, 1st–2nd up, 15th–16th closed floor, no B-teams | Season §Swedish place bands |
| December rollover independent of the August–May `EUROPE` cycle; June rollover reads latest completed `ASV` archive + May `SVC` winner | Season §Swedish calendar-year cycle; Multi-season; UEFA §Sweden |
| Two-stage play-off: `SUP` 3rd v 4th (4th hosts leg 1) → winner v `ASV` 14th (Superettan side hosts leg 1), aggregate, no away goals, extra time then penalties, skipped on `ASV`-only | Season §Swedish place bands; Season §The play-offs |
| `SVC` 64 all-in-R1 (16 + 16 + 32 Ettan stubs), lower hosting through SF, extra time then penalties, neutral Strawberry Arena final, UEL Q2, deferred 8×4 group stage, no *Svenska Supercupen* | Domestic cups (all tables) |
| Tiebreakers points → GD → GF → head-to-head → club name; deciding play-off omitted | Season §Standings |
| EU/EEA 25-man list; matchday ≥50% homegrown (strict majority if odd), max 9 non-homegrown; windows `01-29..03-25`, `07-07..08-31` | Registration §Sweden, §Swedish homegrown matchday rule |
| UEFA rank 20: `UCL Q2CH = 1st`, `UEL Q2 = SVC`, `UECL Q2MP = 2nd & 3rd`, standard cascade, four `SWE` stubs replaced, live cross-cycle refill | UEFA §Sweden; Season §Swedish place bands |
| Market rows `ASV` 1.8/£18/£16M, `SUP` 0.95/£9/£2.5M, `SVC` £2M | Finances §Swedish prize pools |

## Notes

Wiki-only issue: all wiki tasks are pushed. Formal verification is N/A on this
docs-only sub-issue per #2368; the predicate rows, registry and repo mirrors
land on the Sim sub-issue (`#2365`) and the seed/market rows on Data (`#2366`).
The in-repo docs (`docs/data.md` shipped-nation counts and constraint mirrors)
name Sweden as shipped when the Data, Sim and UX work lands, as the acceptance
line states ("when the feature lands"), matching the Denmark wiki issue #2357.
