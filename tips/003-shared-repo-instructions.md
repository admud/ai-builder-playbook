# Shared repo instructions for Claude Code and Codex

Give a fresh session in either tool enough information to finish a change and prove it works.

[Get the project templates](../templates/agents/README.md)

## What You Will Make

A short project guide, a repeatable check, and a handoff that another session can verify.

## Tools

- Claude Code or Codex
- Git and your project's CI service

## Steps

1. Pick a mistake you have corrected twice. In this repo, a new tip can exist on disk but be missing from the README. Write down how you would catch it.
2. Put the project convention and the real check command in a root [AGENTS.md](../AGENTS.md). Keep only details an agent might miss. Move occasional procedures into linked docs.
3. For Claude Code compatibility, put the following line in the root [CLAUDE.md](../CLAUDE.md). If the file exists, preserve its instructions and add the import once. Check for conflicts with parent or local instructions.

   ```text
   @AGENTS.md
   ```

4. Turn the recurring mistake into a test. Our [check](../scripts/check.py) compares tip filenames with README links. Run the same command locally and in [pull request CI](../.github/workflows/check.yml). Require the check in branch settings if it should block merges.
5. Start fresh sessions in the repo root. Ask each tool which command verifies a new tip and what happens if its README link is missing. Both should identify `python3 scripts/check.py` and predict a failure. In a disposable copy, remove one link and confirm the check fails, then restore it and confirm it passes.

## Prompt

```text
Inspect this repo's instructions, test commands and CI. Find one recurring
mistake from the examples I supplied or the project's recent fixes.
State the user-visible outcome and how you will verify it.
Keep shared rules in AGENTS.md and preserve tool-specific guidance.
Add the smallest check that catches the mistake. Demonstrate failure
on a controlled example, then run it on the corrected version.
Review the diff. Report the result, evidence and remaining uncertainty.
Leave credentials, deployment settings and permissions unchanged.
```

## What I Learned

- A fresh session should be able to reproduce the result from the checkout. For unfinished work, record the goal, branch, last check result and next step in the issue or PR. Recheck the current diff before resuming.
- A passing link check cannot tell whether a tutorial works. Try its prompt in a clean session before publishing.
- Keep secrets and production access outside the test environment. Use sandbox and permission controls for actions that must stay off limits.

## Sources

- [Anthropic's guidance on long-running sessions and verification](https://claude.dev/blog/rethinking-claude-code-best-practices/)
- [Claude Code instruction discovery and imports](https://code.claude.com/docs/en/memory#agents-md)
- [Codex project instructions](https://developers.openai.com/codex/guides/agents-md/)
