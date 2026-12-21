# Show Me

See what changed, inspect the evidence and understand what needs your attention. Show Me is the new name for I'm Stupid. Existing installations use the same plugin ID.

## Give this to your agent

> Install Show Me from https://github.com/naidx0/im-stupid for this agent. Follow INSTALL.md for your host. Check for an existing copy first. Use it by default for work handoffs, keep ordinary questions normal, and run the smoke test. Tell me what loaded and whether I need to review a hook.

[Installation and updates](INSTALL.md) · [Read the skill](plugins/im-stupid/skills/im-stupid/SKILL.md) · [Inspect the startup hook](plugins/im-stupid/hooks/start.cjs)

## Example handoff

**Result** · Implemented locally. Save now stands out and confirms your click.

**Scope** · Demo request to make Save easier to spot and acknowledge the click.

**Proof**

| Before | After |
|---|---|
| ![Profile with a gray Save button](docs/before-light.png) | ![Profile with a blue Save button](docs/after-light.png) |

- Same form before and after. Clicking Save now shows “Saved” beside the button.
- The local demo has no storage.

**Next** · Once storage is connected, reload the page and check that the edited name survives.

[More worked handoffs](plugins/im-stupid/skills/im-stupid/features/handoffs.md)

## What you get

| Change | Proof |
|---|---|
| Interface or interaction | Matched screenshots or a short clip showing the action and result |
| Performance, cost or quality | Before, after, sample sizes and signed difference |
| Backend or design | Small Mermaid diagram with the last verified step |
| Pull request | PR, matching CI job and exact test lines when available |

[19 capture examples](plugins/im-stupid/skills/im-stupid/features/changes.md) · [Review links and PR template](plugins/im-stupid/skills/im-stupid/features/links.md)

The plugin adds a short instruction when the session starts. The agent chooses the evidence. It can still miss the format. The hook itself never records the screen, reads prompts, uploads files or edits your project.

## Sharing

Each machine, remote workspace or isolated agent needs access to this repo or a copy of the plugin. For a private repo, use an account with read access. Never send credentials in chat. An authorized recipient can also install from a GitHub source ZIP, including the hidden marketplace directories.

For work across agents, pass along the tested commit ID, the evidence link and what remains unverified. Recheck the revision before reusing another agent's proof.
