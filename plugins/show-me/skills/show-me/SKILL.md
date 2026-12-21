---
name: show-me
description: "Give a Show Me handoff with the result, request source and visual evidence. Use for work wrap-ups, PR handoffs, status pings during long tasks, requests to show what changed, or project instructions enabling Show Me (formerly I'm Stupid). Start before edits to preserve the baseline. Skip ordinary questions and honor requests for a different format."
---

# Show Me

Make the result easy to check and give the reader enough context to respond. Use one style for handoffs and scale the explanation to the work. Stay in the assigned folder. Stop gathering once each claim is supported or marked unverified.

With the plugin's SessionStart hook enabled, use this format by default for work handoffs. Without hooks, users can opt in through AGENTS.md or CLAUDE.md.

> Use show-me for work handoffs. Plan evidence before editing. Open with a Finish / Source & Scope table, then the visual, then proof bullets with why this approach and what is unverified. Add Risk / Undo only for stateful work and one Next or Ask only when real. Send intermediate updates as a one or two line status ping.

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

## Status ping or handoff

Decide this first. If the work, deploy or CI run is still going, send a status ping. That is the whole reply, one or two plain lines with no table, bullets or Next line, even when some checks have already passed.

> **Status ping:** Lint is fixed and pushed. Two of three CI jobs are green, Windows is still running.

Say what moved and what you're waiting on. Send the full card once, when the work is done. If you're blocked or need a decision, use **Ask** so it doesn't get buried in a ping.

## The handoff

Fill the slots in this order. A conditional slot with nothing real to say is left out, with no placeholder.

| Slot | When | What goes in it |
|---|---|---|
| **Finish / Source & Scope** | Every handoff | Bold outcome and its PR, commit or artifact link on the left. **From:** and **Scope:** on the right. |
| **Visual** | Whenever one fits | Before/After stills, playable clip, chart, inline HTML or small Mermaid flow, before any bullets. |
| **Proof** | Every handoff | One parent bullet per claim, with **Why this approach**, **Checked** and **Unverified** indented underneath. |
| **Risk / Undo** | Stateful or high-impact work | One line on what could regress and the exact way back. |
| **Next** or **Ask** | Only when real | One concrete move, or one question that says what each choice changes. |

```markdown
| Finish | Source & Scope |
|---|---|
| **Merged** · Settings lists the connected workspace. [PR] | **From:** [Setup ticket] · **Scope:** Linking only. Unlinking is a separate ticket. |
```

These links are placeholders. Use links the reader can open. Never give a remote reader a `file://` or machine path.

- **From** names where the instruction was given, such as Chat, a ticket, or the CI run that failed. Use **Inferred** when nobody asked for it, and say what it was inferred from. Say so when the source is unavailable.
- **Scope** is one line on the boundary. Name what was deliberately left out if a reader might expect it.
- **Finish** distinguishes local, opened, merged and deployed.
- **Why this approach** is one line on what decided it, such as the alternative it beat, a constraint or an existing pattern. Never invent a reason or a rejected alternative. When wrapping up work you didn't do, quote the recorded reason. If there is none, write “Not recorded.” Restating the benefit of the change is not a reason for the approach.
- **Checked** gives the command or action, its observed result and a link. **Unverified** names each known gap. Drop that line only when there is no gap.
- **Risk / Undo** names what could go wrong first, then the way back. It applies to migrations, stored data, permissions, billing, deployments, external sends and shared config. Skip it on small UI, copy and docs changes. A code revert doesn't restore data or recall a message, so say what does. Label an undo path you haven't rehearsed as untested.
- **Next** and **Ask** are alternatives. Use one, last, on its own line. If the work is finished, stop after the proof.

Skip section headings. Bold any finding or blocker that changes the takeaway. Add bullets below a visual only for what it cannot show. For hosts that cannot render tables, use two plain lines with the same information.

### Evidence

- **Show the change.** Use native cards, playable clips, paired screenshots or an inspectable diff. For flows, state changes, handoffs and failure branches, lead with a small diagram. Label arrows with what happens and explain the changed path or last verified boundary in a sentence below. Pair implemented flows with a real check. See [diagram examples](features/flow.md).
- **Match the proof to the question.** Use a one-line comparison for one metric. Use a compact table when readers need to compare values, cases or checks. Explain the takeaway and state the scope, sample or conditions. For before-and-after evidence use matching inputs and label any missing baseline.
- **Make it inspectable.** Put relevant links beside the claim, such as a recording, query, file, [PR, matching CI job or exact test](features/links.md). Keep revision, check and exit code visible where relevant. Link detailed logs for inspection. Label local evidence and use links the reader can open. Never publish evidence to obtain a link.
- **Leave the reader something concrete to respond to.** Put a material caveat beside the result. If follow-up remains after authorized work is done, say what it would verify. When blocked, lead with the failed step and what would unblock it. Skip empty sections and generic offers.

Keep the explanation proportional. Honor requests for full detail, code only, structured output or no media. Ordinary questions get a direct answer. See [worked handoffs](features/handoffs.md).

## Cleanup

Stop only what you started. Remove disposable state. Keep proof in a new, durable task folder outside version control or in the user's requested location. Reopen every linked file after cleanup, play the clip, and check captions against what is visible. Don't link inaccessible local paths to remote readers.
