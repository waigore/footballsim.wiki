# Evidence — issue #2366

- Issue: https://github.com/waigore/footballsim/issues/2366
- PRs: https://github.com/waigore/footballsim/pull/2383 (merged)
- Platform(s) exercised: Linux, headless seed build and tests; CI Ubuntu

## Expected

Seed Sweden with 16 Allsvenskan (`ASV`) and 16 Superettan (`SUP`) clubs,
the 64-club Svenska Cupen (`SVC`) over 32 Ettan stubs, Swedish market rows
and transfer windows, the SvFF matchday homegrown config, and real `SWE`
UEFA entrants replacing the four rank-20 stubs without changing the access
list counts.

## Proof

### Screenshots

![New League wizard desktop](images/issue-2366-new-league.png)

### Logs

```text
$ python tools/seed/pl_snapshot.py ratings --bump-version
ratings ASV: XI 143/176 (81.2%), squad 330/383 (86.2%)
ratings LL: XI 198/220 (90.0%), squad 450/520 (86.5%)
ratings SUP: XI 33/176 (18.8%), squad 72/306 (23.5%)
ratings: 18405 sheet rows, db_version 76

$ python tools/seed/pl_snapshot.py build
seed data/pl_seed.sqlite: 102 competitions, 2310 clubs, 45612 players, 62357504 bytes, db_version 76

$ python3 tools/seed/seed.py pl-snapshot verify
verify: OK

$ gd-tools test ... tests/test_sweden_seed.gd ...
[OK] All 5 test(s) passed.

$ python3 tools/constraints/check.py --domain league_setup --prove
proved 30 plants over 25 chains and 3 region(s)
```

CI on merged PR #2383 passed `constraints-lint`, `e2e-smoke` (all 54
competitions in one save), the three test shards, `ux-vlm` (new-league),
`build` and `static-lints`.

Seed checks confirm 16 `ASV` + 16 `SUP` clubs, 240 fixtures a tier, 32
`SVC` stubs, 64 round-one entrants, and four real `SWE` UEFA entrants in
their rank-20 slots. Market lint covers all 102 seeded competitions.

## Notes

- The four `SWE` UEFA entrants are Mjällby AIF (`UCL Q2CH`), Hammarby IF
  (`UEL Q2`), GAIS and IFK Göteborg (`UECL Q2MP`); overall access counts
  stay unchanged (93 real clubs and 144 stubs).
- All tasks finished: code PR #2383 merged and the Wiki sub-issue #2368 is
  resolved (DR-20261223-03). Full Swedish sim rules remain on #2365 and the
  Sweden wizard surfaces on #2367, as scoped.
