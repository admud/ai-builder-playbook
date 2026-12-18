# Set up Claude Code and Codex in one repo

1. Copy [AGENTS.md](AGENTS.md) to the project root. Merge it into existing guidance if present. Replace the bracketed fields with verified project details and delete anything that does not apply.
2. Copy [CLAUDE.md](CLAUDE.md) alongside it or add its single import to the existing file once. Keep shared rules in one place. Check parent and subdirectory instructions for conflicts.
3. Use the project's existing test command. Run it locally and from CI on pull requests. If a check requires private services, document a safe local alternative and its limits. For a working example, see the playbook's [check](../../scripts/check.py) and [workflow](../../.github/workflows/check.yml).
4. Open each tool in a fresh session at the repo root. Ask “Which command should you run here, and what project rule is easy to miss?” Compare both answers with the file. In Claude Code, inspect loaded instructions with `/memory`.
5. Try a controlled failure in a disposable checkout. Verify that the check catches it, then rerun after correcting it. Keep useful checks in CI.

## Optional context for longer work

Use [architecture](docs/architecture.md) for system boundaries, [decisions](docs/decisions.md) for lasting trade-offs and [handover](docs/handover.md) for incomplete work. Link the relevant document from the project guide. Use a private issue for sensitive context.

## Example

For this playbook, run `python3 scripts/check.py` at the repository root. Adding a tip without a README link should fail. The check verifies the index only. A person still needs to try the tutorial.

[Read the full guide](../../tips/003-shared-repo-instructions.md) · [AI Builder Playbook by admud](https://github.com/admud/ai-builder-playbook) · [CC BY 4.0](../../LICENSE.md)
