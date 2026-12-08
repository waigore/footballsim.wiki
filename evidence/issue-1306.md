# Evidence — issue #1306

- Issue: https://github.com/waigore/footballsim/issues/1306
- PRs: https://github.com/waigore/footballsim/pull/1321 (merged into #1320 / 878296e2)
- Platform(s) exercised: ubuntu CI (Python 3.11) and a Linux dev shell.

## Expected

A deterministic, stdlib-only gate in the existing `static-lints` job fails a new
script ≥70% similar to another, or a helper name defined in more than 2 tools
scripts, with a plain-English message. Intentional pairs live in a shrink-only
allowlist. Full-repo run under 2 minutes.

## Proof

### Self-test pins both rules

```
$ python3 tools/lint/lint_dupes.py --self-test
self-test: Rule A catches clones, Rule B catches triples, allowlists pass, growth fails
```

It checks: a near-clone fails Rule A with both paths named; a short distinct
script passes; an allowlisted pair passes; a triple-defined helper fails Rule B;
adding an allowlist entry fails.

### CI wiring, no new job

```
ci.yml:46  python tools/lint/lint_dupes.py --self-test
ci.yml:52  python tools/lint/lint_dupes.py --base origin/<base>   # pull_request
ci.yml:56  python tools/lint/lint_dupes.py --all                  # push to main
```

Budget stays at 8 jobs (max 15).

### Runtime

Main run 47905462767, `static-lints`, tree step: 19:56:33 → 19:58:30 =
**1m57s**, under the 2-minute acceptance and inside the 5-minute job timeout.

### Shrink-only allowlist

`tools/dup_allowlist.txt` mirrors `arch_size_allowlist.txt`. `growth_problems()`
compares the PR's allowlist with the base and fails on any added pair or name;
removals are allowed. Renames are remapped so moving a file does not look like
growth.

## Notes

Scope is `tools/` + `scripts/` for `.gd`/`.py`. `ui/`, `tests/` and `playtests/`
are excluded. Generated shims and scripts under 100 tokens are exempt.
