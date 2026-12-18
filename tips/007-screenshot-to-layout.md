# Turn a screenshot into a responsive layout brief

## What You Will Make

An implementation brief with measurable constraints.

## Tools

Screenshot and browser

## Steps

Open the [desktop reference](https://github.com/admud/taste-index/blob/main/examples/after.png). Use a screenshot you have permission to adapt for your own project.

1. Separate text, illustration and navigation. Mark what is visible and what you would have to infer.
2. Specify reading order before measuring spacing. The headline and action should precede decorative artwork on a phone.
3. Sketch a two-column desktop grid and collapse it at 700 px and below. Compare with the [working example](https://github.com/admud/taste-index/blob/main/examples/poster.html) and [mobile result](https://github.com/admud/taste-index/blob/main/examples/after-mobile.png).

## Prompt

```text
Turn this supplied screenshot into a layout brief. List content order,
grid, typography and unknown interactions. Give a narrow-screen rule.
Implement in an isolated local file using semantic HTML and CSS. Check
at 390 and 1080 pixels and record any intentional differences.
```

## What I Learned

The reference implementation puts the action before the illustration in the DOM. The browser check found no horizontal overflow at 320, 390 or 1080 pixels. A screenshot alone cannot determine keyboard behavior.
