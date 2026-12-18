# Evidence — issue #1919

- Issue: https://github.com/waigore/footballsim/issues/1919
- Sub-issues: https://github.com/waigore/footballsim/issues/1920 · https://github.com/waigore/footballsim/issues/1921
- PRs: https://github.com/waigore/footballsim/pull/1932 (data, merged) · https://github.com/waigore/footballsim/pull/1934 (UX, merged; replaces the feature-branch-only squash #1933) · https://github.com/waigore/footballsim/pull/2034 (revision, merged)
- Platform(s) exercised: headless Linux tests plus live 1280×720/1600×900 desktop, 730×411 landscape phone and 360×640 portrait phone captures on a competitive matchweek.

## Expected
Today's Fixtures, Results and Match Report surface up to three whole-day headline cards and at most one sub-line storyline tag per qualifying row, Suggest Watches additively arms top picks from matchweek one, and every competitive Match Report shows a 1–2 line Match Story header; friendlies, forfeits and voids emit none. The pre-season window stays dark. Formal `storyline` checks (C-STORY-01..12) prove truthfulness, priority, headline bounds, determinism and pre-season exclusion; wiki and Design Record updated.

## Revision proof
The owner-reported defects on `main` are fixed:

- Results roundups now render the `TODAY'S STORIES` heading and 1–3 headline cards through `ReportBoard` (no blank gap).
- The retired `TOP-6` row tag is gone from `PlanRow`; storyline tags use the shared pill only.
- `HeadlineCard` fills the competition short code, centres pill text inside its pill, clears the touch watch chip, and touch sheets clear the global search field (hint, full-width Suggest Watches band, headlines, roundup and report scoreline).
- `MatchStoryCopy` uses one phase-aware `STREAK` branch with real club names, English ordinals (`91st`), and no false "at home" on away wins; table-band tags wait for a played sample so matchweek one stays quiet. The raw predicate mirrors that boundary.
- Leaving a Match Report hides its header flags before Results paints.

### Screenshots (competitive matchweek, 22/AUG/2026, GW 2)
Today's Fixtures desktop (headlines, Suggest Watches, row tags):
![hub desktop](images/issue-1919-hub-desktop.png)

Today's Fixtures landscape (2-column strip) and portrait (1-column, full-width Suggest Watches):
![hub landscape](images/issue-1919-hub-landscape.png)
![hub phone](images/issue-1919-hub-phone.png)

Suggest Watches armed the two headline picks on portrait:
![hub suggest phone](images/issue-1919-hub-suggest-phone.png)

Results roundup desktop and portrait (stories, row tags, report cue):
![results desktop](images/issue-1919-results-desktop.png)
![results phone](images/issue-1919-results-phone.png)

Match Report desktop and portrait (Match Story panel, captions shifted, clear of search):
![report desktop](images/issue-1919-report-desktop.png)
![report phone](images/issue-1919-report-phone.png)

### Logs
```text
python tools/constraints/check.py --domain storyline --check --print-summary
12 predicates, 12 with tiers, 0 deferred, 0 plants, 0 controls, 0 alloy maps

gd-tools test (impacted suites)
[OK] All 511 test(s) passed.

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (92% vs 80% required)

python tools/lint/lint_arch.py
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).

python tools/lint/lint_ui.py
canvas points: 180 (outside allowlist: 0; fixed ceiling 180)
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).

python tools/lint/lint_entity_doors.py
entity-doors: 52 surfaces clean

xvfb-run -a godot --path . --script res://tools/shots/run.gd -- --theme=storyline_shots
SHOT issue-1919-hub-desktop … issue-1919-report-desktop
EXIT ok
```

## Notes
- Design Record: [DR-20261217-02](dr-20261217-02).
- Wiki updates: Season (`Matchday storylines` table-band boundary and copy), UX — League season (`Storyline cues` touch/search-band and pill rules), Storyline constraints.
- Existing saves work with no schema migration; all reads are on-demand from existing tables with per-day caching.
