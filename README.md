# AI Builder Playbook: Copy-Paste AI Prompts and Workflows

Turn a website into a promo video, light a portrait, or set up a coding agent. Each guide includes a prompt you can adapt and steps for checking the result.

*Maintained by [@admud](https://github.com/admud) · [X @md_argv](https://x.com/md_argv) · [LinkedIn](https://www.linkedin.com/in/mudddahlan/) · [CC BY 4.0](LICENSE) · New playbooks added as they are built*

![Fold before and after, from a generic headline to a small press fair with a workshop link](examples/comparison.png)

**Try the same example** · [Critique the copy](tips/005-landing-page-critique.md) → [Specify the layout](tips/007-screenshot-to-layout.md) → [Test the keyboard action](tips/008-responsive-check.md)

## Install the review skill

Review the [skill instructions](skills/ai-builder-playbook/SKILL.md), then run this from your project with Node.js installed.

```sh
npx skills add admud/ai-builder-playbook --skill ai-builder-playbook --agent claude-code codex
```

Ask your agent to “Use ai-builder-playbook to review my diff, test one failure case and draft the evidence for my PR.”

[JSON catalog](index.json) · [Contribute a tested workflow](CONTRIBUTING.md) · [Mud AI Builder](https://github.com/admud/mudaibuilder)

## Playbooks

| # | Playbook | What you make | Tools |
|---|---|---|---|
| 001 | [Website to Video](tips/001-website-to-video.md) | A branded promotional video generated from any website, plus reference-inspired variants and localized voiceovers | Codex, HyperFrames, a text-to-speech provider |
| 002 | [Cinematic Backlight Portraits](tips/002-cinematic-backlight-portraits.md) | Three consistent, editorial 4:5 portraits from one reference photo, lit by a window, sheer curtains or a studio panel | Any image generator that accepts reference images |
| 003 | [Shared repo instructions](tips/003-shared-repo-instructions.md) | A shared project guide and a repeatable check | Claude Code and Codex |
| 004 | [Verify an agent-built change](tips/004-agentic-coding-verification.md) | A PR summary with acceptance criteria and evidence for the exact commit | Coding agent, project tests and local or staging runtime |
| 005 | [Replace a generic landing page headline](tips/005-landing-page-critique.md) | A critique with two visible changes | Taste Index and a browser |
| 006 | [Check a shared Claude Code and Codex setup](tips/006-shared-instructions.md) | One project rule with a working failure example | Git and Python 3 |
| 007 | [Turn a screenshot into a responsive layout brief](tips/007-screenshot-to-layout.md) | An implementation brief with measurable constraints | Screenshot and browser |
| 008 | [Catch a broken keyboard action](tips/008-responsive-check.md) | A failing test followed by a passing run | Node.js and Playwright |
| 009 | [Review an AI-generated pull request](tips/009-review-evidence.md) | A short review tied to a specific change | Git and Python 3 |

### By topic

- **Worked examples** — [005 Headline critique](tips/005-landing-page-critique.md) · [006 Shared setup](tips/006-shared-instructions.md) · [007 Layout brief](tips/007-screenshot-to-layout.md) · [008 Keyboard test](tips/008-responsive-check.md) · [009 PR review](tips/009-review-evidence.md)

- **AI video and motion:** [001 Website to Video](tips/001-website-to-video.md)
- **AI images and portraits:** [002 Cinematic Backlight Portraits](tips/002-cinematic-backlight-portraits.md)
- **Coding agents** — [003 Shared repo instructions](tips/003-shared-repo-instructions.md) · [Project templates](templates/agents/README.md)
- **Verification** — [004 Verify an agent-built change](tips/004-agentic-coding-verification.md) · [Agentic coding reference log](references/agentic-coding.md)

## How to use a playbook

1. Open a playbook and read its recommended workflow.
2. Replace every `[PLACEHOLDER]` in the prompt.
3. Run the prompt in the named tools, one step at a time.
4. Review the output before you publish it. Each playbook lists what to check.

New playbooks follow the [tip template](templates/tip.md).

## Related

- **[Taste Index](https://github.com/admud/taste-index):** landing page inspiration galleries, AI prompts and a taste checklist for making beautiful landing pages with AI.

## Follow the builds

Watch selected demos on [Instagram](https://www.instagram.com/mudaibuilder/).

## License

Copyright 2026 admud. The written content is available under the [Creative Commons Attribution 4.0 International License](LICENSE). You may share and adapt it for any purpose with appropriate attribution.
