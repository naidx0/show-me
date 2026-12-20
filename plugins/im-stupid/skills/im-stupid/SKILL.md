---
name: im-stupid
description: "Give a short visual handoff after work. Use for I'm Stupid, proof-only wrap-ups, PR handoffs with linked checks, requests to show what changed with screenshots, video, numbers or a diagram, or project instructions enabling this format. Start before edits to preserve the baseline. Skip ordinary questions, casual self-criticism and requests for a full report."
---

# I'm Stupid

Make the result easy to check in seconds. Speak to a capable adult. Never use the skill's name to describe the person.

For a short wrap-up, use only the requested inputs and the relevant recipe. Stay in the assigned folder. Do not search sibling projects for extra material or narrate routine reads. Stop gathering once each claim is supported or marked unverified.

With the plugin's SessionStart hook enabled, use this format by default for work handoffs. Without hooks, users can opt in through AGENTS.md or CLAUDE.md.

> Use im-stupid for work handoffs. Plan evidence before editing and finish with the result, visual proof and one useful next move.

## Launch

Identify the one thing the person should now be able to see or do. Pick the proof below **before changing anything**. Capture the old state or keep its exact revision and inputs. Use the project's verification skill or existing harness first. For a wrap-up of prior work, use supplied evidence and respect read-only requests.

## Doctor

Check build, data, device and access. Start an isolated instance if needed. Verify the actual entry point works. Use safe sample data, hide private information before recording and keep evidence local unless sharing was authorized. Never perform a real purchase, send or deployment to get proof.

## Drive

Use the real control, command or request. Check the resulting state independently. If a task spans rows, cover each distinct claim together. Open only the relevant [recipes](features/README.md).

| What changed | Show |
|---|---|
| [UI or layout](features/screen.md) | Matched **Before** and **After** screenshots, same screen and state. |
| [UX or interaction](features/screen.md) | Short playable clip showing the action and response. Include the stills too for a redesign. |
| [Speed, cost, quality or counts](features/numbers.md) | Before/after table with units, sample sizes, statistic and signed change. |
| [System design, new project, backend fix, connection or feature](features/flow.md) | Small Mermaid diagram of the changed path. Attach a real check for implemented behavior. Label proposals. |
| [More changes and how to capture them](features/changes.md) | Bugs, accessibility, sync, APIs, permissions, migrations, flags, AI output, releases and more. |
| [PR or review handoff](features/links.md) | Link the existing PR, the most relevant job and the exact test or code lines. Put media inline. |

Optional helpers run from the project. Set SKILL to the directory containing this file. Adapt inputs to the actual task.

```sh
node "$SKILL/scripts/capture.cjs" before.html after.html proof "Add item" "Item added"
python3 "$SKILL/scripts/compare.py" runs.csv ms
python3 "$SKILL/scripts/pr_links.py" --list-jobs
```

## Evidence

Show the result in the first screen. Give the strongest proof a short headline in the user's words. A reader should understand the change without opening a log or reading code.

- **Show.** Put the visual directly under its headline. Label both states and what changed. Pair color with text. Give media a short description. For a narrow screen stack the states in time order. A single changed line can be the whole visual.
- **Qualify.** Put failures, regressions and missing checks beside the claim. If blocked, lead with the failed step and what would unblock it. Never fake a baseline. Use a labeled fallback if the preferred format is unavailable.
- **Offer one move.** Name the next useful action only when it adds value. Skip generic offers. Do any remaining in-scope work first.
- **Link the claim.** For repo changes, check for an existing PR when accessible. Follow [the linking guide](features/links.md). Match evidence to the tested revision. Local work stays labeled local. Never create a PR or upload proof just to get a link.
- **Keep supporting detail available.** Use native cards, attachments or descriptive links. Put long logs or secondary views under a disclosure if supported. Keep required evidence such as revision, check and exit code visible. Never send local paths to remote readers.

Count all prose, including captions. Aim for 30 words, cap at 60 unless a required disclosure or requested format needs more. Delete the preamble, procedure, duplicate numbers and repeated conclusion. Honor requests for full detail, code only, structured output or no media. Ordinary questions need a direct answer.

Example of a partial result

**The export finishes locally. Delivery still fails.**

| Step | Observed |
|---|---|
| Create file | 18 rows |
| Send email | Rejected by test mailbox |

Next, check which senders the test mailbox allows.

## Cleanup

Stop only what you started. Remove disposable state. Keep proof in a new, durable task folder outside version control or in the user's requested location. Reopen every linked file after cleanup, play the clip, and check captions against what is visible. Don't link inaccessible local paths to remote readers.
