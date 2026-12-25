# Evidence — issue #2613

- Issue: https://github.com/waigore/footballsim/issues/2613
- Parent container: https://github.com/waigore/footballsim/issues/2611
- PRs: https://github.com/waigore/footballsim/pull/2615 (merged club-colour accenting), https://github.com/waigore/footballsim/pull/2631 (unit tests and coverage)
- Design Record: [DR-20261225-17](dr-20261225-17)
- Platform(s) exercised: Linux headless Godot 4.7.2 (`gd-tools test`) and rendered desktop/compact-phone captures (1600x900, 411x914, 913x411)

## Expected

Player and Manager encyclopedia pages show Option B club-colour accenting from each person's live current club: attached players and seated managers follow their club, loaned players follow the loanee club, transferred players and moved managers follow the new club, and caretakers follow the seated club. Free agents and unemployed or retired managers fall back to the neutral wiki look, and an open page refreshes on a `data` state change without jumping scroll.

## Proof

### Screenshots

#### Player — attached to Manchester United (red ribbon, wash, swatch and body accents)

![Attached player page on desktop](images/issue-2613-player-attached-desktop.png)

![Attached player page on compact phone portrait](images/issue-2613-player-attached-phone-portrait.png)

![Attached player page on compact phone landscape](images/issue-2613-player-attached-phone-landscape.png)

#### Player — changed club to Chelsea (open page refreshes on a `data` change and follows the new club)

![Changed-club player page on desktop](images/issue-2613-player-changed-desktop.png)

![Changed-club player page on compact phone portrait](images/issue-2613-player-changed-phone-portrait.png)

![Changed-club player page on compact phone landscape](images/issue-2613-player-changed-phone-landscape.png)

#### Player — free agent (neutral chrome, no ribbon or wash, gold tick and FREE AGENT subtitle)

![Free-agent player page on desktop](images/issue-2613-player-free-agent-desktop.png)

![Free-agent player page on compact phone portrait](images/issue-2613-player-free-agent-phone-portrait.png)

![Free-agent player page on compact phone landscape](images/issue-2613-player-free-agent-phone-landscape.png)

#### Manager — seated at Manchester United (club palette in header and body)

![Attached manager page on desktop](images/issue-2613-manager-attached-desktop.png)

![Attached manager page on compact phone portrait](images/issue-2613-manager-attached-phone-portrait.png)

![Attached manager page on compact phone landscape](images/issue-2613-manager-attached-phone-landscape.png)

#### Manager — changed club from Manchester United to Chelsea (live `data` refresh follows the new club)

![Changed-club manager page on desktop](images/issue-2613-manager-changed-desktop.png)

![Changed-club manager page on compact phone portrait](images/issue-2613-manager-changed-phone-portrait.png)

![Changed-club manager page on compact phone landscape](images/issue-2613-manager-changed-phone-landscape.png)

#### Manager — caretaker at Arsenal (follows the seated club palette)

![Caretaker manager page on desktop](images/issue-2613-manager-caretaker-desktop.png)

![Caretaker manager page on compact phone portrait](images/issue-2613-manager-caretaker-phone-portrait.png)

![Caretaker manager page on compact phone landscape](images/issue-2613-manager-caretaker-phone-landscape.png)

#### Manager — unemployed (neutral chrome, no ribbon or wash, gold tick)

![Unemployed manager page on desktop](images/issue-2613-manager-unemployed-desktop.png)

![Unemployed manager page on compact phone portrait](images/issue-2613-manager-unemployed-phone-portrait.png)

![Unemployed manager page on compact phone landscape](images/issue-2613-manager-unemployed-phone-landscape.png)

#### Manager — seed fallback outside a save (follows the club palette)

![Seed fallback manager page on desktop](images/issue-2613-manager-seed-fallback-desktop.png)

![Seed fallback manager page on compact phone portrait](images/issue-2613-manager-seed-fallback-phone-portrait.png)

![Seed fallback manager page on compact phone landscape](images/issue-2613-manager-seed-fallback-phone-landscape.png)

### Logs

```text
gd-tools test tests/test_wiki_model.gd -> PASS (20 tests: attached, loaned, recalled, transferred and free-agent player palettes; seed fallback manager palette)
gd-tools test tests/test_jobs_ui.gd -> PASS (23 tests: seated manager, caretaker, unemployed, retired, moved manager and snapshot fallback palettes)
gd-tools test tests/test_wiki_screen.gd -> PASS (36 tests: open Player page refreshes its palette on a data change)
gd-tools test tests/test_wiki_season.gd -> PASS (46 tests: open Manager page refreshes its palette on a data change without jumping scroll)
python3 tools/ci/select_impacted_tests.py --check-complete -> graph impact complete
python3 tools/lint/lint_no_comments.py -> OK
python3 tools/lint/lint_arch.py -> OK
python3 tools/lint/lint_ui.py -> OK
python3 tools/ui/make_ui_palette.py --check -> OK
python3 tools/ux_vlm/test_catalogue.py -> OK
```

## Notes

The club-colour UI implementation merged in PR #2615 under DR-20261225-17, with the `ux-visual-rubrics` wiki follow-up already updated. PR #2631 adds the Player and Manager palette cases and live-refresh tests that were missing from the merged PR. Screenshots were captured from a generated season save with the player moved between clubs, a free agent state, a manager moved between clubs, a caretaker, an unemployed manager and a seed-only fallback manager, at desktop 1600x900 and compact phone 411x914 and 913x411.
