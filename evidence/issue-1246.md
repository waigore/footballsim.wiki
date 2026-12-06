# Evidence — issue #1246

- Issue: https://github.com/waigore/footballsim/issues/1246
- Sub-issues: [#1247](https://github.com/waigore/footballsim/issues/1247), [#1248](https://github.com/waigore/footballsim/issues/1248), [#1249](https://github.com/waigore/footballsim/issues/1249), [#1250](https://github.com/waigore/footballsim/issues/1250)
- PRs: https://github.com/waigore/footballsim/pull/1264 (merged)
- Platform(s) exercised: macOS desktop at 1600×900, and the compact phone pose at `ui_scale` 2.2. The two `match-hud` frames are the CI live capture of the same commit.

## Expected

During a live match both teams' pass counts read on MATCH STATS as completed/attempts. Passes is the lowest-priority row; a short card keeps a five-row (three on the shortest) window and a vertical up/down rail steps through every row without moving the momentum footer. The focused player card's match line folds — desktop starts open, a phone starts folded — and the choice is remembered. A won tackle that strips the carrier counts one dispossession on that carrier beside the defender's tackle.

## Proof

### MATCH STATS: passes and the row stepper

Desktop at 1600×900, scrolled to the bottom window: `PASSES` reads `361/412` and `331/388`. The rail's up half is gold (there is somewhere to go), the down half is dim.

![Desktop MATCH STATS at the bottom window, passes visible](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1246-passes-1600.png)

The CI live capture of the same commit, used by the ux-vlm gate:

![CI live capture: match HUD](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1246-match-hud-1600.png)

![CI live capture: match HUD hidden](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1246-match-hud-hidden-1600.png)

### Player card: the match line folds

Phone pose (`730×411` design space) on first focus: the card keeps its attributes and offers a `MATCH STATS ▸` strip.

![Phone focused card with the match line folded](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1246-phone-folded.png)

One tap opens the line: passes, shots, tackles, interceptions, **DISP 4** and rating, with a down chevron in the section's corner to fold it again.

![Phone focused card with the match line open](https://raw.githubusercontent.com/wiki/waigore/footballsim/evidence/images/issue-1246-phone-open.png)

### Dispossessions

`tests/test_match_stats.gd` proves the rule in both directions:

- `test_a_won_tackle_strips_the_carrier_and_counts_a_dispossession` runs 40 challenges and asserts, for every one, that a won tackle moves the defender's tackles and the carrier's dispossessions by exactly one, while a failed or foul challenge moves neither.
- `test_an_interception_is_not_a_dispossession` proves a cut-out pass counts no dispossession.
- `test_the_dispossession_counter_survives_a_snapshot` round-trips `to_dict`/`from_dict` with the counter set.

Full impacted run: 27 suites, 761 passed, 0 failed in 2m37s under `--coverage --parallel 4`. Patch coverage 94%.

## Known gap

The season ledger (`sim_player_stat`) still carries goals, assists, shots, passes, tackles, saves and cards; it has no dispossession column, so the counter is a live-match reading carried by the match snapshot only. The design record calls this out.
