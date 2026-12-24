# Evidence — issue #2419

- Issue: https://github.com/waigore/footballsim/issues/2419 — seven-step Custom Competition builder (container #2414).
- PR (merged, squash `ba330567`): [#2458](https://github.com/waigore/footballsim/pull/2458) — seven-step builder, shell wiring, ux-vlm screen `custom-competition-editor`.
- Revision ([#2466](https://github.com/waigore/footballsim/pull/2466)): fixes the narrow phone header and clipped stepper/cycle buttons; refreshes the Pro/Rel screenshots (missing values now show `0`) and adds 400×820 coverage.
- Rules: [Custom competitions](Custom-Competitions) — see "Building a competition in the game".
- Platform(s) exercised: Godot 4.7 desktop capture at 1600×900 and portrait phone captures at 411×914 and 400×820 (touch), plus headless tests at 1600×900 and phone sizes.

## Expected

`NEW` and `EDIT` on the Custom Competitions list open a seven-step builder:
Basics, Link, Format, Carryover, Pro/Rel, Clubs and Review. Steps that do not
apply are skipped (a cup or supercup has no Carryover or Pro/Rel, and a closed
league has no Pro/Rel). The step rail marks steps that have errors, and
`SAVE COMPETITION` stays off while any error is left. Leaving a changed draft
asks before throwing it away. On desktop (960 px and wider) a live structure
pane sits beside the form: pyramid with the new league marked ◆, format, and
clubs. On a phone the pane becomes a summary strip and every control is at
least 44 px tall.

## Screenshots

| Step | Desktop 1600×900 | Phone 411×914 | Phone 400×820 |
|------|------------------|---------------|---------------|
| 1 Basics | ![desktop basics](images/issue-2419-desktop-basics.png) | ![phone basics](images/issue-2419-phone-basics.png) | ![phone400 basics](images/issue-2419-phone400-basics.png) |
| 2 Link (pyramid preview) | ![desktop link](images/issue-2419-desktop-link.png) | ![phone link](images/issue-2419-phone-link.png) | ![phone400 link](images/issue-2419-phone400-link.png) |
| 3 Format (league) | ![desktop format](images/issue-2419-desktop-format.png) | ![phone format](images/issue-2419-phone-format.png) | ![phone400 format](images/issue-2419-phone400-format.png) |
| 3 Format (cup round builder) | ![desktop cup](images/issue-2419-desktop-cup-format.png) | ![phone cup](images/issue-2419-phone-cup-format.png) | ![phone400 cup](images/issue-2419-phone400-cup-format.png) |
| 5 Pro/Rel (coupling) | ![desktop prorel](images/issue-2419-desktop-prorel.png) | ![phone prorel](images/issue-2419-phone-prorel.png) | ![phone400 prorel](images/issue-2419-phone400-prorel.png) |
| 6 Clubs | ![desktop clubs](images/issue-2419-desktop-clubs.png) | ![phone clubs](images/issue-2419-phone-clubs.png) | ![phone400 clubs](images/issue-2419-phone400-clubs.png) |
| 7 Review | ![desktop review](images/issue-2419-desktop-review.png) | ![phone review](images/issue-2419-phone-review.png) | ![phone400 review](images/issue-2419-phone400-review.png) |

The shipped example Border League is attached below the National League, so
it sits sixth in the English preview as `6 ◆ Border League ↑4 ↓0`. Pro/Rel
shows `Linked: NL · National League sends 4 down · this league: 4 go up ✓`, and
the empty Pro/Rel counters read `0` instead of blank boxes. Capture theme:
`competition_editor_shots` (`tools/shots/scenarios/match.gd`).

## Proof

| Check | Result |
|-------|--------|
| `tests/test_ui_custom_competition_wizard.gd` | blank league, step skipping by kind and closed shape, templates for all three kinds, every archetype, format controls, link and coupling, custom-to-custom link plus carryover, cup round builder and per-round sources, supercup of 2 or 4, mixed participants, cup participants, dirty discard; phone layout runs at 913×411, 411×914 and 400×820 with chrome scaling, checks the header title is not overlapped or crushed, footer buttons do not overlap, and every form door stays inside the form (no clipped right-edge controls) |
| `tests/test_ui_custom_competitions.gd` | `NEW` opens the builder; Esc asks, resumes and discards; `EDIT` only when an editor is set |
| Local impacted suites and patch coverage | 9 suites, **200 tests passed**, patch coverage **93%** (gate 80%); league UI suites 72 passed |
| CI | `static-lints`, `constraints-lint`, `tests` (both shards), `build`, `e2e-smoke`, `ai-bench-report`, `ux-vlm` (7 screens incl. `custom-competition-editor`) all green |

## Notes

- The builder reuses the Custom Club wizard shell (`CustomClubWizard`,
  `CustomClubWizardFlow`, `CustomClubSteps`, `CustomClubActions`) through
  small hooks, not copies.
- Using a saved competition in a new save is #2417.
