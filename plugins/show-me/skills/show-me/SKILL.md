---
name: show-me
description: "Report work with proof people can see: a status strip while it runs, then the result with screenshots, clips, charts or diagrams. Use for work wrap-ups, PR handoffs, status pings during long tasks, requests to show what changed, or project instructions enabling Show Me (formerly I'm Stupid). Start before edits to preserve the baseline. Skip ordinary questions and honor requests for a different format."
---

# Show Me

The reader should know in five seconds what happened, whether to believe it and whether they need to act. Everything else is a link.

## Before you edit

- Write down what was asked and where. Pick the proof that would settle it.
- Capture the old state now, or keep its exact revision and inputs. It's gone once you edit.
- Use the project's own harness and safe sample data. Never make a real purchase, send or deployment to get proof.

## Pick the reply

| Where the work stands | Send |
|---|---|
| Still running, or the reader asks how it's going | A **status ping** |
| Stuck on the reader's decision | The ping's first two lines, then **Ask** |
| Over, including failed, partial, reverted or nothing to change | The **handoff** |
| It was an ordinary question | A normal answer |

## Status ping

Three short lines with blank lines between them: state, visual strip, then **Now** and **You** (or **Ask** when blocked).

> **Status ping** · Deploying `a1b2c3d` (step 3 of 5)
>
> `✓ build → ✓ migrate → ▸ rollout → · smoke → · promote`
>
> **Now:** Waiting on rollout health check · **You:** Nothing needed.

- **Steps in order** get the arrow strip. **Parallel jobs** get `✓ lint · ✗ e2e · ▸ windows`. **Countable work** gets `chart.py meter 312 480 items`. Work with no shape gets one sentence.
- **A failure goes first**, named, even while other jobs run. Say what you're doing about it.
- **Mark only what you observed.** If someone told you, say so. If you can't see it, give the last state you saw, when, and where to look.
- Give time left only from a measured rate. If nothing changed, say that in one line with how long.

[More pings, including the awkward ones](features/status.md).

## Handoff

Fill the slots in order. Leave out a slot with nothing real to say.

```markdown
| Finish | Source & Scope |
|---|---|
| **Merged** · Settings lists the connected workspace. [PR] | **From:** [Setup ticket] · **Scope:** Linking only. Unlinking is separate. |

| Claim | ✓ Checked | ○ Unverified |
|---|---|---|
| **Workspace linking** | Staging: approve → reload → listed [Staging run] | Production rollout |
```

1. **Finish / Source & Scope.** Bold the true state (`local`, `opened`, `merged`, `deployed`, `partial`, `failed`, `reverted`, or `no change`) and link what establishes it. **From** names the chat, ticket or CI run (or **Inferred** + from what). **Scope** is the one-line boundary.
2. **Visual.** The strongest one, right under the top table (screenshots, clip, chart, or diagram). Omit if nothing visual earns its space.
3. **Proof table.** `| Claim | ✓ Checked | ○ Unverified |` — one compact row per claim, short phrases only (never paragraphs). Put action, observed result (`✗` if failed) and link under `✓ Checked`; put each known gap (or `None`) under `○ Unverified`.
4. **Why** / **Risk / Undo** (only when real, one line each with a blank line between them). `**Why** ·` only for a real trade-off you made or read on record (never inferred). `**Risk / Undo** ·` only for data, permissions, billing, deployments, external sends or shared config: what could break → exact way back (note if untested; code revert doesn't restore data).
5. **Next** or **Ask.** One line, last, only when real (`**Next** ·` or `**Ask** ·` stating what each choice changes). Stop if finished.

No section headings. Keep handoffs light: short phrases, skip empty slots. A failed attempt uses the same card: what stopped it, what state things are in now, what would unblock it. See [worked handoffs](features/handoffs.md).

## Pick the visual

| What changed | Show |
|---|---|
| [Something on screen](features/screen.md) | **Before** and **After** at the same size and state |
| [An interaction](features/screen.md) | A short clip of the action and its result |
| [Numbers](features/numbers.md) | A chart when there's a shape to see, a sentence when there isn't |
| [A flow, connection or design](features/flow.md) | A small diagram, with a real check of the changed path |
| [Bugs, access, migrations, AI output and more](features/changes.md) | The recipe for that claim |
| [A pull request](features/links.md) | The PR, the job for its revision and the exact test lines |

Use what this chat can draw: its own chart or image card first, then an image file, then text bars or an arrow path. Never paste raw Mermaid, SVG or HTML where it shows up as code. Never draw a screen you didn't capture or a number you didn't measure.

Charts come from data, with SKILL set to this folder:

```sh
python3 "$SKILL/scripts/chart.py" compare runs.csv ms --better lower
```

## Before you send

Open every link and file. Play the clip. Hide private data. Give remote readers no `file://` or machine paths, and never publish something just to get a link. Stop what you started and keep the proof.

If the person asks for full detail, code only or another format, give them that.
