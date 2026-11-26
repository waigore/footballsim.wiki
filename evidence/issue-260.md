# Evidence — issue #260

- Issue: https://github.com/waigore/footballsim/issues/260
- PRs: [262](https://github.com/waigore/footballsim/pull/262) (code, merged),
  [263](https://github.com/waigore/footballsim/pull/263) (docs follow-up, merged),
  [264](https://github.com/waigore/footballsim/pull/264) (podium paint, merged)
- Platform(s) exercised: macOS arm64, 1600x900 (headless suite + rendered shots)

## Expected

Place bands, the 2026/27 play-off brackets and the membership swap resolve for
any contiguous English stack; the save shows who belongs where afterwards; no
second season starts; Germany's Relegation and England's brackets coexist.

## Proof

### Screenshots

Championship table with its own legend (`UP`, `PLO`, `REL`):

![Championship table](images/issue-260-table-championship.png)

Five-tier podium with each league's play-off line:

![Podium](images/issue-260-podium.png)

### Logs

```
$ HOME=/tmp/gdhome1 gd-tools test --parallel 2 tests/test_english_pyramid.gd
Test Results
Total  Passed  Failed  Skipped  Duration
   20      20       0        0     3.14s
[OK] All 20 test(s) passed.

$ godot --path . --script res://tools/english_pyramid_shots.gd
SHOT issue260_table_championship 3703755679 1600x900
SHOT issue260_podium 1334521605 1600x900
EXIT season=pyramid-evidence-2 brackets=4 swaps=4
```

The suite pins, per tier and per seed:

- the bands (`zone()`) for every English tier and the untouched Premier League;
- the bracket shape and its places (six-team eliminators + two-leg semis; the
  four-team semis; the National League's one-leg ladder);
- one seed settling one bracket, and the shared shootout being deterministic;
- the swap keeping every tier its size (20/24/24/24/24), the play-off winner
  moving up, the drop moving down, the National League's bottom four staying;
- a lone tier settling nothing, an unplayed calendar settling nothing, and a
  re-applied swap moving nobody;
- a reopened season reading the same end from the save's `linked_end` stamp.

## Notes

- The tables on the shots are a **layout** sample: the shot tool writes a fixed
  result into every fixture so the season can be read without playing 2 588
  games, which is why one club shows 46 wins and no draws. The bands, the
  play-off lines and the swap are the real ones.
- The four brackets settled on the evidence seed (`brackets=4`, `swaps=4`):
  Championship → Premier League, League One → Championship, League Two → League
  One, National League → League Two.
- The table legend and the podium read each competition's own `league_rules`
  row, so a lower tier paints promotion and play-offs instead of European
  places it does not have.
- Germany keeps its own lane: the 16th-vs-3rd Relegation is settled by
  `LeagueRelegation` and `LeaguePromotion`; both read the same `LeagueTiers`
  graph, so the two countries share a save.
