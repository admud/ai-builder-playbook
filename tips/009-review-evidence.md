# Review an AI-generated pull request

## What You Will Make

A short review tied to a specific change.

## Tools

Git and Python 3

## Steps

Review [the verification guide PR](https://github.com/admud/ai-builder-playbook/pull/1) as a historical example. Use a normal clone with full history.

1. Run `git diff --stat 75fe5e0^2 75fe5e0` to compare the resolved PR head against its main parent.
2. Inspect the changed README links, the new guide and the reference log. Confirm 003 still exists and 004 points at a distinct file.
3. In a fresh clone run `git switch --detach 75fe5e0` and `python3 scripts/check.py`. Record the revision with the result. Do not switch branches in a working directory containing personal changes.

## Prompt

```text
Review this documentation diff for lost links, identifier collisions
and claims without evidence. Cite a path for each finding. Separate what
the index check proves from what requires human review. Return a draft
review with the SHA and a reversible fix. Do not submit it.
```

## What I Learned

The resolved diff contains three Markdown files. Four guides were indexed at that revision. The proposed n8n example is explicitly untested, so a green index check cannot establish that it works.
