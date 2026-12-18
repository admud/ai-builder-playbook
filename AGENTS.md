# AI Builder Playbook

- For a new tip, use templates/tip.md, take the next unused three-digit number in tips/, and link the tip under its category in README.md.
- Give readers a runnable prompt and an observable success condition. Omit the demo section until a real link exists.
- Verify tool-specific claims against official docs and link the sources. Keep machine-specific settings and private project details out of public examples.
- Run python3 scripts/check.py and git diff --check before handing off edits. Report what passed and what still needs manual verification.
- When changing the playbook table, run python3 scripts/index.py and include index.json. Verify with python3 scripts/index.py --check.
