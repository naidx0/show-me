# Show Me

See what changed, inspect the evidence and understand what needs your attention. Install or invoke it as `show-me`.

## Give this to your agent

> Install Show Me from https://github.com/naidx0/show-me for this agent. Follow INSTALL.md for your host. Check for an existing copy first. Use it by default for work handoffs, keep ordinary questions normal, and run the smoke test. Tell me what loaded and whether I need to review a hook.

[Installation and updates](INSTALL.md) · [Read the skill](plugins/show-me/skills/show-me/SKILL.md) · [Inspect the startup hook](plugins/show-me/hooks/start.cjs)

## Example handoff

| Finish | Why |
|---|---|
| **Implemented locally** · Save shows “Saved” when clicked. | The demo request asked for a more visible Save button and an acknowledgment on click. |

| Before | After |
|---|---|
| ![Profile with a gray Save button](docs/before-light.png) | ![Profile with a blue Save button](docs/after-light.png) |

- **Local demo**
  - Same form before and after.
  - Clicking Save shows “Saved” beside the button.
  - The demo has no storage.

**Next** · Once storage is connected, reload the page and check that the edited name survives.

[More worked handoffs](plugins/show-me/skills/show-me/features/handoffs.md)

## What you get

| Change | Proof |
|---|---|
| Interface or interaction | Matched screenshots or a short clip showing the action and result |
| Performance, cost or quality | Before, after, sample sizes and signed difference |
| Backend or design | Small Mermaid diagram with the last verified step |
| Pull request | PR, matching CI job and exact test lines when available |

[19 capture examples](plugins/show-me/skills/show-me/features/changes.md) · [Review links and PR template](plugins/show-me/skills/show-me/features/links.md)

The plugin adds a short instruction when the session starts. The agent chooses the evidence. It can still miss the format. The hook itself never records the screen, reads prompts, uploads files or edits your project.

## Sharing

Each machine, remote workspace or isolated agent needs access to this repo or a copy of the plugin. For a private repo, use an account with read access. Never send credentials in chat. An authorized recipient can also install from a GitHub source ZIP, including the hidden marketplace directories.

For work across agents, pass along the tested commit ID, the evidence link and what remains unverified. Recheck the revision before reusing another agent's proof.
