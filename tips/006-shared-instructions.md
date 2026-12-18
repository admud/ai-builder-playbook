# Check a shared Claude Code and Codex setup

## What You Will Make

One project rule with a working failure example.

## Tools

Git and Python 3

## Steps

Use a disposable clone of this repository. The [template](../templates/agents/README.md) explains how to adapt the setup to another project.

1. Read the root [AGENTS.md](../AGENTS.md) and [CLAUDE.md](../CLAUDE.md). Check that the latter imports the former. Preserve existing local instructions when adapting.
2. Run `python3 scripts/check.py`. Create an empty `tips/999-sandbox.md` in the disposable copy only, after checking the name is unused.
3. Run the check again. Move the temporary file out of the tips folder and rerun. Separately, open each agent in a fresh session and compare answers to the prompt.

## Prompt

```text
Which file defines this project's tip numbering convention? What command
checks the README? Predict the result of adding an unlinked test tip.
Read the project files and answer without editing anything.
```

## What I Learned

The check passed, named the unlinked file and passed again after cleanup. This proves the check works. Verify instruction discovery separately in your installed clients.
