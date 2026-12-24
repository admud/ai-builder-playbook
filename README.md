# ![AI Builder Playbook — AI workflows](assets/social-cover-v2.gif)

Copy a prompt, try it on a real task and check the result. Start with video, portraits or coding agents.

[Browse workflows](#playbooks) · [Set up agents](templates/agents/README.md) · [Verify a PR](tips/009-review-evidence.md)

## Try a workflow

[Turn a website into a promo video](tips/001-website-to-video.md), from planning the shots to exporting the final cut.

<details>
<summary>Install the verification skill</summary>

[Inspect the skill](skills/ai-builder-playbook/SKILL.md)

```sh
npx skills add admud/ai-builder-playbook --skill ai-builder-playbook --agent claude-code codex
```

</details>

<details>
<summary>Try a PR review</summary>

In [PR #1](https://github.com/admud/ai-builder-playbook/pull/1), two guides claimed number 003. The fix kept the original and renumbered the incoming guide to 004.

> Review commit `75fe5e0`. Did both guides survive? Check the README links and tell me what the test leaves unverified.

| Evidence | Result |
|---|---|
| Files at that commit | Both 003 and 004 exist |
| `python3 scripts/check.py` | All four guides at that revision were linked |
| Proposed n8n workflow | Never exercised by the index check |

[Reproduce the review](tips/009-review-evidence.md)

</details>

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
| 010 | [Check which page actually loaded](tips/010-preview-identity.md) | A test for the expected preview content | Playwright and Chromium |
| 011 | [Measure codebase improvements](tips/011-measure-codebase-improvements.md) | Evidence-backed CI, runtime, and maintenance improvements | Coding agent, CI run history and local fixtures |

[JSON catalog](index.json) · [Reference log](references/agentic-coding.md) · [Contribute a workflow](CONTRIBUTING.md)

## Related

- **[Taste Index](https://github.com/admud/taste-index):** landing page inspiration galleries, AI prompts and a taste checklist for making beautiful landing pages with AI.

## Follow the builds

[Mud AI Builder](https://github.com/admud/mudaibuilder) · [X @md_argv](https://x.com/md_argv) · [LinkedIn](https://www.linkedin.com/in/mudddahlan/) · [Instagram demos](https://www.instagram.com/mudaibuilder/)

## License

Copyright 2026 admud. The written content is available under the [Creative Commons Attribution 4.0 International License](LICENSE). You may share and adapt it for any purpose with appropriate attribution.
