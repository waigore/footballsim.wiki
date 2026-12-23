# Evidence — issue #2357

- Issue: https://github.com/waigore/footballsim/issues/2357 (container https://github.com/waigore/footballsim/issues/2356)
- PRs: none (wiki-only issue)
- Platform(s) exercised: wiki documentation

## Expected

Publish Denmark's 2026/27 rules on the wiki before the Data (`#2358`), Sim (`#2359`) and UX (`#2360`) sub-issues land:

- New Design Record `DR-20261223-01` and Design Changelog entry.
- Season, Domestic cups and supercups, UEFA, Registration and associations, Finances, Simulation rules, Design Records and Design Changelog updated with the 3F Superliga and Betinia Liga 6/6 splits, Danish tiebreaks, dynamic European play-off, trimmed 58-club DBU Pokalen and UEFA rank-16 access.
- Evidence linked from the home index.

## Proof

### Wiki pages published / updated

| Page | What was added |
|------|----------------|
| [DR-20261223-01](../dr-20261223-01) | New Design Record for Denmark 2026/27 |
| [Design Records](../design-records) | Newest-first index row |
| [Design Changelog](../design-changelog) | Prepend entry |
| [Season](../season) | §Danish place bands (both 6/6 splits, club lists, tiebreaks, split dividers, dynamic European play-off + worked rank-16 table, non-contiguous bands, Europe, registration, simplifications), §Standings named exception, Shipped game count (54 leagues / 25 nations), Out of scope |
| [Domestic cups and supercups](../domestic-cups) | DBU Pokalen row, entry pool (holder swap, Round 2 separation, hosting, Parken final), hosting table, tie settlement, calendar, season-two pool, three play-off exceptions (`C-GEOM-08` wording) |
| [UEFA club competitions](../uefa) | Sixteen shipped associations, stub counts (93 real / 144 stubs), Denmark rank-16 subsection, play-off slot scope (NED, AUT, DEN), season-two table |
| [Registration and associations](../registration) | Twenty-five associations, Denmark (DBU) windows row, no foreign/non-EU cap, Danish registration paragraph, no permit floor |
| [Finances](../finances) | Danish prize pools (`DSL`, `DSL2`, `DBP`), market knobs and windows |
| [Simulation rules](../simulation-rules) | Season and Domestic cups rows name Denmark |
| [Evidence](../Evidence) | Home index row for #2357 |

### Figure check

| Figure from the issue | Where |
|-----------------------|-------|
| `DSL` 12 clubs, 22 matchdays, split after MD 22, full points, +10 matchdays, 192 fixtures, 11th–12th relegated, band-locked | Season §Danish place bands |
| `DSL2` 12 clubs, same 22+10 split, 1st–2nd up, 11th–12th `RELEGATED` closed floor, no B-teams | Season §Danish place bands |
| Tiebreaks points → GD → GF → total away goals scored (`away_gf`) → club name; no H2H; no deciding play-off | Season §Standings; Season §Danish place bands |
| Dynamic European play-off: live season + 1 `playoff` slot, skipped reasons, host/guest rule, 7th → 8th when 7th won `DBP`, single leg, walkover, worked rank-16 table | Season §Danish place bands; UEFA §Denmark; Domestic cups §Cup winners and Europe |
| Non-contiguous Superliga table bands 3rd and 7th (`ECL PLAY-OFF`, shifting 4th/8th), 11th–12th `REL` | Season §Danish place bands |
| DBU Pokalen 58 clubs: R1 52 (26 ties) → R2 32 (26 winners + 6), holder swap, R2 `DSL`-vs-`DSL` separation, R16, two-leg QF/SF, Parken final on Ascension Day (2027-05-06), lower hosting through R16, `draw` QF/SF, `neutral` final, no Super Cup | Domestic cups §What a save runs, §Entrants, §Hosting, §Settling, §Calendar, §Season two and later |
| UEFA rank-16: stubs replaced, `UCL Q2CH = 1st`, `UEL Q2 = DBP`, `UECL Q2MP = 2nd + play-off winner`, live refill | UEFA §Denmark; Season §Danish place bands |
| EU/EEA 25-man list, no foreign cap; windows 15 Jun–2 Sep, 2 Jan–2 Feb; market knobs `DSL` 1.8/£17/£16M, `DSL2` 0.9/£8/£2M, `DBP` £1.5M | Registration §Denmark; Finances §Danish prize pools |

## Notes

Wiki-only issue: all wiki tasks are pushed. Formal verification is N/A on this
docs-only sub-issue per #2357; the `C-GEOM-08`, `C-GEOM-12` and new `C-GEOM`
predicate rows, their repo mirrors and the `C-GEOM-08` registry update land on
the Sim sub-issue (`#2359`) and the seed/market rows on Data (`#2358`). The
in-repo docs (`docs/data.md`, `docs/requirements.md` non-goals count and the
deferred notes) name Denmark as shipped when the Data, Sim and UX work lands,
as the acceptance line states.
