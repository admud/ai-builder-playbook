# Catch a broken keyboard action

## What You Will Make

A failing test followed by a passing run.

## Tools

Node.js and Playwright

## Steps

Use a disposable clone of [Taste Index](https://github.com/admud/taste-index). Follow its [example setup](https://github.com/admud/taste-index/tree/main/examples). See [Playwright keyboard controls](https://playwright.dev/docs/api/class-keyboard).

1. Run `node examples/check.mjs` from the clone root. It opens two variants at three widths, presses Tab then Enter and checks the focused section.
2. In the disposable HTML only, replace `.focus()` with `.blur()`. Keep the test unchanged.
3. Run again. Check which assertion failed. Undo just the temporary edit and rerun.

## Prompt

```text
Check both Fold variants with keyboard input at 320, 390 and 1080 px.
Confirm that Enter moves focus to the programme section. Demonstrate
a real failure in a temporary copy and report the first failing assertion.
Never relax the assertion to make a broken page pass.
```

## What I Learned

Chromium returned six passes on the intact file. With the mutation, the focused section count was zero instead of one. Matching screenshots would have missed this regression.
