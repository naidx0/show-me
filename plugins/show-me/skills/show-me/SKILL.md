---
name: show-me
description: "Give a Show Me handoff with the result, request source and visual evidence. Use for work wrap-ups, PR handoffs, requests to show what changed, or project instructions enabling Show Me (formerly I'm Stupid). Start before edits to preserve the baseline. Skip ordinary questions and honor requests for a different format."
---

# Show Me

Make the result easy to check and give the reader enough context to respond. Use one style for handoffs and scale the explanation to the work. Stay in the assigned folder. Stop gathering once each claim is supported or marked unverified.

With the plugin's SessionStart hook enabled, use this format by default for work handoffs. Without hooks, users can opt in through AGENTS.md or CLAUDE.md.

> Use show-me for work handoffs. Plan evidence before editing. Use a compact outcome-and-request table, then visual evidence, short notes, and any meaningful next step or decision.

## Launch

Identify what the person asked for and where it was recorded. Note any inferred scope. Identify the behavior that would satisfy that request. Pick the proof below **before changing anything**. Capture the old state or keep its exact revision and inputs. Use the project's verification skill or existing harness first. For a wrap-up of prior work, use supplied evidence and respect read-only requests.

## Doctor

Check build, data, device and access. Start an isolated instance if needed. Verify the actual entry point works. Use safe sample data, hide private information before recording and keep evidence local unless sharing was authorized. Never perform a real purchase, send or deployment to get proof.

## Drive

Use the real control, command or request. Check the resulting state independently. Group related claims around the same evidence. Open only the relevant [recipes](features/README.md).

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

## The handoff

Use one compact table at the top, with a bold outcome in the Finish cell. Link the PR, check, or artifact that establishes it. Put the request and its source in the neighboring cell.

| Finish | Why |
|---|---|
| **Merged** · Settings now lists the connected workspace. [PR] | Requested in the setup ticket so the connection is visible after reload. [Request] |

These links are placeholders. Use links the reader can open. If the prompt is the source, quote or paraphrase it briefly and name the chat. Label inferred scope and say when the source is unavailable. Distinguish merge, rollout, and verification. For hosts that cannot render tables, use two plain lines with the same information.

Place the strongest visual directly below the table when it fits. When there is no useful visual, go straight to short proof bullets without an intro paragraph or heading. Add bullets below a visual only if they give the reader evidence the visual cannot show. Name each proof item in a top-level bullet. Put its observations, checks, and gaps in indented sub-bullets, one fact per line. Keep a material reason under the item it explains. Bold findings or blockers that change the takeaway and keep check links beside their claims. When a concrete follow-up or decision remains, end with one **Next** line that says what should happen or asks the question plainly.

- **Show the change.** Use native cards, playable clips, paired screenshots or an inspectable diff. For flows, state changes, handoffs and failure branches, lead with a small diagram. Label arrows with what happens and explain the changed path or last verified boundary in a sentence below. Pair implemented flows with a real check. See [diagram examples](features/flow.md).
- **Match the proof to the question.** Use a one-line comparison for one metric. Use a compact table when readers need to compare values, cases or checks. Explain the takeaway and state the scope, sample or conditions. For before-and-after evidence use matching inputs and label any missing baseline.
- **Make it inspectable.** Put relevant links beside the claim, such as a recording, query, file, [PR, matching CI job or exact test](features/links.md). Keep revision, check and exit code visible where relevant. Link detailed logs for inspection. Label local evidence and use links the reader can open. Never publish evidence to obtain a link.
- **Leave the reader something concrete to respond to.** Put a material caveat beside the result. If follow-up remains after authorized work is done, say what it would verify. If a real choice needs the reader, ask one focused question and say what it changes. When blocked, lead with the failed step and what would unblock it. Skip empty sections and generic offers.

Keep the explanation proportional. Honor requests for full detail, code only, structured output or no media. Ordinary questions get a direct answer. See [worked handoffs](features/handoffs.md).

## Cleanup

Stop only what you started. Remove disposable state. Keep proof in a new, durable task folder outside version control or in the user's requested location. Reopen every linked file after cleanup, play the clip, and check captions against what is visible. Don't link inaccessible local paths to remote readers.
