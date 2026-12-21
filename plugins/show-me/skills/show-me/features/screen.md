# Appearance and interaction

## Sub-features

- **Appearance** lets someone compare the same point in two builds.
- **Interaction** lets someone watch the input and the resulting change.

## How to get to it (user POV)

Open the same route in both builds with the same account state, viewport, zoom, data, scroll and theme. For a new screen show the actual previous journey when comparable, otherwise label it new. For a cart, open an item, choose Add item and check the cart in a fresh view.

## Driving it with Playwright

Preconditions: trusted local files or isolated loopback apps with safe data. Run from a project with Node, Playwright or playwright-core, matching Chromium and Playwright FFmpeg for recording. NODE_PATH can point to an existing node_modules. The helper opens fresh contexts and runs page code. Use the app harness for routes requiring setup, delayed rendering, multiple actions or external effects.

- **Pair.** Run `node "$SKILL/scripts/capture.cjs" before.html after.html proof`. Open proof/index.html to inspect both pairs. Expand the dark view and open a still for full resolution. Share the whole folder if using the local page. For inline delivery show the best pair directly. Check the target is visible at 960 × 600 and both states match. Repeat at relevant breakpoints with the app driver.
- **Pair and clip.** Instead append the exact button name and new visible text, e.g. `node "$SKILL/scripts/capture.cjs" before.html after.html proof "Add item" "Item added"`. Both screens must have that button. The helper records the changed light page, checks that “Item added” was absent, then clicks once and waits for it. Watch proof/action.webm through the response. Verify side effects through a second view if relevant.
- **Longer journey.** Start native recording before the first input. Use role and name, show any failure and recovery, end on the visible result. Trim idle time only. If recording fails, label ordered frames as a fallback and disclose the missing video.

## Gotchas

A focus ring or confirmation proves feedback only. A short clip cannot establish durability. A requested color scheme may be ignored by the app. An exit failure can leave partial captures. Never present them as a successful run. Use a fresh folder on retry.

Example with attachments present

> The new cart button confirms each click. Cart contents remain unverified.
>
> **Before** · **After** · **Watch Add item**
>
> **Next** · Open the cart and check the quantity.
