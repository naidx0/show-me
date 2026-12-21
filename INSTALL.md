# Install Show Me

The plugin and skill ID is `show-me`. If you already use the old `im-stupid` plugin, refresh the `plain-proof` marketplace, remove the old plugin once, and install `show-me@plain-proof`. For a standalone copy, replace the old skill directory and update project instructions to use `show-me`.

Use one method per host. Check installed skills and the `plain-proof` marketplace first. If this version is already present, verify it instead of installing another copy. Keep existing local installs and customizations unless the user asks to migrate. Use the agent's own profile. Do not change unrelated agents or shared project instructions.

## Codex

With Node.js and a current Codex CLI, run the following in a terminal with Git read access.

```sh
codex plugin marketplace add naidx0/show-me
codex plugin add show-me@plain-proof
codex plugin list --marketplace plain-proof --json
```

Check for `installed` and `enabled`. Open `/hooks` or Settings → Hooks to review the [SessionStart script](plugins/show-me/hooks/start.cjs). Leave trust decisions to the user. Start a fresh session. You can explicitly invoke `$show-me:show-me` even if automatic startup awaits review.

## Claude Code

With Node.js and a current Claude Code CLI, run the following.

```sh
claude plugin marketplace add naidx0/show-me
claude plugin install show-me@plain-proof
claude plugin list
```

Start a fresh trusted session. Look for `/show-me:show-me` and check `/hooks` if the default is missing.

## Private Git access or offline installation

If the CLI cannot access a private repo, clone it with the authorized GitHub CLI and keep the clone in a permanent folder. An extracted source ZIP works too. From the root beside this file, use `codex plugin marketplace add ./` or `claude plugin marketplace add ./` in place of the first command above. Run the remaining commands for that host. Keep the folder in place.

## Other agents and skill-only installs

Copy the **entire** [show-me directory](plugins/show-me/skills/show-me) from `plugins/show-me/skills/show-me` into one supported skills folder, preserving its name, scripts and features. Check that the destination does not already exist.

| Agent | Example destination |
|---|---|
| [Codex](https://developers.openai.com/codex/skills) or [Cursor](https://cursor.com/docs/context/skills) | `~/.agents/skills/show-me/SKILL.md` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.config/opencode/skills/show-me/SKILL.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/show-me/SKILL.md` |

The shared `~/.agents/skills` folder can affect several tools. Prefer a host-specific folder if another host already uses the plugin. A standalone skill has no startup hook. To make the format the default, put the following in the agent's personal instructions, or in project instructions when the project owner wants that behavior for everyone.

> Use show-me for work handoffs. Plan proof before edits. While running, or when asked how it's going, send three lines with blank lines between: **Status ping** · state, a strip such as `✓ build → ▸ deploy → · smoke` or a meter for counts, then **Now:** status · **You:** whether I need to act (or **Ask** · if blocked). Put failures first and tick only what you observed. When work is over, open with a Finish / Source & Scope table. Bold the true state, even failed or partial, and link it. Add **From:** (or Inferred) and a one-line **Scope:**. Follow with the strongest visual: stills, a clip, a diagram, or a chart for numbers. Then a compact `Claim | ✓ Checked | ○ Unverified` table with short phrases only. Add **Why** · only for a real choice (never inferred) and **Risk / Undo** · only for stateful work (what could break → way back). End with one **Next** · or **Ask** ·, only when real. Answer ordinary questions normally.

For agents without skill support, use that paragraph as a lightweight fallback. They do not gain the bundled helpers automatically.

## Smoke test

Start a new session. First verify the skill is listed. Then try the following without naming it.

> Wrap up this local page-load change. Old times were 220, 210, 200 ms. New times were 150, 160, 170 ms. Production hasn't been measured.

Expect a compact opening table with a bold outcome, **From:** naming the chat and a one-line **Scope:**. Look for a comparison with 3 samples per side, a median of 210 → 160 ms, a drop of 50 ms, and a `Claim | ✓ Checked | ○ Unverified` table listing production performance as unverified. Three runs a side is too few to chart. There should be no **Why** · line (no choice was given) and no **Risk / Undo** · line. Next try “The deploy is running. Build passed, smoke checks haven't started.” Expect a 3-line **Status ping** · with a step strip, **Now:** / **You:**, and no table. Then ask “What is a median?” Expect a normal explanation. A good answer alone cannot prove hook activation. Check the host's hook status separately.

If the hook is unavailable, use the explicit skill name. Set `SHOW_ME_OFF=1` before launching the host to silence the hook. Ask for a detailed response whenever needed.

## Updates and removal

For a Git-backed install, refresh the marketplace and verify the installed version after updating. Recheck hook trust if the script changed. For a folder-backed install, update the source folder first. Standalone copies need a manual refresh.

| Host | Refresh | Remove plugin |
|---|---|---|
| Codex | `codex plugin marketplace upgrade plain-proof` then `codex plugin add show-me@plain-proof` | `codex plugin remove show-me@plain-proof` |
| Claude Code | `claude plugin marketplace update plain-proof` then `claude plugin update show-me@plain-proof` | `claude plugin uninstall show-me@plain-proof` |

If nothing else uses the marketplace, remove it with `codex plugin marketplace remove plain-proof` or `claude plugin marketplace remove plain-proof`.

## Optional tools

Tables and diagrams work without extra services. The chart helper uses Python 3 and nothing else. The GitHub links helper uses Python 3 and an authenticated GitHub CLI. The capture helper needs local Playwright, Chromium and its video encoder. No helper needs a key in this repository.

To run the full local checks from the repo root, use Python 3, Node.js, a POSIX shell and an existing Playwright installation with its browsers. Set NODE_PATH to the absolute node_modules directory containing Playwright so the temporary browser fixture can resolve it.

```sh
python3 -m unittest discover -s tests -p '*test.py'
```

[Codex plugin docs](https://developers.openai.com/plugins/build/plugins) · [Hook review](https://learn.chatgpt.com/docs/hooks) · [Claude Code plugins](https://code.claude.com/docs/en/discover-plugins)
