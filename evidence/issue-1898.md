# Evidence — issue #1898

- Issue: https://github.com/waigore/footballsim/issues/1898
- Container: https://github.com/waigore/footballsim/issues/1897
- Wiki commits: `34fe644` (Austria design record and rule pages), `8cec8c0` (season-geometry rows), `f9680d5` (Season: thirty-seven leagues across sixteen nations)
- Repo docs: https://github.com/waigore/footballsim/pull/2210 (`docs/data.md`, `docs/deferred.md`; merged)

## Expected

Wiki pages cover the pyramid, the 2026/27 full-points 6/6 split, the UECL play-off cascade, the reserve sides with 2. Liga refill arithmetic, the 64-club ÖFB-Cup (and no Super Cup), EU/EEA rules with the *Österreichertopf* note, ÖFB windows, Bundesliga head-to-head tie-breaks inside the split bands, and UEFA rank-13 access. In-repo docs name Austria as shipped. The Design Record links from the container theme.

## Proof

| Topic | Wiki page |
|-------|-----------|
| Design Record | [DR-20261221-02](../dr-20261221-02) (listed in [Design records](../design-records), [Design changelog](../design-changelog)) |
| Pyramid, split, play-off, reserves, tie-breaks | [Season](../season) (Austria section) |
| ÖFB-Cup 64 in round one, Wörthersee final, no Super Cup | [Domestic cups](../domestic-cups) |
| EU/EEA list, *Österreichertopf* note, ÖFB windows | [Registration](../registration) |
| UEFA rank 13: `UEL Q3MP = OFC`, `UECL Q2MP #1 = playoff` | [UEFA](../uefa) |
| Nation index | [Simulation rules](../simulation-rules) |
| Predicates C-GEOM-05/08/10/12 | [Season geometry constraints](../Season-geometry-constraints) |

- `docs/data.md`: thirty-seven leagues, sixteen nations, Austria's `ABL`/`AL2` with the DR link, 796 clubs, thirty-one cups including `OFC`.
- `docs/deferred.md`: sixteen nations ship; Austrian Regionalliga are cup stubs; Austria has no Super Cup.

```text
$ python3 tools/lint/lint_docs_words.py -> OK (every doc ≤ 500 words)
```
