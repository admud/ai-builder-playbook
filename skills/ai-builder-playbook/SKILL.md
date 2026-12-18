---
name: ai-builder-playbook
description: Turn an agent-built change into a reproducible verification plan or PR evidence summary. Use for AI Builder Playbook checks, controlled regressions and handoffs.
---

Identify the requested outcome, unchanged behavior and a realistic failure case. Inspect the project's own instructions, changed files and test commands. Pick the cheapest check that can fail for the right reason.

For a UI, exercise the primary action at narrow and wide widths and check the destination. For an API, verify the returned data and resulting state. For docs, follow the links and try the example in isolation.

When useful, demonstrate failure on a disposable fixture. Keep the original checks intact. Record the exact command, expected result, observation and environment. Distinguish a fixture from a live integration. If execution is unavailable, provide a plan and label it unverified.

For a PR summary include the commit, any uncommitted changes, evidence for each acceptance criterion, untested risks and a rollback step. If the diff changes, rerun affected checks. Keep secrets and personal data out of evidence. Return the draft to the user unless publication was requested.
