# Evidence — issue #2074

- Issue: https://github.com/waigore/footballsim/issues/2074
- Sub-issues: https://github.com/waigore/footballsim/issues/2075 · https://github.com/waigore/footballsim/issues/2076
- PRs: https://github.com/waigore/footballsim/pull/2093 (open)
- Platform(s) exercised: headless macOS tests; live 1600×900 desktop captures for ToI News, league setup and the job picker; 913×411 at 2× phone captures of ToI News.

## Expected
Flat ToI News cards (injury, suspension, job and club-level transfer) show the club flag inline before the club name with clear air above and below on desktop and phone, and a no-flag club sits flush at the inset. The UX visual gate grades every captured pose, maps each UI script to the screen that displays it, and grades `league-interest-news`, `league-jobs-pick` and `league-setup`.

## Proof
### Screenshots
![ToI News desktop](images/issue-2074-league-interest-news.png)
![ToI News phone](images/issue-2074-toi-news-phone.png)
![ToI News flat cards phone](images/issue-2074-toi-news-flat-cards-phone.png)
![Appoint manager](images/issue-2074-league-jobs-pick.png)
![Set up teams of interest](images/issue-2074-league-setup.png)

The desktop ToI News capture shows all four card types together (transfer saga, job, suspension, injury), with each flat card drawing its flag on the club-name line and the headline and detail clear below. The scrolled phone capture shows the job, suspension and injury cards with the same inline flag and clear bands. The job picker and setup captures show their new graded screens.

### Logs
```text
python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK

gd-tools test tests/test_league_interest_news.gd tests/test_league_interest_sagas.gd
[OK] All 27 test(s) passed.

gd-tools test tests/test_league_interest_news.gd tests/test_league_interest_sagas.gd tests/test_league_setup.gd tests/test_jobs_ui.gd tests/test_league_sheets.gd tests/test_league_surface.gd tests/test_ui_body_board.gd tests/test_shots_catalogue.gd
[OK] All 278 test(s) passed.

python3 tools/lint/lint_ui.py
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

python3 tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

python3 tools/lint/lint_no_comments.py
All 1011 in-scope .gd files are comment-free.
```

## Notes
- Design Records: [DR-20261219-02](dr-20261219-02), [DR-20261219-03](dr-20261219-03).
- Wiki updates: UX — League season, UX — Visual rubrics, Design Records, Design Changelog, Evidence.
- ToI News and league setup are `flow` screens with right-side primary CTAs; the job picker is `browse`. `tools/ux_vlm/test_catalogue.py` checks pose↔catalogue parity, independent capture guards, `need_season` coverage and script ownership.
