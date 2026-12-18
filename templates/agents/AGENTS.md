# Project instructions

- Start with the README, relevant code, tests and local instructions. Inspect the current diff and preserve unrelated edits.
- Define an observable success condition. For a bug, reproduce it first when practical and add a regression test.
- Follow the project's existing patterns. Keep the change scoped to the requested outcome.
- Run the relevant checks below and inspect the final diff. Report what passed, what you skipped and why. Never claim a check ran without evidence.
- Keep credentials out of code, logs and handoffs. Confirm scope before destructive changes, deployments or external communications.
- For unfinished work, record the goal, current state, evidence and next step in the agreed handoff location.

## Project details

- Setup and dependencies: [command or README section]
- Fast check: [exact command and working directory]
- Full verification: [CI commands and required services]
- Critical invariant: [one project-specific rule that is easy to miss]
- Handoff location: [issue, PR or private document]
