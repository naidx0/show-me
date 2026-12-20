# I'm Stupid

Short, visual answers when an agent finishes work. See what changed, what was checked and what still needs attention.

## Give this to your agent

> Install I'm Stupid from https://github.com/naidx0/im-stupid for this agent. Follow INSTALL.md for your host. Check for an existing copy first. Use it by default for work handoffs, keep ordinary questions normal, and run the smoke test. Tell me what loaded and whether I need to review a hook.

[Installation and updates](INSTALL.md) · [Read the skill](plugins/im-stupid/skills/im-stupid/SKILL.md) · [Inspect the startup hook](plugins/im-stupid/hooks/start.cjs)

## Example handoff

**Save is now blue and shows “Saved” on click.** This local demo has no storage.

| Before | After |
|---|---|
| ![Profile with a gray Save button](docs/before-light.png) | ![Profile with a blue Save button](docs/after-light.png) |

Next, connect Save to storage and verify the value after a reload.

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
