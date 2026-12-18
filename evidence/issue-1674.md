# Evidence — issue #1674

- Issue: https://github.com/waigore/footballsim/issues/1674 (part of #1533, container #1529)
- PRs: first fold batch https://github.com/waigore/footballsim/pull/1885 (merged); fold batch 4 https://github.com/waigore/footballsim/pull/2040 (merged `e6350055`); fold batch 5 https://github.com/waigore/footballsim/pull/2041 (merged `af476ec3`)
- Platform(s) exercised: Linux desktop, headless Godot 4.7.2, Python 3.11

## Expected

- `interest_layer.gd` and `league_overwrite.gd` at most 15 nearest suites without new pins.
- `league_screen.gd` at most 15 direct suites; pin deleted.
- Caps (at most 15 per file, 38 per PR) and the 8-minute tier-1 wall hold; no merged survivor over the 240 s per-suite timeout.
- No fold pushes a capped support fixture (`scratch` / `season_mint`) as a new consumer.

## Proof

### Fold batch 1 (PR #1885, merged `9399552c`)

Two direct-consumer pairs from the issue's fold list moved their tests into the
surviving suite and deleted the folded files. Test bodies are unchanged apart
from helper-variable renames needed by the shared fixtures. The auto-advance
tests reuse the advance-date pristine instead of minting a second season.

| Folded | Survivor | Tests |
|---|---|---|
| `test_league_reason` | `test_league_interest_news` | 6 |
| `test_league_auto_advance` | `test_league_advance_date` | 19 |

Measured on `main` `7c912a7c` before the PR and after the merge:

```text
league_screen.gd direct suites   19 -> 17
interest_layer.gd cone           30 -> 28   (BFS with the pin removed)
league_overwrite.gd cone         22 -> 20   (BFS with the pin removed)
union of both cones              33 -> 31
```

Local checks:

- `select_impacted_tests.py --check-complete`: graph impact complete (789 `.gd`
  files, 7 hubs).
- Merged `test_league_advance_date`: 42 tests pass, 127 s test time (163 s
  process including fixture setup).
- Merged `test_league_interest_news`: 16 tests pass in 8.5 s.
- `test_impact_map`: 9 tests pass in 98 s.
- `lint_arch.py --require-rules-tests`, `lint_no_comments.py`,
  `lint_dupes.py --base origin/main`, and `lint_pr_size.py`: all clean.
- PR size: 6 changed files, 618 additions / 757 deletions, 3 impacted suites.

Tier 1 on the PR: `tests` passed in 2m27s; `e2e-smoke` passed in 2m50s; all
required checks passed.

### Fold batch 4 (PR #2040, merged `e6350055`)

The multi-league UI suite moved its 19 tests and stand-in screens into
`test_multi_league`, which already owns the two-league season fixture, and the
separate file is deleted. Two moved tests reopen the shared season save
explicitly so test order cannot change what they see.

Measured on `main` `7b8f313f` vs the branch:

```text
interest_layer.gd 2-hop cone    28 -> 27
league_overwrite.gd 2-hop cone  20 -> 20
league_screen.gd direct suites  18 -> 18
```

Local checks:

- `select_impacted_tests.py --check-complete`: graph impact complete (840 `.gd`
  files, 7 hubs).
- Merged `test_multi_league`: 35 tests pass, 22.9 s test time.
- Impacted pair `test_impact_map` + `test_multi_league`: 44 tests pass, 82.8 s
  without coverage and 104.3 s with coverage.
- Patch coverage diff: no changed executable lines.
- `lint_arch.py`, `lint_no_comments.py`, `lint_docs_words.py`, and
  `lint_pr_size.py --estimate` (2 files, 1011 churn, 2 suites): all clean.

Tier 1 on the PR: all required checks passed (`static-lints` 56 s,
`constraints-lint` 13 s, `tests` 1m45s, `e2e-smoke` 2m32s, `ux-vlm` 8 s,
`build` 30 s, `ai-bench-report` 23 s).

### Fold batch 5 (PR #2041, merged `af476ec3`)

The academy UI suite moved its eight tests and stand-in host into
`test_wiki_season`, which shares the wiki save fixture and screen subject, and
the separate file is deleted. Both pristines mint into the same scratch save
folder under distinct snapshot names, and each academy test restores its own
snapshot explicitly.

Measured on `main` `e6350055` vs the branch:

```text
interest_layer.gd 2-hop cone    27 -> 26
league_overwrite.gd 2-hop cone  20 -> 20
league_screen.gd direct suites  18 -> 18
```

Local checks:

- `select_impacted_tests.py --check-complete`: graph impact complete (841 `.gd`
  files, 7 hubs).
- Merged `test_wiki_season`: 40 tests pass, 24.6 s.
- `lint_arch.py`, `lint_no_comments.py`, `lint_docs_words.py`, and
  `lint_pr_size.py --estimate` (2 files, 705 churn, 2 suites): all clean.

## Notes

Fold batch 5 ([#2041](https://github.com/waigore/footballsim/pull/2041), merged `af476ec3`):
`test_academy_ui` folded into `test_wiki_season`; `interest_layer` 2-hop cone
27 -> 26, `league_screen` direct stays at 18, so the pin stays.

Fold batch 4 ([#2040](https://github.com/waigore/footballsim/pull/2040), merged `e6350055`):
`test_multi_ui` folded into `test_multi_league`; `interest_layer` 2-hop cone
28 -> 27, `league_screen` direct stays at 18, so the pin stays.

Fold batch 3 ([#1952](https://github.com/waigore/footballsim/pull/1952), merged):
`test_ui_picker` moved into `test_ui_theme`, which already owned the picker
palette case. `interest_layer` true cone 28 -> 27; the two UI cones' union
30 -> 29. `league_screen` direct suites stay at 17, so the pin stays.

Fold batch 2 ([#1949](https://github.com/waigore/footballsim/pull/1949), merged):
`test_ui_chrome_doors` shared the shell-host fixture and the minted pristine
with `test_league_surface_search`, so its three tests moved into the survivor
and the file is deleted. `league_overwrite` true cone 20 -> 19; the two UI
cones' union 31 -> 30. `league_screen` direct suites stay at 17, so the pin
stays.

The `test_league_busy` -> `test_league_advance_date` fold from the same issue is
deferred. Putting all three suites in one file reached 260 s process time
against the 240 s per-suite timeout (56 tests, 186 s test time plus fixture
setup), so that fold needs its own slice.

The hub pin is unchanged and still shrink-only. Remaining acceptance for this
issue is the `interest_layer` / `league_overwrite` cones down to 15 and
`league_screen` down to 15 direct suites, which needs the remaining fold pairs
and re-dooring described in the issue.
