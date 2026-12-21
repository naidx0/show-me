# Show Me

A local plugin for Codex and Claude Code. After setup, give your agent a normal task. A session-start hook asks it to show the result, say where the request came from and what was in scope, and put visual evidence before a compact proof table and any next decision. Ordinary questions keep their usual format. The model decides how to answer. The plugin never intercepts or rewrites messages.

## Install

Keep this extracted folder somewhere permanent. Open a terminal here, beside this README. Use a recent CLI and Node.js on PATH. Run the commands for your host only.

### Codex

```sh
codex plugin marketplace add .
codex plugin add show-me@plain-proof
```

Open Codex and review the plugin's SessionStart command in `/hooks` or Settings → Hooks. It runs only after you trust it. Start a fresh session. Changes to the hook may need another review.

### Claude Code

```sh
claude plugin marketplace add ./
claude plugin install show-me@plain-proof
```

Start a new trusted session. Check `/hooks` if the startup instruction is missing. Your organization's policy may disable plugins or hooks.

## Try it

Ask “Summarize these local page-load measurements in ms. Old 220, 210, 200. New 150, 160, 170.” Expect the medians, 210 and 160 ms, with a 50 ms drop and a note on what the local check leaves unverified. Then ask “What is a median?” Expect an ordinary answer.

If the default is unavailable, ask the agent to use the show-me skill explicitly. For a single exception, ask for a full explanation. To silence the hook, set SHOW_ME_OFF=1 in the host environment before launch. The skill remains available on request.

## Link a change to its proof

Try “Show what changed in this PR. Link the exact check and the test I should review first.” For GitHub.com the optional pr_links.py helper uses Python 3 and an authenticated GitHub CLI. It reads PR details and any selected job or source file, then prints Markdown locally. It never posts a comment, opens a PR or uploads evidence. The startup hook does no lookups.

See the skill’s features/changes.md for capture setups and features/links.md for the PR template, review links and fallbacks.

## What runs

Inspect plugins/show-me/hooks/start.cjs. It prints fixed instructions. It does not read your prompt, record your desktop, change project instructions or upload files. The agent still uses its normal tools and permissions. Review evidence for private information before sharing.

The optional browser helper needs local Playwright, matching Chromium and the Playwright video encoder. It creates a local index.html next to its captures. Keep those files together. The chart helper needs only Python 3. It prints text charts and writes an SVG when asked. No extra dependencies are required for inline tables and diagrams.

## Remove

Run only the pair for the host you used. Remove the local folder after unregistering it.

```sh
codex plugin remove show-me@plain-proof
codex plugin marketplace remove plain-proof
```

```sh
claude plugin uninstall show-me@plain-proof
claude plugin marketplace remove plain-proof
```

[Codex plugin guide](https://developers.openai.com/plugins/build/plugins) · [Codex hook review](https://learn.chatgpt.com/docs/hooks) · [Claude Code marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) · [Claude Code hooks](https://code.claude.com/docs/en/hooks)
