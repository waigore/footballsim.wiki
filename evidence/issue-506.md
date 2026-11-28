# Evidence — issue #506

- Issue: https://github.com/waigore/footballsim/issues/506
- PRs: `fix/cup-pools-season-two` (code), wiki evidence commit
- Platform(s) exercised: desktop 1600×900 (Godot 4.7.2, headless suite plus
  xvfb shots). The cup page uses the same container rig on a phone; the phone
  rubric rides the `ux-vlm` check.

## Expected

After `NEW SEASON` with the domestic cups on:

- the five main cups' entry pools are rebuilt from that season's live tiers;
- a followed stub club keeps the same id in the same round;
- each supercup names the season before it — champion v cup winner, a double
  passing the slot to the league runner-up, and a missing cup labelled;
- a country whose cup toggle is off writes nothing.

Rules: [Domestic cups and supercups §Season two and later](../domestic-cups),
[Multi-season](../multi-season) step 7, record
[DR-20261128-36](../dr-20261128-36).

## Proof

### Screenshots

Community Shield after `NEW SEASON` — the field line reads the sources, and the
match is that season's champion (Arsenal) v the previous FA Cup winner
(Chelsea):

![Community Shield field after the rollover](images/issue-506-shield.png)

The cups hub in season two, the supercup rebuilt beside the main cups:

![Cups hub in season two](images/issue-506-hub.png)

The FA Cup page in season two — the pool is the new season's tiers:

![FA Cup page in season two](images/issue-506-fa-cup.png)

### Logs

`tools/cup_entries_shots.gd` (desktop, seed 5063) printed:

```text
ROLLOVER champion ENG-ARS1 runner ENG-AVL1 cup winner ENG-CHE1
ROLLOVER ok true
SHIELD field ["ENG-ARS1", "ENG-CHE1"]
SHIELD caption PREMIER LEAGUE 1ST · FA CUP WINNER
SHOT cup_entries_hub (1600, 900)
SHOT cup_entries_shield (1600, 900)
SHOT cup_entries_fa_cup (1600, 900)
```

`gd-tools test tests/test_cup_entries.gd` — 8 tests, all passing:

| Test | Acceptance covered |
|------|--------------------|
| `test_the_pools_rebuild_from_the_live_tiers` | every pool's entrant count and tier membership: FA Cup 80/44, Carabao 4/68/11/9 |
| `test_the_carabao_byes_follow_the_league_places_when_europe_is_off` | the 9/11 split with Europe off reads the league places |
| `test_the_shield_names_last_seasons_champion_and_cup_winner` | champion v cup winner, and the named reading |
| `test_a_double_falls_back_to_the_league_runner_up` | a double passes the slot down, labelled `WINNER IN` |
| `test_a_missing_cup_winner_falls_back_to_the_next_place` | a cup that never ran, labelled `FA CUP OFF` |
| `test_a_stub_keeps_its_id_in_the_new_pool` | stub id stability across the rollover |
| `test_the_cup_page_carries_the_field_line` | the cup page draws `FIELD …` from the stored sources |
| `test_cups_that_are_off_write_nothing` | the toggle-off rule |

The same work also passed `test_league_cups.gd`, `test_cup_season.gd`,
`test_season_rollover.gd`, `test_pl_seed.gd` and `test_league_cup_ui.gd`
(43 + 32 tests), so season one's frozen pools and priors are unchanged. Patch
coverage on the change: 85% (gate 80%).

## Notes

- The slot lists are data: each cup's `rules` carries `entry` (per round, an
  ordered slot list) or `pairing` (per round, a league place or a cup result),
  written by `tools/cup_seed_data.py` into the regenerated seed.
- `LeagueCupEntries.regenerate` runs in `SeasonRollover` after the Europe
  regeneration and before the cups draw, writes `competition_member`, and stamps
  each club's round and source into `save_meta.cup_entries`; the cup sheet reads
  that back as the `FIELD …` line.
- Season one's pools and supercup priors are untouched: the rebuild runs only at
  a rollover, and a save whose seed predates the slot lists keeps its pools.
- Out of scope, as the issue says: UEFA entrants and pots (#481, shipped), and
  cup-tied.
