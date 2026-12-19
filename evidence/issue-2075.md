# Evidence — issue #2075

- Issue: https://github.com/waigore/footballsim/issues/2075
- Parent: https://github.com/waigore/footballsim/issues/2074
- PRs: https://github.com/waigore/footballsim/pull/2093 (merged)
- Platform(s) exercised: headless macOS tests; desktop 1600×900 and phone 913×411 at 2× live captures of ToI News.

## Expected
The club flag sits on the club-name line to the left of the club name, clear of the badge above and the headline below, on injury, suspension and job flat cards. A club with no mapped flag draws no flag and its name sits flush at the left inset.

## Proof
### Screenshots
![ToI News desktop](images/issue-2074-league-interest-news.png)
![ToI News flat cards phone](images/issue-2074-toi-news-flat-cards-phone.png)

The desktop capture shows injury, suspension, job and transfer saga cards together; each flat card draws its flag on the club line with the headline and detail below. The phone capture shows the job, suspension and injury cards with the same inline flag and clear bands at touch size.

### Logs
```text
gd-tools test tests/test_league_interest_news.gd tests/test_league_interest_sagas.gd
[OK] All 27 test(s) passed.

gd-tools coverage diff --patch --base origin/main --patch-fail-under 80
Patch coverage gate: PASS (100% vs 80% required)
```

## Notes
- Merged as PR #2093 on 2026-12-19.
- Design Record: [DR-20261219-02](dr-20261219-02).
- Tests in `tests/test_league_interest_news.gd` assert the four band baselines, the inline flag clearance (bottom at or above the club baseline, top below the badge baseline, no horizontal overlap), the flush no-flag fallback, and the narrow right-edge clearances for badge, date, club name and `NEW`.
- Shared container evidence: [evidence/issue-2074](evidence/issue-2074).
