# Evidence — issue #2568

- Issue: https://github.com/waigore/footballsim/issues/2568
- PRs: https://github.com/waigore/footballsim/pull/2575
- Platform(s) exercised: macOS (Godot 4.7.2, headless + rendered showcase)

## Expected
- Shared `VectorLogo` UI component renders declarative GDScript vector primitives crisply at any size without `_draw()` calls (`RUB-P3-06`).
- Faithful, code-drawn sample logos for Arsenal (`ENG-ARS1`) and Manchester United (`ENG-MUN1`) are authored in GDScript and render cleanly through `VectorLogo`.
- Deterministic fallback emblems render cleanly for all unauthored clubs, unauthored competitions, custom clubs (reusing `CustomClubCrest`), and custom competitions.
- CI guardrail and unit tests prove zero club/competition `.svg` or raw logo asset files exist in the repo and 100% of club and competition IDs in `data/pl_seed.sqlite` resolve to valid logos.

## Proof
### Screenshots
![Code-drawn Arsenal, Man Utd, fallback club/league/cup, and custom club logos](images/issue-2568-samples.png)

### Logs
```text
no-logo-assets-lint self-test OK.
no-logo-assets-lint OK (zero SVG/raw logo assets; all logos code-drawn).
All 1372 in-scope .gd files are comment-free.
arch-lint OK (RUB-P3-01…05, RUB-P1-01/05/08).
ui-lint OK (RUB-P3-06: canvas, palette, fonts, hit-rects, reactive views).
gd-tools test --coverage tests/test_vector_logo.gd -> 5/5 passed (0.92s)
Patch coverage gate: PASS (97% vs 80% required; 454/470 lines)
```

## Notes
All acceptance criteria for #2568 are proven by `tests/test_vector_logo.gd` (including 100% resolution of all 2,387 clubs and 109 competitions in `data/pl_seed.sqlite`), `tools/lint/lint_no_logo_assets.py` wired into CI `static-lints`, and the live Godot 4.7.2 rendered showcase above.
