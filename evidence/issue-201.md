# Evidence — issue #201

- Issue: https://github.com/waigore/footballsim/issues/201
- Playtest finding: F3 on [ux-playtest-20261126](ux-playtest-20261126)
- Change: [DR-20261126-09](dr-20261126-09) — a painted name field raises the
  platform keyboard while it has focus, and both ways of typing end in one rule
- Platform(s) exercised: Android 16 emulator (1080×2400, 420 dpi), the design
  layout read headless, and the shipped desktop build where the keyboard is a
  no-op.

## Expected

- Tapping `SAVE NAME` on the wizard raises the on-screen keyboard on the name
  the field already holds; typed letters land in the field and backspace
  deletes them.
- `SYSTEM → SAVE AS` opens the same field and raises the same keyboard; pressing
  the field is a field press, not `Unknown action.`
- `TEAMS OF INTEREST`'s `SEARCH CLUBS` box takes typing and filters the clubs.
- The keyboard goes away when the player presses elsewhere, presses BACK, or
  leaves the pose, and comes back when the field is pressed again.
- A desktop build behaves exactly as before: no IME, the same key grammar.

## Proof

### On the emulator (Android 16, 1080×2400)

The first device run raised the keyboard and it still never appeared: the AVD
had a hardware keyboard (`hw.keyboard=yes`) and Godot's Android template
returns early from `GodotEditText.showKeyboard()` when one exists. The
emulator offered no IME because the platform believed a physical keyboard was
attached.

| Reading | Before | After (`hw.keyboard=no`) |
|---------|--------|--------------------------|
| `dumpsys input_method` after tapping `SAVE NAME` | `mInputShown=false` | `mInputShown=true`, `mServedView=GodotEditText` |
| Typing `HER` then backspace | field unchanged | `League 1HER` → `League 1HE` |
| Android back key | n/a | `mInputShown=false`, wizard still open |
| Pressing the field again | n/a | `mInputShown=true` again |
| `SYSTEM → SAVE AS` | `Unknown action.` | field opens, keyboard up, typed value lands |
| `SEARCH CLUBS` | no keyboard | keyboard up, typing filters to `AFC Bournemouth` |

Typed into the wizard's field, the Save As field and the search box in turn; each
raised the IME, took the characters and put it away with BACK.

### Headless

`tests/test_league_text_fields.gd` (8 cases) stands a fake platform in through
`SoftKeyboard.on_show` / `on_hide` / `on_shown` and pins:

- each of the three fields asks for a keyboard, on the text it already holds,
  with the field's own 24-character limit and the rect the pose painted;
- a repaint the field survives does not restart the IME, but a press after the
  player dismissed it does;
- a press elsewhere, BACK and leaving the pose put it away exactly once;
- typed characters reach the field from the character path and the keycode path
  with the same grammar, and stop at 24;
- the caret shows only while the field owns the keyboard.

### Desktop is untouched

`SoftKeyboard.available()` is false without `FEATURE_VIRTUAL_KEYBOARD`, so every
call is a no-op and the sheet's key grammar is the only path text arrives by —
the same code path the desktop suites have always exercised.
