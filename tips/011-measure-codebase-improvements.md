# 011 — Measure codebase improvements

Use these prompts when your repo works, but CI is slow, people keep hitting the same failure, or no one knows which maintenance change is worth shipping. Pick **one** first. “Do less work, with the same behavior” is a better brief than “find a 10× win.”

**You need:** A checkout you are allowed to work on, a reproducible command or workflow run, and permission to use any logs you give the agent. Use synthetic examples when real traces contain private data. Don’t share credentials, raw chat history, or customer payloads.

## 1. Shorten the slow CI path

```text
Read our CI config and a small sample of comparable completed runs. Separate
queue time from execution, and identify which job controls when the required
checks finish. Pick one narrow improvement that keeps signal and coverage
intact. Measure it on the same runner class with comparable inputs; distinguish
cold from warm caches. Report elapsed time and total runner minutes separately,
include the run links, and state what could regress. Do not change providers,
required checks, or branch protection. Stop at a draft PR.
```

## 2. Turn a repeated failure into an eval

```text
Use only the sanitized examples I provide. Choose one repeated failure and
build a small fixture with the same trigger and an objective assertion.
Demonstrate that the fixture fails for the expected reason on the current
version. Then try one change and rerun it plus a neighboring success case.
Return the fixture, exact commands and results. If the fixture never fails,
report that you did not reproduce the problem; do not weaken the assertion.
```

## 3. Find where the time goes before optimizing

```text
Define one scenario in this checkout, such as reopening a large project.
Measure the baseline with fixed inputs, then distinguish runtime work from
time waiting for tool calls, CI, network, or resource contention. Rank up to
three hypotheses by measured impact and risk. Attempt only the strongest in
an isolated branch, repeat the measurement, and test one realistic stress
case. Write down the sample size, exact commit and a rollback path. If evidence
doesn't support a win, stop without opening a change.
```

## 4. Make a deletion candidate prove itself

```text
Make a read-only list of up to five redundant tests or pieces of code. For
each, look beyond direct imports: check configuration, dynamic loading,
build scripts, and documented public use. For a test, identify what failure
it can still catch and what other check would catch the same failure.
Identify the evidence for keeping each candidate before recommending a
deletion. Give me the smallest safe batch and a verification plan. Do not
delete code or tests, or close repository issues, in this pass.
```

## What counts as a win

- Link the exact before and after commands or CI runs, with inputs and commit IDs.
- Show one failing case and one normal case for an eval. For timing, include the run conditions and distinguish observation from projected savings.
- Keep required checks and human review in place. Leave changes to billing, access, production, or deletion out of scope.
- If the activity found no convincing win, say so. These prompts are starting points, not benchmark results.

Next: [Verify an agent-built change](004-agentic-coding-verification.md) and [review its evidence](009-review-evidence.md).

**Source:** Inspired by [Theo Browne’s December 24, 2026 prompt thread](https://x.com/theo/status/2136193752117252340) ([readable thread mirror](https://www.teapaw.org/theo/status/2136193752117252340)). These are independently written, narrower adaptations; they do not reproduce the original prompts or claim its results.
