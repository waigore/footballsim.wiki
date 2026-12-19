# Evidence — issue #2076

- Issue: https://github.com/waigore/footballsim/issues/2076
- Parent: https://github.com/waigore/footballsim/issues/2074
- PRs: https://github.com/waigore/footballsim/pull/2093 (merged)
- Platform(s) exercised: headless Python checks; live 1600×900 desktop captures; Linux/xvfb CI live capture and VLM grading.

## Expected
Every pose captured by `ux_catalogue_shots` maps to a graded catalogue screen; each catalogue screen has its own pose and can be captured on its own; each UI script maps only to the screen that displays it. The gate grades `league-interest-news`, `league-jobs-pick` and `league-setup`, and the ToI News shot shows injury, suspension, job and transfer saga cards.

## Proof
### Screenshots
![ToI News](images/issue-2074-league-interest-news.png)
![Appoint manager](images/issue-2074-league-jobs-pick.png)
![Set up teams of interest](images/issue-2074-league-setup.png)

The ToI News capture shows one injury card, one suspension card, one job card with a real manager and one transfer saga card in the 2×2 desktop grid. The job picker and league setup captures come from the new `league-jobs-pick` and `league-setup` catalogue screens, each independently capturable with `--screens=<id>`.

### Logs
```text
python3 tools/ux_vlm/test_catalogue.py
test_catalogue: OK

python3 tools/ux_vlm/pr_gate.py --base origin/main --list-affected
league-interest-news

godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots --screens=league-jobs-pick
SHOT league-jobs-pick (1600, 900)

godot --path . --resolution 1600x900 --script res://tools/shots/run.gd -- --theme=ux_catalogue_shots
SHOT × 31 (30 catalogue screens plus league_rules_what_if), 8s locally

CI on PR #2093: ux-vlm pass (live capture, Evidence SHA-256 matched for
league-interest-news, VLM pass).
```

## Notes
- Merged as PR #2093 on 2026-12-19.
- Design Record: [DR-20261219-03](dr-20261219-03).
- Catalogue grew from 27 to 30 screens; `MAX_PR_IMAGES = 30`. `tools/ux_vlm/test_catalogue.py` checks two-way pose parity, independent capture guards, `need_season` coverage and strict ownership of `interest_news_card.gd`, `league_job_pick_sheet.gd` and `league_setup_sheet.gd`.
- Shared container evidence: [evidence/issue-2074](evidence/issue-2074).
