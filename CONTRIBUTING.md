# Contributing

Small, clear changes are the easiest to accept.

## Good first changes

- A wrong fact, number or unit, with a source
- A script that fails on your system, with the error and the fix
- A new line in the realism library, a planet in `worlds.txt`, or a living being in `beings.txt`
- A clearer sentence in a guide

## Before you open a pull request

1. Run the check:
   ```bash
   python3 tests/check_skills.py
   ```
2. Say what you changed and how you tested it.
3. Give the source and licence of anything you did not make yourself. Do not add footage, music, fonts, logos or characters without the right to share them.
4. Leave out keys, account IDs and private numbers.

## Rules that stay

- Ask before spending money, posting or deleting.
- No fake people, events, records or reviews.
- No promise of views.

## Layout

Each folder in `skills/` works on its own: `SKILL.md`, then `references/` (guides), `scripts/` (tools) and `assets/` (examples and data). The five `god` versions share many files. Fix a shared fault in the newest version first, then in the others if it exists there.
