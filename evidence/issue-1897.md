# Evidence — issue #1897

- Issue: https://github.com/waigore/footballsim/issues/1897 (container: Austrian Bundesliga, 2. Liga, ÖFB-Cup and UEFA AUT)
- Sub-issues: #1898 wiki, #1899 data, #1900 sim, #1901 UX
- PRs: https://github.com/waigore/footballsim/pull/2196 (merged), https://github.com/waigore/footballsim/pull/2206 (merged), https://github.com/waigore/footballsim/pull/2209 (merged), https://github.com/waigore/footballsim/pull/2210 (merged), https://github.com/waigore/footballsim/pull/2211 (merged)
- Platform(s) exercised: headless Godot 4.7.2 on macOS and CI (Linux) desktop captures; the sim, data and container/anchor UI are shared with mobile. Mobile hardware was not exercised.

## Acceptance

| Item | Where proved |
|------|--------------|
| Austria in New League; `ABL`/`AL2`/`OFC` playable | Seed [evidence/issue-1899](issue-1899); all-league e2e smoke `SMOKE2 OK leagues=37` (incl. ABL, AL2) |
| MD 22 full-points 6/6 split with band-locked standings | [evidence/issue-1900](issue-1900) — PR #2209 |
| Austrian UECL play-off (cascade, Qualification Group host, bye club hosts leg one) | [evidence/issue-1900](issue-1900) — PR #2206 |
| Four 2. Liga reserve sides with refill arithmetic | [evidence/issue-1900](issue-1900) — PR #2210 |
| 64-club all-in-round-one ÖFB-Cup, neutral Wörthersee final, no Super Cup | [evidence/issue-1899](issue-1899), [evidence/issue-1900](issue-1900) |
| UEFA rank-13 stub supersession and live picks | [evidence/issue-1899](issue-1899), [evidence/issue-1900](issue-1900) |
| Bundesliga head-to-head tie-breaks live | [evidence/issue-1900](issue-1900) — PR #2209 |
| UX surfaces | [evidence/issue-1901](issue-1901) — PR #2211 |
| Wiki updated | [evidence/issue-1898](issue-1898) |

## Formal verification

C-GEOM-05, C-GEOM-08, C-GEOM-10 and C-GEOM-12 name Austria in `data/season_geometry_constraints.{json,md}` and the wiki mirror; `run_constraints_lint.py` and `domain_season_geometry.py --check` pass.
