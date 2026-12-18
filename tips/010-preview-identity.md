# Check which page actually loaded

## What You Will Make

A browser check that catches a missing main landmark or an unexpected heading before testing interactions.

## Tools

Node.js, Chromium and [Playwright role locators](https://playwright.dev/docs/locators#locate-by-role).

## Steps

1. Follow the [Fold setup](https://github.com/admud/taste-index/tree/main/examples) in a disposable clone. Run `node examples/check.mjs`. Expect six passes.
2. Inspect the [test](https://github.com/admud/taste-index/blob/main/examples/check.mjs). It looks for one main landmark and a visible level-one heading with the expected accessible name for each variant.
3. In the temporary HTML, replace the opening and closing `main` tags with `div` tags. Leave the heading and test unchanged. Rerun the command.
4. Restore the original HTML and repeat. For a real preview, choose a stable heading from its brief. Stop on a login screen or host warning.

## Prompt

```text
Check that the preview shows the intended page before testing its controls.
Use the expected heading from the brief. Report the URL status separately
from the visible content. Run a negative test on a disposable local copy.
Do not submit forms or contact the business.
```

## What I Learned

The altered fixture still opened, but the test failed with “Expected one main landmark”. The original passed at 320, 390 and 1080 pixels. A matching heading alone cannot verify that a booking or payment works.
