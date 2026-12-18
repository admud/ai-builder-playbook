# Contribute a playbook

1. Start with [the template](templates/tip.md). Pick the next free three-digit number under `tips/`.
2. Use an example readers can reproduce. Credit sources and share only material you can publish. Omit demo links until a demo exists.
3. Try the steps. Record the environment, what passed, a useful failure case and any untested claims. Remove secrets and personal data.
4. Add a row to the README table and link the guide under the relevant topic. Run `python3 scripts/check.py`.
5. Submit one workflow per PR. Include the commands you ran and the expected outcome.

## Update the JSON index

Edit the README table, then run `python3 scripts/index.py` from the root with Python 3.9 or later. Commit the generated `index.json` with the README. Run `python3 scripts/index.py --check` to check for drift.
